"""ARI's bounded posting and two-hop cosine retrieval reference on small arrays."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def _unit(vectors: ArrayLike) -> np.ndarray:
    x = np.asarray(vectors, dtype=np.float64)
    if x.ndim != 2 or not all(x.shape) or not np.isfinite(x).all():
        raise ValueError("finite rank-two embeddings required")
    size = np.linalg.norm(x, axis=1)
    if np.any(size <= 0) or not np.isfinite(size).all():
        raise ValueError("nonzero finite embeddings required")
    return x / size[:, None]


def build_postings(
    seeds: ArrayLike, streams: ArrayLike, *, reverse_k: int, max_postings: int
) -> tuple[tuple[tuple[int, float], ...], ...]:
    """Publish-time top-K reverse routing; local exact cosine substitutes for ScaNN."""
    s, c = _unit(seeds), _unit(streams)
    if (
        s.shape[1] != c.shape[1]
        or type(reverse_k) is not int
        or not 0 < reverse_k <= len(s)
        or type(max_postings) is not int
        or max_postings <= 0
    ):
        raise ValueError("invalid reverse index settings")
    sims = np.clip(c @ s.T, -1.0, 1.0)
    lists: list[list[tuple[int, float]]] = [[] for _ in s]
    for item_id, scores in enumerate(sims):
        for key in np.argsort(-scores, kind="stable")[:reverse_k]:
            lists[key].append((item_id, float(scores[key])))
    return tuple(
        tuple(sorted(items, key=lambda row: (-row[1], row[0]))[:max_postings]) for items in lists
    )


def retrieve(
    seeds: ArrayLike,
    history: ArrayLike,
    postings: Sequence[Sequence[tuple[int, float]]],
    *,
    threshold: float,
    top_m: int,
    watched: Sequence[int] = (),
    ended: Sequence[int] = (),
) -> tuple[tuple[int, float], ...]:
    """Hop 1 max seed weights; Hop 2 filtered max product scores and top M."""
    s, h = _unit(seeds), _unit(history)
    if (
        s.shape[1] != h.shape[1]
        or len(postings) != len(s)
        or not -1 <= threshold <= 1
        or type(top_m) is not int
        or top_m <= 0
    ):
        raise ValueError("incompatible history, seed inventory or settings")
    weights: dict[int, float] = {}
    for scores in np.clip(h @ s.T, -1.0, 1.0):
        key = int(np.argmax(scores))
        if scores[key] >= threshold:
            weights[key] = max(weights.get(key, -1.0), float(scores[key]))
    skip = set(watched) | set(ended)
    candidates: dict[int, float] = {}
    for key, weight in weights.items():
        for item, similarity in postings[key]:
            if not np.isfinite(similarity) or not -1 <= similarity <= 1:
                raise ValueError("invalid posting similarity")
            if item not in skip:
                score = weight * similarity
                candidates[item] = max(score, candidates.get(item, -np.inf))
    return tuple(sorted(candidates.items(), key=lambda row: (-row[1], row[0]))[:top_m])


def coverage_metrics(
    seeds: ArrayLike,
    history: ArrayLike,
    streams: ArrayLike,
    weights: ArrayLike,
    *,
    threshold: float,
) -> dict[str, float]:
    s, h, c = _unit(seeds), _unit(history), _unit(streams)
    w = np.asarray(weights, dtype=np.float64)
    if (
        w.shape != (len(h),)
        or not np.isfinite(w).all()
        or np.any(w < 0)
        or not np.isclose(w.sum(), 1.0)
        or not -1 <= threshold <= 1
        or s.shape[1] != h.shape[1]
        or s.shape[1] != c.shape[1]
    ):
        raise ValueError("normalized demand weights and compatible vectors required")
    viewer = np.clip((h @ s.T).max(axis=1), -1.0, 1.0)
    corpus = np.clip((c @ s.T).max(axis=1), -1.0, 1.0)
    return {
        "vcd": float(w @ (1 - viewer)),
        "ccd": float(np.mean(1 - corpus)),
        "viewer_coverage": float(w @ (viewer >= threshold)),
        "corpus_coverage": float(np.mean(corpus >= threshold)),
    }


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("ARI embedding diagnostic is CPU-only")
    seeds = np.eye(2)
    streams = np.array([[1.0, 0.0], [0.9, 0.1], [0.0, 1.0]])
    history = np.array([[1.0, 0.01 * (seed % 7 + 1)], [1.0, 0.1]])
    posting = build_postings(seeds, streams, reverse_k=1, max_postings=1)
    selected = retrieve(seeds, history, posting, threshold=0.5, top_m=2)
    metrics = coverage_metrics(seeds, history, streams, [0.4, 0.6], threshold=0.5)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "bounded_postings": all(len(p) == 1 for p in posting),
            "long_tail_routes_by_similarity": tuple(i for i, _ in selected) == (0,),
            "deduplicated_key_union": len(selected) == 1
            and not retrieve(seeds, history, posting, threshold=0.5, top_m=2, watched=(0,)),
            "max_product_score": bool(
                np.isclose(selected[0][1], (history[:, 0] / np.linalg.norm(history, axis=1)).max())
            ),
            "both_coverages": bool(
                np.isclose(metrics["viewer_coverage"], 1.0)
                and np.isclose(metrics["corpus_coverage"], 1.0)
            ),
        },
        "metrics": metrics,
    }
