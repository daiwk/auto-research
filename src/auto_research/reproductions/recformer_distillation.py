"""RecFormer Appendix A cached logit and hidden-state distillation losses."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def masked_logit_loss(teacher: ArrayLike, student: ArrayLike, valid: ArrayLike) -> float:
    t, s = (np.asarray(x, dtype=np.float64) for x in (teacher, student))
    m = np.asarray(valid)
    if (
        not t.size
        or t.shape != s.shape
        or t.shape != m.shape
        or m.dtype != np.dtype(bool)
        or any(not np.isfinite(x).all() or np.any((x < 0) | (x > 1)) for x in (t, s))
    ):
        raise ValueError("valid aligned probabilities and task mask required")
    t_clip, s_clip = (np.clip(x, 1e-7, 1 - 1e-7) for x in (t, s))
    return float(
        np.sum(m * (t * np.log(t_clip / s_clip) + (1 - t) * np.log((1 - t_clip) / (1 - s_clip))))
    )


def hidden_loss(
    first: ArrayLike,
    second: ArrayLike,
    teacher: ArrayLike,
    *,
    alpha: float = 0.5,
    beta: float = 0.3,
) -> float:
    h1, h2, t = (np.asarray(x, dtype=np.float64) for x in (first, second, teacher))
    if (
        t.ndim != 2
        or not all(t.shape)
        or h1.shape != t.shape
        or h2.shape != t.shape
        or any(not np.isfinite(x).all() for x in (h1, h2, t))
        or not np.isfinite(alpha)
        or not np.isfinite(beta)
        or alpha < 0
        or beta < 0
    ):
        raise ValueError("valid projected states and weights required")

    def alignment(h):
        distance = np.abs(h - t)
        smooth = np.mean(np.where(distance < 1.0, 0.5 * distance**2, distance - 0.5))
        denominator = np.linalg.norm(h, axis=1) * np.linalg.norm(t, axis=1)
        if np.any(denominator <= 0):
            raise ValueError("cosine direction undefined at zero norm")
        cosine = np.clip(np.sum(h * t, axis=1) / denominator, -1.0, 1.0)
        return float(smooth + alpha * np.mean(1 - cosine))

    return beta * alignment(h1) + alignment(h2)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("RecFormer distillation diagnostic is CPU-only")
    t = np.array([[0.8, 0.1]])
    s = np.array([[0.4, 0.9]])
    masked = masked_logit_loss(t, s, [[True, False]])
    target = np.array([[1.0, 2.0]])
    bad = -target
    one = hidden_loss(bad, target, target)
    two = hidden_loss(target, bad, target)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "mask_omits_invalid": bool(
                np.isclose(masked, masked_logit_loss(t[:, :1], s[:, :1], [[True]]))
            ),
            "same_probabilities_zero": bool(
                np.isclose(masked_logit_loss(t, t, [[True, True]]), 0.0)
            ),
            "alignment_zero": bool(np.isclose(hidden_loss(target, target, target), 0.0)),
            "second_channel_higher_weight": bool(np.isclose(one, 0.3 * two) and two > 0.0),
        },
        "metrics": {"masked_logit_loss": masked, "second_branch_loss": two},
    }
