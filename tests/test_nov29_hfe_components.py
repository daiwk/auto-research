"""Independent combinatorial HFE checks, not evaluated-model results."""
import itertools
import math
import random

import pytest

from auto_research.foundation_models import hfe as h


@pytest.mark.parametrize("n", range(1, 9))
def test_prompt_estimates_match_exhaustive_without_replacement(n):
    for k in range(1, n + 1):
        subsets = list(itertools.combinations(range(n), k))
        for correct in range(n + 1):
            actual = h.prompt_metrics(correct, n=n, k=k)
            assert actual.pass_at_1 == pytest.approx(correct / n)
            assert actual.pass_at_k == pytest.approx(sum(any(i < correct for i in s) for s in subsets) / len(subsets))
            assert actual.pass_all_k == pytest.approx(sum(all(i < correct for i in s) for s in subsets) / len(subsets))


def test_family_joint_event_matches_exhaustive_four_prompt_sampling():
    counts = [1, 2, 2, 3]
    choices = list(itertools.combinations(range(3), 2))
    results = [tuple(all(i < c for i in chosen) for c, chosen in zip(counts, sample))
               for sample in itertools.product(choices, repeat=4)]
    successes = [tuple(any(i < c for i in chosen) for c, chosen in zip(counts, sample))
                 for sample in itertools.product(choices, repeat=4)]
    actual = h.family_metrics(counts, n=3, k=2)
    assert actual.pass_all_k == pytest.approx(sum(all(r) for r in results) / len(results))
    assert actual.pass_at_k == pytest.approx(sum(any(r) for r in successes) / len(successes))


def test_ceiling_is_anywhere_not_every_variant_and_floor_is_not_iid_power():
    actual = h.family_metrics([0, 6, 6, 6])
    assert actual.pass_at_k == 1. and actual.pass_all_k == 0.
    assert actual.reliability_gap == 1. and actual.pass_all_1 == 0.
    assert h.prompt_metrics(5).pass_all_k == pytest.approx(1 / 3)
    assert h.prompt_metrics(5).pass_all_k != pytest.approx((5 / 6)**4)
    assert h.family_metrics([3] * 4).pass_all_k == 0.


def test_summary_keeps_failed_families_and_macro_averages_after_products():
    rows = [[6] * 4, [0] * 4]
    result = h.summarize_families(rows)
    assert all(value == .5 for key, value in result.items() if key != "family_reliability_gap")
    assert result["family_reliability_gap"] == 0.
    # Averaging counts first invents one intermediate family and is different.
    assert result["family_pass_all_k"] != h.family_metrics([3] * 4).pass_all_k
    assert rows == [[6] * 4, [0] * 4]


def test_summary_ordering_and_prompt_family_permutation():
    rows = [[5, 4, 3, 2], [6, 5, 6, 6], [0, 1, 2, 3]]
    result = h.summarize_families(rows)
    assert result == h.summarize_families([list(reversed(row)) for row in reversed(rows)])
    assert result["family_pass_all_k"] <= result["pass_all_k"] <= result["pass_at_1"]
    assert result["pass_at_1"] <= result["pass_at_k"] <= result["family_pass_at_k"]


def test_bootstrap_resamples_whole_families_not_individual_prompts():
    # Every family is internally constant. A whole-family resample can only
    # yield mean scores 0, 1/2 or 1; prompt-wise resampling invents others.
    rows = [[6] * 4, [0] * 4]
    seed, resamples = 43, 13
    rng = random.Random(seed)
    samples = sorted(sum(rng.randrange(2) == 0 for _ in range(2)) / 2 for _ in range(resamples))
    def quantile(q):
        index = (len(samples) - 1) * q
        lo, hi = math.floor(index), math.ceil(index)
        return samples[lo] + (samples[hi] - samples[lo]) * (index - lo)
    expected = (quantile(.025), quantile(.975))
    actual = h.family_cluster_intervals(rows, seed=seed, resamples=resamples)
    assert actual["family_pass_all_k"] == pytest.approx(expected)
    assert actual["pass_at_1"] == actual["family_pass_all_k"]
    assert actual["family_reliability_gap"] == (0., 0.)
    assert actual == h.family_cluster_intervals(rows, seed=seed, resamples=resamples)


def test_saturated_bootstrap_not_a_wilson_claim():
    ci = h.family_cluster_intervals([[6] * 4], seed=42, resamples=2)
    assert ci["family_pass_at_k"] == (1., 1.)
    assert ci["family_pass_all_k"] == (1., 1.)


@pytest.mark.parametrize("correct", [-1, 7, True, False, 6., float("nan"), float("inf"), "6", None, 1 + 0j])
def test_invalid_correct_counts_rejected(correct):
    with pytest.raises(ValueError):
        h.prompt_metrics(correct)


@pytest.mark.parametrize("n,k", [(True, 1), (6., 4), (0, 1), (6, 0), (3, 4), (6, True), (6, 4.)])
def test_invalid_rollout_configuration_rejected(n, k):
    with pytest.raises(ValueError):
        h.prompt_metrics(0, n=n, k=k)


@pytest.mark.parametrize("rows", [[], [[]], [[6] * 3], [[6] * 5], [[True, 6, 6, 6]], [[6, 6., 6, 6]], [None], 6, None])
def test_incomplete_or_noninteger_families_rejected(rows):
    with pytest.raises(ValueError):
        h.summarize_families(rows)


@pytest.mark.parametrize("kwargs", [{"seed": True}, {"seed": -1}, {"seed": 2**32}, {"seed": 1.},
    {"seed": 42, "resamples": 1}, {"seed": 42, "resamples": True}, {"seed": 42, "resamples": 2.},
    {"seed": 42, "confidence": 0}, {"seed": 42, "confidence": 1}, {"seed": 42, "confidence": True},
    {"seed": 42, "confidence": float("nan")}, {"seed": 42, "confidence": float("inf")}])
def test_invalid_bootstrap_settings_rejected(kwargs):
    with pytest.raises(ValueError):
        h.family_cluster_intervals([[6] * 4], **kwargs)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostic_contract_without_model_or_gpu_claim(seed):
    result = h.diagnostic(seed)
    assert result["seed"] == seed and result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism" and result["diagnostic_only"] is True
    assert result["checks"] and all(type(v) is bool and v for v in result["checks"].values())
    assert all(math.isfinite(v) for v in result["metrics"].values())
    assert h.REQUIRES_GPU_VALIDATION is False


@pytest.mark.parametrize("seed,device", [(-1, "cpu"), (2**32, "cpu"), (True, "cpu"), (42., "cpu"), (42, "cuda"), (42, "mps")])
def test_diagnostic_rejects_other_devices_or_seeds(seed, device):
    with pytest.raises(ValueError):
        h.diagnostic(seed, device)
