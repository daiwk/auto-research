import numpy as np
import pytest

from auto_research.post_training.davpo_credit import diagnostic, dual_horizon_advantages


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_three_cpu_diagnostics(seed):
    assert all(diagnostic(seed)["checks"].values())


def test_credits_both_horizons_but_only_emits_inside_window():
    r = [[[1], [-1]], [[-1], [1]]]
    w = [[1], [1]]
    values = dual_horizon_advantages(r, w, [0], [1], window=1, gamma=0,
                                     short_scale=1, stabilizer=1, clip=1)
    np.testing.assert_allclose(values, [[.5], [-.5]])
    longer = dual_horizon_advantages(r, w, [0], [1], window=1, gamma=1,
                                     short_scale=1, stabilizer=1, clip=1)
    np.testing.assert_array_equal(longer, [[0], [0]])


def test_reliability_can_ignore_current_chunk_without_underflow():
    r = [[[123], [1e308]], [[456], [-1e308]]]
    w = [[0], [1e-320]]
    a = dual_horizon_advantages(r, w, [0], [1], window=1, gamma=1e-300,
                                short_scale=1, stabilizer=1, clip=2)
    np.testing.assert_allclose(a, [[2], [-2]])


def test_population_sd_gate_and_clip():
    r = [[[-2]], [[2]]]
    a = dual_horizon_advantages(r, [[1]], [2], [1], window=1, gamma=1,
                                short_scale=1, stabilizer=2, clip=.4)
    np.testing.assert_allclose(a, [[-.4], [.4]])


def test_ignored_large_rewards_do_not_mask_small_signal():
    a = dual_horizon_advantages([[[1e308], [1e-320]], [[-1e308], [-1e-320]]],
                                [[0], [1]], [0], [1], window=1, gamma=.5,
                                short_scale=0, stabilizer=1e-320, clip=1)
    np.testing.assert_allclose(a, [[.5], [-.5]])


@pytest.mark.parametrize("w,gamma", [([[0], [1]], 0), ([[0], [0]], 1)])
def test_undefined_returns_rejected(w, gamma):
    with pytest.raises(ValueError, match="zero reliability"):
        dual_horizon_advantages([[[0], [1]], [[1], [0]]], w, [0], [1],
                                 window=1, gamma=gamma, short_scale=1, stabilizer=1, clip=1)
