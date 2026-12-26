import math

import pytest

torch = pytest.importorskip("torch")
from auto_research.post_training.cs_opd import deficit_event, diagnostic, response_mean, token_loss


def test_off_head_action_calibrates_without_joining_event():
    teacher = torch.tensor([2.0, 1.0, 0.0, -1.0], dtype=torch.double)
    rollout = torch.tensor([1.0, 0.0, 3.0, 0.0], dtype=torch.double)
    a, alpha, ids, target = deficit_event(teacher, rollout, 2, k=2)
    assert a < 0 and alpha == pytest.approx(math.sqrt(7 / 3))
    assert ids.tolist() == [0, 1]
    expected = teacher.softmax(0)[:3].sum() * (teacher[:3] * alpha).softmax(0)[:2].sum()
    assert target == pytest.approx(expected)


def test_conditional_allocation_is_free_and_only_current_differentiates():
    t = torch.zeros(4, dtype=torch.double, requires_grad=True)
    r = torch.tensor([0.1, 0.1, 0.4, 0.4], dtype=torch.double).log().requires_grad_()
    a, alpha, ids, mass = deficit_event(t, r, 3)
    assert a < 0 and alpha == 1 and ids.tolist() == [0, 1] and mass == 0.5
    x = torch.tensor([0.1, 0.2, 0.2, 0.5], dtype=torch.double).log().requires_grad_()
    y = torch.tensor([0.25, 0.05, 0.35, 0.35], dtype=torch.double).log()
    loss = token_loss(t, r, x, 3)
    assert loss.item() == pytest.approx(token_loss(t, r, y, 3).item())
    loss.backward()
    assert t.grad is None and r.grad is None
    assert x.grad.abs().sum() == pytest.approx(0.4)
    assert token_loss(t, r, torch.tensor([1000.0, 1000.0, -1000.0, -1000.0]), 3).isfinite()


def test_positive_clipping_neutral_and_masked_average():
    t, r = torch.tensor([3.0, 0.0]), torch.zeros(2)
    assert token_loss(t, r, t, 0) == pytest.approx(-1.2 * math.log(2 / (1 + math.exp(-3))))
    assert token_loss(t, t, r, 0) == 0
    assert (
        response_mean(
            torch.tensor([[2.0, 0.0], [3.0, 7.0]]), torch.tensor([[True, True], [True, False]])
        )
        == 2
    )
    with pytest.raises(ValueError):
        deficit_event(t, r, 2)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_descent(seed):
    assert all(diagnostic(seed)["checks"].values())
