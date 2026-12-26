"""CS-OPD (arXiv:2612.36722v1, §3 and Appendix A), dense CPU reference."""

from __future__ import annotations

import torch
from torch import Tensor

REQUIRES_GPU_VALIDATION = False


@torch.no_grad()
def deficit_event(teacher: Tensor, rollout: Tensor, token: int, k: int = 16):
    """Compute the detached route, scale, deficit indices and mass for one prefix."""
    if (
        teacher.ndim != 1
        or teacher.shape != rollout.shape
        or teacher.numel() < 2
        or not 0 <= token < teacher.numel()
        or k < 1
        or not torch.isfinite(teacher).all()
        or not torch.isfinite(rollout).all()
    ):
        raise ValueError("expected finite equal-sized vocabulary vectors, valid token and k")
    log_p = teacher.double().log_softmax(0)
    log_q = rollout.double().log_softmax(0)
    feedback = log_p[token] - log_q[token]
    head = log_p.argsort(descending=True, stable=True)[:k]
    # Append a missing action only for calibration. It cannot enlarge the teacher head.
    candidates = head if token in head else torch.cat((head, head.new_tensor([token])))
    scores = log_p[candidates]
    spread = scores.std(correction=0)
    alpha = 1.0
    if spread > 1e-6:
        alpha = float((log_q[candidates].std(correction=0) / spread).clamp(0.25, 4))
    calibrated = scores if alpha == 1 else (scores.logsumexp(0) + (alpha * scores).log_softmax(0))
    deficit = calibrated[: len(head)] > log_q[head]
    return feedback, alpha, head[deficit], calibrated[: len(head)][deficit].exp().sum().clamp(0, 1)


def token_loss(
    teacher: Tensor, rollout: Tensor, current: Tensor, token: int, k: int = 16
) -> Tensor:
    """Eq. 5 and 11. Only current logits receive gradients."""
    if current.shape != teacher.shape or not torch.isfinite(current).all():
        raise ValueError("invalid current logits")
    a, _, indices, p = deficit_event(teacher, rollout, token, k)
    log_q = current.double().log_softmax(0)
    if a > 0:
        log_ratio = log_q[token] - rollout.detach().double().log_softmax(0)[token]
        return -a * log_ratio.clamp(-20, 20).exp().clamp(max=1.2)
    if a == 0 or not indices.numel():
        return log_q[token] * 0
    # Evaluate both partitions directly. No cancellation in log(1-Q) for Q near one.
    mask = torch.zeros_like(log_q, dtype=torch.bool)
    mask[indices] = True
    log_event = log_q[mask].logsumexp(0)
    log_other = log_q[~mask].logsumexp(0)
    return torch.xlogy(p, p) - p * log_event + torch.xlogy(1 - p, 1 - p) - (1 - p) * log_other


def response_mean(losses: Tensor, valid: Tensor) -> Tensor:
    """Eq. 12 includes every valid zero-contribution token in its denominator."""
    if (
        losses.ndim != 2
        or not losses.size(0)
        or valid.shape != losses.shape
        or valid.dtype != torch.bool
    ):
        raise ValueError("expected [batch, time] losses and matching boolean mask")
    return (losses.masked_fill(~valid, 0).sum(1) / valid.sum(1).clamp_min(1)).mean()


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU diagnostic only")
    generator = torch.Generator().manual_seed(seed)
    teacher, rollout = torch.randn(2, 32, generator=generator, dtype=torch.float64)
    token = int((rollout - teacher).argmax())
    current = rollout.clone().requires_grad_()
    a, alpha, indices, p = deficit_event(teacher, rollout, token)
    q = current.detach().softmax(0)[indices].sum()
    loss = token_loss(teacher, rollout, current, token)
    (grad,) = torch.autograd.grad(loss, current)
    after = token_loss(teacher, rollout, rollout - 0.1 * grad, token)
    error = abs(grad.abs().sum() - 2 * abs(p - q))
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {
            "alpha": alpha,
            "deficit_size": indices.numel(),
            "mass_gap": float(p - q),
            "kl_before": loss.item(),
            "kl_after": after.item(),
            "gradient_identity_error": error.item(),
        },
        "checks": {
            "negative_route": bool(a < 0),
            "positive_deficit": bool(p > q),
            "gradient_identity": bool(error < 1e-10),
            "descent": bool(after < loss),
        },
    }
