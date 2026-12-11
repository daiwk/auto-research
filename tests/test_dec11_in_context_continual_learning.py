import numpy as np
import pytest

from auto_research.agent_research.in_context_continual_learning import (
    counterfactual_regret,
    diagnostic,
    exogenous_rps_bayes_scores,
    exogenous_rps_profiles,
)


def test_exact_discrete_prior_retains_boundary_margin():
    profiles = exogenous_rps_profiles()
    assert len(profiles) == 27
    np.testing.assert_allclose(profiles.sum(axis=1), 1)
    assert any(np.array_equal(row, [.4, .3, .3]) for row in profiles) is False
    assert any(np.array_equal(row, [.4, .4, .2]) for row in profiles)
    assert any(np.array_equal(row, [.8, .1, .1]) for row in profiles)


@pytest.mark.parametrize("counts", [[0, 0, 0], [4, 1, 2], [8, 1, 0], [1, 8, 3]])
def test_bayes_scores_equal_direct_likelihood_and_payoff_sum(counts):
    profiles = exogenous_rps_profiles()
    likelihood = np.prod(profiles**np.array(counts), axis=1)
    opponent = (likelihood / likelihood.sum()) @ profiles
    rock, paper, scissors = opponent
    np.testing.assert_allclose(exogenous_rps_bayes_scores(counts),
                               [scissors - paper, rock - scissors, paper - rock], atol=1e-14)


def test_bayes_scores_remain_finite_past_linear_underflow():
    scores = exogenous_rps_bayes_scores([20000, 0, 0])
    np.testing.assert_allclose(scores, [0, .7, -.7])


def test_comparison_oracle_still_pays_pseudo_regret():
    measures = counterfactual_regret([[.5, 0], [0, .5], [0, .5]],
                                      [1, 0, 1], [1, 1, 1], [0, 0, 0], [0, 1, 0])
    assert measures["bayes_regret"] == .5
    assert measures["negative_transfer"] == -.5
    assert measures["detection_and_reaction"] == .5
    assert measures["within_segment"] == .5
    assert measures["total_gap"] == .5


@pytest.mark.parametrize("counts", [[1, 2], [1, -1, 2], [1.0, 2.0, 1.0], [True, False, True]])
def test_bad_counts_raise(counts):
    with pytest.raises(ValueError, match="R/P/S counts"):
        exogenous_rps_bayes_scores(counts)


@pytest.mark.parametrize("means,trace", [
    ([[.5, 0]], [2]), ([[1.1, 0]], [0]), ([[0, np.nan]], [0]),
    ([[.5, 0], [.7, 0]], [0]), ([[.5, 0]], [True]),
])
def test_bad_trace_alignment_or_payoffs_raise(means, trace):
    with pytest.raises(ValueError):
        counterfactual_regret(means, trace, trace, trace, trace)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_contract(seed):
    payload = diagnostic(seed, device="cpu")
    assert payload["status"] == "passed"
    assert payload["evaluation_tier"] == "l1_mechanism" and payload["diagnostic_only"]
    assert all(payload["checks"].values())


def test_no_cuda_path():
    with pytest.raises(ValueError, match="CPU"):
        diagnostic(42, device="cuda")
