"""CPU diagnostic for AgreRank's consensus expansion and geometric gate."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def percentile_scores(scores: ArrayLike) -> np.ndarray:
    """Convert one retriever's scores to empirical percentile ranks."""
    values = np.asarray(scores, dtype=np.float64)
    if values.ndim != 1 or len(values) < 2 or not np.isfinite(values).all():
        raise ValueError("at least two finite scores are required")
    order = np.argsort(values, kind="stable")
    ranks = np.empty(len(values), dtype=np.float64)
    ranks[order] = np.arange(len(values), dtype=np.float64) / (len(values) - 1)
    return ranks


def expand_and_gate(
    query: ArrayLike,
    documents: ArrayLike,
    sparse_scores: ArrayLike,
    dense_scores: ArrayLike,
    *,
    threshold: float = 0.8,
    alpha: float = 0.65,
    minimum_anchors: int = 2,
    gate_floor: float = 0.0,
) -> dict[str, np.ndarray]:
    """Run consensus seeding, weighted centroid expansion and cosine gating.

    The routine preserves the paper's zero-shot mechanism. It consumes already
    computed sparse/dense scores and vectors, so no retriever or cross-encoder
    is claimed by this CPU diagnostic.
    """
    q = np.asarray(query, dtype=np.float64)
    d = np.asarray(documents, dtype=np.float64)
    sparse = np.asarray(sparse_scores, dtype=np.float64)
    dense = np.asarray(dense_scores, dtype=np.float64)
    if (
        q.ndim != 1
        or d.ndim != 2
        or d.shape[1] != q.shape[0]
        or sparse.shape != (len(d),)
        or dense.shape != (len(d),)
        or not np.isfinite(q).all()
        or not np.isfinite(d).all()
        or not np.isfinite(sparse).all()
        or not np.isfinite(dense).all()
        or np.linalg.norm(q) == 0
    ):
        raise ValueError("finite query, document vectors and matching scores required")
    if not 0 <= threshold < 1 or not 0 < alpha <= 1 or minimum_anchors < 1:
        raise ValueError("invalid threshold, alpha or anchor count")
    sparse_pct = percentile_scores(sparse)
    dense_pct = percentile_scores(dense)
    anchors = np.flatnonzero((sparse_pct > threshold) & (dense_pct > threshold))
    if len(anchors) < minimum_anchors:
        fused_rank = np.argsort(-(sparse_pct + dense_pct), kind="stable")
        anchors = fused_rank[: max(minimum_anchors, min(10, len(d)))].astype(int)
    weights = np.sqrt(sparse_pct[anchors] * dense_pct[anchors])
    if not np.isfinite(weights).all() or weights.sum() <= 0:
        weights = np.ones(len(anchors), dtype=np.float64)
    centroid = np.average(d[anchors], axis=0, weights=weights)
    centroid_norm = np.linalg.norm(centroid)
    if centroid_norm == 0:
        raise ValueError("anchor centroid must be nonzero")
    centroid /= centroid_norm
    query_unit = q / np.linalg.norm(q)
    document_norms = np.linalg.norm(d, axis=1)
    if np.any(document_norms == 0):
        raise ValueError("document vectors must be nonzero")
    document_unit = d / document_norms[:, None]
    expanded = document_unit @ (alpha * query_unit + (1 - alpha) * centroid)
    alignment = document_unit @ query_unit
    gated = np.where(alignment >= gate_floor, expanded, -np.inf)
    return {
        "anchors": anchors,
        "sparse_percentiles": sparse_pct,
        "dense_percentiles": dense_pct,
        "expanded_scores": expanded,
        "alignment": alignment,
        "gated_scores": gated,
    }


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("AgreRank diagnostic is CPU-only")
    query = np.array([1.0, 0.0])
    documents = np.array([[1.0, 0.0], [0.8, 0.6], [-1.0, 0.0], [0.0, 1.0]])
    result = expand_and_gate(
        query,
        documents,
        [0.95, 0.80, 0.10, 0.20],
        [0.90, 0.85, 0.20, 0.30],
        threshold=0.66,
        minimum_anchors=2,
        gate_floor=0.0,
    )
    order = np.argsort(-result["gated_scores"], kind="stable")
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "consensus_anchors": set(result["anchors"]) == {0, 1},
            "query_intent_retained": bool(result["alignment"][0] > result["alignment"][3]),
            "geometric_gate_blocks_drift": bool(np.isneginf(result["gated_scores"][2])),
            "stable_reorder": bool(order[0] == 0 and order[1] == 1),
        },
        "metrics": {
            "anchor_count": float(len(result["anchors"])),
            "top_alignment": float(result["alignment"][order[0]]),
        },
    }
