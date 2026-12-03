"""CPU reference operators for Moira/MoMixer Eq2–6 and serving-cost arithmetic.

No trained recommender, FFN/towers, optimizer, production tier service or CUDA.
Inputs are explicit external embeddings, weights and fixed sampling indices.
"""
from __future__ import annotations

from numbers import Integral
import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, name):
    if str(getattr(value, "device", "cpu")) != "cpu":
        raise ValueError("CPU arrays only")
    a = np.asarray(value)
    if a.dtype.kind not in "fiu" or not a.size:
        raise ValueError(name)
    a = a.astype(np.float64)
    if not np.isfinite(a).all():
        raise ValueError(name)
    return a


def scenario_tokens(embeddings, scenario_embeddings, w1, w2, projections):
    """Eq2–4, gamma=2. No biases invented for the published gate equations."""
    e, g, a, b, p = [_array(x, n) for x, n in zip(
        (embeddings, scenario_embeddings, w1, w2, projections), ("e", "scenario", "w1", "w2", "projections"), strict=True)]
    if (e.ndim != 2 or g.ndim != 2 or a.ndim != 2 or b.ndim != 2 or p.ndim != 3
            or g.shape[0] != e.shape[0] or g.shape[1] != a.shape[0] or a.shape[1] != b.shape[0]
            or b.shape[1] != e.shape[1] or p.shape[0] * p.shape[1] != e.shape[1]):
        raise ValueError("incompatible gate/projection shapes")
    with np.errstate(over="ignore", invalid="ignore"):
        logits = np.maximum(g @ a, 0.) @ b
    if not np.isfinite(logits).all():
        raise ValueError("gate overflow")
    gate = np.empty_like(logits)
    positive = logits >= 0
    gate[positive] = 2 / (1 + np.exp(-logits[positive]))
    z = np.exp(logits[~positive])
    gate[~positive] = 2 * z / (1 + z)
    with np.errstate(over="ignore", invalid="ignore"):
        chunks = (e * gate).reshape(e.shape[0], p.shape[0], p.shape[1])
        tokens = np.einsum("btf,tfd->btd", chunks, p)
    if not np.isfinite(tokens).all():
        raise ValueError("projection overflow")
    return tokens, gate


def fixed_indices(tokens, width, output_width, seed):
    """Once-at-initialization independent without-replacement rows (Eq5)."""
    for value in (tokens, width, output_width, seed):
        if isinstance(value, bool) or not isinstance(value, Integral):
            raise ValueError("integer dimensions/seed required")
    if tokens < 1 or width < 1 or not 0 <= output_width <= tokens * width or seed < 0:
        raise ValueError("invalid sampling dimensions")
    rng = np.random.default_rng(seed)
    return np.stack([rng.choice(tokens * width, output_width, replace=False) for _ in range(tokens)])


def _indices(value, rows, bound):
    raw = np.asarray(value)
    if raw.ndim != 2 or raw.shape[0] != rows or raw.dtype.kind not in "iu":
        raise ValueError("explicit integer index matrix required")
    if np.any(raw < 0) or np.any(raw >= bound) or any(len(set(row)) != len(row) for row in raw):
        raise ValueError("each token samples without replacement within bounds")
    return raw


def sparse_prefix_mixing(tokens, scenario_prefix_embeddings, mixing_indices, prefix_indices):
    """Eq5–6 only. Dedicated prefix embeddings are the caller's obligation."""
    x, e = _array(tokens, "tokens"), _array(scenario_prefix_embeddings, "prefix")
    if x.ndim != 3 or e.ndim != 2 or x.shape[0] != e.shape[0]:
        raise ValueError("batch×tokens×width and batch×prefix features required")
    batch, count, width = x.shape
    mix = _indices(mixing_indices, count, count * width)
    prefix = _indices(prefix_indices, count, e.shape[1])
    if mix.shape[1] + prefix.shape[1] != width:
        raise ValueError("Dp+Dm must equal original token width")
    return np.concatenate([e[:, prefix], x.reshape(batch, -1)[:, mix]], axis=-1)


def request_value(revenue, requests):
    r, q = _array(revenue, "past revenue"), _array(requests, "past requests")
    if r.shape != q.shape or np.any(r < 0) or np.any(q <= 0):
        raise ValueError("nonnegative revenue and positive historical request volume required")
    values = r / q
    if not np.isfinite(values).all():
        raise ValueError("value overflow")
    return values


def serving_resource_ratio(high_request_share, full_qps_ratio, lite_qps_ratio):
    values = _array([high_request_share, full_qps_ratio, lite_qps_ratio], "routing/capacity")
    p, full, lite = values
    if not 0 <= p <= 1 or min(full, lite) <= 0:
        raise ValueError("share in[0,1], positive relative QPS required")
    result = float(p / full + (1 - p) / lite)
    if not np.isfinite(result):
        raise ValueError("resource ratio overflow")
    return result


def diagnostic(seed=42, device="cpu"):
    if device != "cpu":
        raise ValueError("CPU formula slice only, no CUDA recommender")
    if isinstance(seed, bool) or not isinstance(seed, Integral) or seed < 0:
        raise ValueError("seed")
    rng = np.random.default_rng(seed)
    e, g = rng.normal(size=(2, 8)), rng.normal(size=(2, 4))
    p = rng.normal(size=(2, 4, 4))
    x, gate = scenario_tokens(e, g, np.zeros((4, 3)), np.zeros((3, 8)), p)
    idx = fixed_indices(2, 4, 2, seed)
    pi = fixed_indices(2, 2, 2, seed + 1)
    prefix = rng.normal(size=(2, 4))
    mixed = sparse_prefix_mixing(x, prefix, idx, pi)
    again = sparse_prefix_mixing(x, prefix, idx, pi)
    ratio = serving_resource_ratio(.2, 1 - .5418, 1 + .175)
    return {"seed": int(seed), "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "formal_comparison": False, "promotion_eligible": False, "evolve_integrated": False,
            "checks": {"zero_gate_logits_preserve_embeddings": bool(np.all(gate == 1)),
                       "per_token_projection": bool(np.allclose(x, np.einsum("btf,tfd->btd", e.reshape(2, 2, 4), p))),
                       "fixed_indices_not_resampled_per_forward": bool(np.array_equal(mixed, again)),
                       "prefix_width_preserves_pffn_input": mixed.shape == x.shape,
                       "capacity_based_not_parameter_based_cost": 1.11 < ratio < 1.12},
            "metrics": {"fixture_token_count": 2, "fixture_token_width": 4,
                        "paper_table_capacity_ratio_recalculation": ratio}}
