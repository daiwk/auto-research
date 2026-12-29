"""SourceKV (arXiv:2612.41824v1), small CPU reference for Algorithms 1 and 2.

Inputs are already projected queries, keys and values. The full history and compact
cache both live in CPU memory. Fetch counts are KV pairs, not GPU timings.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations

import numpy as np


@dataclass(frozen=True)
class Routing:
    """Layer-major head IDs, including selected sources whose routes may tie."""

    heads_per_layer: int
    budget: int
    sources: tuple[int, ...]
    routes: tuple[int, ...]
    worst_mse: float


@dataclass(frozen=True)
class CompactCache:
    """One request, [layer, head, slot] positions and corresponding KV rows."""

    length: int
    positions: np.ndarray
    keys: np.ndarray
    values: np.ndarray
    fetched: int


def _attention_logits(q, k):
    # Promote before multiplying. Even 300 * 300 overflows float16.
    with np.errstate(over="ignore", invalid="ignore"):
        scores = np.matmul(q, k.swapaxes(-2, -1), dtype=np.result_type(q, k, np.float64))
    if not np.isfinite(scores).all():
        raise ValueError("attention scores must be finite")
    return scores / np.sqrt(q.shape[-1])


def _probabilities(q, k, valid):
    logits = _attention_logits(q, k)
    if not valid.any(axis=-1).all():
        raise ValueError("a selected set leaves an observation query fully masked")
    logits = np.where(valid[:, None, :], logits, -np.inf)
    weights = np.exp(logits - logits.max(axis=-1, keepdims=True))
    return weights / weights.sum(axis=-1, keepdims=True)


def _top_positions(q, k, budget):
    """Eqs. 2, 9–10. q is [last W positions, GQA group, dimension]."""
    if not np.isfinite(k).all():
        raise ValueError("full source keys must be finite")
    visible = np.arange(len(k)) <= np.arange(len(k) - len(q), len(k))[:, None]
    scores = _probabilities(q, k, visible).mean(axis=1).sum(axis=0) / visible.sum(axis=0)
    return np.argsort(-scores, kind="stable")[:budget]


def _tensor(x, ndim):
    x = np.asarray(x)
    if x.ndim != ndim or not all(x.shape) or x.dtype.kind != "f":
        raise ValueError(f"expected a nonempty rank-{ndim} floating point array")
    return x


def calibration_mse(queries, keys, values, *, budget: int) -> np.ndarray:
    """Eq. 5 on equal-length calibration prompts.

    Q: [samples, layers, heads, window, group, dim], K/V: [samples, layers,
    heads, length, dim]. Return [target, source] with future layers excluded.
    """
    q = _tensor(queries, 6)
    k, v = _tensor(keys, 5), _tensor(values, 5)
    batch, layers, heads, length, dim = k.shape
    window, group = q.shape[3:5]
    if q.shape[:3] != k.shape[:3] or v.shape != k.shape or q.shape[-1] != dim:
        raise ValueError("incompatible calibration tensors")
    if type(budget) is not int or not 1 <= budget <= length or window > length:
        raise ValueError("budget and observation window must fit the prompt")
    if not all(np.isfinite(x).all() for x in (q, k, v)):
        raise ValueError("calibration inputs must be finite")

    m = layers * heads
    errors = np.zeros((m, m))
    visible = np.arange(length) <= np.arange(length - window, length)[:, None]
    for qi, ki, vi in zip(
        q.reshape(batch, m, window, group, dim),
        k.reshape(batch, m, length, dim),
        v.reshape(batch, m, length, dim),
    ):
        selected = [_top_positions(qt, kt, budget) for qt, kt in zip(qi, ki)]
        for target in range(m):
            limit = (target // heads + 1) * heads
            outputs = [
                _probabilities(qi[target], ki[target, pos], visible[:, pos]) @ vi[target, pos]
                for pos in selected[:limit]
            ]
            with np.errstate(over="ignore", invalid="ignore"):
                errors[target, :limit] += np.mean(
                    (np.stack(outputs) - outputs[target]) ** 2, axis=(1, 2, 3)
                )
            if not np.isfinite(errors[target, :limit]).all():
                raise ValueError("calibration output MSE must be finite")
            errors[target, limit:] = np.inf
    return errors / batch


def _segment_dp(errors, heads, source_count, layer_cap, budget):
    """Exact bottleneck DP for Eq. 8, with the source subset on a segment's first layer."""
    layers = len(errors) // heads
    if type(layer_cap) is not int or not 1 <= layer_cap <= heads:
        raise ValueError("layer_cap must lie between one and the number of KV heads")
    if type(source_count) is not int or not 1 <= source_count <= layers * layer_cap:
        raise ValueError("infeasible source_count")
    costs = np.full((layers + 1, source_count + 1), np.inf)
    costs[0, 0] = 0.0
    back = {}
    for start in range(layers):
        candidates = range(start * heads, (start + 1) * heads)
        for size in range(1, min(layer_cap, source_count) + 1):
            for subset in combinations(candidates, size):
                nearest = errors[start * heads :, subset].min(axis=1)
                per_layer = nearest.reshape(-1, heads).max(axis=1)
                for end, worst in enumerate(np.maximum.accumulate(per_layer), start + 1):
                    for used in range(source_count - size + 1):
                        cost = max(costs[start, used], worst)
                        if cost < costs[end, used + size]:
                            costs[end, used + size] = cost
                            back[end, used + size] = (start, subset)

    routes = [0] * len(errors)
    sources = []
    end, count = layers, source_count
    while end:
        start, subset = back[end, count]
        sources.extend(subset)
        for target in range(start * heads, end * heads):
            routes[target] = min(subset, key=lambda s: errors[target, s])
        end, count = start, count - len(subset)
    return Routing(heads, budget, tuple(sorted(sources)), tuple(routes), float(costs[-1, -1]))


