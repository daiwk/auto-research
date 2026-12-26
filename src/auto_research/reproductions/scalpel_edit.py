"""Scalpel Edit's independent Vertical 1 scoring-head fit (2612.40698v1).

Inputs are frozen final-token features, grouped by query. This CPU component
excludes the joint FFN fit, attention edit, checkpoint export and search traffic.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike

LabeledQuery = tuple[ArrayLike, ArrayLike]
REQUIRES_GPU_VALIDATION = False


def _features(rows: ArrayLike, width: int) -> np.ndarray:
    x = np.asarray(rows, dtype=np.float64)
    if x.ndim != 2 or x.shape[1] != width or len(x) == 0 or not np.isfinite(x).all():
        raise ValueError("expected finite nonempty feature matrix matching head width")
    return x


def _pairs(queries: Sequence[LabeledQuery], head: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    features, targets = [], []
    for rows, grades in queries:
        x = _features(rows, head.size)
        g = np.asarray(grades)
        if g.shape != (len(x),) or not np.isin(g, [0, 1, 2, 3]).all():
            raise ValueError("one grade in 0..3 per document required")
        # Enumerate each unequal-grade pair once, higher grade first.
        g = g.astype(np.int64)
        high, low = np.nonzero(g[:, None] > g[None, :])
        difference = x[high] - x[low]
        shortfall = np.minimum(g[high] - g[low], 2) - difference @ head
        features.append(difference)
        # Rows with satisfied margins still constrain the fit.
        targets.append(np.maximum(shortfall, 0))
    if not targets or not any(t.size for t in targets):
        raise ValueError("each source must supply at least one unequal-grade pair")
    return np.vstack(features), np.concatenate(targets)


def fit_head_edit(
    base_head: ArrayLike,
    random_queries: Sequence[LabeledQuery],
    hard_queries: Sequence[LabeledQuery],
    reference_queries: Sequence[ArrayLike],
    *,
    inner_fit_features: ArrayLike | None = None,
    protection: float = 10,
    ridge_multiplier: float = 0.1,
) -> np.ndarray:
    """Return Δw, not the final head, using Eqs. 2 and 4 with u=0.

    Each target query supplies (document features, grades). Each separate
    reference query supplies features alone. The two target source losses are
    pair means with coefficients 4 and 1. RMS scales default to the target fit
    pool; pass the inner-fit rows separately when refitting on a larger pool.
    """
    head = np.asarray(base_head, dtype=np.float64)
    if head.ndim != 1 or not head.size or not np.isfinite(head).all():
        raise ValueError("expected a finite nonempty scoring head")
    if (
        not np.isfinite([protection, ridge_multiplier]).all()
        or protection < 0
        or ridge_multiplier <= 0
    ):
        raise ValueError("nonnegative protection and positive ridge multiplier required")
    if not len(reference_queries):
        raise ValueError("a separate reference pool is required")

    random = _pairs(random_queries, head)
    hard = _pairs(hard_queries, head)
    if inner_fit_features is None:
        inner_fit_features = np.vstack([x for qs in (random_queries, hard_queries) for x, _ in qs])
    inner = _features(inner_fit_features, head.size)
    scale = np.maximum(np.sqrt(np.mean(inner**2, axis=0)), 1e-6)
    gram = np.zeros((head.size, head.size))
    rhs = np.zeros_like(head)
    for (differences, shortfalls), weight in ((random, 4), (hard, 1)):
        f = differences / scale
        gram += (weight / len(f)) * (f.T @ f)
        rhs += (weight / len(f)) * (f.T @ shortfalls)
    ridge = ridge_multiplier * gram.trace() / head.size
    if ridge == 0:
        raise ValueError("target feature differences supply no direction to edit")

    centered = []
    for rows in reference_queries:
        x = _features(rows, head.size)
        centered.append((x - x.mean(axis=0)) / scale)
    p = np.vstack(centered)
    system = gram + (protection / len(p)) * (p.T @ p) + ridge * np.eye(head.size)
    lower = np.linalg.cholesky(system)
    theta = np.linalg.solve(lower.T, np.linalg.solve(lower, rhs))
    return theta / scale


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Fit the same two target pairs with and without reference protection."""
    if device != "cpu":
        raise ValueError("Scalpel Edit diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    head = np.array([-0.2, 0.2])
    targets = [(np.eye(2), [1, 0])]
    hard = [(np.eye(2), [3, 0])]
    reference = [rng.normal(size=(4, 2)), rng.normal(size=(3, 2))]
    delta = fit_head_edit(head, targets, hard, reference)
    free = fit_head_edit(head, targets, hard, reference, protection=0)
    shifted = [x + rng.normal(size=2) for x in reference]
    shifted_delta = fit_head_edit(head, targets, hard, shifted)

    def distortion(update: np.ndarray) -> float:
        return float(sum(np.sum(((x - x.mean(axis=0)) @ update) ** 2) for x in reference))

    before = float(head[0] - head[1])
    after = float(before + delta[0] - delta[1])
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "target_gap_increases": after > before,
            "reference_distortion_decreases": distortion(delta) < distortion(free),
            "within_query_shift_invariant": bool(np.allclose(shifted_delta, delta)),
        },
        "metrics": {
            "base_gap": before,
            "edited_gap": after,
            "protected_squared_distortion": distortion(delta),
            "unprotected_squared_distortion": distortion(free),
        },
    }
