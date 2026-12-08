import numpy as np
import pytest

from auto_research.post_training.react_opsd import (
    diagnostic,
    route_local_hints,
    sampled_token_distillation,
)


def test_teacher_hint_route_requires_marker_and_accepted_hint():
    sampled = ((2, 7, 3), (2, 3), (2, 7, 3), ())
    hints = ("accepted", "present but not triggered", None, "trigger absent")
    assert route_local_hints(sampled, hints, reconsider_token_id=7) == ("accepted", None, None, None)


def test_equal_and_negative_gaps_keep_the_signed_loss():
    result = sampled_token_distillation([[-3.0, -1.0]], [[-2.0, -1.0]], [[True, True]], beta=1.0)
    negative_weight = 1 / (1 + np.e)
    assert result.loss == pytest.approx(-negative_weight / 2)
    np.testing.assert_allclose(result.weights, [[negative_weight, 0.5]])


def test_gradient_is_only_the_detached_gate_times_negative_log_likelihood():
    teacher = np.array([[-1.0, -3.0], [-2.0, -1.0]])
    student = np.array([[-2.0, -2.0], [-4.0, -2.0]])
    mask = np.array([[True, False], [True, True]])
    direction = np.array([[2.0, 51.0], [-0.75, 3.0]])
    result = sampled_token_distillation(teacher, student, mask, beta=1.2)

    def loss_with_frozen_gate(delta):
        current = student + delta * direction
        return np.mean(result.weights[mask] * (teacher[mask] - current[mask]))

    epsilon = 1e-5
    reference = (loss_with_frozen_gate(epsilon) - loss_with_frozen_gate(-epsilon)) / (2 * epsilon)
    assert np.sum(result.student_logprob_gradient * direction) == pytest.approx(reference)
    assert result.weights[0, 1] == 0


def test_padded_or_conditioning_scores_are_ignored():
    result = sampled_token_distillation(
        [[np.inf, -2.0, -3.0], [np.nan, -1.0, -3.0]],
        [[np.nan, -3.0, -2.0], [np.inf, -4.0, np.nan]],
        [[False, True, True], [False, True, False]], beta=0.0,
    )
    assert result.loss == pytest.approx(0.5)
    np.testing.assert_allclose(result.weights, [[0, 0.5, 0.5], [0, 0.5, 0]])
    np.testing.assert_allclose(result.student_logprob_gradient, -result.weights / 3)


def test_extreme_gate_magnitudes_keep_the_loss_finite():
    result = sampled_token_distillation(
        [[-1e308, 0, 0]], [[0, -1e308, -1e308]], [[True, True, True]], beta=1e308,
    )
    assert result.loss == pytest.approx(2 * (1e308 / 3))
    np.testing.assert_array_equal(result.weights, [[0, 1, 1]])


@pytest.mark.parametrize("hints, marker", [((), 7), (("",), 7), (("valid",), -1)])
def test_rejects_invalid_hint_routing_contract(hints, marker):
    with pytest.raises(ValueError):
        route_local_hints(((7,),), hints, reconsider_token_id=marker)


@pytest.mark.parametrize("mask, beta", [([[False]], 1.0), ([[1]], 1.0), ([[True]], -1.0), ([[True]], np.inf)])
def test_rejects_undefined_mask_or_gate(mask, beta):
    with pytest.raises(ValueError):
        sampled_token_distillation([[-2.0]], [[-3.0]], mask, beta=beta)


@pytest.mark.parametrize("bad_score", [np.nan, -np.inf, 0.01])
def test_rejects_invalid_valid_token_scores(bad_score):
    with pytest.raises(ValueError):
        sampled_token_distillation([[-2.0]], [[bad_score]], [[True]], beta=1.0)


def test_rejects_unaligned_shapes():
    with pytest.raises(ValueError):
        sampled_token_distillation([[-2.0, -3.0]], [[-2.0]], [[True]], beta=2.0)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_seeded_diagnostic_contract(seed):
    result = diagnostic(seed)
    assert result["seed"] == seed
    assert result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"]
    assert not result["formal_comparison"]
    assert not result["promotion_eligible"]
    assert all(result["checks"].values())


def test_diagnostic_rejects_cuda():
    with pytest.raises(ValueError, match="CPU-only"):
        diagnostic(device="cuda")
