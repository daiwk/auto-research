"""CEOS (arXiv:2612.33820v1, Eqs. 2–4) on a small CPU backbone.

The synthetic diagnostic isolates gradient routing. It does not fit production
embeddings, reconstruct attribution logs, or estimate a revenue lift.
"""

from __future__ import annotations

import math

import torch
from torch import Tensor, nn
from torch.nn import functional as F

REQUIRES_GPU_VALIDATION = False


class CEOS(nn.Module):
    """Separate click tower and two order heads sharing the conversion tower."""

    def __init__(self, features: int, hidden: int = 12):
        super().__init__()
        if features < 1 or hidden < 1:
            raise ValueError("positive feature and hidden dimensions required")
        self.click = nn.Sequential(nn.Linear(features, hidden), nn.ReLU(), nn.Linear(hidden, 1))
        self.shared = nn.Sequential(nn.Linear(features, hidden), nn.ReLU())
        self.clicked = nn.Linear(hidden, 1)
        self.unclicked = nn.Linear(hidden, 1)

    def _towers(self, x: Tensor) -> tuple[Tensor, Tensor]:
        if (
            x.device.type != "cpu"
            or x.dtype != self.clicked.weight.dtype
            or x.ndim != 2
            or x.shape[1] != self.shared[0].in_features
            or len(x) == 0
            or not torch.isfinite(x).all()
        ):
            raise ValueError("expected a finite nonempty CPU feature matrix matching the model")
        return self.click(x).squeeze(-1), self.shared(x)

    def forward(self, x: Tensor) -> tuple[Tensor, Tensor, Tensor]:
        """Return the logits of c, w1 and w0, respectively."""
        c, h = self._towers(x)
        return c, self.clicked(h).squeeze(-1), self.unclicked(h).squeeze(-1)

    def serving_score(self, x: Tensor) -> Tensor:
        """Eq. 2. The auxiliary head and the observed click are absent at serving."""
        c, h = self._towers(x)
        return c.sigmoid() * self.clicked(h).squeeze(-1).sigmoid()


def ceos_loss(
    model: CEOS,
    x: Tensor,
    click: Tensor,
    order: Tensor,
    *,
    lambda1: float = 1.0,
    lambda0: float = 0.5,
    lambda_dec: float = 0.3,
    l2: float = 1e-6,
) -> Tensor:
    """Eq. 4, averaging each BCE within its population (zero for an empty arm).

    'order' is the any-entry order Z, not the attributed event C * Z.
    The decomposition uses predicted click probability on all exposures.
    """
    if any(not math.isfinite(w) or w < 0 for w in (lambda1, lambda0, lambda_dec, l2)):
        raise ValueError("finite nonnegative loss weights required")
    c, w1, w0 = model(x)
    for label in (click, order):
        if (
            label.shape != c.shape
            or label.device != c.device
            or not ((label == 0) | (label == 1)).all()
        ):
            raise ValueError("binary click and order vectors required, one label per exposure")
    clicked = click.bool()
    # With binary labels, softplus((1 - 2Z) * logit) is the conditional NLL.
    sign = 1 - 2 * order.to(c.dtype)
    nll1, nll0 = F.softplus(sign * w1), F.softplus(sign * w0)
    conditional1 = nll1[clicked].sum() / clicked.sum().clamp_min(1)
    conditional0 = nll0[~clicked].sum() / (~clicked).sum().clamp_min(1)
    # Compute -log(c_hat * P1(Z) + (1-c_hat) * P0(Z)) in log space.
    decomposition = -torch.logaddexp(-F.softplus(-c) - nll1, -F.softplus(c) - nll0).mean()
    return (
        F.softplus((1 - 2 * click.to(c.dtype)) * c).mean()
        + lambda1 * conditional1
        + lambda0 * conditional0
        + lambda_dec * decomposition
        + l2 * sum(p.square().sum() for p in model.parameters())
    )


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Permute only unclicked orders, then take one full-objective SGD step."""
    if device != "cpu":
        raise ValueError("CEOS diagnostic is CPU-only")
    with torch.random.fork_rng(devices=[]):
        torch.random.default_generator.manual_seed(seed)
        model = CEOS(4).double()
        x = torch.randn(8, 4, dtype=torch.float64)
    click = torch.tensor([0, 0, 1, 1] * 2)
    order = torch.tensor([1, 0, 1, 0] * 2)
    permuted = torch.tensor([0, 1, 1, 0] * 2)

    def shared_gradient(z: Tensor, aux: float) -> Tensor:
        loss = ceos_loss(model, x, click, z, lambda0=aux, lambda_dec=0)
        return torch.autograd.grad(loss, model.shared[0].weight)[0]

    baseline = shared_gradient(order, 0) - shared_gradient(permuted, 0)
    delta = shared_gradient(order, 0.5) - shared_gradient(permuted, 0.5)
    loss = ceos_loss(model, x, click, order)
    loss.backward()
    with torch.no_grad():
        for parameter in model.parameters():
            parameter.add_(parameter.grad, alpha=-0.05)
        after = ceos_loss(model, x, click, order)
        c, w1, _ = model(x)
        serving = model.serving_score(x)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "click_only_ignores_permutation": bool(torch.count_nonzero(baseline) == 0),
            "auxiliary_reaches_shared_tower": bool(delta.norm() > 0),
            "step_reduces_objective": bool(after < loss),
            "serving_uses_click_path": torch.allclose(serving, c.sigmoid() * w1.sigmoid()),
        },
        "metrics": {
            "shared_gradient_delta_l2": delta.norm().item(),
            "loss_before": loss.item(),
            "loss_after": after.item(),
        },
    }
