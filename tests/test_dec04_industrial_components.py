"""Published-equation controls, not industrial models or production lift tests."""
from itertools import combinations

import numpy as np
import pytest

from auto_research.reproductions.moira_components import (
    fixed_indices, request_value, scenario_tokens, serving_resource_ratio, sparse_prefix_mixing,
)
from auto_research.reproductions.rada_components import (
    DualState, discount_guardrails, initial_state, shadow_scores, update_duals,
)
from auto_research.reproductions.real_rubric_components import select_confusion_cells, select_validated_patches


def test_real_discrepancy_is_weighted_and_per_industry_with_explicit_ties():
    rows = [("a", 0, 3), ("a", 0, 1), ("a", 0, 1), ("b", 2, 1), ("b", 3, 2), ("a", 1, 1)]
    r = select_confusion_cells(rows)
    assert r["a"]["cells"] == [{"cell": ("a", 0, 3), "count": 1}]
    assert len(r["b"]["cells"]) == 2
    blocked = select_confusion_cells(rows, excluded=[("a", 0, 3)])
    assert blocked["a"]["score"] == 2


def test_real_singleton_nonregression_precedes_best_subset_and_fewer_changes_tie():
    scores = {(): (60, 100), ("a",): (65, 100), ("b",): (59, 100), ("c",): (60, 100),
        ("a", "b"): (99, 100), ("a", "c"): (65, 100), ("b", "c"): (90, 100), ("a", "b", "c"): (100, 100)}
    r = select_validated_patches(["a", "b", "c"], scores)
    assert r["eligible_patch_ids"] == ("a", "c")
    assert r["optimal_sets"] == (("a",),)
    assert r["strict_improvement"] and not r["exclude_selected_cell"]


def test_real_equal_accuracy_empty_change_wins_and_excludes_cell():
    r = select_validated_patches(["a"], {(): (5, 10), ("a",): (5, 10)})
    assert r["optimal_sets"] == ((),) and r["exclude_selected_cell"]


@pytest.mark.parametrize("patches,scores", [
    (["a", "a"], {}), (["a", "b", "c", "d"], {}), (["a"], {(): (1, 2)}),
    (["a"], {(): (1, 2), ("a",): (2, 3)}), (["a"], {(): (3, 2), ("a",): (2, 2)}),
])
def test_real_rejects_incomplete_or_mixed_validation_evidence(patches, scores):
    with pytest.raises(ValueError):
        select_validated_patches(patches, scores)


def test_real_all_three_patch_interactions_are_enumerated():
    p = ["a", "b", "c"]
    scores = {s: (50 + len(s)**2, 100) for n in range(4) for s in combinations(p, n)}
    assert select_validated_patches(p, scores)["optimal_sets"] == (("a", "b", "c"),)


def test_moira_zero_logits_and_per_token_projectors():
    e = np.arange(16.).reshape(2, 8)
    p = np.stack([np.eye(4), 2 * np.eye(4)])
    tokens, gate = scenario_tokens(e, np.ones((2, 2)), np.zeros((2, 3)), np.zeros((3, 8)), p)
    assert np.array_equal(gate, np.ones_like(e))
    assert np.array_equal(tokens[:, 0], e[:, :4])
    assert np.array_equal(tokens[:, 1], 2 * e[:, 4:])


def test_moira_fixed_sparse_rows_without_replacement_but_cross_token_overlap_allowed():
    idx = fixed_indices(3, 2, 6, 8)
    assert np.array_equal(idx, fixed_indices(3, 2, 6, 8))
    assert all(set(row) == set(range(6)) for row in idx)
    x = np.arange(12.).reshape(2, 2, 3)
    p = np.arange(8.).reshape(2, 4)
    mixed = sparse_prefix_mixing(x, p, np.array([[0, 1], [0, 5]]), np.array([[3], [0]]))
    assert mixed.shape == x.shape
    assert np.array_equal(mixed[:, 0, :1], p[:, 3:4])
    assert np.array_equal(mixed[:, 1, 1:], x.reshape(2, -1)[:, [0, 5]])


def test_moira_rejects_per_token_duplicate_samples_and_wrong_prefix_budget():
    x, e = np.ones((1, 2, 3)), np.ones((1, 4))
    with pytest.raises(ValueError):
        sparse_prefix_mixing(x, e, [[0, 0], [1, 2]], [[0], [1]])
    with pytest.raises(ValueError):
        sparse_prefix_mixing(x, e, [[0, 1], [1, 2]], [[0, 1], [1, 2]])


