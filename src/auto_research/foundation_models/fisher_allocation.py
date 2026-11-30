"""Fixed-v1 DIFW and DTFMW allocators; CPU L1, not LLM compression.

Source: arXiv:2611.35589v1 Eqs.1,8--13,36 and Appendix A Algorithm 1.
Supplied gradients/spectra are diagnostic inputs, not model measurements.
"""
from __future__ import annotations

import heapq
import math
from numbers import Integral, Real

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, ndim, name):
    try:
        out = np.asarray(value)
        if out.dtype.kind not in "iuf" or out.ndim != ndim or not out.size:
            raise ValueError(name)
        out = out.astype(float)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"invalid {name}") from exc
    if not np.isfinite(out).all():
        raise ValueError(f"nonfinite {name}")
    return out


def _integer(value, name, minimum=0):
    if isinstance(value, bool) or not isinstance(value, Integral) or value < minimum:
        raise ValueError(f"{name} must be integer >= {minimum}")
    return int(value)


def _compression(value):
    if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value) or value < 1:
        raise ValueError("compression ratio must be finite and >= 1")
    return float(value)


def observed_fisher(per_example_gradients):
    """Eq.1 mean of squared per-example gradients, NOT square of their mean."""
    gradients = _array(per_example_gradients, 2, "gradients")
    with np.errstate(over="raise", invalid="raise"):
        try:
            return np.mean(gradients**2, axis=0)
        except FloatingPointError as exc:
            raise ValueError("Fisher overflow") from exc


def difw_ratios(fisher_totals, compression, *, sizes=None):
    """Eqs.8--10 Fair; Eq.36 Total when sizes are supplied.

    Fair matches mean ratios, not parameter bytes. The source has no clipping
    rule for infeasible c_W<1; reject that domain instead of inventing one.
    """
    fisher = _array(fisher_totals, 1, "Fisher totals")
    compression = _compression(compression)
    total = float(fisher.sum())
    if fisher.size < 2 or np.any(fisher < 0) or not math.isfinite(total) or total <= 0:
        raise ValueError("need >=2 layers with finite positive total Fisher")
    share = fisher / total
    if np.any(share >= 1):
        raise ValueError("singular Fisher share")
    if sizes is None:
        alpha = compression / (1 - 1 / fisher.size)
    else:
        sizes = _array(sizes, 1, "sizes")
        if sizes.shape != fisher.shape or np.any(sizes <= 0) or not math.isfinite(float(sizes.sum())):
            raise ValueError("invalid layer sizes")
        alpha = compression * float(np.sum(sizes / (1 - share))) / float(sizes.sum())
    ratios = alpha * (1 - share)
    if not np.isfinite(ratios).all() or np.any(ratios < 1 - 1e-12):
        raise ValueError("source formula asks for expansion; clipping is not defined")
    return ratios


def weighted_spectrum(weight, input_fisher):
    """SVD of W diag(sqrt(F)), preserving input/output orientation."""
    weight, fisher = _array(weight, 2, "weight"), _array(input_fisher, 1, "input Fisher")
    if weight.shape[1] != fisher.size or np.any(fisher < 0):
        raise ValueError("input-side Fisher mismatch")
    scaled = weight * np.sqrt(fisher)[None, :]
    if not np.isfinite(scaled).all():
        raise ValueError("weighted matrix overflow")
    return np.linalg.svd(scaled, compute_uv=False)**2


def dtfmw(squared_spectra, shapes, budget, *, rank_floor=0):
    """Appendix A Algorithm 1, integer density heap with rank-prefix closure.

    The fractional relaxation is optimal; unequal-cost integer choices need
    not be globally optimal. No such integer claim is made by this function.
    """
    budget, floor = _integer(budget, "budget"), _integer(rank_floor, "rank floor")
    try:
        shapes = tuple(tuple(_integer(x, "dimension", 1) for x in shape) for shape in shapes)
        spectra = tuple(_array(s, 1, "spectrum") for s in squared_spectra)
    except TypeError as exc:
        raise ValueError("invalid layer collection") from exc
    if not spectra or len(shapes) != len(spectra) or any(len(s) != 2 for s in shapes):
        raise ValueError("mismatched layers")
    costs, ranks = [], [floor] * len(spectra)
    for s, shape in zip(spectra, shapes):
        if s.size != min(shape) or floor > s.size or np.any(s < 0) or np.any(np.diff(s) > 0):
            raise ValueError("spectra must be nonnegative descending and match matrix rank")
        costs.append(sum(shape))
    used = sum(floor * c for c in costs)
    if used > budget:
        raise ValueError("rank floors exceed budget")
    heap = [(-float(s[floor]) / c, i) for i, (s, c) in enumerate(zip(spectra, costs)) if floor < s.size]
    heapq.heapify(heap)
    while heap:
        _, i = heapq.heappop(heap)
        if used + costs[i] <= budget:
            ranks[i] += 1
            used += costs[i]
            if ranks[i] < spectra[i].size:
                heapq.heappush(heap, (-float(spectra[i][ranks[i]]) / costs[i], i))
    retained = math.fsum(float(np.sum(s[:r])) for s, r in zip(spectra, ranks))
    if not math.isfinite(retained):
        raise ValueError("retained Fisher overflow")
    return {"ranks": tuple(ranks), "parameters": used, "retained_fisher": retained}


def diagnostic(seed=42, device="cpu"):
    seed = _integer(seed, "seed")
    if seed >= 2**32 or device != "cpu":
        raise ValueError("CPU diagnostic requires seed < 2**32 and device='cpu'")
    rng = np.random.default_rng(seed)
    gradients = rng.normal(size=(5, 3))
    fisher = observed_fisher(gradients)
    fair = difw_ratios([1., 2., 3.], 2.)
    sizes = np.array([8., 12., 16.])
    total = difw_ratios([1., 2., 3.], 2., sizes=sizes)
    allocation = dtfmw([[9., 1.], [8., 2.]], [(2, 2), (2, 2)], 12)
    return {"seed": seed, "device": device, "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {"fisher_mean_of_squares": bool(np.allclose(fisher, (gradients**2).mean(0))),
                       "fair_mean_ratio": bool(np.isclose(fair.mean(), 2.)),
                       "total_size_budget": bool(np.isclose(np.sum(sizes / total), np.sum(sizes) / 2)),
                       "heap_prefix": allocation["ranks"] == (1, 2),
                       "budget": allocation["parameters"] <= 12},
            "metrics": {"fisher_sum": float(fisher.sum()), "fair_mean_ratio": float(fair.mean()),
                        "retained_fisher": allocation["retained_fisher"],
                        "allocated_parameters": float(allocation["parameters"])}}
