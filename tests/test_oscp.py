import json

import numpy as np
import pytest

from auto_research.agent_research.oscp import (
    StateChange,
    auxiliary_batch_loss,
    candidate_weights,
    diagnostic,
    serialize_ordered_target,
)


def test_suffix_keeps_both_reversals_and_groups_facts_per_transition():
    placed = ("in", "book", "shelf")
    held = ("holds", "book")
    changes = (StateChange(add=(placed,), remove=(held,)), StateChange(), StateChange(add=(held,), remove=(placed,)))
    assert json.loads(serialize_ordered_target(changes, start_step=0, successful=True)) == [
        {"add": [list(placed)], "remove": [list(held)]},
        {"add": [list(held)], "remove": [list(placed)]},
    ]
    assert json.loads(serialize_ordered_target(changes, start_step=1, successful=True)) == [
        {"add": [list(held)], "remove": [list(placed)]},
    ]


def test_success_with_only_no_changes_still_yields_empty_json_target():
    assert serialize_ordered_target((StateChange(),), start_step=0, successful=True) == "[]"


def test_failed_trajectory_yields_no_training_label():
    assert serialize_ordered_target((StateChange(add=(("held", "book"),)),), start_step=0, successful=False) is None


@pytest.mark.parametrize("start_step", [-1, 1, True])
def test_rejects_invalid_nonterminal_start(start_step):
    with pytest.raises(ValueError, match="nonterminal"):
        serialize_ordered_target((StateChange(),), start_step=start_step, successful=True)


def test_weight_normalization_counts_trajectories_not_prefixes():
    weights = candidate_weights(["a", "a", "a", "b", "b"], ["x", "x", "y", "x", "x"])
    np.testing.assert_allclose(weights, [5/7, 5/7, 5/7, 10/7, 10/7])
    assert weights.mean() == pytest.approx(1)


def test_empty_or_misaligned_candidate_pool():
    assert candidate_weights([], []).size == 0
    with pytest.raises(ValueError, match="align"):
        candidate_weights(["a"], [])


def test_loss_masks_prompt_and_divides_by_unweighted_target_tokens():
    weights = candidate_weights(["a", "a", "a", "b"], ["x", "x", "y", "z"])
    scores = [[np.inf, -2, -3], [np.nan, -4, np.inf]]
    mask = [[False, True, True], [False, True, False]]
    assert auxiliary_batch_loss(scores, mask, weights[[0, 3]]) == pytest.approx((0.8 * 5 + 1.6 * 4) / 3)


def test_single_selected_sample_keeps_eligible_pool_weight():
    weights = candidate_weights(["a", "a", "b"], ["x", "y", "z"])
    assert auxiliary_batch_loss([[-6]], [[True]], weights[[2]]) == pytest.approx(9)


def test_empty_auxiliary_batch_uses_zero():
    assert auxiliary_batch_loss(np.empty((0, 2)), np.empty((0, 2), dtype=bool), []) == 0


@pytest.mark.parametrize(
    "scores,mask,weights",
    [
        ([[-1]], [[False]], [1]),
        ([[-1]], [[1]], [1]),
        ([[-1]], [[True]], [0]),
        ([[-1]], [[True]], [np.nan]),
        ([[-1]], [[True]], [1, 1]),
        ([[np.nan]], [[True]], [1]),
        ([[0.5]], [[True]], [1]),
    ],
)
def test_undefined_auxiliary_inputs_are_rejected(scores, mask, weights):
    with pytest.raises(ValueError):
        auxiliary_batch_loss(scores, mask, weights)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_envelope(seed):
    result = diagnostic(seed)
    assert result["seed"] == seed
    assert result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"]
    assert all(result["checks"].values())
    assert np.isfinite(list(result["metrics"].values())).all()


def test_diagnostic_rejects_cuda():
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(device="cuda")
