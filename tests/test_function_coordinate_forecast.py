import numpy as np
import pytest

from auto_research.foundation_models.function_coordinate_forecast import (
    diagnostic,
    forecast_endpoint,
    perplexity_weights,
)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_declared_diagnostic(seed):
    assert all(diagnostic(seed)["checks"].values())


def test_perplexity_limits_and_infeasible_nearest_tie():
    np.testing.assert_array_equal(perplexity_weights([1, 1, 4, 8], 2), [.5, .5, 0, 0])
    np.testing.assert_array_equal(perplexity_weights([1, 1, 4, 8], 4), [.25] * 4)
    with pytest.raises(ValueError, match="tie count"):
        perplexity_weights([1, 1, 4, 8], 1.5)


def test_weights_are_gibbs_with_entropy_calibration():
    distances = np.array([0, 1, 2, 4.0])
    w = perplexity_weights(distances, 2.5)
    assert np.exp(-w @ np.log(w)) == pytest.approx(2.5)
    np.testing.assert_allclose(np.diff(np.log(w)) / np.diff(distances), np.log(w[1] / w[0]))
    np.testing.assert_allclose(perplexity_weights(17 * distances + 40, 2.5), w)


def test_endpoint_transfers_shared_run_displacement_not_raw_endpoints():
    observed = np.array([[1, 0], [0, 1]])
    pool = np.array([[[3, 0], [0, 2]], [[1, 0], [0, 1]]])
    end = pool + np.array([[[0, 2], [3, 0]], [[2, 0], [0, 0]]])
    predicted, weights = forecast_endpoint(observed, pool, end, perplexity=2)
    logits = observed + ((end - pool) * weights[:, None, None]).sum(axis=0)
    expected = np.exp(logits) / np.exp(logits).sum(axis=1, keepdims=True)
    np.testing.assert_allclose(predicted, expected)


def test_row_offsets_cancel_even_for_saturated_model_predictions():
    observed = np.array([[1000, 0]])
    pool = np.array([[[1100, 0]], [[700, 0]]])
    end = np.array([[[100, 0]], [[200, 0]]])
    pred, weights = forecast_endpoint(observed, pool, end, perplexity=1)
    np.testing.assert_allclose(pred, [[.5, .5]])
    np.testing.assert_allclose(weights, [1, 0])
    shifted_pred, shifted_weights = forecast_endpoint(observed + 40, pool - 500, end + 307, perplexity=1)
    np.testing.assert_allclose(shifted_pred, pred)
    np.testing.assert_allclose(shifted_weights, weights)


@pytest.mark.parametrize("bad", [[[np.nan, 1]], [[1]], [[0, 0], [0, 0]]])
def test_rejects_invalid_or_misaligned_target(bad):
    with pytest.raises(ValueError, match="aligned"):
        forecast_endpoint(bad, [[[0, 0]]], [[[0, 0]]], perplexity=1)


def test_clr_of_constant_float64_limit_is_uniform_without_overflow():
    constant = np.full((1, 3), np.finfo(np.float64).max)
    expected = np.full((1, 3), 1 / 3)
    actual, weights = forecast_endpoint(constant, constant[None, ...], constant[None, ...], perplexity=1)
    np.testing.assert_array_equal(actual, expected)
    np.testing.assert_array_equal(weights, [1])
