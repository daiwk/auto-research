"""CPU scoring for the fixed-v1 split-half curriculum analysis of 2612.10086."""

from __future__ import annotations

import math

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False
_HALF_SIZE = 8


def mixed_group_probability(probability: float) -> float:
    """Probability of both outcomes in eight IID Bernoulli rollouts."""
    if not math.isfinite(probability) or not 0 <= probability <= 1:
        raise ValueError("pass probability must be finite and in [0, 1]")
    smaller = min(probability, 1 - probability)
    return -math.expm1(_HALF_SIZE * math.log1p(-smaller)) - smaller**_HALF_SIZE


def split_half_frontier(
    correct: ArrayLike, output_tokens: ArrayLike, in_half_a: ArrayLike,
) -> dict[int, dict[str, int | float]]:
    """Group by Half A's pass count and measure variance per 1,000 Half B tokens.

    Every row contains 16 recorded rollouts for one problem. Each Boolean
    partition assigns eight to A; its complement is B. In each observed bin,
    divide mean unbiased binary variance by mean output tokens. Selection of
    the split, problem bootstrap and evaluation protocol belong to the caller.
    """
    correct = np.asarray(correct)
    output_tokens = np.asarray(output_tokens)
    in_half_a = np.asarray(in_half_a)
    if (correct.ndim != 2 or not correct.shape[0] or correct.shape[1] != 2 * _HALF_SIZE
            or output_tokens.shape != correct.shape or in_half_a.shape != correct.shape):
        raise ValueError("expected aligned nonempty problem rows of 16 rollout records")
    if correct.dtype.kind not in "bui" or np.any((correct != 0) & (correct != 1)):
        raise ValueError("rollout outcomes must be binary")
    if output_tokens.dtype.kind not in "iu" or np.any(output_tokens < 0):
        raise ValueError("output token counts must be nonnegative integers")
    if in_half_a.dtype.kind != "b" or not np.all(in_half_a.sum(axis=1) == _HALF_SIZE):
        raise ValueError("each row needs an exact Boolean 8/8 split")

    passes_a = np.count_nonzero(correct & in_half_a, axis=1)
    passes_b = np.count_nonzero(correct & ~in_half_a, axis=1)
    unbiased_variance_b = passes_b * (_HALF_SIZE - passes_b) / (_HALF_SIZE * (_HALF_SIZE - 1))
    tokens_b = np.where(in_half_a, 0, output_tokens).sum(axis=1, dtype=np.float64) / _HALF_SIZE
    result = {}
    for count in np.unique(passes_a):
        member = passes_a == count
        mean_variance = float(unbiased_variance_b[member].mean())
        mean_tokens = float(tokens_b[member].mean())
        if mean_tokens == 0:
            raise ValueError("a populated bin must have positive mean Half B output length")
        result[int(count)] = {
            "problems": int(member.sum()),
            "mean_half_b_variance": mean_variance,
            "mean_half_b_tokens": mean_tokens,
            "variance_per_1000_tokens": 1000 * mean_variance / mean_tokens,
        }
    return result


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    """Apply the estimator to synthetic, disjoint partitions with a known ratio."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    rng = np.random.default_rng(seed)
    correct = np.zeros((4, 16), dtype=bool)
    lengths = np.full((4, 16), 400, dtype=int)
    half_a = np.zeros((4, 16), dtype=bool)
    for i, (pass_a, pass_b, tokens) in enumerate(((0, 8, 10), (4, 2, 100), (4, 4, 900), (8, 0, 50))):
        a, b = rng.permutation(16).reshape(2, 8)
        half_a[i, a] = True
        correct[i, a[:pass_a]] = True
        correct[i, b[:pass_b]] = True
        lengths[i, b] = tokens
    frontier = split_half_frontier(correct, lengths, half_a)
    score = frontier[4]["variance_per_1000_tokens"]
    expected = 1000 * ((12 + 16) / (2 * 56)) / 500
    checks = {
        "disjoint_split_bins": [frontier[k]["problems"] for k in (0, 4, 8)] == [1, 2, 1],
        "variance_and_token_means_before_division": math.isclose(score, expected),
        "constant_rewards_have_zero_variance": all(frontier[k]["mean_half_b_variance"] == 0
                                                   for k in (0, 8)),
        "iid_mixed_group_anchor": mixed_group_probability(.5) == 127 / 128,
    }
    return {
        "seed": seed, "device": device, "evaluation_tier": "l1_mechanism",
        "status": "passed" if all(checks.values()) else "failed",
        "diagnostic_only": True, "formal_comparison": False, "promotion_eligible": False,
        "checks": checks,
        "metrics": {"mixed_bin_variance_per_1000_tokens": score, "mixed_bin_problem_count": 2,
                    "iid_mixed_group_probability_p50": mixed_group_probability(.5)},
    }
