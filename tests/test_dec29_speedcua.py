"""Numerical checks for SpeedCUA's alternating update rule."""

import numpy as np
import pytest

from auto_research.agent_research.speedcua import (
    Rollout,
    centered_rewards,
    clipped_objective,
    diagnostic,
    train,
)


def test_center_only_valid_rollouts_within_a_task_and_keep_partial_credit():
    rollouts = [Rollout(score, n, (), ()) for score, n in [(0.5, 0), (0.5, 5), (0, 1), (None, 3)]]

    def values(bonus):
        return [a for _, a in centered_rewards(rollouts, horizon=5, bonus=bonus)]

    np.testing.assert_allclose(values(1), [0.5, 0, -0.5])
    np.testing.assert_allclose(values(0), [1 / 6, 1 / 6, -1 / 3])
    assert centered_rewards(rollouts[-1:], horizon=5, bonus=1) == []


@pytest.mark.parametrize(
    "score,steps,horizon,bonus",
    [
        (1, 1, 0, 1),
        (0, -1, 2, 0),
        (1.1, 1, 1, 1),
        (1, 3, 2, 0),
        (0.5, 1, 1, -0.1),
        (np.nan, 1, 1, 1),
        (0.5, 1, 1, np.inf),
    ],
)
def test_invalid_rewards(score, steps, horizon, bonus):
    with pytest.raises(ValueError):
        centered_rewards([Rollout(score, steps, (), ())], horizon=horizon, bonus=bonus)


@pytest.mark.parametrize(
    "token,advantage,objective,saturated",
    [
        (0, 1, 1.2, True),
        (1, -1, -0.8, True),
        (0, -1, -1.6, False),
        (1, 1, 0.4, False),
    ],
)
def test_clipping_direction(token, advantage, objective, saturated):
    old = np.zeros((1, 2))
    obj, grad = clipped_objective(np.log([[0.8, 0.2]]), old, [(0, token, advantage)])
    assert obj == pytest.approx(objective)
    assert bool(np.any(grad)) != saturated


def test_token_weighted_objective_and_gradient_match_finite_differences():
    old = np.zeros((2, 2))
    current = np.array([[0.2, 0.1], [0.2, 0.3]])
    targets = [(0, 0, 0.5), (0, 0, 0.5), (1, 1, -0.5)]
    value, _ = clipped_objective(old, old, targets)
    assert value == pytest.approx(1 / 6)
    _, gradient = clipped_objective(current, old, targets)
    for i in np.ndindex(current.shape):
        diff = np.zeros_like(current)
        diff[i] = 1e-6
        left, _ = clipped_objective(current - diff, old, targets)
        right, _ = clipped_objective(current + diff, old, targets)
        assert gradient[i] == pytest.approx((right - left) / 2e-6, abs=1e-8)


def test_new_rollouts_use_updated_supervisor_and_fresh_snapshots():
    observed = []

    def sample(task, executor, supervisor, rng):
        assert not executor.flags.writeable and not supervisor.flags.writeable
        observed.append((executor[0, 0], supervisor[0, 0]))
        token = len(observed) % 2
        return Rollout(1.0 - token, 1, ((0, token),), ((0, token),))

    source = np.zeros((1, 2))
    executor, supervisor, log = train(
        source,
        source,
        [0],
        sample,
        seed=1,
        rounds=1,
        supervisor_updates=2,
        executor_updates=2,
        batch_size=1,
        rollouts_per_task=2,
        learning_rate=1,
        horizon=1,
    )
    assert [entry.role for entry in log] == ["supervisor", "supervisor", "executor", "executor"]
    assert observed[0::2] == observed[1::2]
    np.testing.assert_allclose(
        [s for _, s in observed[::2]], 1 / (1 + np.exp(-np.array([0, 0.5, 1, 1])))
    )
    np.testing.assert_allclose(
        [e for e, _ in observed[::2]], 1 / (1 + np.exp(-np.array([0, 0, 0, 0.5])))
    )
    np.testing.assert_allclose(executor, [[0.5, -0.5]])
    np.testing.assert_allclose(supervisor, [[0.5, -0.5]])
    np.testing.assert_array_equal(source, [[0, 0]])


def test_invalid_and_empty_targets_skip_updates_and_no_cross_task_centering():
    def sample(task, executor, supervisor, rng):
        # Each valid task has constant reward. Pooling their means would
        # incorrectly reward token 1 relative to token 0.
        if task == 2:
            return Rollout(None, 1, ((0, 0),), ((0, 1),))
        return Rollout(float(task), 1, (), ((0, task),))

    old = np.zeros((1, 2))
    executor, supervisor, log = train(
        old,
        old,
        [0, 1, 2],
        sample,
        seed=42,
        rounds=1,
        supervisor_updates=1,
        executor_updates=1,
        batch_size=3,
        rollouts_per_task=2,
    )
    assert [(u.target_tokens, u.valid_rollouts) for u in log] == [(0, 4), (4, 4)]
    np.testing.assert_array_equal(executor, old)
    np.testing.assert_array_equal(supervisor, old)


def test_multiple_gradient_steps_keep_original_behavior_snapshot():
    calls = 0

    def sample(task, executor, supervisor, rng):
        nonlocal calls
        calls += 1
        token = calls % 2
        return Rollout(1.0 - token, 1, ((0, token),), ())

    old = np.zeros((1, 2))
    _, supervisor, _ = train(
        old,
        old,
        [0],
        sample,
        seed=42,
        rounds=1,
        supervisor_updates=1,
        executor_updates=1,
        batch_size=1,
        rollouts_per_task=2,
        horizon=1,
        learning_rate=2,
        gradient_steps=3,
    )
    # The first step saturates both token ratios. The next two have zero gradient.
    np.testing.assert_allclose(supervisor, [[0.5, -0.5]])
    assert calls == 4


@pytest.mark.parametrize("context,token,adv", [(-1, 0, 1), (0, 2, 1), (0, 0, np.inf)])
def test_invalid_targets(context, token, adv):
    logits = np.zeros((1, 2))
    with pytest.raises(ValueError):
        clipped_objective(logits, logits, [(context, token, adv)])


def test_cpu_l1_only():
    for seed in (42, 43, 44):
        row = diagnostic(seed)
        assert row["seed"] == seed and row["device"] == "cpu"
        assert row["evaluation_tier"] == "l1_mechanism" and row["diagnostic_only"] is True
        assert all(v is True for v in row["checks"].values())
        assert row["metrics"]["joint_rollouts"] == 128
    with pytest.raises(ValueError):
        diagnostic(42, device="cuda")
