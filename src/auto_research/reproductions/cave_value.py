"""CaVE label normalization, item-conditioned expert mixture, and score modes."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike


REQUIRES_GPU_VALIDATION = False


def normalize_labels(labels: ArrayLike, ceilings: ArrayLike) -> np.ndarray:
    """Section 3.2: concave log1p normalization with per-type label ceilings."""
    y = np.asarray(labels, dtype=np.float64)
    maximum = np.asarray(ceilings, dtype=np.float64)
    if (not y.size or maximum.shape != y.shape or not np.isfinite(y).all()
        or not np.isfinite(maximum).all() or np.any(maximum <= 0) or np.any(y < 0) or np.any(y > maximum)):
        raise ValueError("nonempty labels and corresponding finite positive ceilings required")
    return np.log1p(y) / np.log1p(maximum)


def item_conditioned_mixture(experts: ArrayLike, gate_logits: ArrayLike) -> np.ndarray:
    """Section 3.3: softmax weights indexed by candidate, then mixture of shared experts."""
    h = np.asarray(experts, dtype=np.float64)
    logits = np.asarray(gate_logits, dtype=np.float64)
    if (h.ndim != 3 or not all(h.shape) or logits.shape != h.shape[:2]
        or not np.isfinite(h).all() or not np.isfinite(logits).all()):
        raise ValueError("finite candidate × expert × features and candidate × expert logits required")
    with np.errstate(over="ignore"):
        exp = np.exp(logits - logits.max(axis=1, keepdims=True))
    weights = exp / exp.sum(axis=1, keepdims=True)
    mixed = np.sum(h * weights[..., None], axis=1)
    if not np.isfinite(mixed).all():
        raise ValueError("mixed features overflow")
    return mixed


def scoring_modes(
    probabilities: ArrayLike, incremental_values: ArrayLike, learned_utilities: ArrayLike,
) -> dict[str, np.ndarray]:
    """CaVE-M retargets with p*V; deployed CaVE-V sorts on the supplied utility head."""
    p, v, u = (np.asarray(x, dtype=np.float64) for x in (probabilities, incremental_values, learned_utilities))
    if (p.ndim != 1 or not p.size or p.shape != v.shape or p.shape != u.shape
        or any(not np.isfinite(x).all() for x in (p, v, u))
        or np.any((p < 0) | (p > 1))):
        raise ValueError("compatible finite probabilities, value estimates and utility head scores required")
    return {"cave_m": p*v, "cave_v": u}


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CaVE mechanism diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    labels = np.array([0., 1., 4., 9.])
    normalized = normalize_labels(labels, np.full_like(labels, 9.))
    h = np.tile(np.array([[[1., 0.], [0., 1.]]]), (2, 1, 1))
    delta = rng.uniform(4., 8.)
    mixed = item_conditioned_mixture(h, [[delta, 0.], [0., delta]])
    scores = scoring_modes([.8, .4], [1., 4.], [.7, .3])
    retargeted = scoring_modes([.8, .4], [4., 1.], [.7, .3])
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "log_compression_boundaries": bool(normalized[0] == 0 and normalized[-1] == 1
                and normalized[1] > 1/9 and np.all(np.diff(normalized) > 0)),
            "candidate_specific_gates": bool(mixed[0, 0] > mixed[1, 0] and np.allclose(mixed.sum(axis=1), 1.)),
            "inference_modes": bool(np.argmax(scores["cave_m"]) == 1 and np.argmax(scores["cave_v"]) == 0
                and np.argmax(retargeted["cave_m"]) == 0
                and np.array_equal(scores["cave_v"], retargeted["cave_v"])),
        },
        "metrics": {"normalized_label_one": float(normalized[1]),
                    "retargeted_value_top_score": float(retargeted["cave_m"].max())},
    }
