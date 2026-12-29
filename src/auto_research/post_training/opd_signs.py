"""Sampled-token OPD sign probes from arXiv:2612.44503v1, Algorithm 1 (p. 24).

The API consumes log probabilities of the same student-sampled actions under
three policies. The CPU diagnostic uses a tiny autoregressive categorical policy.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import math

import torch
from torch import Tensor

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class Probe:
    selected: Tensor  # S, or its size-matched control for the two flip probes
    mismatches: Tensor  # M, strict opposite signs on valid tokens
    edited: Tensor  # positions affected by the particular probe
    weights: Tensor  # detached and zero on padding


def _random_subset(pool: Tensor, count: int, generator: torch.Generator | None) -> Tensor:
    indices = pool.flatten().nonzero().flatten()
    order = torch.randperm(len(indices), generator=generator, device=pool.device)
    mask = torch.zeros_like(pool.flatten())
    mask[indices[order[:count]]] = True
    return mask.view_as(pool)


@torch.no_grad()
def probe_weights(
    log_student: Tensor,
    log_teacher: Tensor,
    log_reference: Tensor,
    valid: Tensor,
    *,
    probe: str,
    selection: str = "critical",
    ratio: float = 0.2,
    unit_magnitude: bool = True,
    generator: torch.Generator | None = None,
) -> Probe:
    """Algorithm 1, lines 3–18. All tensors are [batch, response time].

    For fractional cardinalities use floor(ratio * valid_count), breaking ties
    in row-major order. Padding is excluded even if its payload is nonfinite.
    """
    if valid.ndim != 2 or valid.dtype != torch.bool or not valid.any():
        raise ValueError("expected a 2D boolean mask with at least one valid token")
    if probe not in ("flip", "flip rest", "mask", "replace"):
        raise ValueError("unknown probe")
    if selection not in ("critical", "random"):
        raise ValueError("unknown selection")
    if isinstance(ratio, bool) or not 0 <= ratio <= 1 or type(unit_magnitude) is not bool:
        raise ValueError("expected ratio in [0, 1] and boolean unit_magnitude")
    logs = []
    for x in (log_student, log_teacher, log_reference):
        if x.shape != valid.shape or x.device != valid.device or not x.is_floating_point():
            raise ValueError("expected matching floating point log probabilities")
        x = x.masked_fill(~valid, 0)
        if not torch.isfinite(x).all() or (x > 0).any():
            raise ValueError("valid log probabilities must be finite and nonpositive")
        logs.append(x if x.dtype == torch.float64 else x.float())
    student, teacher, reference = logs
    a_t, a_r = teacher - student, reference - student
    positions = valid.flatten().nonzero().flatten()
    # Use the requested decimal fraction, e.g. 0.29 of 100 is exactly 29.
    count = math.floor(len(positions) * Fraction(str(ratio)))
    order = a_r.abs().flatten()[positions].argsort(descending=True, stable=True)
    selected = torch.zeros_like(valid.flatten())
    selected[positions[order[:count]]] = True
    selected = selected.view_as(valid)
    # Compare signs directly to avoid underflow of the product of small gaps.
    mismatch = valid & (a_t.sign() * a_r.sign() < 0)
    edited = selected & mismatch
    if selection == "random":
        if probe in ("flip", "flip rest"):
            selected = _random_subset(valid, count, generator)
        else:
            positive, negative = a_t > 0, a_t < 0
            edited = _random_subset(
                mismatch & positive, int((edited & positive).sum()), generator
            ) | _random_subset(mismatch & negative, int((edited & negative).sum()), generator)

    weights = (
        a_t.sign()
        if unit_magnitude
        else (teacher.clamp_min(-10) - student.clamp_min(-10)).clamp(-10, 10)
    )
    if probe in ("flip", "flip rest"):
        edited = selected if probe == "flip" else valid & ~selected
        weights[edited] *= -1
    elif probe == "mask":
        weights[edited] = 0
    else:
        weights[edited] = weights[edited].abs() * a_r[edited].sign().to(weights.dtype)
    return Probe(selected, mismatch, edited, weights)


def sampled_loss(
    log_student: Tensor,
    log_teacher: Tensor,
    log_reference: Tensor,
    valid: Tensor,
    *,
    rollout_log_probs: Tensor | None = None,
    **options,
) -> tuple[Tensor, Probe]:
    """Eq. 2 with detached weights and Appendix A.2 token averaging.

    Optional generation log probabilities enable the capped rollout correction
    when the training and generation policies differ. Call before updating the student.
    """
    result = probe_weights(log_student, log_teacher, log_reference, valid, **options)
    weights = result.weights[valid]
    if rollout_log_probs is not None:
        if (
            rollout_log_probs.shape != valid.shape
            or rollout_log_probs.device != valid.device
            or not rollout_log_probs.is_floating_point()
        ):
            raise ValueError("incompatible rollout probabilities")
        rollout = rollout_log_probs.detach()[valid]
        if not torch.isfinite(rollout).all() or (rollout > 0).any():
            raise ValueError("invalid rollout log probabilities")
        log_ratio = log_student.detach()[valid].to(weights.dtype) - rollout.to(weights.dtype)
        weights = weights * log_ratio.clamp_max(math.log(5)).exp()
    # Masked positions still contribute to the denominator.
    return -(weights * log_student[valid]).mean(), result


def diagnostic(seed: int, device: str = "cpu") -> dict:
    """Generate two fresh on-policy batches and update a bigram student with masking."""
    if device != "cpu":
        raise ValueError("CPU diagnostic only")
    generator = torch.Generator().manual_seed(seed)
    initial, teacher, reference = torch.randn(3, 9, 9, dtype=torch.float64, generator=generator)
    student = initial.clone().requires_grad_()
    optimizer = torch.optim.SGD([student], lr=0.1)
    matched, edited = True, 0
    for _ in range(2):
        with torch.no_grad():
            probs = student.softmax(-1)
            tokens = [torch.randint(9, (12,), generator=generator)]
            for _ in range(10):
                tokens.append(torch.multinomial(probs[tokens[-1]], 1, generator=generator)[:, 0])
            context = torch.stack(tokens[:-1], dim=1)
            actions = torch.stack(tokens[1:], dim=1)
        logs = [x.log_softmax(-1)[context, actions] for x in (student, teacher, reference)]
        valid = torch.ones_like(actions, dtype=torch.bool)
        loss, result = sampled_loss(*logs, valid, probe="mask")
        control = probe_weights(*logs, valid, probe="mask", selection="random", generator=generator)
        gap = logs[1] - logs[0].detach()
        for sign in (gap > 0, gap < 0):
            matched &= int((result.edited & sign).sum()) == int((control.edited & sign).sum())
        edited += int(result.edited.sum())
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    change = float((student.detach() - initial).norm())
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "matched_control_counts": matched,
            "masked_disagreements": edited > 0,
            "detached_weights": not result.weights.requires_grad,
            "student_changed": change > 0,
        },
        "metrics": {
            "valid_tokens": 240,
            "masked_tokens": edited,
            "student_update_norm": change,
        },
    }
