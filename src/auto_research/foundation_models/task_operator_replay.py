"""Task Operator's per-head affine decomposition and replay."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def extract_operator(
    attention: ArrayLike, values: ArrayLike, context: ArrayLike
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Section 3.1 for one query position, with heads and causal positions supplied."""
    a, v = (np.asarray(x, dtype=np.float64) for x in (attention, values))
    ctx = np.asarray(context)
    if (
        a.ndim != 2
        or not all(a.shape)
        or v.ndim != 3
        or v.shape[:2] != a.shape
        or ctx.shape != (a.shape[1],)
        or ctx.dtype != np.dtype(bool)
        or ctx.all()
        or not np.isfinite(a).all()
        or not np.isfinite(v).all()
        or np.any(a < 0)
        or not np.allclose(a.sum(axis=-1), 1.0)
    ):
        raise ValueError("normalized head attention, values and context mask required")
    mass = a[:, ~ctx].sum(axis=-1)
    if np.any(mass <= 0):
        raise ValueError("non-context softmax mass must be positive")
    bias = np.einsum("ht,htd->hd", a[:, ctx], v[:, ctx])
    masked = np.einsum("ht,htd->hd", a[:, ~ctx] / mass[:, None], v[:, ~ctx])
    return mass, bias, masked


def replay(
    masked: ArrayLike, mass: ArrayLike, bias: ArrayLike, projection: ArrayLike
) -> np.ndarray:
    u, w, b, p = (np.asarray(x, dtype=np.float64) for x in (masked, mass, bias, projection))
    if (
        u.ndim != 2
        or not all(u.shape)
        or u.shape != b.shape
        or w.shape != (len(u),)
        or p.ndim != 2
        or p.shape[1] != u.size
        or any(not np.isfinite(x).all() for x in (u, w, b, p))
        or np.any((w <= 0) | (w > 1))
    ):
        raise ValueError("valid head operator and output projection required")
    return p @ (w[:, None] * u + b).ravel()


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Task Operator algebra diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    v = rng.normal(size=(2, 3, 2))
    a = np.array([[0.2, 0.3, 0.5], [0.7, 0.2, 0.1]])
    mass, bias, masked = extract_operator(a, v, [True, False, False])
    projection = rng.normal(size=(3, 4))
    reference = projection @ np.einsum("ht,htd->hd", a, v).ravel()
    replayed = replay(masked, mass, bias, projection)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "affine_identity": bool(np.allclose(replayed, reference)),
            "headwise_mass": bool(np.allclose(mass, [0.8, 0.3])),
            "new_head_input": bool(
                not np.allclose(replay(masked + 1, mass, bias, projection), reference)
            ),
        },
        "metrics": {"identity_max_error": float(np.max(np.abs(replayed - reference)))},
    }
