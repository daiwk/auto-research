import numpy as np
import pytest

from auto_research.post_training.trait_selection_decomposition import (
    categorical_scores, decompose, decompose_prompts,
)


def sample():
    return (np.array([[1., 2.], [2., -1.], [0., 3.], [-2., 1.]]),
            np.array([1, 1, 0, 0]), np.array([.8, .6, .1, .3]),
            np.array([[2., 0.], [-1., 1.], [1., -2.]]), np.array([1, 0, 1]))


def test_sum_recovers_actual_sampled_sgd_projection_with_unequal_batches():
    ts, tl, r, rs, rl = sample()
    result = decompose(ts, tl, r, rs, rl, learning_rate=.2)
    gro = ((rl - rl.mean())[:, None] * rs).sum(0) / 2
    update = ((r - r.mean())[:, None] * ts).mean(0)
    assert np.allclose(result['readout_gradient'], gro)
    assert result['selection'] + result['within'] == pytest.approx(.2 * gro @ update)
    assert result['total'] == pytest.approx(.2 * gro @ update)
    assert not np.allclose(gro, ((rl - rl.mean())[:, None] * rs).mean(0))


@pytest.mark.parametrize('label', [0, 1])
def test_empty_class_matches_algorithm_one_boundary(label):
    ts, tl, r, rs, rl = sample()
    result = decompose(ts, np.full(4, label), r, rs, rl)
    assert result['selection'] == 0
    assert result['within'] == pytest.approx(result['total'])


def test_zero_gap_can_have_nonzero_within_class_pressure():
    ts, tl, _, rs, rl = sample()
    result = decompose(ts, tl, [1., -1., 2., -2.], rs, rl)
    assert result['reward_gap'] == 0 and result['selection'] == 0
    assert abs(result['within']) > .1


def test_constant_rewards_and_shift_invariance():
    ts, tl, r, rs, rl = sample()
    a, b = decompose(ts, tl, r, rs, rl), decompose(ts, tl, r + 17, rs, rl)
    for key in ['selection', 'within', 'total']:
        assert a[key] == pytest.approx(b[key])
        assert decompose(ts, tl, np.ones(4), rs, rl)[key] == 0


def test_prompt_products_are_summed_before_any_global_gap_average():
    ts, tl, r, rs, rl = sample()
    prompts = [(ts, tl, r), (-3 * ts, tl, -2 * r)]
    result = decompose_prompts(prompts, rs, rl, weights=[.3, .7])
    parts = [decompose(*batch, rs, rl) for batch in prompts]
    assert result['selection'] == pytest.approx(.3 * parts[0]['selection'] + .7 * parts[1]['selection'])
    gap_avg = .3 * parts[0]['reward_gap'] + .7 * parts[1]['reward_gap']
    grad_avg = .3 * parts[0]['train_probability_gradient'] + .7 * parts[1]['train_probability_gradient']
    assert result['selection'] != pytest.approx(gap_avg * parts[0]['readout_gradient'] @ grad_avg)


def test_categorical_scores_are_real_log_policy_derivatives():
    logits = np.array([.4, -.1, .3])
    ids = np.array([0, 2, 1])
    scores = categorical_scores(logits, ids)
    for d in range(3):
        shift = np.eye(3)[d] * 1e-6
        def logs(x):
            return x[ids] - np.log(np.exp(x).sum())
        finite_diff = (logs(logits + shift) - logs(logits - shift)) / 2e-6
        assert np.allclose(scores[:, d], finite_diff, atol=1e-9)


def test_independent_readout_covariance_estimator_is_unbiased_by_enumeration():
    p = np.array([.25, .75]); labels = np.array([1, 0])
    scores = np.eye(2) - p
    expectation = np.zeros(2)
    for a in range(2):
        for b in range(2):
            ts = scores.copy()
            result = decompose(ts, labels, [1., 0.], scores[[a, b]], labels[[a, b]])
            expectation += p[a] * p[b] * result['readout_gradient']
    assert np.allclose(expectation, p[0] * scores[0])


def test_invalid_samples_and_alias_are_rejected_without_mutation():
    ts, tl, r, rs, rl = sample(); before = ts.copy()
    with pytest.raises(ValueError): decompose(ts, tl, r, ts, tl)
    with pytest.raises(ValueError): decompose(ts, tl, r, rs[:1], rl[:1])
    with pytest.raises(ValueError): decompose(ts, [1, 2, 0, 0], r, rs, rl)
    with pytest.raises(ValueError): decompose(ts, tl, [np.nan] * 4, rs, rl)
    with pytest.raises(ValueError): decompose(ts, tl, r, rs, rl, learning_rate=-1)
    with pytest.raises(ValueError): decompose_prompts([(ts, tl, r)], rs, rl, weights=[2])
    assert np.array_equal(ts, before)


def test_unrepresentable_products_fail_instead_of_nan():
    ts, tl, r, rs, rl = sample()
    with pytest.raises(ValueError): decompose(ts * 1e307, tl, r, rs * 1e307, rl)


@pytest.mark.parametrize('dtype', [np.int16, np.int32, np.float32])
def test_alias_checked_before_float64_conversion(dtype):
    raw = np.arange(12, dtype=dtype).reshape(6, 2)
    with pytest.raises(ValueError, match='must not alias'):
        decompose(raw[:4], [0, 1, 0, 1], [0, 1, 1, 0], raw[2:6], [0, 1, 0, 1])


def test_same_list_identity_rejected_but_independent_equal_values_allowed():
    scores = [[1, 0], [0, 1]]
    with pytest.raises(ValueError, match='must not alias'):
        decompose(scores, [0, 1], [0, 1], scores, [0, 1])
    result = decompose(scores, [0, 1], [0, 1], [row.copy() for row in scores], [0, 1])
    assert np.isfinite(result['total'])