def calibrate(queries, keys, values, *, budget: int, source_count: int, layer_cap: int) -> Routing:
    """Algorithm 1. Freeze one route map for a given model and retrieval budget."""
    errors = calibration_mse(queries, keys, values, budget=budget)
    return _segment_dp(errors, np.shape(keys)[2], source_count, layer_cap, budget)


def decode(
    routing: Routing, queries, keys, values, *, previous: CompactCache | None = None
) -> tuple[np.ndarray, CompactCache]:
    """Algorithm 2. Q [L,H,G,D] attends to K/V [L,H,N,D] through routed indices.

    Pass the previous cache only for the same request after appending one position.
    Historical rows must remain immutable. Start every new request with previous=None.
    """
    q, k, v = (_tensor(x, 4) for x in (queries, keys, values))
    layers, heads, length, dim = k.shape
    b = routing.budget
    if (
        (layers * heads, heads) != (len(routing.routes), routing.heads_per_layer)
        or q.shape[:2] != k.shape[:2]
        or q.shape[-1] != dim
        or v.shape != k.shape
        or length < b
    ):
        raise ValueError("incompatible routing, decode shapes or budget")
    shape = (layers, heads, b, dim)
    if previous is not None and (
        previous.length + 1 != length
        or previous.keys.shape != shape
        or previous.values.shape != shape
        or previous.positions.shape != shape[:-1]
    ):
        raise ValueError("expected the preceding step of this request")

    selected = {}
    ck, cv = np.empty(shape, dtype=k.dtype), np.empty(shape, dtype=v.dtype)
    positions = np.empty(shape[:-1], dtype=int)
    fetched = 0
    for layer in range(layers):
        for s in routing.sources:
            if s // heads == layer:
                head = s % heads
                selected[s] = _top_positions(q[layer, head, None], k[layer, head], b)
        for head in range(heads):
            t = (layer, head)
            pos = selected[routing.routes[layer * heads + head]]
            positions[t] = pos
            old = {} if previous is None else dict(zip(previous.positions[t], range(b)))
            for slot, token in enumerate(pos):
                if token in old:
                    ck[t][slot] = previous.keys[t][old[token]]
                    cv[t][slot] = previous.values[t][old[token]]
                else:
                    ck[t][slot], cv[t][slot] = k[t][token], v[t][token]
                    fetched += 1
    if not all(np.isfinite(x).all() for x in (q, ck, cv)):
        raise ValueError("non-finite compact attention inputs")
    logits = _attention_logits(q, ck)
    weights = np.exp(logits - logits.max(axis=-1, keepdims=True))
    output = (weights / weights.sum(axis=-1, keepdims=True)) @ cv
    return output, CompactCache(length, positions, ck, cv, fetched)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Fit on synthetic prompts, then compare incremental retrieval to a cold gather."""
    if device != "cpu":
        raise ValueError("SourceKV reference is CPU-only")
    rng = np.random.default_rng(seed)
    q = rng.normal(size=(3, 4, 3, 3, 2, 5))
    k, v = rng.normal(size=(2, 3, 4, 3, 14, 5))
    plan = calibrate(q, k, v, budget=5, source_count=3, layer_cap=2)
    q1, q2 = rng.normal(size=(2, 4, 3, 2, 5))
    k, v = rng.normal(size=(2, 4, 3, 15, 5))
    _, first = decode(plan, q1, k[:, :, :-1], v[:, :, :-1])
    output, warm = decode(plan, q2, k, v, previous=first)
    cold_output, cold = decode(plan, q2, k, v)
    error = float(np.max(np.abs(output - cold_output)))
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "fixed_source_count": len(plan.sources) == 3,
            "causal_routing": all(s // 3 <= t // 3 for t, s in enumerate(plan.routes)),
            "reuses_and_fetches": 0 < warm.fetched < cold.fetched,
            "matches_cold_gather": error < 1e-12,
        },
        "metrics": {
            "source_heads": len(plan.sources),
            "calibration_worst_mse": plan.worst_mse,
            "retained_pairs": cold.fetched - warm.fetched,
            "fetched_pairs": warm.fetched,
            "max_cold_gather_error": error,
        },
    }