def test_moira_values_are_historical_per_request_not_total_revenue():
    assert np.array_equal(request_value([100, 80], [100, 10]), [1., 8.])
    with pytest.raises(ValueError):
        request_value([1], [0])
    assert serving_resource_ratio(.2, .4582, 1.175) == pytest.approx(.2 / .4582 + .8 / 1.175)
    with pytest.raises(ValueError):
        serving_resource_ratio(.2, 0, 1)


def settings(horizon=3):
    return dict(horizon=horizon, target=2., residual_weight=.5, correction_clip=.5,
        learning_rates=[.1, .02], beta1=[.9, .8], beta2=[.99, .9], caps=[2., 2.], epsilon=1e-8)


def test_rada_correction_excludes_current_residual_and_debt_remains_raw():
    s0 = initial_state(2)
    s1, a = update_duals(s0, [2., .1], **settings())
    assert a["rho"] == 0 and s1.raw_fulfillment_debt == 2
    s2, b = update_duals(s1, [0., -.1], **settings())
    assert b["rho"] == .5  # clip(olddebt/(H-t),-1,1)*.5
    assert np.array_equal(b["corrected_residuals"], [.5, -.1])
    assert s2.raw_fulfillment_debt == 2
    assert np.array_equal(s0.multipliers, [0., 0.])


def test_rada_amsgrad_bias_correction_matches_independent_equations():
    s0 = initial_state(2)
    s1, _ = update_duals(s0, [2., .5], **settings())
    expected = np.array([.1, .02]) * np.array([2., .5]) / (np.array([2., .5]) + 1e-8)
    assert np.allclose(s1.multipliers, expected)
    s2, r = update_duals(s1, [-.5, -.5], **settings())
    g = r["corrected_residuals"]
    m = np.array([.9, .8]) * s1.first_moment + np.array([.1, .2]) * g
    b2 = np.array([.99, .9])
    v = b2 * s1.second_moment + (1 - b2) * g**2
    maximum = np.maximum(s1.max_second_moment, v)
    expected2 = np.clip(s1.multipliers + np.array([.1, .02]) * (m / (1 - np.array([.9, .8])**2)) /
        (np.sqrt(maximum / (1 - np.array([.99, .9])**2)) + 1e-8), 0, 2)
    assert np.allclose(s2.multipliers, expected2)
    assert np.array_equal(s2.max_second_moment, maximum)


def test_rada_end_of_horizon_and_invalid_state_fail_closed():
    s = initial_state(2)
    s, _ = update_duals(s, [1., 0.], **settings(1))
    with pytest.raises(ValueError):
        update_duals(s, [1., 0.], **settings(1))
    invalid = DualState(np.zeros(2), np.zeros(2), np.ones(2), np.zeros(2))
    with pytest.raises(ValueError):
        update_duals(invalid, [1., 0.], **settings())


def test_rada_guardrail_equivalence_and_zero_reference_omission():
    r = np.array([.2, .3, .4])
    z = np.array([1, 2, 3])
    a = np.array([2., 4., 8.])
    result = discount_guardrails(r, z, a, .95)
    assert np.array_equal(result["pairs"], [1, 2])
    assert np.allclose(result["beta"], [.475, .475])
    assert np.allclose(result["coefficients"][:, 0], [.2, -.1425, 0.])
    assert np.allclose(result["per_batch_bounds"], [.1, .2])
    empty = discount_guardrails(r, z, [2., 0., 8.], .95)
    assert empty["coefficients"].shape == (3, 0)
    assert np.allclose(shadow_scores(r, [.01, .02, .03], empty["coefficients"], [1.]), r - [.01, .02, .03])


@pytest.mark.parametrize("fn,args", [
    (request_value, ([np.nan], [1])), (serving_resource_ratio, (True, 1, 0)),
    (discount_guardrails, ([.1], [1], [1., 1.], 1.1)),
    (shadow_scores, ([.1], [-1.], [[0.]], [1., 1.])),
])
def test_nonfinite_or_invalid_protocols_are_rejected(fn, args):
    with pytest.raises(ValueError):
        fn(*args)
