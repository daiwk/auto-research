"""RankCert (2612.04061v1), CPU statistical component, Eqs.2--8.

Implements CP audit bounds, Hoeffding/Bonferroni intervals and fixed predictable
bets permitted by Eq.8, not the paper's truncated-Kelly experiment variant.
Caller assertions describe assumptions; they do not verify audit completeness,
contamination bounds, independent tasks or valid conditional cluster means.
No model, semantic adjudicator, task acquisition or Evolve operator is supplied.
"""
from __future__ import annotations

import math

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _level(value):
    if not np.isscalar(value) or not math.isfinite(value) or not 0 < value < 1:
        raise ValueError("level must be finite and in (0,1)")
    return float(value)


def _matrix(values):
    result = np.array(values, dtype=float, copy=True)
    if result.ndim != 2 or not all(result.shape) or not np.isfinite(result).all():
        raise ValueError("nonempty finite agents-by-tasks matrix required")
    return result


def _cells(value, shape):
    array = np.array(value, dtype=float, copy=True)
    if array.ndim == 1 and array.size == shape[0]:
        array = array[:, None]
    try:
        array = np.broadcast_to(array, shape).copy()
    except ValueError as error:
        raise ValueError("expected scalar, per-agent or broadcastable cell budget") from error
    if not np.isfinite(array).all() or np.any(array < 0) or np.any(array > 1):
        raise ValueError("budgets must be finite probabilities in [0,1]")
    return array


def clopper_pearson(false_positives, audited_passes, *, delta=.05):
    """Eq.2: two-sided CP interval for ONE pre-specified audit stratum.

    For joint audit coverage, allocate delta across strata before this call.
    Detected-FP upper bounds cover true FP only under A1; CP does not prove A1.
    """
    from scipy.stats import beta

    delta = _level(delta)
    if (type(false_positives) is not int or type(audited_passes) is not int
            or audited_passes < 1 or not 0 <= false_positives <= audited_passes):
        raise ValueError("integer audit count 0 <= k <= N and N >= 1 required")
    k, n = false_positives, audited_passes
    lower = 0. if k == 0 else float(beta.ppf(delta / 2, k, n - k + 1))
    upper = 1. if k == n else float(beta.ppf(1 - delta / 2, k + 1, n - k))
    return lower, upper


def clean_envelopes(outcomes, fp_lower, fp_upper, *, contamination=0., failure_credit=0.):
    """Eqs.3--4; do NOT clip negative floor contributions before averaging.

    A 1-D budget is per-agent. Per-task budgets use shape (1,n). The caller must
    freeze audit/contamination budgets before certification and establish their
    conditional validity externally; this routine does not estimate budgets.
    Failure credit is an A3 upper bound on P(correct | observed failure).
    """
    y = _matrix(outcomes)
    if not np.isin(y, [0, 1]).all():
        raise ValueError("binary official outcomes required, not correctness labels")
    low, high, debit, credit = [
        _cells(v, y.shape) for v in (fp_lower, fp_upper, contamination, failure_credit)
    ]
    if np.any(low > high):
        raise ValueError("FP lower bound exceeds upper bound")
    return y * (1 - high) - debit, y * (1 - low) + credit * (1 - y)


def cluster_means(values, cluster_ids, *, prespecified=False):
    """Appendix A: one equally weighted mean per pre-specified cluster.

    Cluster IDs are processed in ascending fixed-ID order, not score order.
    Arbitrary within-cluster dependence is allowed only if the caller's across-
    cluster conditional mean bounds hold. Unequal cluster sizes do not by
    themselves preserve an instance-weighted target population.
    """
    data = _matrix(values)
    ids = np.asarray(cluster_ids)
    if (prespecified is not True or ids.shape != (data.shape[1],)
            or ids.dtype.kind not in "iu" or np.any(ids < 0)):
        raise ValueError("pre-specified nonnegative integer cluster IDs required")
    return np.column_stack([data[:, ids == key].mean(axis=1) for key in np.unique(ids)])


