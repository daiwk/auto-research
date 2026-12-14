import numpy as np
import pytest

from auto_research.reproductions.music_onemodel_grpo import (
    diagnostic,
    expansion_objective,
    retrieval_reward,
    valid_group_advantages,
)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_three_seed_diagnostics(seed):
    assert all(diagnostic(seed)["checks"].values())


def test_reward_uses_max_count_unique_hits_and_actual_returning_paths():
    actual = retrieval_reward({"a": 8, "b": 4}, {"a", "noise"}, (), [(), ()],
                              [{"a", "noise"}, {"a", "b"}], schema_valid=True, core_matches_sft=True)
    expected = 1.5 - .1 * (2 / 3) - (1 - 2 / 3) - .03 * 2
    assert actual == pytest.approx(expected)


def test_copy_penalty_includes_unexecuted_paths_and_guard_is_fixed():
    core = {("mood", str(i)) for i in range(9)}
    paths = [set()] * 5 + [core | {("language", "en")}]
    result = retrieval_reward({"hit": 1}, set(), core, paths,
                              [{"hit"}, set(), set(), set(), set()],
                              schema_valid=True, core_matches_sft=False)
    assert result == pytest.approx(1 - .03 - .2 - .5 - .5)


def test_invalid_or_empty_rollouts_are_excluded():
    assert retrieval_reward({}, (), (), [()], [], schema_valid=False, core_matches_sft=True) is None
    assert retrieval_reward({}, (), (), [()], [set()], schema_valid=True, core_matches_sft=True) is None
    with pytest.raises(ValueError, match="one result set"):
        retrieval_reward({}, (), (), [()], [], schema_valid=True, core_matches_sft=True)


def test_group_advantages_cover_missing_singleton_and_sample_sd():
    np.testing.assert_equal(valid_group_advantages([None, None]), [0, 0])
    np.testing.assert_allclose(valid_group_advantages([None, 4], epsilon=.25), [0, 3.2])
    np.testing.assert_allclose(valid_group_advantages([-1, None, 1]), [-2**-.5, 0, 2**-.5])


def test_extreme_tied_rewards_remain_zero():
    np.testing.assert_equal(valid_group_advantages([1e308, 1e308], epsilon=1e-320), [0, 0])


def test_clipping_and_kl_normalization_use_only_expansion_tokens():
    ratios = [[3.0, np.nan], [.3, 2.0]]
    kl = [[.2, np.nan], [.3, .7]]
    result = expansion_objective(ratios, [2.0, -1.0], kl, [[True, False], [True, True]])
    assert result == pytest.approx((1.2 * 2 - .8 - 2 - .015 * 1.2) / 3)


def test_zero_advantage_with_active_tokens_still_has_kl():
    assert expansion_objective([[1]], [0], [[2]], [[True]]) == pytest.approx(-.03)
    assert expansion_objective([[np.nan]], [0], [[np.nan]], [[False]]) == 0
    with pytest.raises(ValueError, match="nonnegative"):
        expansion_objective([[1]], [0], [[-1]], [[True]])
