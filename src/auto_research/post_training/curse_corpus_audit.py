"""CPU audit metrics for first-error verifier evaluation."""

from __future__ import annotations

from collections import defaultdict

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def _pair_auc(positive: np.ndarray, negative: np.ndarray) -> float:
    if len(positive) == 0 or len(negative) == 0:
        return float("nan")
    comparisons = positive[:, None] - negative[None, :]
    return float((comparisons > 0).mean() + 0.5 * (comparisons == 0).mean())


def hazard_auc(
    scores: ArrayLike,
    first_error: ArrayLike,
    corpus: ArrayLike,
    position: ArrayLike,
    solution_length: ArrayLike,
) -> float:
    """Compute A_hazard using same-corpus, position and length strata."""
    values = np.asarray(scores, dtype=np.float64)
    errors = np.asarray(first_error, dtype=bool)
    corpora = np.asarray(corpus)
    positions = np.asarray(position)
    lengths = np.asarray(solution_length)
    if (
        values.ndim != 1
        or any(array.shape != values.shape for array in (errors, corpora, positions, lengths))
        or len(values) == 0
        or not np.isfinite(values).all()
    ):
        raise ValueError("aligned finite step records are required")
    buckets: dict[tuple[object, object, object], list[np.ndarray]] = defaultdict(list)
    for key in zip(corpora, positions, lengths, strict=True):
        buckets[key].append(np.array([], dtype=np.float64))
    for key in list(buckets):
        mask = (corpora == key[0]) & (positions == key[1]) & (lengths == key[2])
        buckets[key] = [values[mask & errors], values[mask & ~errors]]
    aucs = [_pair_auc(pos, neg) for pos, neg in buckets.values()]
    aucs = [value for value in aucs if np.isfinite(value)]
    if not aucs:
        raise ValueError("each stratum needs a first-error and correct step")
    return float(np.mean(aucs))


def pooled_auc(scores: ArrayLike, first_error: ArrayLike) -> float:
    values = np.asarray(scores, dtype=np.float64)
    errors = np.asarray(first_error, dtype=bool)
    if values.ndim != 1 or errors.shape != values.shape or not np.isfinite(values).all():
        raise ValueError("aligned finite scores and labels are required")
    return _pair_auc(values[errors], values[~errors])


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Curse of Corpus diagnostic is CPU-only")
    # A position/corpus-only scorer is deliberately strong in pooled AUROC,
    # while the restricted hazard metric removes that shortcut.
    corpus = np.array(["a", "a", "a", "b", "b", "b"])
    position = np.array([1, 2, 2, 1, 2, 2])
    length = np.full(6, 2)
    first_error = np.array([False, False, True, False, False, True])
    shortcut = np.array([0.1, 0.8, 0.8, 0.1, 0.8, 0.8])
    hazard = hazard_auc(shortcut, first_error, corpus, position, length)
    pooled = pooled_auc(shortcut, first_error)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "restricted_metric_finite": bool(np.isfinite(hazard)),
            "pooled_metric_finite": bool(np.isfinite(pooled)),
            "same_stratum_shortcut_neutral": bool(np.isclose(hazard, 0.5)),
            "pooled_shortcut_can_look_strong": bool(pooled > hazard),
        },
        "metrics": {"hazard_auc": hazard, "pooled_auc": pooled},
    }
