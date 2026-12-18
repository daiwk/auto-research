"""RLEF engagement-weighted retrieval ranking reward and fixed calibration."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def dr_dcg(ranked: ArrayLike, target_ids: ArrayLike, weights: ArrayLike) -> float:
    """Section 5: rank all frozen-index candidates other than the seed."""
    ranked, target_ids = np.asarray(ranked), np.asarray(target_ids)
    weights = np.asarray(weights, dtype=np.float64)
    if (
        ranked.ndim != 1
        or not ranked.size
        or target_ids.ndim != 1
        or not target_ids.size
        or not np.issubdtype(ranked.dtype, np.integer)
        or not np.issubdtype(target_ids.dtype, np.integer)
        or len(set(ranked)) != ranked.size
        or len(set(target_ids)) != target_ids.size
        or not set(target_ids) <= set(ranked)
        or weights.shape != target_ids.shape
        or not np.isfinite(weights).all()
        or np.any(weights < 0)
        or not np.isclose(weights.sum(), 1.0)
    ):
        raise ValueError("complete distinct ranking and normalized target gains required")
    positions = {item: k + 1 for k, item in enumerate(ranked)}
    return float(
        sum(w / np.log2(positions[t] + 1) for t, w in zip(target_ids, weights, strict=True))
    )


def calibrated_reward(
    score: float,
    *,
    repeated_trigram_fraction: float,
    words: int,
    bullets: int,
    mean: float = 0.0682,
    std: float = 0.012,
) -> float:
    """Fixed reference z-score, output penalties, and extra-bullet penalty."""
    if (
        not np.isfinite([score, repeated_trigram_fraction, mean, std]).all()
        or not 0 <= score <= 1
        or not 0 <= repeated_trigram_fraction <= 1
        or std < 0
        or type(words) is not int
        or words < 0
        or type(bullets) is not int
        or bullets < 0
    ):
        raise ValueError("invalid score, calibration or format features")
    normalized = np.clip((score - mean) / max(std, 1e-3), -10.0, 10.0)
    penalty = 0.5 * repeated_trigram_fraction + 0.15 * max(0, words - 80) / 80
    penalty += float(bullets != 3) + 1.5 * max(0, bullets - 3)
    return float(normalized - penalty)


def group_advantage(rewards: ArrayLike) -> np.ndarray:
    r = np.asarray(rewards, dtype=np.float64)
    if r.ndim != 1 or not r.size or not np.isfinite(r).all():
        raise ValueError("nonempty finite reward group required")
    return r - r.mean()


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("RLEF reward diagnostic is CPU-only")
    weight = 0.7 + 0.01 * (seed % 3)
    top = dr_dcg([1, 2, 3, 4], [1, 3], [weight, 1 - weight])
    lower = dr_dcg([2, 4, 1, 3], [1, 3], [weight, 1 - weight])
    ok = calibrated_reward(0.0682, repeated_trigram_fraction=0.0, words=80, bullets=3)
    bad = calibrated_reward(0.0682, repeated_trigram_fraction=0.5, words=160, bullets=4)
    advant = group_advantage([0.0, 2.0, 4.0])
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "hard_negatives_displace": top > lower,
            "fixed_format_penalty": bool(np.isclose(ok - bad, 0.25 + 0.15 + 1.0 + 1.5)),
            "center_without_variance_scaling": bool(np.array_equal(advant, [-2.0, 0.0, 2.0])),
        },
        "metrics": {"rank_reward_gap": top - lower, "format_penalty": ok - bad},
    }
