import math

import numpy as np
import pytest

from auto_research.post_training.cox_opd import clipped_rollout_loss, diagnostic, survival_credit


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostics(seed):
    assert all(diagnostic(seed)["checks"].values())


def test_single_token_has_no_hazard():
    weights, credit = survival_credit([3.0])
    np.testing.assert_equal(weights, [1])
    np.testing.assert_equal(credit, [-3])


def test_beta_zero_retains_the_realized_length_prior():
    weights, credit = survival_credit([1, -1, 2, -3], beta=0)
    baseline = [1, 15 / 16, 3 / 4, 7 / 16]
    np.testing.assert_allclose(weights, baseline)
    np.testing.assert_allclose(credit, -np.array([1, -1, 2, -3]) * baseline)


def test_deviation_only_changes_subsequent_weights():
    normal, _ = survival_credit([0, 0, 0])
    deviated, credit = survival_credit([0, math.log(2), 0])
    np.testing.assert_equal(deviated[:2], normal[:2])
    assert deviated[2] < normal[2]
    assert credit[1] == pytest.approx(-normal[1] * math.log(2))


def test_tiny_baseline_can_be_rescaled_before_rounding():
    signal = math.log(2)
    weights, _ = survival_credit([signal, 0], beta=2400 * signal, shape=1200)
    np.testing.assert_allclose(weights, [1, math.exp(-1)], rtol=1e-12)


def test_large_hazard_saturates_weights_without_nan():
    weights, credit = survival_credit([0, 2, -1], beta=1e308)
    assert weights[1] == pytest.approx(8 / 9)
    assert weights[2] == credit[2] == 0


@pytest.mark.parametrize("sequence,beta,shape", [([], 3, 2), ([np.nan], 3, 2), ([0], -1, 2), ([0], 3, .5)])
def test_invalid_credit_inputs(sequence, beta, shape):
    with pytest.raises(ValueError):
        survival_credit(sequence, beta=beta, shape=shape)


def test_clips_by_advantage_sign_and_preserves_sum():
    expected = -(1.2 * 2 - 2 * 3 + .2 * 2 - .8 * 3)
    assert clipped_rollout_loss([2, 2, .2, .2], [2, -3, 2, -3]) == pytest.approx(expected)


@pytest.mark.parametrize("ratios,advantages", [([], []), ([1], [0, 0]), ([-1], [0]), ([1], [np.inf])])
def test_invalid_surrogate_inputs(ratios, advantages):
    with pytest.raises(ValueError):
        clipped_rollout_loss(ratios, advantages)
