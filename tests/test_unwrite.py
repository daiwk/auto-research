import numpy as np
import pytest

from auto_research.foundation_models.unwrite import (
    RecurrentState, UnwriteTracker, diagnostic, randomized_truncation,
)


def scalar_step(state, x):
    m = state.matrices[0]
    return RecurrentState((m * (0.65 + 0.2 * np.tanh(m)) + x,), state.conv * 0.2 + x)


def initial():
    return RecurrentState((np.zeros((1, 1)),), np.zeros(1))


def replay(tokens):
    state = initial()
    for token in tokens:
        state = scalar_step(state, token)
    return state


def test_every_suffix_token_recomputes_counterfactual_forcing_not_factual_propagation():
    tracker = UnwriteTracker(initial(), scalar_step, rank=1, interval=2)
    tracker.advance(0.2)
    tracker.begin_record("wrong")
    tracker.advance(1.3)
    tracker.end_record()
    propagated = tracker.counterfactual("wrong").matrices[0] - tracker.state.matrices[0]
    for token in (0.7, -0.4, 0.3):
        propagated *= 0.65 + 0.2 * np.tanh(tracker.state.matrices[0])
        tracker.advance(token)
    factual = tracker.state.matrices[0].copy()
    calls = tracker.forward_calls
    tracker.delete("wrong")
    expected = replay([0.2, 0.7, -0.4, 0.3])
    assert tracker.state.matrices[0] == pytest.approx(expected.matrices[0], abs=1e-14)
    assert tracker.state.conv == pytest.approx(expected.conv, abs=1e-14)
    assert not np.allclose(factual + propagated, expected.matrices[0])
    assert tracker.forward_calls == calls == 8


def test_compression_at_record_end_every_k_tokens_and_deletion_between_grid_points():
    state = RecurrentState((np.zeros((12, 12)),), np.zeros(2))

    def step(s, x):
        return RecurrentState((0.8 * s.matrices[0] + np.diag(np.arange(12) + x),), s.conv + x)

    tracker = UnwriteTracker(state, step, rank=2, interval=3)
    tracker.begin_record("r"); tracker.advance(1); tracker.end_record()
    assert tracker.compressions == 1
    assert tracker.counterfactual("r").conv == pytest.approx(np.zeros(2))
    for token in [2, 3, 4]:
        tracker.advance(token)
    assert tracker.compressions == 2
    delta = tracker.counterfactual("r").matrices[0] - tracker.state.matrices[0]
    assert np.linalg.matrix_rank(delta, tol=1e-9) <= 2
    assert tracker.counterfactual("r").conv == pytest.approx(np.full(2, 9))
    tracker.advance(5)
    tracker.delete("r")
    assert tracker.compressions == 3
    assert tracker.state.conv == pytest.approx(np.full(2, 14))


def test_delete_rebases_all_rows_but_independent_second_delete_is_not_joint_replay():
    tracker = UnwriteTracker(initial(), scalar_step, rank=1, interval=3)
    tracker.advance(0.2)
    tracker.begin_record("A"); tracker.advance(1.3); tracker.end_record()
    tracker.advance(0.4)
    tracker.begin_record("B"); tracker.advance(0.9); tracker.end_record()
    tracker.advance(-0.3)
    before_delta = tracker.counterfactual("B").matrices[0] - tracker.state.matrices[0]
    tracker.delete("A")
    assert tracker.state.matrices[0] == pytest.approx(replay([0.2, 0.4, 0.9, -0.3]).matrices[0])
    after_delta = tracker.counterfactual("B").matrices[0] - tracker.state.matrices[0]
    assert after_delta == pytest.approx(before_delta)
    tracker.delete("B")
    assert not np.allclose(tracker.state.matrices[0], replay([0.2, 0.4, -0.3]).matrices[0])


def test_source_randomized_range_finder_is_seeded_rank_bounded_and_not_fixed_matrix():
    rng = np.random.default_rng(1)
    a = rng.normal(size=(24, 20))
    l, r = randomized_truncation(a, 3, np.random.default_rng(42))
    l2, r2 = randomized_truncation(a, 3, np.random.default_rng(42))
    assert l.shape == (24, 3) and r.shape == (3, 20)
    assert l @ r == pytest.approx(l2 @ r2)
    optimum = np.linalg.norm(np.linalg.svd(a, compute_uv=False)[3:])
    assert np.linalg.norm(a - l @ r) <= optimum * 1.05
    for shape in [(3, 5), (5, 3)]:
        x = rng.normal(size=shape)
        left, right = randomized_truncation(x, 3, rng)
        assert np.array_equal(left @ right, x)


def test_state_and_counterfactual_snapshots_do_not_alias_caller_inputs():
    state = initial()
    tracker = UnwriteTracker(state, scalar_step, rank=1, interval=2)
    state.matrices[0][:] = 100
    tracker.begin_record("r"); tracker.advance(1); tracker.end_record()
    copy = tracker.counterfactual("r")
    copy.matrices[0][:] = 99
    assert tracker.counterfactual("r").matrices[0] == pytest.approx(np.zeros((1, 1)))


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    result = diagnostic(seed)
    assert all(result["checks"].values())
    assert all(np.isfinite(value) for value in result["metrics"].values())
    assert result["diagnostic_only"] and not result["promotion_eligible"]


@pytest.mark.parametrize("rank,interval,seed", [(0, 1, 42), (2, 1, 42), (True, 1, 42), (1, 0, 42), (1, True, 42), (1, 1, True), (1, 1, -1)])
def test_invalid_configuration(rank, interval, seed):
    with pytest.raises(ValueError):
        UnwriteTracker(initial(), scalar_step, rank=rank, interval=interval, seed=seed)


@pytest.mark.parametrize("seed,device", [(True, "cpu"), (-1, "cpu"), (2**32, "cpu"), (42, "cuda"), (42, "mps")])
def test_invalid_execution(seed, device):
    with pytest.raises(ValueError):
        diagnostic(seed, device)


def test_invalid_record_lifecycle_and_state_shapes_are_rejected():
    tracker = UnwriteTracker(initial(), scalar_step, rank=1, interval=2)
    with pytest.raises(ValueError): tracker.end_record()
    with pytest.raises(ValueError): tracker.delete("missing")
    tracker.begin_record("r")
    with pytest.raises(ValueError): tracker.end_record()
    with pytest.raises(ValueError): tracker.begin_record("nested")
    with pytest.raises(ValueError): tracker.delete("r")
    tracker.advance(1); tracker.end_record()
    with pytest.raises(ValueError): tracker.begin_record("r")
    bad = UnwriteTracker(initial(), lambda s, x: RecurrentState((np.zeros((2, 2)),), s.conv), rank=1, interval=1)
    with pytest.raises(ValueError): bad.advance(1)
