"""FiGen bidirectional CVAE objectives and target-aware generated-value pooling."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def generator_loss(
    predicted: ArrayLike,
    target: ArrayLike,
    mean: ArrayLike,
    log_variance: ArrayLike,
    *,
    step: int,
    warm_steps: int,
    beta_max: float,
) -> tuple[float, float, float]:
    """Section 4.3's reconstruction and Gaussian prior loss for one direction."""
    p, t, m, v = (np.asarray(x, dtype=np.float64) for x in (predicted, target, mean, log_variance))
    if (
        p.ndim != 2
        or not all(p.shape)
        or p.shape != t.shape
        or m.ndim != 2
        or not all(m.shape)
        or m.shape != v.shape
        or len(m) != len(p)
        or any(not np.isfinite(x).all() for x in (p, t, m, v))
        or type(step) is not int
        or step < 0
        or type(warm_steps) is not int
        or warm_steps <= 0
        or not np.isfinite(beta_max)
        or beta_max < 0
    ):
        raise ValueError("valid paired generated embeddings and latent Gaussian required")
    reconstruction = float(np.mean((p - t) ** 2))
    with np.errstate(over="ignore"):
        kl = float(0.5 * np.mean(np.sum(m * m + np.expm1(v) - v, axis=1)))
    beta = beta_max * min(1.0, step / warm_steps)
    total = reconstruction + beta * kl
    if not np.isfinite(total) or not np.isfinite(kl):
        raise ValueError("CVAE objective overflow")
    return reconstruction, kl, total


def target_pool(
    query: ArrayLike, keys: ArrayLike, values: ArrayLike
) -> tuple[np.ndarray, np.ndarray]:
    """Section 4.2: supplied projected target query, generated keys and values."""
    q, k, v = (np.asarray(x, dtype=np.float64) for x in (query, keys, values))
    if (
        k.ndim != 2
        or not all(k.shape)
        or q.shape != (k.shape[1],)
        or v.ndim != 2
        or not all(v.shape)
        or len(v) != len(k)
        or any(not np.isfinite(x).all() for x in (q, k, v))
    ):
        raise ValueError("valid target query and candidate generation projections required")
    logits = k @ q / np.sqrt(k.shape[1])
    if not np.isfinite(logits).all():
        raise ValueError("generated attention overflow")
    weights = np.exp(logits - logits.max())
    weights /= weights.sum()
    return weights @ v, weights


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("FiGen objective diagnostic is CPU-only")
    truth = np.array([[1.0, 2.0], [3.0, 4.0]])
    mean = np.ones((2, 2))
    cold = generator_loss(
        truth, truth, mean, np.zeros_like(mean), step=0, warm_steps=10, beta_max=0.2
    )
    warm = generator_loss(
        truth, truth, mean, np.zeros_like(mean), step=10, warm_steps=10, beta_max=0.2
    )
    q = np.array([4.0 + seed * 0.01, 0.0])
    p, w = target_pool(q, np.eye(2), np.eye(2))
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "reconstruction_exact": cold[0] == 0.0,
            "kl_per_sample": bool(np.isclose(warm[1], 1.0)),
            "kl_warmup": bool(cold[2] == 0.0 and np.isclose(warm[2], 0.2)),
            "target_specific_pooling": bool(
                w[0] > w[1] and np.allclose(p, w) and np.isclose(w.sum(), 1.0)
            ),
        },
        "metrics": {"full_warm_objective": warm[2], "target_attention": float(w[0])},
    }
