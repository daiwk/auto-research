"""Closed-form and domain checks for the CalibFlow layer solver."""

import math

import numpy as np
import pytest

from auto_research.foundation_models.calibflow import calibflow_layer, diagnostic


def test_second_pass_restarts_from_sum_and_favors_larger_relative_error():
    # Both input metrics equal 1. The first expert is relatively undersatisfied.
    result = calibflow_layer([[0]], [[[1]], [[4]]], [[[1]], [[1]]], horizon=1)
    decay = math.exp(-1)
    assert result.pilot.item() == pytest.approx(2.5 + 2.5 * decay)
    factor = math.exp(math.log(1.26) * math.tanh(1 / (2 * 1.4826)))
    w1 = 2 * factor / (factor + 1 / factor)
    np.testing.assert_allclose(result.weights, [w1, 2 - w1], atol=1e-6)
    target = (w1 + 4 * (2 - w1)) / 2
    assert result.update.item() == pytest.approx(target + (5 - target) * decay)


def test_rotated_rank_one_anchor_and_width_scaled_time():
    gram = np.full((2, 2), 0.5)
    result = calibflow_layer(
        [[0, 0]], [[[1, 1]]], [gram], base_gram=gram, lambda_gen=3, horizon=0.5
    )
    # Width 2, trace 4 => exponent 1 in the active direction. Base has zero target.
    expected = 0.25 + 0.75 * math.exp(-1)
    np.testing.assert_allclose(result.update, [[expected, expected]], atol=1e-6)
    np.testing.assert_allclose(result.update @ np.array([1, -1]), [0], atol=1e-6)


def test_zero_alignment_and_bf16_rounding_ties_to_even():
    result = calibflow_layer([[1, 1]], [[[1 / 256, 0]]], [np.diag([0, 1])])
    assert result.activation_shares[0] == pytest.approx(0.42)
    assert result.update[0, 0] == pytest.approx(1 / 256)
    np.testing.assert_array_equal(result.merged, [[1, 1]])


@pytest.mark.parametrize("bad", [np.eye(2), np.diag([2, -1]), [[0, 1], [0, 1]], [[1]], [[np.nan]]])
def test_invalid_gram_rejected(bad):
    with pytest.raises(ValueError, match="Grams"):
        calibflow_layer([[1, 1]], [[[1, 0]]], [bad])


@pytest.mark.parametrize("options", [{"lambda_gen": 1}, {"lambda_gen": -1}, {"horizon": np.inf}])
def test_invalid_control_rejected(options):
    with pytest.raises(ValueError):
        calibflow_layer([[1]], [[[1]]], [[[1]]], **options)


def test_zero_specialist_has_no_normalized_proxy():
    with pytest.raises(ValueError, match="energy"):
        calibflow_layer([[1]], [[[0]]], [[[1]]])


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    output = diagnostic(seed)
    assert output["diagnostic_only"] and all(output["checks"].values())
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(seed, device="cuda")
