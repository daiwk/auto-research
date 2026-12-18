"""S1-SHAP constrained KernelSHAP over externally measured coalition probabilities."""

from __future__ import annotations

import math
import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def coalition_attributions(
    coalitions: ArrayLike,
    probabilities: ArrayLike,
    *,
    logit_link: bool = True,
    epsilon: float = 1e-4,
) -> np.ndarray:
    """Section 3.3: exact endpoints and Shapley kernel for supplied coalitions."""
    z = np.asarray(coalitions)
    p = np.asarray(probabilities, dtype=np.float64)
    if (
        z.ndim != 2
        or not all(z.shape)
        or p.shape != (len(z),)
        or np.any((z != 0) & (z != 1))
        or not np.isfinite(p).all()
        or np.any((p < 0) | (p > 1))
        or not 0 < epsilon < 0.5
        or len({tuple(x) for x in z}) != len(z)
    ):
        raise ValueError("distinct Boolean coalitions and measured class probabilities required")
    z = z.astype(np.float64)
    size = z.sum(axis=1).astype(int)
    m = z.shape[1]
    if np.count_nonzero(size == 0) != 1 or np.count_nonzero(size == m) != 1:
        raise ValueError("empty and full coalition measurements required")
    clipped = np.clip(p, epsilon, 1 - epsilon)
    y = np.log(clipped / (1 - clipped)) if logit_link else p
    empty = float(y[size == 0][0])
    total = float(y[size == m][0] - empty)
    if m == 1:
        return np.array([total])
    inside = (size > 0) & (size < m)
    zi = z[inside]
    target = y[inside] - empty - zi[:, -1] * total
    design = zi[:, :-1] - zi[:, -1, None]
    weights = np.array([(m - 1) / (math.comb(m, n) * n * (m - n)) for n in size[inside]])
    a = np.sqrt(weights)[:, None] * design
    b = np.sqrt(weights) * target
    solution, _, rank, _ = np.linalg.lstsq(a, b, rcond=None)
    if rank < m - 1:
        raise ValueError("coalition designs do not identify all attributions")
    return np.r_[solution, total - solution.sum()]


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("S1-SHAP attribution diagnostic is CPU-only")
    z = np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
    effects = np.array([1.2, 2.0])
    logits = 1.0 + z @ effects
    p = 1 / (1 + np.exp(-logits))
    phi = coalition_attributions(z, p)
    prob = coalition_attributions(z, p, logit_link=False)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "logit_additivity": bool(np.allclose(phi, effects)),
            "probability_efficiency": bool(np.isclose(prob.sum(), p[-1] - p[0])),
            "saturation_compresses": bool(np.linalg.norm(phi) > np.linalg.norm(prob)),
        },
        "metrics": {"logit_total": float(phi.sum()), "probability_total": float(prob.sum())},
    }
