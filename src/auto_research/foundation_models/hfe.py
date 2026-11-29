"""HFE Eqs.1-2 reliability estimators over evaluator-supplied counts.

CPU L1 mathematics only. No model calls, answer keys, judge, dataset loader,
training, active selection, or capability/Evolve evidence is provided.
Source: Google's November 24, 2026 HFE technical report, pp.6-8.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from numbers import Integral, Real
import random

REQUIRES_GPU_VALIDATION = False


def _integer(value, name: str, *, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, Integral) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}, not a boolean")
    return int(value)


def _configuration(n: int, k: int) -> tuple[int, int]:
    n, k = _integer(n, "n", minimum=1), _integer(k, "k", minimum=1)
    if k > n:
        raise ValueError("k cannot exceed observed rollout count n")
    return n, k


def _count(correct: int, n: int) -> int:
    correct = _integer(correct, "correct count")
    if correct > n:
        raise ValueError("correct count cannot exceed n")
    return correct


@dataclass(frozen=True)
class PromptMetrics:
    pass_at_1: float
    pass_at_k: float
    pass_all_k: float


def prompt_metrics(correct: int, *, n: int = 6, k: int = 4) -> PromptMetrics:
    """Eq.1: at least one versus all k correct, without replacement.

    For counts below k, comb(count,k) is zero. These estimators are not
    (c/n)**k and must not be read as independent future-call guarantees.
    """
    n, k = _configuration(n, k)
    correct = _count(correct, n)
    denominator = math.comb(n, k)
    return PromptMetrics(correct / n,
                         1.0 - math.comb(n - correct, k) / denominator,
                         math.comb(correct, k) / denominator)


def _family(correct_counts, n: int) -> tuple[int, ...]:
    try:
        values = tuple(correct_counts)
    except TypeError as exc:
        raise ValueError("a family must contain four correct counts") from exc
    if len(values) != 4:
        raise ValueError("a family must contain exactly four prompts")
    return tuple(_count(value, n) for value in values)


@dataclass(frozen=True)
class FamilyMetrics:
    pass_at_k: float
    pass_all_k: float
    pass_all_1: float
    reliability_gap: float


def family_metrics(correct_counts, *, n: int = 6, k: int = 4) -> FamilyMetrics:
    """Eq.2: one success anywhere versus all 4*k successes in a family.

    Prompt variants need not share the same reference answer. This module
    receives only already-graded counts and never selects a model response.
    """
    n, k = _configuration(n, k)
    values = _family(correct_counts, n)
    prompts = [prompt_metrics(c, n=n, k=k) for c in values]
    ceiling = 1.0 - math.prod(1.0 - p.pass_at_k for p in prompts)
    floor = math.prod(p.pass_all_k for p in prompts)
    return FamilyMetrics(ceiling, floor,
                         math.prod(p.pass_at_1 for p in prompts), ceiling - floor)


def _families(correct_counts, n: int) -> tuple[tuple[int, ...], ...]:
    try:
        values = tuple(_family(row, n) for row in correct_counts)
    except TypeError as exc:
        raise ValueError("counts must contain complete four-prompt families") from exc
    if not values:
        raise ValueError("at least one complete family is required")
    return values


def summarize_families(correct_counts, *, n: int = 6, k: int = 4) -> dict[str, float]:
    """Table3 macro means; every prompt/family is retained, including zeros."""
    n, k = _configuration(n, k)
    rows = _families(correct_counts, n)
    prompts = [prompt_metrics(c, n=n, k=k) for row in rows for c in row]
    families = [family_metrics(row, n=n, k=k) for row in rows]
    return {
        "pass_at_1": math.fsum(p.pass_at_1 for p in prompts) / len(prompts),
        "pass_at_k": math.fsum(p.pass_at_k for p in prompts) / len(prompts),
        "pass_all_k": math.fsum(p.pass_all_k for p in prompts) / len(prompts),
        "family_pass_at_k": math.fsum(f.pass_at_k for f in families) / len(families),
        "family_pass_all_k": math.fsum(f.pass_all_k for f in families) / len(families),
        "family_pass_all_1": math.fsum(f.pass_all_1 for f in families) / len(families),
        "family_reliability_gap": math.fsum(f.reliability_gap for f in families) / len(families),
    }


def _percentile(sorted_values: list[float], q: float) -> float:
    position = (len(sorted_values) - 1) * q
    low = math.floor(position)
    high = math.ceil(position)
    return sorted_values[low] + (sorted_values[high] - sorted_values[low]) * (position - low)


def family_cluster_intervals(correct_counts, *, seed: int, n: int = 6, k: int = 4,
                             resamples: int = 2000, confidence: float = .95) -> dict[str, tuple[float, float]]:
    """Whole-family percentile bootstrap, not Table4's special Wilson CI.

    Seed, resample count and linear percentile interpolation are explicit
    local settings, not published HFE hyperparameters. Saturated observations
    produce degenerate bootstrap intervals; this does not certify certainty.
    """
    n, k = _configuration(n, k)
    seed = _integer(seed, "seed")
    if seed >= 2**32:
        raise ValueError("seed must be a 32-bit nonnegative integer")
    resamples = _integer(resamples, "resamples", minimum=2)
    if isinstance(confidence, bool) or not isinstance(confidence, Real) or not 0 < confidence < 1:
        raise ValueError("confidence must be a finite real number strictly between zero and one")
    rows = _families(correct_counts, n)
    row_metrics = [summarize_families([row], n=n, k=k) for row in rows]
    rng = random.Random(seed)
    samples = {name: [] for name in row_metrics[0]}
    for _ in range(resamples):
        indices = [rng.randrange(len(rows)) for _ in rows]
        for name, values in samples.items():
            values.append(math.fsum(row_metrics[i][name] for i in indices) / len(rows))
    tail = (1.0 - float(confidence)) / 2
    return {name: (_percentile(sorted(values), tail), _percentile(sorted(values), 1 - tail))
            for name, values in samples.items()}


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only execution required")
    # Evaluator-only teaching controls, never observations from a model.
    counts = ((6, 6, 6, 6), (5, 6, 6, 6), (0, 0, 0, 0), (3, 3, 3, 3))
    metrics = summarize_families(counts)
    intervals = family_cluster_intervals(counts, seed=seed, resamples=64)
    one_flaky = family_metrics([5, 6, 6, 6])
    weak_variant = family_metrics([0, 6, 6, 6])
    checks = {
        "perfect_family_is_one": family_metrics([6] * 4).pass_all_k == 1.,
        "failed_family_is_zero": family_metrics([0] * 4).pass_at_k == 0.,
        "one_flaky_prompt_has_one_third_floor": math.isclose(one_flaky.pass_all_k, 1 / 3),
        "ceiling_can_hide_failed_variant": weak_variant.pass_at_k == 1. and weak_variant.pass_all_k == 0.,
        "without_replacement_not_power": prompt_metrics(5).pass_all_k != (5 / 6)**4,
        "too_few_correct_has_zero_floor": prompt_metrics(3).pass_all_k == 0.,
        "metric_ordering": (metrics["family_pass_all_k"] <= metrics["pass_all_k"]
                            <= metrics["pass_at_1"] <= metrics["pass_at_k"]
                            <= metrics["family_pass_at_k"]),
        "gap_is_ceiling_minus_floor": math.isclose(metrics["family_reliability_gap"],
                                                    metrics["family_pass_at_k"] - metrics["family_pass_all_k"]),
        "family_bootstrap_bounds_finite": all(0 <= lo <= hi <= 1 for lo, hi in intervals.values()),
        "counts_unchanged": counts == ((6, 6, 6, 6), (5, 6, 6, 6), (0, 0, 0, 0), (3, 3, 3, 3)),
    }
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks, "metrics": metrics}
