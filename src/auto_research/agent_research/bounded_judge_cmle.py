"""CMLE with constrained judge TPR/FPR on paired and judge-only counts."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def _counts(paired: ArrayLike, judge_only: ArrayLike) -> tuple[np.ndarray, np.ndarray]:
    a, b = (np.asarray(x, dtype=np.float64) for x in (paired, judge_only))
    if (
        a.shape != (2, 2)
        or b.shape != (2,)
        or any(
            not np.isfinite(x).all() or np.any(x < 0) or np.any(x != np.floor(x)) for x in (a, b)
        )
        or a.sum() <= 0
    ):
        raise ValueError("nonnegative integral contingency counts and paired labels required")
    return a, b


def likelihood_gradient(
    parameters: ArrayLike, paired: ArrayLike, judge_only: ArrayLike
) -> tuple[float, np.ndarray]:
    """Equation 2; [theta, TPR, FPR], rows indexed by actual human labels."""
    a, b = _counts(paired, judge_only)
    x = np.asarray(parameters, dtype=np.float64)
    if x.shape != (3,) or not np.isfinite(x).all() or np.any((x < 0) | (x > 1)):
        raise ValueError("three probabilities required")
    theta, tpr, fpr = np.clip(x, 1e-12, 1 - 1e-12)
    human = a.sum(axis=1)
    marg = theta * tpr + (1 - theta) * fpr
    terms = np.array([theta, tpr, fpr, marg])
    positive = np.array([human[1], a[1, 1], a[0, 1], b[1]])
    negative = np.array([human[0], a[1, 0], a[0, 0], b[0]])
    loglik = float(positive @ np.log(terms) + negative @ np.log1p(-terms))
    direct = positive / terms - negative / (1 - terms)
    gradient = direct[:3] + direct[3] * np.array([tpr - fpr, theta, 1 - theta])
    return loglik, gradient


def fit_cmle(
    paired: ArrayLike,
    judge_only: ArrayLike,
    tpr_bounds: tuple[float, float],
    fpr_bounds: tuple[float, float],
    *,
    step: float = 1e-6,
    iterations: int = 200,
) -> np.ndarray:
    """Section 4.2 / Appendix A.2.8 projected ascent."""
    a, b = _counts(paired, judge_only)
    lo = np.array([0.0, tpr_bounds[0], fpr_bounds[0]])
    hi = np.array([1.0, tpr_bounds[1], fpr_bounds[1]])
    if (
        not np.isfinite(lo).all()
        or not np.isfinite(hi).all()
        or np.any(lo < 0)
        or np.any(hi > 1)
        or np.any(lo > hi)
        or not np.isfinite(step)
        or step <= 0
        or type(iterations) is not int
        or iterations <= 0
    ):
        raise ValueError("valid bounded parameters and fixed iteration settings required")
    row = a.sum(axis=1)
    x = np.array(
        [row[1] / a.sum(), a[1, 1] / row[1] if row[1] else 0.5, a[0, 1] / row[0] if row[0] else 0.5]
    )
    x = np.clip(x, lo, hi)
    for _ in range(iterations):
        _, g = likelihood_gradient(x, a, b)
        x = np.clip(x + step * g, lo, hi)
    return x


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CMLE estimator diagnostic is CPU-only")
    paired = np.array([[77, 3], [4, 16]])
    unlabeled = np.array([600, 400])
    x = np.array([0.2, 0.8, 0.0375])
    value, grad = likelihood_gradient(x, paired, unlabeled)
    delta = 1e-6
    finite = np.array(
        [
            (
                likelihood_gradient(x + delta * e, paired, unlabeled)[0]
                - likelihood_gradient(x - delta * e, paired, unlabeled)[0]
            )
            / (2 * delta)
            for e in np.eye(3)
        ]
    )
    fit = fit_cmle(paired, unlabeled, (0.75, 0.9), (0.02, 0.08))
    fitted = likelihood_gradient(fit, paired, unlabeled)[0]
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "analytic_gradient": bool(np.allclose(grad, finite, rtol=1e-5, atol=1e-5)),
            "bounded_judge": bool(0.75 <= fit[1] <= 0.9 and 0.02 <= fit[2] <= 0.08),
            "likelihood_increase": bool(fitted > value),
            "probability": bool(0 <= fit[0] <= 1),
        },
        "metrics": {
            "estimated_failure_rate": float(fit[0]),
            "log_likelihood_increase": fitted - value,
        },
    }
