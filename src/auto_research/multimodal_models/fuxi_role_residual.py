"""Fuxi role-queried attention over residual sources (depth mechanism)."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def role_residual(
    sources: ArrayLike,
    roles: ArrayLike,
    queries: ArrayLike,
    rms_gain: ArrayLike,
    *,
    epsilon: float = 1e-6,
) -> tuple[np.ndarray, np.ndarray]:
    """Section 4.1: normalize each source for keys, mix original source values."""
    s, q, gain = (np.asarray(x, dtype=np.float64) for x in (sources, queries, rms_gain))
    r = np.asarray(roles)
    if (
        s.ndim != 3
        or not all(s.shape)
        or q.ndim != 2
        or not all(q.shape)
        or q.shape[1] != s.shape[2]
        or gain.shape != (s.shape[2],)
        or r.shape != (s.shape[1],)
        or not np.issubdtype(r.dtype, np.integer)
        or np.any(r < 0)
        or np.any(r >= len(q))
        or any(not np.isfinite(x).all() for x in (s, q, gain))
        or not np.isfinite(epsilon)
        or epsilon <= 0
    ):
        raise ValueError("source x token x hidden and valid role queries required")
    keys = s / np.sqrt(np.mean(s * s, axis=-1, keepdims=True) + epsilon) * gain
    logits = np.einsum("std,td->st", keys, q[r])
    if not np.isfinite(logits).all():
        raise ValueError("role attention logits overflow")
    alpha = np.exp(logits - logits.max(axis=0, keepdims=True))
    alpha /= alpha.sum(axis=0, keepdims=True)
    return np.einsum("st,std->td", alpha, s), alpha


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Fuxi depth diagnostic is CPU-only")
    source = np.array([[[3.0, 0.0], [3.0, 0.0]], [[0.0, 2.0], [0.0, 2.0]]])
    strength = 2.0 + 0.01 * (seed % 5)
    out, weights = role_residual(source, [0, 1], strength * np.eye(2), [1.0, 1.0])
    uniform, _ = role_residual(source, [0, 1], np.zeros((2, 2)), [1.0, 1.0])
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "role_changes_source": bool(weights[0, 0] > 0.5 and weights[1, 1] > 0.5),
            "source_axis_normalized": bool(np.allclose(weights.sum(axis=0), 1.0)),
            "uses_original_values": bool(np.allclose(uniform, source.mean(axis=0))),
            "mixed_by_role": bool(out[0, 0] > out[1, 0] and out[1, 1] > out[0, 1]),
        },
        "metrics": {"first_role_source_mass": float(weights[0, 0])},
    }