def simultaneous_intervals(floors, ceilings, *, alpha=.05, floor_lower=-1., floor_upper=1.):
    """Eq.6, source-permitted Hoeffding variant with delta=alpha/(2M).

    Frozen deterministic ranges must contain every contribution, not just the
    observations. Audit/contamination miscoverage is additional to alpha.
    This arithmetic function does not independently establish A1--A4.
    """
    f, g = _matrix(floors), _matrix(ceilings)
    alpha = _level(alpha)
    if f.shape != g.shape or np.any(f > g) or np.any(g < 0) or np.any(g > 1):
        raise ValueError("compatible floor <= ceiling matrices, ceiling in [0,1], required")
    m, n = f.shape
    a = np.broadcast_to(np.asarray(floor_lower, float), (m,))
    b = np.broadcast_to(np.asarray(floor_upper, float), (m,))
    if (not np.isfinite(a).all() or not np.isfinite(b).all() or np.any(a >= b)
            or np.any(f < a[:, None]) or np.any(f > b[:, None])):
        raise ValueError("frozen nonzero ranges must contain floor observations")
    radius = math.sqrt(math.log(2 * m / alpha) / (2 * n))
    lower = np.maximum(0, f.mean(axis=1) - (b - a) * radius)
    upper = np.minimum(1, g.mean(axis=1) + radius)
    return np.column_stack((lower, upper))


def certified_order(intervals, *, top_k=1):
    """Eq.7; strict nonoverlap only. Overlap and equal endpoints abstain."""
    bounds = _matrix(intervals)
    m = bounds.shape[0]
    if (bounds.shape[1] != 2 or np.any(bounds < 0) or np.any(bounds > 1)
            or np.any(bounds[:, 0] > bounds[:, 1])
            or type(top_k) is not int or not 1 <= top_k <= m):
        raise ValueError("valid [0,1] intervals and 1 <= top_k <= agents required")
    edges = bounds[:, 0, None] > bounds[None, :, 1]
    rank_min = 1 + edges.sum(axis=0)
    rank_max = m - edges.sum(axis=1)
    return {"dominance": edges, "rank_min": rank_min, "rank_max": rank_max,
            "top_k_in": rank_max <= top_k, "top_k_out": rank_min > top_k}


def betting_log_evalue(values, *, threshold, lower, upper, gamma=.5, direction="above"):
    """Eq.8 with ONE fixed, hence predictable, positive-fraction bet.

    For above: lambda=gamma/(threshold-lower). For reflected no-go:
    lambda=gamma/(upper-threshold), increment=threshold-value. Fixed bets are
    allowed by the theorem but are NOT the experimental truncated-Kelly rule.
    The caller must establish the appropriate conditional mean bound in a
    pre-specified, score-independent order after freezing all bias budgets.
    Log-space prevents overflow and is consumed directly by e_bh.
    """
    x = np.asarray(values, float)
    if (x.ndim != 1 or not x.size or not np.isfinite(x).all()
            or not all(math.isfinite(v) for v in (lower, upper, threshold))
            or not lower < threshold < upper or np.any(x < lower) or np.any(x > upper)
            or direction not in ("above", "below")):
        raise ValueError("bounded vector and interior threshold/direction required")
    gamma = _level(gamma)
    distance = threshold - lower if direction == "above" else upper - threshold
    increment = x - threshold if direction == "above" else threshold - x
    return float(np.log1p((gamma / distance) * increment).sum())


def e_bh(log_evalues, *, alpha=.1):
    """Largest k with E_(k) >= M/(alpha*k); arbitrary BETWEEN-agent dependence."""
    alpha = _level(alpha)
    logs = np.asarray(log_evalues, float)
    if (logs.ndim != 1 or not logs.size or np.isnan(logs).any()
            or np.isposinf(logs).any()):
        raise ValueError("finite log e-values or -inf (zero capital) required")
    order = np.argsort(-logs, kind="stable")
    cutoffs = math.log(logs.size / alpha) - np.log(np.arange(1, logs.size + 1))
    passing = np.flatnonzero(logs[order] >= cutoffs)
    k = 0 if not passing.size else int(passing[-1]) + 1
    return tuple(sorted(int(i) for i in order[:k]))


