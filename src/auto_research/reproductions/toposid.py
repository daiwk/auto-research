"""TopoSID pure-order endpoint multiplicities and margin regression (v2 Eqs. 8–16)."""

from __future__ import annotations

from collections import Counter
from collections.abc import Collection, Mapping, Sequence
import math

import numpy as np
from numpy.typing import ArrayLike


REQUIRES_GPU_VALIDATION = False


def _adjacency(graph: Mapping[str, Collection[str]]) -> dict[str, frozenset[str]]:
    adjacency = {node: frozenset(neighbors) for node, neighbors in graph.items()}
    if any(len(graph[node]) != len(neighbors) or node in neighbors
           or any(other not in adjacency or node not in adjacency[other] for other in neighbors)
           for node, neighbors in adjacency.items()):
        raise ValueError("a simple undirected graph with declared endpoints is required")
    return adjacency


def _expand(counts: Counter, adjacency: Mapping[str, Collection[str]]) -> Counter:
    result = Counter()
    for node, count in counts.items():
        for other in adjacency[node]:
            result[other] += count
    return result


def _overlap(a: Counter, b: Counter) -> float:
    total = a.total() * b.total()
    return sum(n*b[node] for node, n in a.items()) / total if total else 0.


def pure_order_similarities(
    graph: Mapping[str, Collection[str]], left: str, right: str, order: int,
) -> tuple[float, ...]:
    """Multiset subtraction in Eq. 12 precedes the next-hop expansion."""
    adjacency = _adjacency(graph)
    if left not in adjacency or right not in adjacency or type(order) is not int or order < 1:
        raise ValueError("declared pair and positive walk order required")
    a, b = Counter(adjacency[left]), Counter(adjacency[right])
    scores = [_overlap(a, b)]
    for _ in range(1, order):
        pure_a, pure_b = _expand(a-b, adjacency), _expand(b-a, adjacency)
        scores.append(_overlap(pure_a, pure_b))
        a, b = _expand(a, adjacency), _expand(b, adjacency)
    return tuple(scores)


def topology_score(
    graph: Mapping[str, Collection[str]], left: str, right: str, weights: Sequence[float],
) -> float:
    """The first weight is the intercept; remaining weights correspond to orders 1…K."""
    if len(weights) < 2 or any(not math.isfinite(w) or w < 0 for w in weights):
        raise ValueError("finite nonnegative intercept and order weights required")
    similarities = pure_order_similarities(graph, left, right, len(weights)-1)
    value = weights[0] + math.fsum(w*s for w, s in zip(weights[1:], similarities))
    if not math.isfinite(value):
        raise ValueError("topology score overflow")
    return value


def sid_cosine(left: ArrayLike, right: ArrayLike) -> float:
    """Equations 13–14 on caller-selected per-layer codebook vectors."""
    a, b = np.asarray(left, dtype=np.float64), np.asarray(right, dtype=np.float64)
    if (a.ndim != 2 or not all(a.shape) or a.shape != b.shape
        or not np.isfinite(a).all() or not np.isfinite(b).all()):
        raise ValueError("nonempty equal layer-by-feature code vectors required")
    sa, sb = np.max(np.abs(a)), np.max(np.abs(b))
    if sa == 0 or sb == 0:
        raise ValueError("SID cosine requires nonzero vectors")
    a, b = a.ravel()/sa, b.ravel()/sb
    return float(np.clip(np.dot(a, b)/(np.linalg.norm(a)*np.linalg.norm(b)), -1, 1))


def alignment_loss(target: ArrayLike, sid_similarity: ArrayLike, *, epsilon: float) -> float:
    a, b = np.asarray(target, dtype=np.float64), np.asarray(sid_similarity, dtype=np.float64)
    if (a.ndim != 1 or not a.size or a.shape != b.shape or not np.isfinite(a).all()
        or not np.isfinite(b).all() or not math.isfinite(epsilon) or epsilon < 0
        or np.any(a < 0) or np.any(np.abs(b) > 1)):
        raise ValueError("nonnegative graph scores, cosine similarities and finite margin required")
    with np.errstate(over="ignore"):
        loss = float(np.mean(np.maximum(0., np.abs(a-b)-epsilon)**2))
    if not math.isfinite(loss):
        raise ValueError("alignment loss overflow")
    return loss


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("TopoSID component diagnostic is CPU-only")
    common = f"shared-{seed}"
    graph = {"x": {common, "u"}, "y": {common, "v"}, common: {"x", "y"},
             "u": {"x", "z"}, "v": {"y", "z"}, "z": {"u", "v"}}
    pure = pure_order_similarities(graph, "x", "y", 2)
    target = topology_score(graph, "x", "y", [0., .5, .5])
    sid = sid_cosine([[1., 0.], [0., 1.]], [[1., 0.], [0., 1.]])
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "multiset_pure_orders": bool(np.allclose(pure, [1/4, 1/4])),
            "symmetric_graph_score": math.isclose(target, topology_score(graph, "y", "x", [0., .5, .5])),
            "shared_lower_order_removed": pure_order_similarities(graph, "x", "x", 2)[1] == 0.,
            "margin_behavior": alignment_loss([target], [target+.05], epsilon=.1) == 0.
            and math.isclose(alignment_loss([target], [sid], epsilon=.1), (.75-.1)**2),
        },
        "metrics": {"second_order_pure_similarity": pure[1],
                    "margin_loss": alignment_loss([target], [sid], epsilon=.1)},
    }
