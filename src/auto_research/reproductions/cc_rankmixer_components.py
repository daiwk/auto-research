"""CC-RankMixer Eqs4/8-12/16: CPU parameterization and exact folding only.

No production embeddings, RankMixer trainer, duration labels or serving claim.
The SGD identity is not the paper's Adagrad optimization trajectory.
"""
from __future__ import annotations

import math
import torch
from torch import nn

REQUIRES_GPU_VALIDATION = False


def finite_cpu(x):
    if not isinstance(x, torch.Tensor) or x.device.type != "cpu" or not x.is_floating_point() or not bool(torch.isfinite(x).all()):
        raise ValueError("finite floating-point CPU tensor required")
    return x


def token_mix(x):
    finite_cpu(x)
    if x.ndim != 3 or min(x.shape) < 1 or x.shape[2] % x.shape[1]:
        raise ValueError("nonempty B,T,D with D divisible by T required")
    b, t, d = x.shape
    return x.reshape(b, t, t, d // t).transpose(1, 2).reshape(b, t, d)


def compose(center, offsets):
    finite_cpu(center)
    finite_cpu(offsets)
    if offsets.ndim != center.ndim + 1 or offsets.shape[1:] != center.shape or not offsets.shape[0]:
        raise ValueError("per-view offsets must match the center")
    return finite_cpu(center.unsqueeze(0) * (1 + offsets))


def sgd_effective_change(center, offsets, gradients, *, center_lr, offset_lr):
    """Exact finite-step Eq12 including the second-order cross term."""
    effective = compose(center, offsets)
    finite_cpu(gradients)
    if gradients.shape != effective.shape or any(type(v) not in (int, float) or not math.isfinite(v) or v < 0 for v in (center_lr, offset_lr)):
        raise ValueError("matching gradients and finite nonnegative learning rates required")
    aggregate = (gradients * (1 + offsets)).sum(0)
    return (-center_lr * aggregate * (1 + offsets)
            - offset_lr * center.square() * gradients
            + center_lr * offset_lr * aggregate * center * gradients)


class ViewCenteredFFN(nn.Module):
    """Two-layer per-view FFN with GELU, as in the paper's Figure1."""
    def __init__(self, views, width, hidden, *, seed=42):
        super().__init__()
        if any(type(n) is not int or n < 1 for n in (views, width, hidden)):
            raise ValueError("positive integer dimensions required")
        if type(seed) is not int or not 0 <= seed < 2**32:
            raise ValueError("unsigned32 seed required")
        generator = torch.Generator(device="cpu").manual_seed(seed)
        self.w1 = nn.Parameter(torch.randn(width, hidden, generator=generator, dtype=torch.float64) / math.sqrt(width))
        self.w2 = nn.Parameter(torch.randn(hidden, width, generator=generator, dtype=torch.float64) / math.sqrt(hidden))
        self.d1 = nn.Parameter(torch.zeros(views, width, hidden, dtype=torch.float64))
        self.d2 = nn.Parameter(torch.zeros(views, hidden, width, dtype=torch.float64))
        self.b1 = nn.Parameter(torch.zeros(hidden, dtype=torch.float64))
        self.b2 = nn.Parameter(torch.zeros(width, dtype=torch.float64))
        self.db1 = nn.Parameter(torch.zeros(views, hidden, dtype=torch.float64))
        self.db2 = nn.Parameter(torch.zeros(views, width, dtype=torch.float64))

    def effective(self):
        return compose(self.w1, self.d1), self.b1 + self.db1, compose(self.w2, self.d2), self.b2 + self.db2

    @staticmethod
    def apply_weights(x, weights):
        finite_cpu(x)
        w1, b1, w2, b2 = weights
        if x.ndim != 3 or x.shape[1:] != (w1.shape[0], w1.shape[1]):
            raise ValueError("B,T,D must match per-view matrices")
        h = torch.nn.functional.gelu(torch.einsum("btd,tdh->bth", x, w1) + b1)
        return torch.einsum("bth,thd->btd", h, w2) + b2

    def forward(self, x):
        return self.apply_weights(x, self.effective())

    def fold(self):
        """Immutable independent weight snapshots; no center/offset at inference."""
        return tuple(value.detach().clone() for value in self.effective())


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("CPU-only unsigned32 seed required")
    generator = torch.Generator().manual_seed(seed)
    x = torch.randn(12, 4, 8, generator=generator, dtype=torch.float64)
    model = ViewCenteredFFN(4, 8, 12, seed=seed)
    before = model(token_mix(x))
    optimizer = torch.optim.Adagrad(model.parameters(), lr=.005)
    # Numerical training diagnostic, not the undocumented production L_rank.
    loss = before.square().mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    folded = model.fold()
    error = float((model(token_mix(x)) - model.apply_weights(token_mix(x), folded)).abs().max().detach())
    center = torch.randn(2, 3, generator=generator, dtype=torch.float64)
    offsets = torch.randn(4, 2, 3, generator=generator, dtype=torch.float64)
    g = torch.randn(4, 2, 3, generator=generator, dtype=torch.float64)
    a = (g * (1 + offsets)).sum(0)
    actual = compose(center - .03 * a, offsets - .07 * g * center) - compose(center, offsets)
    identity_error = float((actual - sgd_effective_change(center, offsets, g, center_lr=.03, offset_lr=.07)).abs().max())
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {"fold_after_adagrad": error < 1e-12, "sgd_finite_step_identity": identity_error < 1e-12,
                       "mix_involution": bool(torch.equal(token_mix(token_mix(x)), x)),
                       "offsets_updated": bool(model.d1.detach().abs().sum() > 0),
                       "fold_has_no_parameter_graph": all(not p.requires_grad for p in folded)},
            "metrics": {"fold_max_abs_error": error, "sgd_identity_max_abs_error": identity_error,
                        "diagnostic_loss": float(loss.detach())}}
