"""Offline rank-1 collapse diagnostics on fixed embeddings (arXiv:2612.41879v1).

Relevance grades enter evaluation only. No encoder, reranker or width selection.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import comb

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def _unit(rows: np.ndarray) -> np.ndarray:
    # Scale before squaring so tiny or large finite vectors keep their direction.
    scale = np.max(np.abs(rows), axis=1, keepdims=True)
    if not np.isfinite(scale).all() or (scale == 0).any():
        raise ValueError("cosine similarity requires finite, nonzero rows")
    scaled = rows / scale
    return scaled / np.linalg.norm(scaled, axis=1, keepdims=True)


def cosine_scores(
    queries: ArrayLike,
    documents: ArrayLike,
    *,
    width: int | None = None,
    operator: str = "prefix",
    seed: int = 0,
) -> np.ndarray:
    """§4.2. Apply the same map to both sets, then L2 normalize and score."""
    q, d = np.asarray(queries, dtype=float), np.asarray(documents, dtype=float)
    if q.ndim != 2 or d.ndim != 2 or q.shape[1] != d.shape[1] or not len(q) or len(d) < 2:
        raise ValueError("expected aligned queries and at least two documents")
    if not np.isfinite(q).all() or not np.isfinite(d).all():
        raise ValueError("embeddings must be finite")
    if width is None:
        width = d.shape[1]
    if type(width) is not int or not 1 <= width <= d.shape[1]:
        raise ValueError("width must be a positive integer within the native width")
    if operator == "prefix":
        q, d = q[:, :width], d[:, :width]
    elif operator == "pca":
        if width >= len(d):
            raise ValueError("centered PCA needs more documents than output dimensions")
        mean = d.mean(axis=0)
        d = d - mean
        _, _, axes = np.linalg.svd(d, full_matrices=False)
        q, d = (q - mean) @ axes[:width].T, d @ axes[:width].T
    elif operator == "gaussian":
        projection = np.random.default_rng(seed).normal(0, width**-0.5, (d.shape[1], width))
        q, d = q @ projection, d @ projection
    else:
        raise ValueError("expected prefix, pca or gaussian")
    return _unit(q) @ _unit(d).T


@dataclass(frozen=True)
class MarginReport:
    full_success: dict[int, float]
    reduced_success: dict[int, float]
    strict_indices: np.ndarray
    full_margins: np.ndarray
    full_gaps: np.ndarray
    flipped: np.ndarray
    quintile_flip_rates: tuple[float | None, ...]
    margin_auc: float | None
    gap_auc: float | None


def _failure_auc(values: np.ndarray, flipped: np.ndarray) -> float | None:
    """Probability a failure had the smaller initial separation, ties count half."""
    kept = np.sort(values[~flipped])
    if not kept.size or not flipped.any():
        return None
    left = np.searchsorted(kept, values[flipped], side="left")
    right = np.searchsorted(kept, values[flipped], side="right")
    return float(1 - (left + right).mean() / (2 * len(kept)))


def compare_rankings(
    full: ArrayLike,
    reduced: ArrayLike,
    grades: ArrayLike,
    *,
    cutoffs: tuple[int, ...] = (1, 10, 100, 1000),
) -> MarginReport:
    """§§3, 4.3, 5.2. Evaluate paired score matrices in cached document order.

    Aggregate hits include tied maxima. Per-query fields cover only strict
    full-width successes with a competitor. Empty bins and one-class AUROCs
    are undefined. Equal margins are ordered by input query index for binning.
    """
    base, other, labels = (np.asarray(a, dtype=float) for a in (full, reduced, grades))
    if (
        base.ndim != 2
        or base.shape[1] < 2
        or base.shape != other.shape
        or labels.shape != base.shape
    ):
        raise ValueError("expected aligned query-by-document matrices with at least two documents")
    if not all(np.isfinite(a).all() for a in (base, other, labels)):
        raise ValueError("scores and grades must be finite")
    if not cutoffs or any(type(k) is not int or k < 1 for k in cutoffs):
        raise ValueError("expected positive integer cutoffs")

    relevant = labels > 0
    valid = relevant.any(axis=1)
    if not valid.any():
        raise ValueError("no queries with judged positives")
    positive = np.where(relevant, base, -np.inf).max(axis=1)
    negative = np.where(relevant, -np.inf, base).max(axis=1)
    strict = np.flatnonzero(valid & (positive > negative) & np.isfinite(negative))
    margins = positive[strict] - negative[strict]
    best_two = np.partition(base[strict], -2, axis=1)[:, -2:]
    gaps = best_two[:, 1] - best_two[:, 0]
    bins = np.array_split(np.argsort(margins, kind="stable"), 5)

    def first_relevant(scores):
        order = np.argsort(-scores, axis=1, kind="stable")
        return np.take_along_axis(relevant, order, axis=1).argmax(axis=1) + 1

    def aggregate(ranks):
        return {k: float((ranks[valid] <= k).mean()) for k in cutoffs}

    reduced_ranks = first_relevant(other)
    flipped = reduced_ranks[strict] != 1
    return MarginReport(
        aggregate(first_relevant(base)),
        aggregate(reduced_ranks),
        strict,
        margins,
        gaps,
        flipped,
        tuple(float(flipped[b].mean()) if b.size else None for b in bins),
        _failure_auc(margins, flipped),
        _failure_auc(gaps, flipped),
    )


def target_first_probability(
    target_scores: ArrayLike, negative_scores: ArrayLike, *, reservoir: int, draws: int
) -> np.ndarray:
    """Appendix B. Exact chance the designated target beats H sampled competitors.

    Recompute on each width's scores. This ordering stress test has no qrels.
    """
    target = np.asarray(target_scores, dtype=float)
    negatives = np.asarray(negative_scores, dtype=float)
    if negatives.ndim != 2 or not len(negatives) or target.shape != (len(negatives),):
        raise ValueError("expected one designated target and a negative pool per query")
    if not np.isfinite(target).all() or not np.isfinite(negatives).all():
        raise ValueError("expected finite scores")
    if (
        type(draws) is not int
        or type(reservoir) is not int
        or not 1 <= draws <= reservoir <= negatives.shape[1]
    ):
        raise ValueError("require 1 <= draws <= reservoir <= pool size")
    # Any tie or stronger negative precedes all beatable ones in the top-M reservoir.
    blocked = np.minimum((negatives >= target[:, None]).sum(axis=1), reservoir)
    total = comb(reservoir, draws)
    return np.array([comb(reservoir - int(b), draws) / total for b in blocked])


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Exercise the three reductions and fixed-cohort evaluation on synthetic vectors."""
    if device != "cpu":
        raise ValueError("rank-1 diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    docs = rng.normal(size=(160, 48))
    queries = docs[:80] + 1.5 * rng.normal(size=(80, 48))
    grades = np.eye(len(queries), len(docs))
    full = cosine_scores(queries, docs)
    reports = {
        op: compare_rankings(
            full, cosine_scores(queries, docs, width=16, operator=op, seed=seed), grades
        )
        for op in ("prefix", "pca", "gaussian")
    }
    prefix = reports["prefix"]
    identity = compare_rankings(full, full, grades)
    negatives = full[~grades.astype(bool)].reshape(len(queries), -1)
    one, many = (
        target_first_probability(full.diagonal(), negatives, reservoir=50, draws=h) for h in (1, 20)
    )
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "identity_never_flips": not identity.flipped.any(),
            "fixed_strict_cohort": all(
                np.array_equal(r.strict_indices, identity.strict_indices) for r in reports.values()
            ),
            "single_positive_gap": bool(np.allclose(prefix.full_gaps, prefix.full_margins)),
            "both_outcomes": prefix.margin_auc is not None,
            "competition_monotonic": bool((many <= one).all() and (many < one).any()),
        },
        "metrics": {
            "full_success_at_1": prefix.full_success[1],
            "strict_queries": len(prefix.strict_indices),
            "prefix_flips": int(prefix.flipped.sum()),
            "prefix_margin_auc": prefix.margin_auc,
            "prefix_success_at_10": prefix.reduced_success[10],
            **{f"{op}_success_at_1": r.reduced_success[1] for op, r in reports.items()},
        },
    }
