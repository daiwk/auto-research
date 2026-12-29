"""KPop combined-ratio surrogate from Algorithm 1 of arXiv:2612.42394v1."""

from __future__ import annotations

import math

import torch
from torch import Tensor

REQUIRES_GPU_VALIDATION = False


def _binary_kl(log_p: Tensor, log_q: Tensor) -> Tensor:
    # exp(log_p) can round to one before forming the complement. Preserve
    # arbitrarily small nonzero complements and the exact endpoint at log_p=0.
    rest_p, rest_q = -torch.expm1(log_p), -torch.expm1(log_q)
    return (
        log_p.exp() * (log_p - log_q)
        + torch.special.xlogy(rest_p, rest_p)
        - torch.special.xlogy(rest_p, rest_q)
    )


def kpop_loss(
    live: Tensor,
    old: Tensor,
    rollout: Tensor,
    advantage: Tensor,
    *,
    delta: float,
    lower: float,
    upper: float,
) -> tuple[Tensor, Tensor]:
    """Mean negative surrogate and mask, one log probability per sampled token.

    Compare the *old* training and rollout engines before the policy update.
    Apply both ratio clipping and the gradient to live/rollout. Masked tokens
    remain in the reduction denominator.
    """
    if (
        not all(math.isfinite(x) for x in (delta, lower, upper))
        or delta < 0
        or not 0 <= lower < 1
        or upper < 0
    ):
        raise ValueError("invalid KL or ratio bound")
    if not live.numel():
        raise ValueError("empty sample")
    for x in (live, old, rollout, advantage):
        if (
            x.device.type != "cpu"
            or not x.is_floating_point()
            or x.shape != live.shape
            or not torch.isfinite(x).all()
        ):
            raise ValueError("expected matching finite floating CPU tensors")
    if any((x > 0).any() for x in (live, old, rollout)):
        raise ValueError("expected log probabilities")
    with torch.no_grad():
        p, q = old.double(), rollout.double()
        keep = (_binary_kl(p, q) <= delta) & (_binary_kl(q, p) <= delta)
    # Do not exponentiate a rejected extreme ratio even for a zero loss.
    ratio = (live[keep].double() - rollout[keep].detach().double()).exp()
    a = advantage[keep].detach()
    if not torch.isfinite(ratio).all():
        raise ValueError("nonfinite retained ratio")
    loss = -torch.minimum(a * ratio, a * ratio.clamp(1 - lower, 1 + upper)).sum() / live.numel()
    return loss, keep


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU only")
    generator = torch.Generator().manual_seed(seed)
    rare = 0.001 + 0.001 * torch.rand((), generator=generator).item()
    q = torch.tensor([rare, 0.1, 0.2, 0.3], dtype=torch.float64)
    old = q * torch.tensor([4.0, 4.0, 1.0, 1.0])
    live = (q * torch.tensor([1.0, 1.0, 2.0, 0.5])).log().requires_grad_()
    loss, keep = kpop_loss(
        live,
        old.log(),
        q.log(),
        torch.tensor([1.0, 1.0, 1.0, -1.0]),
        delta=0.05,
        lower=0.2,
        upper=0.3,
    )
    grad = torch.autograd.grad(loss, live)[0]
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {"kept": int(keep.sum()), "rare_probability": rare, "loss": loss.item()},
        "checks": {
            "same_ratio_different_mask": keep.tolist() == [True, False, True, True],
            "clipped_and_rejected_gradients": grad.tolist() == [-0.25, 0.0, 0.0, 0.0],
            "asymmetric_clip": math.isclose(loss.item(), -1.5 / 4),
        },
    }
