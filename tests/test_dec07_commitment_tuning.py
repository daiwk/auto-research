import numpy as np
import pytest

from auto_research.post_training.commitment_tuning import commitment_loss, diagnostic, garl_gradient


def test_loss_endpoints_and_near_one_limit():
    log_success = np.array([-680.0, -2.0, -1e-18, 0.0])
    np.testing.assert_allclose(commitment_loss(log_success, 0), -np.expm1(log_success))
    np.testing.assert_array_equal(commitment_loss(log_success, 1), -log_success)
    np.testing.assert_allclose(commitment_loss(log_success, np.nextafter(1.0, 0.0)),
                               -log_success, rtol=1e-12, atol=0)


@pytest.mark.parametrize("q", [0.0, 0.5, 0.75, 1.0])
def test_garl_matches_paper_formula_and_keeps_both_score_terms(q):
    weights = np.array([0.1, 0.7, 0.35])
    rationale = np.array([[2.0, 0.0], [0.0, 3.0], [0.0, 4.0]])
    answer = np.array([[0.0, 0.4], [1.0, 0.0], [-2.0, 0.0]])
    expected = np.zeros(2)
    count = weights.size
    for index, weight in enumerate(weights):
        path = weight / weights.mean() ** q
        baseline = np.delete(weights, index).mean() ** (1 - q)
        expected -= (path - baseline) * rationale[index] + path * answer[index]
    expected /= count ** (q + 1)
    result = garl_gradient(np.log(weights), rationale, answer, commitment=q)
    np.testing.assert_allclose(result, expected)
    assert not np.allclose(result, garl_gradient(np.log(weights), rationale, answer * 0, commitment=q))
    assert not np.allclose(result, garl_gradient(np.log(weights), rationale * 0, answer, commitment=q))


def test_equal_weights_cancel_rationale_only():
    rationale = np.array([[1.0, 0.0], [2.0, 4.0]])
    answer = np.array([[0.5, 0.0], [0.0, -1.0]])
    np.testing.assert_allclose(garl_gradient([-1.0, -1.0], rationale, answer, commitment=0.75),
                               garl_gradient([-1.0, -1.0], rationale * 0, answer, commitment=0.75))


def test_log_space_preserves_q_one_weights_at_extremely_small_likelihood():
    np.testing.assert_allclose(
        garl_gradient([-1e300, -1e300], np.zeros((2, 2)), np.eye(2), commitment=1),
        [-0.25, -0.25],
    )


def test_leave_one_out_keeps_a_tiny_alternative_weight():
    # Isolate the excluded dominant sample via an answer-score cancellation.
    g = garl_gradient([0, -800], [[1], [0]], [[-1], [0]], commitment=0.995)
    baseline = np.exp((1 - 0.995) * -800) / 2 ** (1 + 0.995)
    np.testing.assert_allclose(g, [baseline], rtol=1e-12)


@pytest.mark.parametrize("log_weights, scores, q", [
    ([-1], [[0]], 0),
    ([-1, float("-inf")], [[0], [0]], 0),
    ([-1, 0.1], [[0], [0]], 0.5),
    ([-1, -2], [[float("nan")], [0]], 0.5),
    ([-1, -2], [[0]], 0.5),
    ([-1, -2], [[0], [0]], float("nan")),
])
def test_reject_invalid_estimator_inputs(log_weights, scores, q):
    with pytest.raises(ValueError):
        garl_gradient(log_weights, scores, scores, commitment=q)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_controls(seed):
    result = diagnostic(seed, device="cpu")
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"] and not result["formal_comparison"]
    assert all(result["checks"].values())


def test_diagnostic_rejects_cuda():
    with pytest.raises(ValueError):
        diagnostic(42, device="cuda")
