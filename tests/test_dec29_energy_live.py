import math

import numpy as np
import pytest
import torch

from auto_research.post_training import espot, live_opd


def test_energy_reference_sets_and_distances():
    v = np.eye(3)
    out = espot.energy_advantages(["a", "a", "b"], v, {"a": 1, "b": 3}, {"a": v[:1], "b": v[2:]})
    np.testing.assert_allclose(out.rating, [-0.25, -0.25, 0.75])
    np.testing.assert_allclose(out.text, [math.sqrt(2), 0, 0])
    assert out.text_defined.tolist() == [True, True, False]
    # Centering over only the defined subset gives +1 and -1.
    assert out.reward[0] - out.reward[1] == pytest.approx(1.6)
    assert out.reward[2] == pytest.approx(0.2 * math.sqrt(2))


def test_missing_text_still_counts_and_invalid_samples_get_penalty():
    out = espot.energy_advantages(["a", "a", "c", None], np.eye(4), {"a": 1, "b": 3}, {})
    np.testing.assert_allclose(out.rating, [-1 / 12, -1 / 12, 0, 0])
    assert not out.text_defined.any() and out.reward[-1] == -10
    assert out.advantage.sum() == pytest.approx(0)


@pytest.mark.parametrize("labels", [[None, None], ["a", "a"]])
def test_constant_group(labels):
    out = espot.energy_advantages(labels, np.eye(2), {"a": 2}, {})
    assert not out.advantage.any()


@pytest.mark.parametrize(
    "v,counts,refs",
    [
        (np.zeros((2, 2)), {"a": 1}, {}),
        (np.eye(2), {}, {}),
        (np.eye(2), {"a": 1}, {"a": np.eye(2)}),
        (np.eye(2), {"a": 1}, {"a": np.eye(3)}),
    ],
)
def test_bad_reference_set(v, counts, refs):
    with pytest.raises(ValueError):
        espot.energy_advantages(["a", "b"], v, counts, refs)


@pytest.mark.parametrize("alpha", [0.0, 0.5, 1.0, 1.25, 2.0])
def test_live_exact_gradient_for_distinct_teacher_and_nonuniform_draws(alpha):
    # Four draws from q=(.25,.75) represented with their exact frequencies.
    logits = torch.tensor([1.0, 2.0], dtype=torch.float64, requires_grad=True)
    p = logits.log_softmax(0)
    q = torch.tensor([0.25, 0.75], dtype=p.dtype).log()
    t = torch.tensor([0.7, 0.3], dtype=p.dtype).log()
    ix = [0, 1, 1, 1]
    loss = live_opd.live_opd_loss(p[ix], t[ix], q[ix], alpha=alpha, weighting="exact")
    observed = torch.autograd.grad(loss, logits, retain_graph=True)[0]
    kl = (p.exp() * ((p - t) - (1 - alpha) * (p - q))).sum()
    torch.testing.assert_close(observed, torch.autograd.grad(kl, logits)[0])


def test_live_truncation_and_detachment():
    p, t, q = [torch.tensor([x, float("nan")], requires_grad=True) for x in (-2.0, -1.0, -1000.0)]
    mask = torch.tensor([True, False])
    live_opd.live_opd_loss(p, t, q, alpha=1, valid=mask).backward()
    assert p.grad.tolist() == [-2.0, 0.0]
    assert t.grad is None and q.grad is None
    with pytest.raises(ValueError):
        live_opd.live_opd_loss(p, t, q, valid=mask, weighting="exact")


@pytest.mark.parametrize(
    "args", [{"valid": torch.tensor([False])}, {"alpha": float("nan")}, {"weighting": "ppo"}]
)
def test_invalid_live_inputs(args):
    x = torch.zeros(1)
    with pytest.raises(ValueError):
        live_opd.live_opd_loss(x, x, x, **args)


@pytest.mark.parametrize("module", [espot, live_opd])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_controls(module, seed):
    assert all(module.diagnostic(seed)["checks"].values())


def test_equal_rational_rating_scores_do_not_amplify_roundoff():
    out = espot.energy_advantages(["a", "a", "b", "c"], np.eye(4), {"a": 5, "b": 2, "c": 2}, {})
    np.testing.assert_array_equal(out.rating, np.full(4, 2 / 9))
    assert not out.advantage.any()
