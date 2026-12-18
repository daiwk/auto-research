"""CURE's per-user cross-domain moment calibration and pooled advantages."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def coupled_advantages(
    in_domain: ArrayLike, cross_domain: ArrayLike, *, epsilon: float = 1e-6
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Section 3.2.1: equal-size groups from two prompts with one shared user anchor."""
    inside, cross = (np.asarray(x, dtype=np.float64) for x in (in_domain, cross_domain))
    if (
        inside.ndim != 1
        or not inside.size
        or inside.shape != cross.shape
        or not np.isfinite(inside).all()
        or not np.isfinite(cross).all()
        or not np.isfinite(epsilon)
        or epsilon <= 0
    ):
        raise ValueError("paired finite rewards from one user and positive epsilon required")
    a = inside.std() / (cross.std() + epsilon)
    b = inside.mean() - a * cross.mean()
    scaled = a * cross + b
    merged = np.r_[inside, scaled]
    advantage = (merged - merged.mean()) / (merged.std() + epsilon)
    if not np.isfinite(advantage).all():
        raise ValueError("calibrated rewards overflow")
    return scaled, advantage[: len(inside)], advantage[len(inside) :]


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CURE coupled reward diagnostic is CPU-only")
    inside = np.array([0.0, 1.0, 2.0])
    cross = (3.0 + seed * 0.01) * inside + 100
    scaled, a, b = coupled_advantages(inside, cross)
    flat, fa, fb = coupled_advantages(inside, np.ones(3))
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "calibrates_mean": bool(np.isclose(scaled.mean(), inside.mean())),
            "calibrates_scale": bool(np.isclose(scaled.std(), inside.std(), atol=1e-5)),
            "joint_zero_mean": bool(np.isclose(np.r_[a, b].mean(), 0.0)),
            "constant_cross_changes_shared_scale": bool(
                np.allclose(flat, 1.0) and np.allclose(fb, 0.0) and not np.allclose(a, fa)
            ),
        },
        "metrics": {
            "joint_advantage_std": float(np.r_[a, b].std()),
            "flat_cross_advantage": float(fb.max()),
        },
    }
