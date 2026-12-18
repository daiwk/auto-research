"""BAD's closed-form parent/child stationary probabilities."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def stationary_scores(forward: ArrayLike, backtrack: ArrayLike) -> tuple[float, np.ndarray]:
    """Equations 7–9. Scores preserve the parent mass, as in Eq. 9."""
    p, q = (np.asarray(x, dtype=np.float64) for x in (forward, backtrack))
    if (
        p.ndim != 1
        or not p.size
        or p.shape != q.shape
        or not np.isfinite(p).all()
        or not np.isfinite(q).all()
        or np.any(p < 0)
        or not np.isclose(p.sum(), 1.0)
        or np.any(q <= 0)
        or np.any(q > 1)
    ):
        raise ValueError(
            "normalized valid-child probabilities and strictly positive return probabilities required"
        )
    # A zero-return state would break the unique-stationary-distribution premise.
    # Log-space normalization preserves the formula even for small q.
    logs = np.full_like(p, -np.inf)
    positive = p > 0
    logs[positive] = np.log(p[positive]) - np.log(q[positive])
    maximum = max(0.0, float(logs.max()))
    parent = np.exp(-maximum)
    children = np.exp(logs - maximum)
    normalizer = parent + children.sum()
    return float(parent / normalizer), children / normalizer


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("BAD stationary diagnostic is CPU-only")
    p = np.array([0.7, 0.3])
    q = np.array([0.8, 0.1 + 0.001 * (seed % 5)])
    parent, child = stationary_scores(p, q)
    transition = np.array([[0.0, p[0], p[1]], [q[0], 1 - q[0], 0.0], [q[1], 0.0, 1 - q[1]]])
    distribution = np.r_[parent, child]
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "stationary": bool(np.allclose(distribution @ transition, distribution)),
            "unit_mass": bool(np.isclose(distribution.sum(), 1.0)),
            "branch_reordered": bool(np.argmax(child) == 1),
            "parent_mass_retained": bool(parent > 0 and child.sum() < 1),
        },
        "metrics": {"parent_mass": parent, "corrected_second_score": float(child[1])},
    }
