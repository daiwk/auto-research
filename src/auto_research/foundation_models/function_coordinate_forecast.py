"""The fixed-v1 function-coordinate delta estimator, equations (1)–(3)."""
from __future__ import annotations

import math

import numpy as np
from numpy.typing import ArrayLike, NDArray


REQUIRES_GPU_VALIDATION = False


def perplexity_weights(distances: ArrayLike, perplexity: float) -> NDArray[np.float64]:
    """Pick one Gibbs weight per run at the requested Shannon perplexity.

    The exact limiting solutions are uniform over all runs at P=n and
    uniform over the nearest tied runs at P=number of nearest ties.
    """
    distances = np.asarray(distances, dtype=np.float64)
    if (distances.ndim != 1 or not distances.size or not np.isfinite(distances).all()
            or np.any(distances < 0)):
        raise ValueError("distances must be a nonempty finite nonnegative vector")
    gaps = distances - distances.min()
    nearest = gaps == 0
    tied = int(nearest.sum())
    if not math.isfinite(perplexity) or not tied <= perplexity <= distances.size:
        raise ValueError("perplexity must be between the nearest tie count and the pool size")
    if perplexity == distances.size:
        return np.full(distances.size, 1 / distances.size)
    if perplexity == tied:
        return nearest.astype(np.float64) / tied

    # Work in log-temperature: a large common distance offset cancels.
    log_gaps = np.log(gaps[~nearest])
    lo = float(log_gaps.min()) - 8
    hi = float(log_gaps.max()) + 39
    log_target = math.log(perplexity)
    for _ in range(72):
        midpoint = (lo + hi) / 2
        scores = np.zeros_like(distances)
        scores[~nearest] = -np.exp(np.minimum(log_gaps - midpoint, math.log(750)))
        weights = np.exp(scores)
        weights /= weights.sum()
        positive = weights > 0
        entropy = -float(weights[positive] @ np.log(weights[positive]))
        if entropy < log_target:
            lo = midpoint
        else:
            hi = midpoint
    return weights


def _clr_from_logits(logits):
    scale = np.max(np.abs(logits), axis=-1, keepdims=True)
    scaled = np.divide(logits, scale, out=np.zeros_like(logits), where=scale != 0)
    return logits - scaled.mean(axis=-1, keepdims=True) * scale


def forecast_endpoint(
    observed_logits: ArrayLike,
    historical_prefix_logits: ArrayLike,
    historical_endpoint_logits: ArrayLike,
    *,
    perplexity: float,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Return predicted class distributions and run weights for aligned logits.

    The caller matches the training fraction and fixes any smoothing or
    perplexity selection on historical runs. The held-out endpoint is absent.
    """
    observed, prefixes, endpoints = (
        np.asarray(value, dtype=np.float64)
        for value in (observed_logits, historical_prefix_logits, historical_endpoint_logits)
    )
    if (observed.ndim != 2 or not observed.shape[0] or observed.shape[1] < 2
            or prefixes.ndim != 3 or not prefixes.shape[0]
            or prefixes.shape[1:] != observed.shape or endpoints.shape != prefixes.shape
            or any(not np.isfinite(x).all() for x in (observed, prefixes, endpoints))):
        raise ValueError("expected aligned finite logits for nonempty examples, classes and runs")
    with np.errstate(over="ignore", invalid="ignore", under="ignore"):
        # CLR(softmax(logits)) = logits minus the row mean, even when softmax
        # would round some class probabilities to zero.
        current, pool, final = (_clr_from_logits(x) for x in (observed, prefixes, endpoints))
        distances = np.hypot.reduce((pool - current).reshape(len(pool), -1), axis=1)
        weights = perplexity_weights(distances, perplexity)
        delta = final - pool
        if not np.isfinite(delta).all():
            raise ValueError("historical displacement must fit float64")
        predicted = current + np.einsum("n,nij->ij", weights, delta)
        if not np.isfinite(predicted).all():
            raise ValueError("forecast coordinates must fit float64")
        probabilities = np.exp(predicted - predicted.max(axis=-1, keepdims=True))
        probabilities /= probabilities.sum(axis=-1, keepdims=True)
    return probabilities, weights


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("function-coordinate diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    observed = rng.normal(size=(5, 3))
    pool = rng.normal(size=(4, 5, 3))
    delta = rng.normal(scale=.25, size=observed.shape)
    predicted, weights = forecast_endpoint(observed, pool, pool + delta, perplexity=2.5)
    oracle = np.exp(observed + delta)
    oracle /= oracle.sum(axis=-1, keepdims=True)
    error = float(np.max(np.abs(predicted - oracle)))
    entropy_error = abs(float(np.exp(-weights @ np.log(weights))) - 2.5)
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {"shared_displacement": error < 1e-12, "weight_perplexity": entropy_error < 1e-12},
        "metrics": {"shared_displacement_max_abs_error": error, "perplexity_abs_error": entropy_error,
                    "historical_runs": len(pool), "example_count": len(observed)},
    }
