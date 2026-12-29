"""Diffusion-Gibbs Alignment, arXiv:2612.45238v1, Eqs. 9, 11–12 and 15–17.

Independent energy and reweighting operators. The final reduction accepts
per-candidate negative ELBO, negative EUBO and masked KL from a caller.
It does not estimate likelihood bounds or run a diffusion model.
"""

from __future__ import annotations

import math

import torch
from torch import Tensor
from torch.nn.functional import softplus

REQUIRES_GPU_VALIDATION = False


def _groups(*arrays: Tensor):
    for x in arrays:
        if (
            x.ndim != 2
            or not x.numel()
            or x.shape[1] < 2
            or x.shape != arrays[0].shape
            or x.device.type != "cpu"
            or not x.is_floating_point()
            or not torch.isfinite(x).all()
        ):
            raise ValueError("expected matching finite CPU [prompts, candidates] arrays")


def ranking_loss(energy: Tensor, reward: Tensor, *, beta: float) -> Tensor:
    """Average over strict pairs within prompt, then prompts with pairs."""
    _groups(energy, reward)
    if not math.isfinite(beta) or beta <= 0:
        raise ValueError("beta must be positive")
    pairs = reward[:, :, None] > reward[:, None, :]
    diffs = energy[:, :, None] - energy[:, None, :]
    counts = pairs.sum((1, 2))
    values = softplus(diffs.masked_fill(~pairs, 0) / beta).masked_fill(~pairs, 0).sum((1, 2))
    return (values / counts.clamp_min(1)).sum() / (counts > 0).sum().clamp_min(1)


def _center(x: Tensor) -> Tensor:
    # Subtract a common offset before averaging so ties survive rounding.
    relative = x - x[:, :1]
    return relative - relative.mean(1, keepdim=True)


@torch.no_grad()
def weights(
    energy: Tensor,
    reward: Tensor,
    format_score: Tensor,
    *,
    eta: float,
    energy_scale: float,
    format_weight: float,
    linearized: bool = True,
) -> tuple[Tensor, Tensor]:
    """Return sign-controlled advantages and exact Gibbs effective sample sizes."""
    _groups(energy, reward, format_score)
    if (
        not all(math.isfinite(x) for x in (eta, energy_scale, format_weight))
        or eta <= 0
        or energy_scale < 0
    ):
        raise ValueError("invalid shaping parameters")
    spread = energy.std(unbiased=False)
    z = (_center(energy)) / spread if spread > 0 else torch.zeros_like(energy)
    score = reward + format_weight * format_score - energy_scale * z.clamp(-2.5, 2.5)
    centered = (_center(score)) / eta
    if not torch.isfinite(centered).all():
        raise ValueError("nonfinite score")
    w = centered.softmax(1)
    a = centered if linearized else w * energy.shape[1] - 1
    deviation = _center(reward)
    return a.masked_fill(
        ((deviation > 0) & (a < 0)) | ((deviation < 0) & (a > 0)), 0
    ), w.square().sum(1).reciprocal()


def alignment_loss(
    advantage: Tensor, neg_elbo: Tensor, neg_eubo: Tensor, masked_kl: Tensor, *, trust: float = 0.0
) -> Tensor:
    """Sum over candidates, average prompts. Negative weights mix both bounds."""
    _groups(advantage, neg_elbo, neg_eubo, masked_kl)
    if not math.isfinite(trust) or trust < 0:
        raise ValueError("invalid trust penalty")
    a = advantage.detach()
    bound = torch.where(a >= 0, neg_elbo, (neg_elbo + neg_eubo) / 2)
    return (a * bound + trust * masked_kl).sum(1).mean()


def diagnostic(seed: int, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CPU only")
    rng = torch.Generator().manual_seed(seed)
    energy = torch.randn((2, 4), generator=rng, dtype=torch.float64, requires_grad=True)
    rewards = energy.new_tensor([[1.0, 0.0, 1.0, 0.0], [1.0, 1.0, 1.0, 1.0]])
    loss = ranking_loss(energy, rewards, beta=1.0)
    grad = torch.autograd.grad(loss, energy)[0]
    a, ess = weights(
        energy, rewards, torch.zeros_like(energy), eta=1.0, energy_scale=2.0, format_weight=0.0
    )
    alignment = alignment_loss(a, energy.abs(), energy.abs() / 2, torch.zeros_like(energy))
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "metrics": {
            "pair_loss": loss.item(),
            "mean_ess": ess.mean().item(),
            "bound_reduction": alignment.item(),
        },
        "checks": {
            "lower_winner_energy": bool((grad[0, ::2] > 0).all() and (grad[0, 1::2] < 0).all()),
            "tie_signal": bool(not grad[1].any() and a[1].abs().sum() > 0),
            "verifier_sign": bool((a[0] * (rewards[0] - 0.5) >= 0).all()),
            "effective_samples": bool(((ess >= 1) & (ess <= 4)).all()),
        },
    }
