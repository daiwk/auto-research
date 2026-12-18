"""CFA cached reference-feature and varentropy weighted MMD regularizer."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def _probabilities(values: ArrayLike, vocabulary: int) -> np.ndarray:
    p = np.asarray(values, dtype=np.float64)
    if (
        p.ndim != 3
        or not all(p.shape)
        or p.shape[-1] != vocabulary
        or not np.isfinite(p).all()
        or np.any(p < 0)
        or not np.allclose(p.sum(axis=-1), 1.0)
    ):
        raise ValueError("batch x sequence x vocabulary probabilities required")
    return p


def cache_reference(
    reference: ArrayLike, embeddings: ArrayLike, *, epsilon: float = 1e-8
) -> tuple[np.ndarray, np.ndarray]:
    """Section 3.4: only feature means and sequence-normalized varentropy."""
    e = np.asarray(embeddings, dtype=np.float64)
    if (
        e.ndim != 2
        or not all(e.shape)
        or not np.isfinite(e).all()
        or not np.isfinite(epsilon)
        or epsilon <= 0
    ):
        raise ValueError("finite token embedding matrix and positive epsilon required")
    p = _probabilities(reference, len(e))
    logp = np.zeros_like(p)
    np.log(p, out=logp, where=p > 0)
    mean_log = np.sum(p * logp, axis=-1, keepdims=True)
    variance = np.sum(p * (logp - mean_log) ** 2, axis=-1)
    weights = variance / (variance.sum(axis=1, keepdims=True) + epsilon)
    return p @ e / np.sqrt(e.shape[1]), weights


def anchor_loss(
    active: ArrayLike,
    embeddings: ArrayLike,
    reference_features: ArrayLike,
    weights: ArrayLike,
    *,
    strength: float,
) -> float:
    e = np.asarray(embeddings, dtype=np.float64)
    if e.ndim != 2 or not all(e.shape) or not np.isfinite(e).all():
        raise ValueError("valid token embeddings required")
    p = _probabilities(active, len(e))
    ref, w = (np.asarray(x, dtype=np.float64) for x in (reference_features, weights))
    if (
        ref.shape != (*p.shape[:2], e.shape[1])
        or w.shape != p.shape[:2]
        or not np.isfinite(ref).all()
        or not np.isfinite(w).all()
        or np.any(w < 0)
        or np.any(w.sum(axis=1) > 1.0 + 1e-8)
        or not np.isfinite(strength)
        or strength < 0
    ):
        raise ValueError("matching cached reference contract required")
    diff = p @ e / np.sqrt(e.shape[1]) - ref
    return float(strength * np.mean(w * np.sum(diff * diff, axis=-1)))


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CFA anchor diagnostic is CPU-only")
    e = np.array([[1.0, 0.0], [0.0, 1.0]])
    ref = np.array([[[0.5, 0.5], [0.8, 0.2], [1.0, 0.0]]])
    mu, w = cache_reference(ref, e)
    changed = ref.copy()
    changed[0, 1] = [0.2, 0.8]
    loss = anchor_loss(changed, e, mu, w, strength=1.0)
    direct = float(w[0, 1] * 0.36 / 3)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "uniform_and_deterministic_zero": bool(w[0, 0] == 0.0 and w[0, 2] == 0.0),
            "decision_fork_weight": bool(w[0, 1] > 0.99),
            "identity_zero": anchor_loss(ref, e, mu, w, strength=1.0) == 0.0,
            "feature_mmd": bool(np.isclose(loss, direct)),
        },
        "metrics": {"weighted_anchor_loss": loss, "fork_weight": float(w[0, 1])},
    }
