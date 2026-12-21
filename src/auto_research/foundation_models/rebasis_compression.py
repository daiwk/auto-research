"""CPU diagnostic for ReBasis expand-read-compress recurrent states."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def rebasis_step(
    basis: ArrayLike,
    coefficients: ArrayLike,
    decay: float,
    key: ArrayLike,
    delta: ArrayLike,
    rank: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Apply Eq. 4 and the rank-r Gram truncation from ReBasis.

    The state is represented as ``U @ M``. The new rank-one write adds at most
    one basis direction, so the compression only diagonalizes the small Gram
    matrix. This is a mechanism-level CPU implementation and does not claim a
    fused decoder kernel.
    """
    u = np.asarray(basis, dtype=np.float64)
    m = np.asarray(coefficients, dtype=np.float64)
    k = np.asarray(key, dtype=np.float64)
    d = np.asarray(delta, dtype=np.float64)
    if (
        u.ndim != 2
        or m.ndim != 2
        or k.ndim != 1
        or d.ndim != 1
        or u.shape[1] != m.shape[0]
        or u.shape[0] != k.shape[0]
        or m.shape[1] != d.shape[0]
        or type(rank) is not int
        or rank != u.shape[1]
        or rank < 1
        or not np.isfinite(np.concatenate((u.ravel(), m.ravel(), k, d))).all()
        or not np.isfinite(decay)
    ):
        raise ValueError("consistent finite factorized state and rank are required")
    q, _ = np.linalg.qr(u, mode="reduced")
    new_direction = k - q @ (q.T @ k)
    new_norm = np.linalg.norm(new_direction)
    if new_norm > 1e-12:
        new_direction = new_direction / new_norm
        expanded_basis = np.column_stack((q, new_direction))
        expanded_coefficients = np.vstack((decay * m, d[None, :]))
    else:
        expanded_basis = q
        expanded_coefficients = decay * m
    readout = expanded_basis @ expanded_coefficients
    gram = expanded_coefficients @ expanded_coefficients.T
    eigenvalues, eigenvectors = np.linalg.eigh(gram)
    order = np.argsort(eigenvalues)[::-1]
    keep = order[:rank]
    kept_basis = expanded_basis[:, keep]
    kept_coefficients = eigenvectors[:, keep].T @ expanded_coefficients
    truncation = float(np.maximum(eigenvalues[order[rank:]].sum(), 0.0))
    return kept_basis, kept_coefficients, readout, truncation


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("ReBasis diagnostic is CPU-only")
    basis = np.eye(3, 2)
    coefficients = np.array([[2.0, 0.0], [0.0, 0.5]])
    updated = rebasis_step(basis, coefficients, 0.9, [0.0, 0.0, 1.0], [1.0, 0.25], 2)
    new_basis, new_coefficients, readout, error = updated
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "rank_preserved": new_basis.shape == (3, 2) and new_coefficients.shape == (2, 2),
            "orthonormal_basis": bool(np.allclose(new_basis.T @ new_basis, np.eye(2), atol=1e-8)),
            "read_before_truncation": readout.shape == (3, 2),
            "nonnegative_truncation": bool(error >= 0 and np.isfinite(error)),
        },
        "metrics": {
            "rank": float(new_basis.shape[1]),
            "truncation_error": error,
        },
    }
