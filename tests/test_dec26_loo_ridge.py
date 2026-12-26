"""Cross-check analytic calibration with direct ridge refits and numerical NLL search."""

import numpy as np
import pytest
from scipy.optimize import minimize_scalar
from scipy.special import softmax

from auto_research.foundation_models.loo_ridge import diagnostic, fit_calibrated_ridge


def test_joint_selection_and_full_head_match_explicit_loo(monkeypatch):
    rng = np.random.default_rng(88)
    y = np.tile(np.arange(3), 6)
    target = np.eye(3)[y]
    x = target + rng.normal(0, 0.8, target.shape)
    penalties = [1e-3, 0.5, 5.0, 100.0]
    bounds = (0.2, 16.0)

    def solve(train, penalty):
        rows = x[train]
        return np.linalg.solve(rows.T @ rows + penalty * np.eye(3), rows.T @ target[train])

    def objective(penalty):
        scores = np.array([row @ solve(np.arange(len(x)) != i, penalty) for i, row in enumerate(x)])

        def nll(c):
            probs = softmax(scores * c, axis=1)
            return -np.log(probs[np.arange(len(y)), y]).mean()

        result = minimize_scalar(nll, bounds=bounds, method="bounded")
        return result.fun, penalty, result.x

    expected_nll, expected_lambda, expected_scale = min(map(objective, penalties))
    factors = []
    original = np.linalg.cholesky

    def counted(gram):
        factors.append(gram.shape)
        return original(gram)

    monkeypatch.setattr(np.linalg, "cholesky", counted)
    model = fit_calibrated_ridge(x, y * 3 - 1, penalties=penalties, scale_bounds=bounds)
    assert factors == [(3, 3)] * len(penalties)
    assert model.regularization == expected_lambda
    assert model.scale == pytest.approx(expected_scale, abs=1e-5)
    assert model.loo_nll == pytest.approx(expected_nll, abs=1e-10)
    np.testing.assert_array_equal(model.classes, [-1, 2, 5])
    np.testing.assert_allclose(model.weights, model.scale * solve(slice(None), expected_lambda))
    unseen = rng.normal(size=(7, 3))
    expected = softmax(unseen @ model.weights, axis=1)
    np.testing.assert_allclose(model.predict_proba(unseen), expected)


@pytest.mark.parametrize(
    "x,expected",
    [
        ([-1, -1, 1, 1], 4.0),  # separable, NLL decreases throughout
        ([1, 1, 1, 1], 0.1),  # left-out class is the minority
        ([0, 0, 0, 0], 0.1),  # constant loss
    ],
)
def test_closed_scale_interval_and_rank_deficient_features(x, expected):
    model = fit_calibrated_ridge(
        np.column_stack([x, x]), [0, 0, 1, 1], penalties=[1], scale_bounds=(0.1, 4)
    )
    assert model.scale == expected


@pytest.mark.parametrize(
    "kwargs",
    [
        {"penalties": []},
        {"penalties": [1, 0]},
        {"penalties": [np.inf]},
        {"scale_bounds": (1, 1)},
        {"scale_bounds": (0, 1)},
        {"scale_bounds": (1, np.nan)},
    ],
)
def test_rejects_invalid_search(kwargs):
    with pytest.raises(ValueError):
        fit_calibrated_ridge(np.eye(2), [1, 2], **kwargs)


@pytest.mark.parametrize(
    "x,y",
    [
        (np.eye(2), [1]),
        (np.eye(2), [1, 1]),
        (np.eye(2), [0.1, 1]),
        (np.zeros((2, 0)), [0, 1]),
        ([[0], [np.nan]], [0, 1]),
    ],
)
def test_invalid_training_data(x, y):
    with pytest.raises(ValueError):
        fit_calibrated_ridge(x, y)


def test_no_imputation_when_leverage_rounds_to_one():
    with pytest.raises(ValueError, match="leverage"):
        fit_calibrated_ridge(np.eye(2), [1, 2], penalties=[1e-20])


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_has_no_capability_claim(seed):
    result = diagnostic(seed)
    assert result["diagnostic_only"] and result["device"] == "cpu"
    assert all(check is True for check in result["checks"].values())
    assert result["metrics"]["max_refit_error"] < 1e-10
    with pytest.raises(ValueError):
        diagnostic(seed, device="cuda")
