"""SEARS v1 prototype/root routing and ARS on external feature/LoRA inputs.

No instruction encoder, VLM, projector training or continual-learning score.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _array(value, name, ndim=2):
    raw = np.asarray(value)
    if raw.ndim != ndim or not raw.size or raw.dtype.kind not in "iuf":
        raise ValueError(f"{name} must be a nonempty real {ndim}-D array")
    out = raw.astype(np.float64, copy=True)
    if not np.isfinite(out).all():
        raise ValueError(f"{name} must be finite")
    return out


def _positive(value, name):
    if isinstance(value, (bool, np.bool_)) or not isinstance(value, (int, float, np.integer, np.floating)):
        raise ValueError(f"{name} must be positive and finite")
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be positive and finite")
    return value


def prototype(features):
    """Eq.3: normalize the mean, not each feature before averaging."""
    mean = _array(features, "features").mean(axis=0)
    norm = np.linalg.norm(mean)
    if not np.isfinite(norm) or norm == 0:
        raise ValueError("instruction feature mean must be finite and nonzero")
    return mean / norm


def _bank(prototypes, assignments):
    p = _array(prototypes, "prototypes")
    roots = tuple(assignments)
    if len(roots) != len(p) or any(type(r) is not int or r < 1 for r in roots):
        raise ValueError("one positive integer root identifier per prototype required")
    if not np.allclose(np.linalg.norm(p, axis=1), 1., atol=1e-10, rtol=0):
        raise ValueError("stored prototypes must be unit vectors")
    return p, roots


def allocate(scan_prototype, stored_prototypes, assignments, *, threshold=.95):
    """Eqs.4-5; ties use earliest identity, equality reuses its root."""
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not -1 <= threshold <= 1:
        raise ValueError("threshold must be finite in [-1,1]")
    q = _array(scan_prototype, "scan_prototype", 1)
    if not np.isclose(np.linalg.norm(q), 1., atol=1e-10, rtol=0):
        raise ValueError("scan prototype must be unit length")
    roots = tuple(assignments)
    if not roots:
        if np.asarray(stored_prototypes).size:
            raise ValueError("empty assignments require empty prototype bank")
        return 1
    p, roots = _bank(stored_prototypes, roots)
    if p.shape[1] != q.size or any(r > len(roots) for r in roots):
        raise ValueError("incompatible feature width or nonhistorical root")
    scores = p @ q
    closest = int(np.argmax(scores))
    return roots[closest] if scores[closest] >= threshold else len(roots) + 1


def root_probabilities(query_feature, stored_prototypes, assignments, *, temperature=.05):
    """Eqs.21-22: softmax over identities, then sum into shared roots."""
    p, assignments = _bank(stored_prototypes, assignments)
    q = _array(query_feature, "query_feature", 1)
    norm = np.linalg.norm(q)
    if q.size != p.shape[1] or not np.isfinite(norm) or norm == 0:
        raise ValueError("nonzero query with matching feature width required")
    q /= norm
    with np.errstate(over="ignore", invalid="ignore"):
        logits = p @ q / _positive(temperature, "temperature")
    if not np.isfinite(logits).all():
        raise ValueError("routing logits overflow")
    identity = np.exp(logits - logits.max())
    identity /= identity.sum()
    roots = tuple(sorted(set(assignments)))
    probabilities = np.array([sum(identity[i] for i, root in enumerate(assignments) if root == r) for r in roots])
    return roots, probabilities, identity


def mix_outputs(weights, outputs):
    """Eqs.23-24: mix effective operators or already-evaluated projectors.

    This is not projector parameter interpolation for nonlinear projectors.
    """
    weights = _array(weights, "weights", 1)
    values = [_array(x, "output") for x in outputs]
    if len(weights) != len(values) or any(v.shape != values[0].shape for v in values):
        raise ValueError("one equally shaped output per weight required")
    if (weights < 0).any() or not np.isclose(weights.sum(), 1., atol=1e-12, rtol=0):
        raise ValueError("mixture weights must be a probability simplex")
    return np.sum(np.array(values) * weights[:, None, None], axis=0)


def effective_lora(a, b, *, scale=1.):
    a, b = _array(a, "A"), _array(b, "B")
    if a.shape[0] != b.shape[1]:
        raise ValueError("LoRA inner ranks do not match")
    result = _positive(scale, "scale") * (b @ a)
    if not np.isfinite(result).all():
        raise ValueError("effective LoRA overflow")
    return result


@dataclass(frozen=True)
class Synthesis:
    target: np.ndarray
    restored: np.ndarray
    a: np.ndarray
    b: np.ndarray
    amplitude_share: np.ndarray
    confidence: np.ndarray
    coefficient: np.ndarray
    truncation_error: float


def _restore(target, rank, scale):
    if type(rank) is not int or rank < 1:
        raise ValueError("rank must be a positive integer")
    scale = _positive(scale, "scale")
    u, singular, vh = np.linalg.svd(target, full_matrices=False)
    retained = min(rank, len(singular))
    # Equal sqrt split preserves the requested execution scale.
    a = np.zeros((rank, target.shape[1]))
    b = np.zeros((target.shape[0], rank))
    factor = np.sqrt(singular[:retained] / scale)
    a[:retained] = factor[:, None] * vh[:retained]
    b[:, :retained] = u[:, :retained] * factor
    return a, b, scale * b @ a, float(np.linalg.norm(singular[retained:]))


def synthesize(old_weights, new_weights, *, ranks, scales=None, epsilon=1e-12):
    """Eqs.9-19; calibration gives equal weight to each positive-median module.

    When U+ is empty, keep old effective operators. With some eligible
    modules, a zero-median module has tau²=0 and still uses the epsilon floor.
    Caller retains the newly trained projector directly, not an ARS blend.
    """
    old = [_array(w, "old weight") for w in old_weights]
    new = [_array(w, "new weight") for w in new_weights]
    ranks = tuple(ranks)
    scales = (1.,) * len(old) if scales is None else tuple(scales)
    eps = _positive(epsilon, "epsilon")
    if not old or len(old) != len(new) or len(old) != len(ranks) or len(old) != len(scales):
        raise ValueError("matching nonempty old/new/rank/scale module lists required")
    if any(o.shape != n.shape for o, n in zip(old, new)):
        raise ValueError("old and new module shapes must match")
    changes, medians, ratios = [], [], []
    for o, n in zip(old, new):
        with np.errstate(over="ignore", invalid="ignore"):
            z = (n - o)**2
        if not np.isfinite(z).all():
            raise ValueError("squared displacement overflow")
        m = float(np.partition(z.ravel(), (z.size - 1) // 2)[(z.size - 1) // 2])
        mean = float(z.mean())
        changes.append(z)
        medians.append(m)
        if m > 0 and mean > 0:
            ratios.append(m / mean)
    kappa = float(np.median(ratios)) if ratios else None
    results = []
    for o, n, z, median, rank, scale in zip(old, new, changes, medians, ranks, scales):
        with np.errstate(over="ignore", invalid="ignore"):
            io, inn = (np.abs(o) + eps)**2, (np.abs(n) + eps)**2
            amp = inn / (io + inn + eps)
        if not np.isfinite(amp).all():
            raise ValueError("amplitude importance overflow")
        confidence = np.zeros_like(o) if kappa is None else z / (z + max(median / kappa, eps) + eps)
        coefficient = confidence * amp
        target = o + coefficient * (n - o)
        a, b, restored, residual = _restore(target, rank, scale)
        # Old weights are assumed to satisfy the supplied rank. If U+ is
        # empty the exact operator is retained, not silently rank-truncated.
        if kappa is None:
            if residual > 1e-10 * max(1., np.linalg.norm(o)):
                raise ValueError("stored weights violate prescribed LoRA rank")
            restored = o.copy()
            residual = 0.
        results.append(Synthesis(target, restored, a, b, amp, confidence, coefficient, residual))
    return tuple(results), kappa


def synthesize_lora(old_pairs, new_pairs, *, scales, epsilon=1e-12):
    """Factor-input wrapper; empty U+ retains the original stored factors.

    Each pair is (A,B), including the per-module execution scale. The newly
    acquired pair must have the same prescribed rank and matrix dimensions.
    """
    old_pairs, new_pairs, scales = tuple(old_pairs), tuple(new_pairs), tuple(scales)
    if not old_pairs or len(old_pairs) != len(new_pairs) or len(old_pairs) != len(scales):
        raise ValueError("matching nonempty old/new factor pairs and scales required")
    old, new, ranks, factors = [], [], [], []
    for old_pair, new_pair, scale in zip(old_pairs, new_pairs, scales):
        if len(old_pair) != 2 or len(new_pair) != 2:
            raise ValueError("factor pairs must contain A and B")
        oa, ob = [_array(v, "stored factor") for v in old_pair]
        na, nb = [_array(v, "acquired factor") for v in new_pair]
        if oa.shape != na.shape or ob.shape != nb.shape:
            raise ValueError("stored and acquired factor shapes must match")
        old.append(effective_lora(oa, ob, scale=scale))
        new.append(effective_lora(na, nb, scale=scale))
        ranks.append(oa.shape[0])
        factors.append((oa, ob))
    results, kappa = synthesize(old, new, ranks=ranks, scales=scales, epsilon=epsilon)
    if kappa is None:
        results = tuple(Synthesis(r.target, r.restored, a, b, r.amplitude_share,
                                 r.confidence, r.coefficient, 0.)
                        for r, (a, b) in zip(results, factors))
    return results, kappa


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only execution required")
    rng = np.random.default_rng(seed)
    old_a, old_b = rng.normal(size=(2, 5)), rng.normal(size=(4, 2))
    new_a, new_b = rng.normal(size=(2, 5)), rng.normal(size=(4, 2))
    old, new = effective_lora(old_a, old_b, scale=.5), effective_lora(new_a, new_b, scale=.5)
    (result,), kappa = synthesize([old], [new], ranks=[2], scales=[.5])
    change = np.linalg.norm(result.coefficient * (new - old))
    amplitude = np.linalg.norm(result.amplitude_share * (new - old))
    reconstructed = effective_lora(result.a, result.b, scale=.5)
    prototypes = np.array([[1., 0], [1., 0], [0, 1.]])
    roots, weights, identities = root_probabilities([1, 0], prototypes, [1, 1, 3])
    old_copy, new_copy = old.copy(), new.copy()
    (unchanged,), empty_kappa = synthesize([old], [old], ranks=[2], scales=[.5])
    identity_mix = sum(identities[i] * [old, old, new][i] for i in range(3))
    root_mix = mix_outputs(weights, [old, new])
    checks = {"threshold_equality_reuses": allocate([1., 0], [[1., 0]], [1], threshold=1.) == 1,
              "separate_task_prototype_shared_root": roots == (1, 3) and weights[0] == identities[:2].sum(),
              "root_aggregation_preserves_operator": np.allclose(root_mix, identity_mix),
              "confidence_contracts_amplitude_proposal": change <= amplitude + 1e-12,
              "fixed_rank_scale_recovered": np.allclose(reconstructed, result.restored),
              "svd_tail_error": math.isclose(np.linalg.norm(result.target - result.restored), result.truncation_error, abs_tol=1e-12),
              "empty_positive_set_keeps_old": empty_kappa is None and np.array_equal(unchanged.restored, old),
              "input_operators_unchanged": np.array_equal(old, old_copy) and np.array_equal(new, new_copy),
              "probability_mass_preserved": math.isclose(weights.sum(), 1.),
              "coefficient_in_unit_interval": bool(((result.coefficient >= 0) & (result.coefficient <= 1)).all())}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {k: bool(v) for k, v in checks.items()},
            "metrics": {"kappa": kappa, "truncation_error": result.truncation_error,
                        "retained_update_norm": float(change), "amplitude_update_norm": float(amplitude),
                        "root_operator_error": float(np.max(np.abs(root_mix - identity_mix)))}}