def certify(outcomes, fp_lower, fp_upper, *, contamination=0., failure_credit=0.,
            alpha_rank=.05, alpha_gate=.1, threshold=.5, gamma=.5, top_k=1,
            a1_upper_valid=False, ceiling_valid=False, sequential_mean_valid=False,
            cluster_ids=None, clusters_prespecified=False):
    """Bounded Algorithm1 component; assumptions fail closed by default.

    The three flags are CALLER ASSERTIONS, not empirical validation. Without A1
    use a vacuous zero floor and disable admission. Without A3 use ceiling one
    and disable no-go. Without A4 return no gate decisions. For rank Hoeffding
    intervals, the same independent/conditional-mean unit condition is required;
    otherwise return [0,1]. No assumption is inferred from data or diagnostics.
    """
    if any(type(flag) is not bool for flag in (a1_upper_valid, ceiling_valid, sequential_mean_valid)):
        raise ValueError("assumption declarations must be explicit booleans")
    threshold = _level(threshold)
    _level(alpha_gate)
    f, g = clean_envelopes(outcomes, fp_lower, fp_upper,
                           contamination=contamination, failure_credit=failure_credit)
    debit = _cells(contamination, f.shape)
    a = -debit.max(axis=1)
    if not a1_upper_valid:
        f = np.zeros_like(f)
        a = np.zeros(f.shape[0])
    if not ceiling_valid:
        g = np.ones_like(g)
    if cluster_ids is not None:
        f = cluster_means(f, cluster_ids, prespecified=clusters_prespecified)
        g = cluster_means(g, cluster_ids, prespecified=clusters_prespecified)
    bounds = simultaneous_intervals(f, g, alpha=alpha_rank, floor_lower=a)
    if not sequential_mean_valid:
        bounds[:] = (0., 1.)
    elif not a1_upper_valid:
        bounds[:, 0] = 0.
    if not ceiling_valid:
        bounds[:, 1] = 1.
    order = certified_order(bounds, top_k=top_k)
    admit_logs = np.zeros(f.shape[0])
    reject_logs = np.zeros(f.shape[0])
    if sequential_mean_valid:
        for i in range(f.shape[0]):
            if a1_upper_valid:
                admit_logs[i] = betting_log_evalue(f[i], threshold=threshold, lower=a[i],
                                                  upper=1., gamma=gamma)
            if ceiling_valid:
                reject_logs[i] = betting_log_evalue(g[i], threshold=threshold, lower=0.,
                                                   upper=1., gamma=gamma, direction="below")
    return {"intervals": bounds, **order,
            "admit": e_bh(admit_logs, alpha=alpha_gate),
            "no_go": e_bh(reject_logs, alpha=alpha_gate),
            "log_e_admit": admit_logs, "log_e_no_go": reject_logs,
            "admit_enabled": a1_upper_valid and sequential_mean_valid,
            "no_go_enabled": ceiling_valid and sequential_mean_valid,
            "betting_units": f.shape[1]}


def diagnostic(seed=42, device="cpu"):
    """L1 synthetic arithmetic checks, not real-agent or clean-FDR measurements."""
    if device != "cpu" or type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError("CPU device and uint32 integer seed required")
    rng = np.random.default_rng(seed)
    y = (rng.random((3, 2048)) < np.array([.9, .55, .1])[:, None]).astype(int)
    audits = [clopper_pearson(k, 100, delta=.05 / 3) for k in (5, 20, 0)]
    low, high = np.array(audits).T
    common = dict(contamination=.02, threshold=.5, a1_upper_valid=True,
                  ceiling_valid=True, sequential_mean_valid=True)
    full = certify(y, low, high, **common)
    no_a1 = certify(y, low, high, **{**common, "a1_upper_valid": False})
    f, g = clean_envelopes(y, low, high, contamination=.02)
    lower = np.maximum(0, f.mean(1) - 1.02 * math.sqrt(math.log(120) / 4096))
    cluster = cluster_means(y, np.repeat(np.arange(32), 64), prespecified=True)
    checks = {
        "cp_contains_observed_rate": all(lo <= k / 100 <= hi for (lo, hi), k in zip(audits, (5, 20, 0))),
        "floor_not_clipped": bool(np.any(f < 0)),
        "envelope_order": bool(np.all(f <= g)),
        "hoeffding_bonferroni_formula": bool(np.allclose(full["intervals"][:, 0], lower)),
        "strict_order_certifies_extremes": bool(full["dominance"][0, 2]),
        "a1_missing_disables_admission": not no_a1["admit_enabled"] and not no_a1["admit"],
        "no_go_does_not_need_a1": full["no_go"] == no_a1["no_go"] and bool(no_a1["no_go"]),
        "ebh_known_cutoff": e_bh(np.log([30., 25., 1.]), alpha=.1) == (0, 1),
        "prespecified_cluster_means": cluster.shape == (3, 32),
        "finite_log_capital": bool(np.isfinite(full["log_e_admit"]).all() and np.isfinite(full["log_e_no_go"]).all()),
    }
    return {"seed": seed, "device": device, "component": "rankcert",
            "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "formal_comparison": False, "promotion_eligible": False,
            "evolve_integrated": False,
            "requires_gpu_validation": False, "checks": checks,
            "metrics": {"audit_mean_width": float(np.diff(np.array(audits), axis=1).mean()),
                        "certified_edges": int(full["dominance"].sum()),
                        "mean_rank_set_width": float((full["rank_max"] - full["rank_min"] + 1).mean()),
                        "admit_count": len(full["admit"]), "no_go_count": len(full["no_go"]),
                        "max_log_admit_capital": float(full["log_e_admit"].max())}}
