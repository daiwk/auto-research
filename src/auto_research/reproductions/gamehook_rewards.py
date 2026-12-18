"""GameHook's validity-first reward and within-group advantages."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def gated_reward(click: ArrayLike, effective_view: ArrayLike, valid: ArrayLike) -> np.ndarray:
    """Section 3.2: explicit external script validity, then two reward heads."""
    c, e = (np.asarray(x, dtype=np.float64) for x in (click, effective_view))
    v = np.asarray(valid)
    if (
        not c.size
        or c.shape != e.shape
        or c.shape != v.shape
        or v.dtype != np.dtype(bool)
        or not np.isfinite(c).all()
        or not np.isfinite(e).all()
        or np.any((c < 0) | (c > 1))
        or np.any((e < 0) | (e > 1))
    ):
        raise ValueError("paired probabilities and explicit Boolean validity required")
    return np.where(v, (c + e) / 2, 0.0)


def group_advantages(rewards: ArrayLike, *, delta: float = 1e-6) -> np.ndarray:
    x = np.asarray(rewards, dtype=np.float64)
    if (
        x.ndim != 1
        or not x.size
        or not np.isfinite(x).all()
        or not np.isfinite(delta)
        or delta <= 0
    ):
        raise ValueError("nonempty finite rewards and positive stability constant required")
    return (x - x.mean()) / (x.std() + delta)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("GameHook reward diagnostic is CPU-only")
    r = gated_reward([0.99, 0.7, 0.4], [0.99, 0.1, 0.8], [False, True, True])
    a = group_advantages(r)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "invalid_zero_even_high_scores": bool(r[0] == 0.0),
            "two_heads_mean": bool(np.allclose(r, [0.0, 0.4, 0.6])),
            "relative_order": bool(np.argmax(a) == 2 and np.isclose(a.mean(), 0.0)),
            "constant_group": bool(np.allclose(group_advantages([0.0, 0.0]), 0.0)),
        },
        "metrics": {"valid_best_reward": float(r.max()), "invalid_advantage": float(a[0])},
    }
