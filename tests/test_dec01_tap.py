"""TAP equations, non-proxy score updates, and bounded synthetic-bandit checks."""
import inspect
import math

import numpy as np
import pytest

from auto_research.post_training.tap import (
    diagnostic, run_two_choice_bandit, standardized_rewards, tail_weights, tap_advantages,
)


def test_exact_population_std_softmin_and_advantage_not_beta_division():
    rewards = np.array([[0., 0., 0., -1.]])
    z = (rewards[0] - rewards.mean()) / (math.sqrt(3 / 16) + 1e-8)
    raw = [math.exp(-2 * value) for value in z]
    expected_weights = np.array(raw) / sum(raw)
    assert tail_weights(rewards)[0] == pytest.approx(expected_weights)
    assert tap_advantages(rewards)[0] == pytest.approx(1 - 4 * expected_weights)
    assert not np.allclose(tap_advantages(rewards)[0], (1 - 4 * expected_weights) / 2)
    assert standardized_rewards(rewards)[0] == pytest.approx(z)
    assert not np.allclose(z, (rewards[0] - rewards.mean()) / rewards.std(ddof=1))


def test_group_isolation_permutation_and_affine_epsilon_boundary():
    r = np.array([[0., 1., -3.], [200., 201., 202.]])
    actual = tap_advantages(r)
    assert np.allclose(actual[:1], tap_advantages(r[:1]))
    assert np.allclose(actual, tap_advantages(r + np.array([[300.], [-40.]])))
    assert np.allclose(actual[:, ::-1], tap_advantages(r[:, ::-1]))
    assert np.allclose(actual, tap_advantages(7 * r), atol=1e-7)
    # epsilon prevents exact positive-scale invariance near zero; do not overclaim.
    assert not np.allclose(actual, tap_advantages(1e-12 * r))
    assert np.array_equal(tap_advantages(np.full((1, 4), 3.)), np.zeros((1, 4)))


def test_score_function_gradient_matches_finite_difference_fixed_samples():
    logits = np.array([.3, -.4])
    actions = np.array([0, 1, 1, 0])
    advantages = tap_advantages(np.array([[.6, 1.3, -1.5, .6]]))[0]
    p = np.exp(logits - logits.max())
    p /= p.sum()
    analytic = np.array([np.mean(advantages * ((actions == k) - p[k])) for k in range(2)])

    def objective(theta):
        log_p = theta - math.log(np.exp(theta).sum())
        return float(np.mean(advantages * log_p[actions]))

    numerical = []
    for k in range(2):
        delta = np.zeros(2)
        delta[k] = 1e-6
        numerical.append((objective(logits + delta) - objective(logits - delta)) / 2e-6)
    assert analytic == pytest.approx(numerical, abs=1e-9)
    assert np.sum(analytic) == pytest.approx(0., abs=1e-15)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_actual_sampled_bandit_and_diagnostic(seed):
    outcome = diagnostic(seed)
    assert outcome["diagnostic_only"] and outcome["device"] == "cpu"
    assert all(outcome["checks"].values()), outcome
    assert outcome == diagnostic(seed)
    assert "gold" not in inspect.signature(run_two_choice_bandit).parameters


@pytest.mark.parametrize("bad", [np.array([1., 2.]), np.ones((0, 2)), np.ones((2, 1)),
                                     np.array([[1, 2]]), [[1., 2.]],
                                     np.array([[np.nan, 1.]]), np.array([[np.inf, 1.]]),
                                     np.array([[1. + 0.j, 2. + 0.j]])])
def test_invalid_or_non_numpy_cpu_inputs_rejected(bad):
    with pytest.raises(ValueError):
        tap_advantages(bad)


@pytest.mark.parametrize("beta", [0., 1., math.inf, math.nan, "-2"])
def test_invalid_risk_parameter_rejected(beta):
    with pytest.raises(ValueError):
        tap_advantages(np.ones((1, 2)), beta=beta)


def test_overflow_and_bad_budget_device_seed_rejected():
    with pytest.raises(ValueError, match="overflow"):
        tap_advantages(np.array([[1e308, -1e308]]))
    for epsilon in [0, -1, math.inf, math.nan]:
        with pytest.raises(ValueError):
            standardized_rewards(np.ones((1, 2)), epsilon=epsilon)
    for kwargs in [{"seed": True}, {"seed": -1}, {"seed": 2**32}, {"device": "cuda"}]:
        with pytest.raises(ValueError):
            diagnostic(**kwargs)
    for kwargs in [{"method": "oracle"}, {"u": .5}, {"steps": 1001}, {"steps": 0}]:
        params = {"method": "tap", "u": .7, "seed": 42} | kwargs
        with pytest.raises(ValueError):
            run_two_choice_bandit(**params)
