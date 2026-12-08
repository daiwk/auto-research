"""ReActOPSD §4.2–4.3 on supplied, aligned post-rollout inputs."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np

REQUIRES_GPU_VALIDATION = False


def route_local_hints(
    sampled_token_ids: Sequence[Sequence[int]],
    accepted_hints: Sequence[str | None],
    *,
    reconsider_token_id: int,
) -> tuple[str | None, ...]:
    """Route a prevalidated hint only when the sampled response contains the marker.

    The caller already performed the rollout, generated hints, and checked their
    format and command legality. A missing or rejected hint is represented by
    None. Outputs go to teacher scoring only, alongside the caller's static
    skills. This function never changes the sampled actions or student context.
    """
    if type(reconsider_token_id) is not int or reconsider_token_id < 0:
        raise ValueError("the reconsideration marker must be a nonnegative token id")
    if len(sampled_token_ids) != len(accepted_hints):
        raise ValueError("one hint disposition is required per decision")
    if any(hint is not None and (not isinstance(hint, str) or not hint.strip()) for hint in accepted_hints):
        raise ValueError("hints must be prevalidated nonempty strings or None")
    return tuple(
        hint if reconsider_token_id in token_ids else None
        for token_ids, hint in zip(sampled_token_ids, accepted_hints)
    )


@dataclass(frozen=True)
class DistillationResult:
    loss: float
    weights: np.ndarray
    student_logprob_gradient: np.ndarray


def sampled_token_distillation(
    teacher_log_probs,
    student_log_probs,
    response_mask,
    *,
    beta: float,
) -> DistillationResult:
    """Compute Eq. 7 and its gradient with respect to sampled student log-probabilities.

    Both score matrices refer to the same sampled tokens/prefixes. The teacher
    scores come from the fixed pre-update policy under its augmented context.
    The gradient holds teacher scores and gate weights fixed. It is a derivative
    at the log-probability interface, not a parameter update.
    """
    teacher = np.asarray(teacher_log_probs, dtype=np.float64)
    student = np.asarray(student_log_probs, dtype=np.float64)
    mask = np.asarray(response_mask)
    if teacher.ndim != 2 or teacher.shape != student.shape or teacher.shape != mask.shape:
        raise ValueError("teacher, student, and response mask must be aligned [decision, token] matrices")
    if mask.dtype != np.bool_ or not mask.any():
        raise ValueError("the response mask must be boolean with at least one valid token")
    if not np.isfinite(beta) or beta < 0:
        raise ValueError("beta must be finite and nonnegative")

    valid_teacher = teacher[mask]
    valid_student = student[mask]
    if any(not np.isfinite(values).all() or (values > 0).any() for values in (valid_teacher, valid_student)):
        raise ValueError("valid sampled log probabilities must be finite and nonpositive")
    difference = valid_teacher - valid_student
    with np.errstate(over="ignore", under="ignore"):
        weights_valid = np.exp(-np.logaddexp(0, -beta * difference))

    num_valid = len(difference)
    loss = float(np.sum(weights_valid * (difference / num_valid)))
    weights = np.zeros_like(student)
    weights[mask] = weights_valid
    return DistillationResult(loss, weights, -weights / num_valid)


def diagnostic(seed=42, device="cpu"):
    """Check teacher-only hint routing, direction, masking and the frozen gate."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU-only required")
    shift = np.random.default_rng(seed).uniform(0.1, 2.0)
    sampled = ((21, 7, 2), (21, 8), (21, 7))
    hints = route_local_hints(sampled, ("accepted", "untriggered", None), reconsider_token_id=7)
    teacher = np.array([[-1, -2, np.nan], [-2, -3, np.nan]]) - shift
    student = np.array([[-2, -2, np.nan], [-1, -4, np.nan]]) - shift
    mask = np.array([[True, True, False], [True, True, False]])
    output = sampled_token_distillation(teacher, student, mask, beta=2.0)
    weights = output.weights[mask]
    return {
        "seed": seed,
        "device": "cpu",
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "formal_comparison": False,
        "promotion_eligible": False,
        "checks": {
            "hint_requires_marker_and_prevalidation": hints == ("accepted", None, None),
            "larger_teacher_student_gap_means_larger_weight": bool(weights[0] > weights[1] > weights[2]),
            "masked_tokens_have_zero_weight_and_gradient": bool(
                (output.weights[~mask] == 0).all() and (output.student_logprob_gradient[~mask] == 0).all()
            ),
            "detached_gradient_equals_weighted_negative_log_likelihood": bool(
                np.allclose(output.student_logprob_gradient[mask], -weights / 4)
            ),
        },
        "metrics": {
            "signed_loss": output.loss,
            "positive_gap_weight": float(weights[0]),
            "negative_gap_weight": float(weights[2]),
            "routed_local_hints": sum(hint is not None for hint in hints),
            "valid_response_tokens": int(mask.sum()),
        },
    }
