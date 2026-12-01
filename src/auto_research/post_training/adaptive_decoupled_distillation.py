"""ADD top-K+tail regional min-max distillation, 2611.40583v1 Eq.14.

Externally aligned logits only: no vision backbone, crops, EMA teacher, or
on-policy generation. Top-K membership, sign partition and outer max weights
are held fixed during differentiation, while regional masses remain trainable.
"""
from __future__ import annotations

import math
import torch

REQUIRES_GPU_VALIDATION = False


def _logits(value: torch.Tensor, name: str) -> None:
    if (not isinstance(value, torch.Tensor) or value.device.type != "cpu"
            or not value.is_floating_point() or value.ndim < 1 or value.numel() == 0
            or not torch.isfinite(value).all()):
        raise ValueError(f"{name} must be nonempty finite floating CPU logits")


def add_loss(student_logits: torch.Tensor, teacher_logits: torch.Tensor, *,
             top_k: int = 100, alignment_weight: float = .7,
             detach_weights: bool = True) -> torch.Tensor:
    """Eq.14 with student-selected candidates and one aggregated tail outcome.

    Empty sign regions contribute zero. Computation uses log probabilities to
    preserve exact zero-mass limits without adding an artificial epsilon.
    detach_weights=False is an explicit diagnostic shortcut negative control.
    """
    _logits(student_logits, "student")
    _logits(teacher_logits, "teacher")
    if student_logits.shape != teacher_logits.shape or student_logits.dtype != teacher_logits.dtype:
        raise ValueError("matching shapes and dtypes required")
    if type(top_k) is not int or not 1 <= top_k <= student_logits.shape[-1]:
        raise ValueError("top_k must lie in [1,vocabulary_size]")
    if (isinstance(alignment_weight, bool) or not isinstance(alignment_weight, (int, float))
            or not math.isfinite(alignment_weight) or alignment_weight <= 0):
        raise ValueError("positive finite alignment weight required")
    if type(detach_weights) is not bool:
        raise ValueError("detach_weights must be Boolean")
    log_s = student_logits.log_softmax(-1)
    log_t = teacher_logits.detach().log_softmax(-1)
    if not torch.isfinite(log_s).all() or not torch.isfinite(log_t).all():
        raise ValueError("log-probability overflow: logit range is not representable")
    selected = log_s.detach().topk(top_k, dim=-1, sorted=False).indices
    kept_s, kept_t = log_s.gather(-1, selected), log_t.gather(-1, selected)
    signs = kept_t.detach() >= kept_s.detach()
    # Summing large, equal finite logits can overflow even though log_softmax
    # is finite. Keep a connected zero without an avoidable reduction.
    total = log_s[..., 0] * 0
    for membership in (signs, ~signs):
        # logsumexp over an empty region is -inf; replace before subtraction.
        nonempty = membership.any(-1)
        masked_s = kept_s.masked_fill(~membership, -torch.inf)
        masked_t = kept_t.masked_fill(~membership, -torch.inf)
        # Avoid the undefined backward of logsumexp(all -inf), even when its
        # downstream value is masked out by torch.where.
        rs = torch.where(nonempty.unsqueeze(-1), masked_s, torch.zeros_like(masked_s)).logsumexp(-1)
        rt = torch.where(nonempty.unsqueeze(-1), masked_t, torch.zeros_like(masked_t)).logsumexp(-1)
        safe_rs = torch.where(nonempty, rs, torch.zeros_like(rs))
        safe_rt = torch.where(nonempty, rt, torch.zeros_like(rt))
        ws = torch.where(nonempty, rs.exp(), torch.zeros_like(rs))
        wt = torch.where(nonempty, rt.exp(), torch.zeros_like(rt))
        conditional = (torch.where(membership, (kept_s - safe_rs.unsqueeze(-1)).exp(),
                                   torch.zeros_like(kept_s))
                       * torch.where(membership, kept_s - kept_t - safe_rs.unsqueeze(-1)
                                     + safe_rt.unsqueeze(-1), torch.zeros_like(kept_s))).sum(-1)
        weight = torch.maximum(ws, wt)
        if detach_weights:
            weight = weight.detach()
        total = total + ws * (safe_rs - safe_rt) + alignment_weight * weight * conditional
    if top_k < student_logits.shape[-1]:
        tail = torch.ones_like(log_s, dtype=torch.bool).scatter(-1, selected, False)
        ls_tail = log_s.masked_fill(~tail, -torch.inf).logsumexp(-1)
        lt_tail = log_t.masked_fill(~tail, -torch.inf).logsumexp(-1)
        total = total + ls_tail.exp() * (ls_tail - lt_tail)
    result = total.mean()
    if not torch.isfinite(result):
        raise ValueError("ADD objective overflow: finite output required")
    return result


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU-only execution required")
    generator = torch.Generator(device="cpu").manual_seed(seed)
    student = torch.randn(3, 8, generator=generator, dtype=torch.float64).requires_grad_()
    teacher = torch.randn(3, 8, generator=generator, dtype=torch.float64).requires_grad_()
    before = add_loss(student, teacher, top_k=5)
    before.backward()
    gradient = student.grad.clone()
    updated = student.detach() - .01 * gradient
    after = add_loss(updated, teacher, top_k=5)
    shortcut = student.detach().clone().requires_grad_()
    add_loss(shortcut, teacher, top_k=5, detach_weights=False).backward()
    same = add_loss(student.detach(), student.detach(), top_k=5)
    checks = {"finite_student_gradient": bool(torch.isfinite(gradient).all()),
              "teacher_frozen": teacher.grad is None,
              "identical_distribution_zero": abs(float(same)) < 1e-12,
              "gradient_step_decreases_local_objective": bool(after < before),
              "outer_weight_shortcut_changes_gradient": not torch.allclose(gradient, shortcut.grad),
              "logit_shift_invariant": bool(torch.allclose(before.detach(), add_loss(student.detach()+7, teacher.detach()-3, top_k=5)))}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks,
            "metrics": {"add_before": float(before.detach()), "add_after": float(after.detach()),
                        "shortcut_gradient_distance": float((gradient-shortcut.grad).norm()),
                        "student_gradient_norm": float(gradient.norm())}}
