import math

import numpy as np
import pytest

from auto_research.post_training.self_training_efficiency import (
    diagnostic,
    mixed_group_probability,
    split_half_frontier,
)


def test_half_a_is_only_for_binning_and_half_b_uses_a_ratio_of_means():
    correct = [[1] * 4 + [0] * 4 + [1] * 2 + [0] * 6,
               [0] * 4 + [1] * 4 + [1] * 4 + [0] * 4]
    costs = [[0] * 8 + [100] * 8, [5000] * 8 + [900] * 8]
    split = [[True] * 8 + [False] * 8] * 2
    result = split_half_frontier(correct, costs, split)
    assert set(result) == {4}
    row = result[4]
    assert row["problems"] == 2
    assert row["mean_half_b_variance"] == pytest.approx(.25)
    assert row["mean_half_b_tokens"] == 500
    assert row["variance_per_1000_tokens"] == pytest.approx(.5)
    assert row["variance_per_1000_tokens"] != pytest.approx(500 * ((12 / 56) / 100 + (16 / 56) / 900))


def test_joint_rollout_order_permutation_does_not_change_the_result():
    correct = np.array([[1, 0] * 8, [0, 1] * 8])
    lengths = np.arange(1, 33).reshape(2, 16)
    split = np.array([[True] * 8 + [False] * 8] * 2)
    permutation = np.random.default_rng(2026).permutation(16)
    assert split_half_frontier(correct, lengths, split) == split_half_frontier(
        correct[:, permutation], lengths[:, permutation], split[:, permutation],
    )


def test_homogeneous_b_groups_have_zero_variance_even_if_a_is_mixed():
    correct = [[1, 0] * 4 + [1] * 8, [1, 0] * 4 + [0] * 8]
    costs = [[100] * 16] * 2
    split = [[True] * 8 + [False] * 8] * 2
    assert split_half_frontier(correct, costs, split)[4]["variance_per_1000_tokens"] == 0


@pytest.mark.parametrize("p", [0, .25, .5, .75, 1])
def test_iid_mixed_group_probability_matches_direct_formula(p):
    assert mixed_group_probability(p) == pytest.approx(1 - p**8 - (1-p)**8)


def test_near_zero_probability_does_not_cancel_to_zero():
    assert mixed_group_probability(1e-30) == pytest.approx(8e-30, rel=1e-12, abs=0)


@pytest.mark.parametrize("p", [-.2, 1.2, math.nan])
def test_rejects_invalid_iid_probability(p):
    with pytest.raises(ValueError, match="pass probability"):
        mixed_group_probability(p)


@pytest.mark.parametrize("outcomes,costs,split", [
    ([[0] * 15], [[10] * 16], [[True] * 8 + [False] * 8]),
    ([[2] + [0] * 15], [[10] * 16], [[True] * 8 + [False] * 8]),
    ([[0] * 16], [[-1] + [10] * 15], [[True] * 8 + [False] * 8]),
    ([[0] * 16], [[10] * 16], [[True] * 9 + [False] * 7]),
    ([[0] * 16], [[10] * 8 + [0] * 8], [[True] * 8 + [False] * 8]),
])
def test_rejects_bad_counts_or_invalid_partitions(outcomes, costs, split):
    with pytest.raises(ValueError):
        split_half_frontier(outcomes, costs, split)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_controls(seed):
    result = diagnostic(seed, device="cpu")
    assert result["status"] == "passed"
    assert result["diagnostic_only"] and not result["formal_comparison"]
    assert all(result["checks"].values())


def test_rejects_cuda():
    with pytest.raises(ValueError, match="CPU"):
        diagnostic(42, device="cuda")
