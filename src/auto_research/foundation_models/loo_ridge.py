"""Training-only analytic LOO calibration for ridge classifiers (arXiv:2612.39656).

The inputs are frozen training features and integer class labels. Calibration
adds no intercept, performs no representation learning and uses no test data.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class CalibratedRidge:
    classes: np.ndarray
    weights: np.ndarray  # Full-fit weights already multiplied by the selected scale.
    regularization: float
    scale: float
    loo_nll: float  # Mean validation NLL, not a test metric.

    def predict_proba(self, features: ArrayLike) -> np.ndarray:
        from scipy.special import softmax

        x = np.asarray(features, dtype=float)
        if x.ndim != 2 or x.shape[1] != len(self.weights) or not np.isfinite(x).all():
            raise ValueError("expected aligned, finite frozen features")
        return softmax(x @ self.weights, axis=1)


def _fit_loo(x, targets, gram, rhs, penalty):
    """Equations 3.5–3.7. Use one factor and never materialize the n-by-n hat."""
    from scipy.linalg import cho_solve, solve_triangular

    lower = np.linalg.cholesky(gram + penalty * np.eye(gram.shape[0]))
    weights = cho_solve((lower, True), rhs)
    projected = solve_triangular(lower, x.T, lower=True)
    h = np.einsum("ij,ij->j", projected, projected)[:, None]
    if np.any(1.0 - h <= 32 * np.finfo(float).eps):
        raise ValueError("leverage too close to one for reliable leave-one-out scores")
    return weights, (x @ weights - h * targets) / (1.0 - h)


def _calibrate(scores, indices, low, high):
    """Minimize convex NLL on the closed interval, including boundary optima."""
    from scipy.optimize import brentq
    from scipy.special import logsumexp, softmax

    # Shift by the observed-class score to avoid subtracting large terms in NLL.
    diffs = scores - scores[np.arange(len(indices)), indices, None]

    def slope(c):
        return float(np.sum(softmax(c * diffs, axis=1) * diffs))

    if slope(low) >= 0:
        c = low
    elif slope(high) <= 0:
        c = high
    else:
        c = brentq(slope, low, high)
    return c, float(logsumexp(c * diffs, axis=1).mean())


def fit_calibrated_ridge(
    features: ArrayLike,
    labels: ArrayLike,
    *,
    penalties: Iterable[float] = tuple(10.0**i for i in range(-4, 5)),
    scale_bounds: tuple[float, float] = (0.01, 100.0),
) -> CalibratedRidge:
    """Select λ and positive inverse temperature on training folds (Eqs. 3.8–3.10).

    The default λ grid follows §4.1. The finite scale bounds are a local choice.
    Ties retain the first candidate. Columns follow the sorted integer classes.
    """
    x = np.asarray(features, dtype=float)
    y = np.asarray(labels)
    if x.ndim != 2 or x.shape[1] == 0 or len(x) < 2 or not np.isfinite(x).all():
        raise ValueError("at least two finite feature rows are required")
    if y.shape != (len(x),) or not np.issubdtype(y.dtype, np.integer):
        raise ValueError("one integer label per feature row is required")
    classes, indices = np.unique(y, return_inverse=True)
    if len(classes) < 2:
        raise ValueError("at least two classes are required")
    low, high = map(float, scale_bounds)
    if not 0 < low < high < np.inf:
        raise ValueError("scale bounds must be positive, finite and ordered")
    grid = tuple(map(float, penalties))
    if not grid or any(not 0 < value < np.inf for value in grid):
        raise ValueError("a nonempty grid of finite positive penalties is required")

    targets = np.eye(len(classes))[indices]
    gram = x.T @ x
    rhs = x.T @ targets
    best = None
    for penalty in grid:
        weights, scores = _fit_loo(x, targets, gram, rhs, penalty)
        scale, nll = _calibrate(scores, indices, low, high)
        if best is None or nll < best.loo_nll:
            best = CalibratedRidge(classes, scale * weights, penalty, scale, nll)
    return best


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Check the selected training folds against explicit deletion and refitting."""
    from scipy.special import logsumexp

    if device != "cpu":
        raise ValueError("analytic ridge diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    y = np.repeat(np.arange(3), 12)
    x = np.eye(3, 5)[y] + rng.normal(0, 0.7, (len(y), 5))
    model = fit_calibrated_ridge(x, y)
    targets = np.eye(3)[y]
    weights, scores = _fit_loo(x, targets, x.T @ x, x.T @ targets, model.regularization)
    refits = np.empty_like(scores)
    for i, row in enumerate(x):
        keep = np.arange(len(x)) != i
        lhs = x[keep].T @ x[keep] + model.regularization * np.eye(x.shape[1])
        refits[i] = row @ np.linalg.solve(lhs, x[keep].T @ targets[keep])
    error = float(np.abs(scores - refits).max())
    unscaled = float(np.mean(logsumexp(refits, axis=1) - refits[np.arange(len(y)), y]))
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "matches_explicit_deletions": error < 1e-10,
            "self_influence_removed": not np.allclose(x @ weights, refits),
            "scale_preserves_argmax": np.array_equal(
                (x @ weights).argmax(axis=1), model.predict_proba(x).argmax(axis=1)
            ),
            "loo_objective_not_worse_than_unit_scale": model.loo_nll <= unscaled + 1e-12,
        },
        "metrics": {
            "regularization": model.regularization,
            "inverse_temperature": model.scale,
            "loo_nll": model.loo_nll,
            "unit_scale_loo_nll": unscaled,
            "max_refit_error": error,
        },
    }
