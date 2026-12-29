"""Check SGBC objectives and optimizer against hand-computed finite games."""

import json

import numpy as np
import pytest

from auto_research.reproductions.sgbc import diagnostic, optimistic_equilibrium, trajectory_payoffs


def test_welfare_cap_after_horizon_and_corrected_residual_norm():
    w, c = trajectory_payoffs(
        allocated=[[1, 1], [1, 0]],
        ctr=[[0.5, 1], [1, 1]],
        value=[[4, 3], [4, 20]],
        base_price=[[10, 20], [10, 30]],
        action=[[0.1, -0.1], [0.2, 0.1]],
        drift=[[5, 2], [3, 0]],
        multiplier=[[2, 1], [1, 1]],
        caps=[5, 10],
        capacity=0.2,
        penalty=0.5,
    )
    # Per-tick corrections (1, -2), (2, 0). Last unsold impression has no charge.
    assert w == 5 + 3
    assert c == pytest.approx(-(5 + 1 + 0.5 * (np.sqrt(5) + 2)))


def test_optimistic_tie_with_worse_response_excluded_even_at_higher_welfare():
    result = optimistic_equilibrium(
        [[[1], [9], [99]], [[8], [1], [0]]], [[[-1], [-1], [-2]], [[-1], [-2], [-3]]]
    )
    assert result.responses == (1, 0)
    assert (result.leader, result.follower) == (0, 1)
    assert result.welfare == 9 and result.follower_payoff == -1


def test_policies_are_selected_on_expectations_not_separately_per_path():
    result = optimistic_equilibrium(
        [[[100, 100], [1, 1]], [[3, 5], [7, 7]]], [[[0, -10], [-1, -1]], [[-4, -4], [-8, -8]]]
    )
    assert result.responses == (1, 0)
    assert result.leader == 1 and result.welfare == 4


def test_invalid_trajectories_and_games():
    x = np.ones((2, 1))
    with pytest.raises(ValueError, match="capacity"):
        trajectory_payoffs(x, x, x, x, x, x, x, caps=[2], capacity=0.1, penalty=0)
    with pytest.raises(ValueError, match="aligned"):
        trajectory_payoffs(x, x, x, x, x, x[0], x, caps=[2], capacity=1, penalty=0)
    with pytest.raises(ValueError, match="paired"):
        optimistic_equilibrium(x, x)
    with pytest.raises(ValueError, match="finite"):
        optimistic_equilibrium([[[1]]], [[[np.nan]]])
    with pytest.raises(ValueError, match="CPU"):
        diagnostic(42, device="cuda")


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    result = diagnostic(seed)
    json.dumps(result, allow_nan=False)
    assert all(val is True for val in result["checks"].values())
    assert result["diagnostic_only"] and result["evaluation_tier"] == "l1_mechanism"


def test_trajectory_permutations_preserve_exact_response_ties():
    welfare = [[[10, 10, 10], [1, 1, 1]]]
    result = optimistic_equilibrium(welfare, [[[-0.1, -0.2, -0.3], [-0.3, -0.2, -0.1]]])
    assert result.follower == 0 and result.welfare == 10
    # Near ties with a real advantage must not enter optimistic tie-breaking.
    better = optimistic_equilibrium(welfare, [[[-0.1, -0.2, -0.3], [-0.3, -0.2, -0.1 + 1e-12]]])
    assert better.follower == 1 and better.welfare == 1


def test_reordered_welfare_paths_retain_first_leader_on_tie():
    result = optimistic_equilibrium([[[0.3, 0.2, 0.1]], [[0.1, 0.2, 0.3]]], np.zeros((2, 1, 3)))
    assert result.leader == 0
