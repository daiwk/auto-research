"""LiveOPD, arXiv:2612.42984v1 Eqs. 1–3. Sampled-token loss, no rollout engine."""

from __future__ import annotations

import math

import torch
from torch import Tensor

REQUIRES_GPU_VALIDATION = False


def live_opd_loss(
    live: Tensor,
    teacher: Tensor,
    sampler: Tensor,
    *,
    alpha: float = 1.25,
    weighting: str = "tis",
    valid: Tensor | None = None,
) -> Tensor:
    """Mean over valid tokens using one log probability per policy per token.

    The sampler log probability must be recorded at draw time. Truncate the
    detached ratio, never the surrogate. Exact weighting is for controls.
    """
    if not math.isfinite(alpha) or alpha < 0 or weighting not in ("tis", "exact", "unit"):
        raise ValueError("invalid alpha or weighting")
    if valid is None:
        valid = torch.ones_like(live, dtype=torch.bool)
    if valid.dtype != torch.bool or not valid.any():
        raise ValueError("need a nonempty boolean mask")
    for x in (live, teacher, sampler):
        if x.shape != valid.shape or x.device.type != "cpu" or not x.is_floating_point():
            raise ValueError("expected aligned CPU log probabilities")
        if not torch.isfinite(x[valid]).all() or (x[valid] > 0).any():
            raise ValueError("invalid log probability")
    log_p = live[valid]
    with torch.no_grad():
        drift = log_p - sampler[valid]
        advantage = teacher[valid] - log_p + (1 - alpha) * drift
        if weighting == "tis":
            weight = torch.exp(drift.clamp_max(math.log(2)))
        elif weighting == "exact":
            weight = torch.exp(drift)
        else:
            weight = torch.ones_like(drift)
        coefficient = weight * advantage
    loss = -(coefficient * log_p).mean()
    if not torch.isfinite(loss):
        raise ValueError("nonfinite loss")
    return loss


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU only")
    rng = torch.Generator().manual_seed(seed)
    logits = torch.randn(5, generator=rng, dtype=torch.float64, requires_grad=True)
    p = logits.log_softmax(0)
    # Enumerate each draw exactly once under a uniform sampler.
    q = torch.full_like(p, -math.log(p.numel()))
    target = p.detach()

    def gradient(alpha, mode):
        loss = live_opd_loss(p, target, q, alpha=alpha, weighting=mode)
        return torch.autograd.grad(loss, logits, retain_graph=True)[0]

    kl = torch.autograd.grad((p.exp() * (p - q)).sum(), logits, retain_graph=True)[0]
    stale, live, prox = gradient(0, "exact"), gradient(1, "tis"), gradient(1.25, "exact")
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {
            "stale_norm": stale.norm().item(),
            "live_norm": live.norm().item(),
            "proximal_norm": prox.norm().item(),
        },
        "checks": {
            "live_at_teacher": live.norm().item() == 0,
            "stale_repels": kl.norm().item() > 0 and torch.allclose(stale, -kl),
            "proximal_anchors": torch.allclose(prox, 0.25 * kl),
        },
    }
