"""Selective RL update transfer with matrix-wise norm-matched spectral truncation."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def norm_matched_update(delta: ArrayLike, rank: int) -> tuple[np.ndarray, float]:
    """Section 3.2 spectral direction control, including zero updates."""
    x = np.asarray(delta, dtype=np.float64)
    if (
        x.ndim != 2
        or not all(x.shape)
        or not np.isfinite(x).all()
        or type(rank) is not int
        or rank <= 0
    ):
        raise ValueError("finite matrix and positive rank required")
    scale = np.max(np.abs(x))
    if scale == 0:
        return np.zeros_like(x), 0.0
    u, s, v = np.linalg.svd(x / scale, full_matrices=False)
    partial = (u[:, :rank] * s[:rank]) @ v[:rank]
    ratio = float(np.sum(s[:rank] ** 2) / np.sum(s**2))
    selected = partial * (scale / np.sqrt(ratio))
    if not np.isfinite(selected).all():
        raise ValueError("selected update overflow")
    return selected, ratio


def transfer(
    recipient: ArrayLike,
    base: ArrayLike,
    rl: ArrayLike,
    *,
    alpha: float,
    beta: float,
    rank: int | None,
) -> np.ndarray:
    """Section 3.3: independent donor displacement and isolated RL contribution."""
    v, b, r = (np.asarray(x, dtype=np.float64) for x in (recipient, base, rl))
    if (
        v.ndim != 2
        or not all(v.shape)
        or v.shape != b.shape
        or v.shape != r.shape
        or any(not np.isfinite(x).all() for x in (v, b, r))
        or not np.isfinite([alpha, beta]).all()
    ):
        raise ValueError("aligned finite weight matrices and coefficients required")
    delta = r - b
    selected = delta if rank is None else norm_matched_update(delta, rank)[0]
    return v + alpha * (b - v) + beta * selected


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("selective transfer diagnostic is CPU-only")
    delta = np.diag([4.0, 1.0])
    selected, ratio = norm_matched_update(delta, 1)
    base = np.eye(2)
    v = np.zeros((2, 2))
    a = transfer(v, base, base + delta, alpha=0.5, beta=0.5, rank=1)
    b = transfer(v, base, base + delta, alpha=0.0, beta=0.5, rank=1)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "norm_matched": bool(np.isclose(np.linalg.norm(selected), np.linalg.norm(delta))),
            "rank_one": bool(np.linalg.matrix_rank(selected) == 1),
            "energy": bool(np.isclose(ratio, 16 / 17)),
            "composition_isolates_init": bool(np.allclose(a - b, 0.5 * base)),
        },
        "metrics": {"retained_energy": ratio, "selected_norm": float(np.linalg.norm(selected))},
    }
