import numpy as np
import pytest

from auto_research.foundation_models.ark_attention import diagnostic, routed_attention


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_dense_equivalence(seed):
    result = diagnostic(seed)
    assert result["status"] == "passed"
    assert len(result["checks"]) == 3


def test_both_branches_share_one_denominator_and_decay():
    # At t=1 the old linear key contributes 2 * .5 and the new exp key 1.
    zeros = [[0.0], [0.0]]
    out = routed_attention(zeros, zeros, [[2], [2]], [[1], [1]], [[2], [10]],
                           [False, True], [.1, .5])
    assert out[:, 0] == pytest.approx([2, 6])


def test_numerically_extreme_exponential_logits():
    out = routed_attention([[1], [1]], [[-1200], [-1200]], [[1], [1]],
                           [[1], [1]], [[2], [6]], [True, True], [1, 1])
    assert out[:, 0] == pytest.approx([2, 4])
    out = routed_attention([[1], [1]], [[1200], [1200]], [[1], [1]],
                           [[1], [1]], [[2], [6]], [False, True], [1, 1])
    assert out[:, 0] == pytest.approx([2, 6])


def test_recurrently_decayed_linear_mass_can_still_beat_exponential_mass():
    out = routed_attention([[1], [1], [1]], [[0], [-1800], [-1800]],
                           [[1], [1], [1]], [[1], [1], [1]], [[4], [6], [8]],
                           [False, True, True], [1, np.exp(-600), np.exp(-600)])
    assert out[:, 0] == pytest.approx([4, 4, 4])


@pytest.mark.parametrize("retain,decay", [([0], [1]), ([True], [0]), ([True], [np.nan])])
def test_rejects_invalid_routes_or_decay(retain, decay):
    with pytest.raises(ValueError):
        routed_attention([[1]], [[1]], [[1]], [[1]], [[1]], retain, decay)


@pytest.mark.parametrize("feature", [1e-200, 1e200])
def test_extreme_linear_feature_products_remain_normalized(feature):
    out = routed_attention([[0]], [[0]], [[feature]], [[feature]],
                           [[3]], [False], [1])
    assert out[:, 0] == pytest.approx([3])


def test_extreme_linear_channels_and_exponential_branch_compete_on_common_scale():
    # The second query's linear weights are 2 and 1 despite very different
    # feature scales. The new exponential key contributes another unit.
    out = routed_attention(
        [[0], [0]], [[0], [0]], [[2e200, 1e-200]] * 2,
        [[1e-200, 1e200]] * 2, [[2], [10]], [False, True], [1, 1],
    )
    assert out[:, 0] == pytest.approx([2, 4])


def test_unrepresentable_exponential_logits_are_rejected():
    with pytest.raises(ValueError, match="exponential logits"):
        routed_attention([[1e200]], [[1e200]], [[1]], [[1]],
                         [[3]], [True], [1])
