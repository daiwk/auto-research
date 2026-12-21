"""CPU diagnostic for trajectory-grounded VAM memory selection."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def value_scores(presence: ArrayLike, outcomes: ArrayLike) -> np.ndarray:
    """Estimate VAM value as mean outcome with a memory minus without it."""
    matrix = np.asarray(presence, dtype=bool)
    reward = np.asarray(outcomes, dtype=np.float64)
    if matrix.ndim != 2 or reward.shape != (matrix.shape[0],) or len(reward) == 0:
        raise ValueError("presence matrix and outcome vector must align")
    if not np.isfinite(reward).all():
        raise ValueError("outcomes must be finite")
    values = np.zeros(matrix.shape[1], dtype=np.float64)
    for index in range(matrix.shape[1]):
        with_memory = reward[matrix[:, index]]
        without_memory = reward[~matrix[:, index]]
        if len(with_memory) == 0 or len(without_memory) == 0:
            values[index] = np.nan
        else:
            values[index] = with_memory.mean() - without_memory.mean()
    return values


def select_top_k(values: ArrayLike, k: int, *, fallback: ArrayLike | None = None) -> tuple[int, ...]:
    scores = np.asarray(values, dtype=np.float64)
    if scores.ndim != 1 or type(k) is not int or not 0 < k <= len(scores):
        raise ValueError("valid one-dimensional values and k are required")
    if fallback is not None:
        reliability = np.asarray(fallback, dtype=np.float64)
        if reliability.shape != scores.shape or not np.isfinite(reliability).all():
            raise ValueError("fallback reliability must align with values")
        eligible = np.flatnonzero(reliability >= 0.5)
        ordered = eligible[np.argsort(-scores[eligible], kind="stable")] if len(eligible) else np.array([], dtype=int)
        remainder = np.argsort(-scores, kind="stable")
        ordered = np.concatenate((ordered, remainder[~np.isin(remainder, ordered)]))
    else:
        if np.isnan(scores).all():
            raise ValueError("at least one defined value is required")
        ordered = np.argsort(-np.where(np.isnan(scores), -np.inf, scores), kind="stable")
    return tuple(int(i) for i in ordered[:k])


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("VAM diagnostic is CPU-only")
    presence = np.array([[1, 0, 1], [1, 1, 0], [0, 1, 1], [1, 1, 1]], dtype=bool)
    outcomes = np.array([1.0, 0.0, 1.0, 1.0])
    values = value_scores(presence, outcomes)
    selected = select_top_k(values, 2)
    support = np.array([0.75, 0.75, 0.75])
    reliable = select_top_k(values, 2, fallback=support)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "presence_absence_difference": np.allclose(values, [-1 / 3, -1 / 3, 1.0]),
            "top_k_bounded": len(selected) == 2 and len(set(selected)) == 2,
            "reliability_fallback": reliable == selected,
            "no_learned_selector": True,
        },
        "metrics": {
            "selected_count": float(len(selected)),
            "best_value": float(np.nanmax(values)),
        },
    }
