"""Full-vocabulary KL direction, gradient isolation, response weighting and selection."""
import math

import pytest
import torch

from auto_research.post_training.abstention_opsd import (
    ExampleRollouts, diagnostic, disagreement_score, reverse_kl_loss,
    select_example, token_reverse_kl,
)


def logits(probabilities):
    return torch.tensor(probabilities, dtype=torch.float64).log()


def test_reverse_direction_full_vocabulary_and_analytic_logit_gradient():
    p, q = [.7, .2, .1], [.2, .3, .5]
    student = logits(p).requires_grad_()
    teacher = logits(q).requires_grad_()
    loss = token_reverse_kl(student, teacher)
    expected = sum(x * math.log(x / y) for x, y in zip(p, q, strict=True))
    assert float(loss.detach()) == pytest.approx(expected)
    assert expected != pytest.approx(sum(y * math.log(y / x) for x, y in zip(p, q, strict=True)))
    loss.backward()
    assert student.grad.tolist() == pytest.approx([x * (math.log(x / y) - expected) for x, y in zip(p, q, strict=True)])
    assert teacher.grad is None
    assert float(student.grad.sum()) == pytest.approx(0, abs=1e-15)


def test_finite_difference_gradient_and_shift_invariance():
    s = torch.tensor([1., -.7, .2], dtype=torch.float64, requires_grad=True)
    t = torch.tensor([-.3, .4, .8], dtype=torch.float64)
    token_reverse_kl(s, t).backward()
    for i in range(3):
        delta = torch.zeros_like(s)
        delta[i] = 1e-6
        fd = (token_reverse_kl(s.detach() + delta, t) - token_reverse_kl(s.detach() - delta, t)) / 2e-6
        assert float(fd) == pytest.approx(float(s.grad[i]), rel=1e-7, abs=1e-9)
    assert torch.allclose(token_reverse_kl(s, t), token_reverse_kl(s + 1000, t - 1000))
    assert torch.isfinite(token_reverse_kl(s * 1e4, t * 1e4))


def test_per_completion_not_pooled_tokens_and_padding_has_no_gradient():
    s = torch.zeros(2, 3, 2, dtype=torch.float64, requires_grad=True)
    t = torch.tensor([[[3., 0.]] * 3, [[0., 0.]] * 3], dtype=torch.float64)
    mask = torch.tensor([[True, False, False], [True, True, True]])
    loss = reverse_kl_loss(s, t, mask)
    per = token_reverse_kl(s, t)
    expected = (per[0, 0] + per[1].mean()) / 2
    pooled = (per * mask).sum() / mask.sum()
    assert torch.allclose(loss, expected) and not torch.allclose(loss, pooled)
    loss.backward()
    assert torch.equal(s.grad[0, 1:], torch.zeros_like(s.grad[0, 1:]))
    assert torch.allclose(reverse_kl_loss(s.detach().flip(-1), t.flip(-1), mask), loss.detach())


def batch(delta=0., closed=(True,) * 4):
    student = torch.zeros(4, 2, 2, dtype=torch.float64)
    teacher = student.clone()
    teacher[..., 0] = delta
    return ExampleRollouts(student, teacher, torch.ones(4, 2, dtype=torch.bool), closed)


def test_initial_selector_uses_four_equal_rollout_means_no_labels():
    picked, scores = select_example({"low": batch(.2), "high": batch(2)})
    assert picked == "high" and scores["high"] > scores["low"] > 0
    assert disagreement_score(batch()) == 0
    assert select_example({"b": batch(), "a": batch()})[0] == "a"
    for invalid in [(), (True,) * 3, (True, True, True, False), (1,) * 4]:
        with pytest.raises(ValueError, match="four closed"):
            disagreement_score(batch(closed=invalid))
    with pytest.raises(ValueError):
        select_example({})
    with pytest.raises(ValueError):
        select_example({"": batch()})


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), -float("inf")])
def test_nonfinite_rejected_before_loss(bad):
    b = batch()
    b.student[0, 0, 0] = bad
    with pytest.raises(ValueError, match="finite"):
        disagreement_score(b)


def test_shape_mask_empty_and_integer_input_rejection():
    b = batch()
    invalid = [torch.zeros(4, 2, dtype=torch.bool), torch.ones(4, 2),
               torch.zeros(4, 2, dtype=torch.bool), torch.ones(3, 2, dtype=torch.bool)]
    for mask in invalid:
        with pytest.raises(ValueError):
            reverse_kl_loss(b.student, b.teacher, mask)
    with pytest.raises(ValueError):
        token_reverse_kl(torch.ones(2, dtype=torch.int64), torch.zeros(2))
    with pytest.raises(ValueError):
        token_reverse_kl(torch.empty(0, 1), torch.empty(0, 1))
    with pytest.raises(ValueError):
        reverse_kl_loss(b.student, b.teacher[..., :1], b.completion)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostic_contract(seed):
    result = diagnostic(seed)
    assert all(result["checks"].values())
    assert result == diagnostic(seed)
    assert result["evaluation_tier"] == "l1_mechanism" and result["diagnostic_only"]
    assert all(math.isfinite(x) for x in result["metrics"].values())


@pytest.mark.parametrize("seed,device", [(True, "cpu"), (-1, "cpu"), (2**32, "cpu"), (42, "cuda")])
def test_invalid_execution_rejected(seed, device):
    with pytest.raises(ValueError):
        diagnostic(seed, device)
