import math
import pytest
import torch
from auto_research.post_training import dga, kpop_combined as kpop


def policy(p, q, u, a=1.0, delta=0.2):
    logs = [torch.tensor([x], dtype=torch.float64).log().requires_grad_() for x in (u, p, q)]
    loss, mask = kpop.kpop_loss(*logs, torch.tensor([a]), delta=delta, lower=0.1, upper=0.3)
    loss.backward()
    assert logs[1].grad is logs[2].grad is None
    return loss.item(), mask.item(), logs[0].grad.item()


def test_two_directions_and_endpoints():
    # KL(.01||.2)=.18 but KL(.2||.01)=.43. Both orientations reject.
    assert policy(0.01, 0.2, 0.2) == policy(0.2, 0.01, 0.01) == (0.0, False, 0.0)
    assert policy(1.0, 0.99, 0.99) == (0.0, False, 0.0)
    assert policy(1.0, 1.0, 1.0, delta=0) == (-1.0, True, -1.0)


def test_use_old_for_discrepancy_and_live_over_draw_for_gradient():
    value, kept, grad = policy(0.11, 0.1, 0.12)
    assert kept and value == pytest.approx(-1.2) and grad == pytest.approx(value)
    assert policy(0.2, 0.2, 0.01, -1.0, 0) == pytest.approx((0.9, True, 0.0))
    assert policy(0.2, 0.2, 0.99, -1.0, 0)[2] == pytest.approx(4.95)


def test_rejected_overflow_and_bad_inputs():
    x = torch.tensor([0.0])
    loss, mask = kpop.kpop_loss(x, x, x - 1000, x + 1, delta=0.2, lower=0.2, upper=0.2)
    assert loss.item() == 0 and not mask.item()
    with pytest.raises(ValueError):
        policy(0.1, 0.2, 0.1, delta=math.nan)
    with pytest.raises(ValueError):
        policy(0.1, 0.2, 1.1)


def test_group_ranking_and_ties():
    e = torch.tensor([[0.0, 1.0, 2.0], [3.0, 2.0, 1.0]], requires_grad=True)
    r = torch.tensor([[1.0, 0.0, 0.0], [1.0, 1.0, 1.0]])
    loss = dga.ranking_loss(e, r, beta=1.0)
    assert loss.item() == pytest.approx(sum(math.log1p(math.exp(-i)) for i in [1, 2]) / 2)
    loss.backward()
    assert not e.grad[1].any()
    assert dga.ranking_loss(e, r * 0, beta=1.0).item() == 0


@pytest.mark.parametrize("linear", [True, False])
def test_verifier_owns_sign_and_ties_keep_energy(linear):
    e = torch.tensor([[1.0, -1.0], [1.0, -1.0]], requires_grad=True)
    r = torch.tensor([[1.0, 0.0], [0.0, 0.0]])
    a, ess = dga.weights(
        e, r, r * 0, eta=1.0, energy_scale=2.0, format_weight=0.0, linearized=linear
    )
    assert not a.requires_grad and not a[0].any()
    assert a[1, 0].item() == pytest.approx(-2.0 if linear else -math.tanh(2))
    assert (ess < 2.0).all()


def test_clipping_global_std_and_identical_energy():
    e = torch.zeros(2, 10, dtype=torch.float64)
    args = dict(eta=1.0, energy_scale=1.0, format_weight=0.0)
    a, ess = dga.weights(e, e, e, **args)
    assert not a.any() and torch.allclose(ess, torch.full_like(ess, 10))
    e[0, 0] = 1
    a, _ = dga.weights(e, e * 0, e * 0, **args)
    assert (a[0, 1] - a[0, 0]).item() == pytest.approx(2.5 + 0.1 / math.sqrt(0.05 * 0.95))


def test_equal_mixture_for_negative_only():
    a = torch.tensor([[2.0, -1.0]], requires_grad=True)
    elbo = torch.ones_like(a, requires_grad=True)
    eubo = torch.zeros_like(a, requires_grad=True)
    loss = dga.alignment_loss(a, elbo, eubo, elbo.detach(), trust=0.25)
    loss.backward()
    assert loss.item() == 2 and a.grad is None
    assert elbo.grad.tolist() == [[2.0, -0.5]] and eubo.grad.tolist() == [[0.0, -0.5]]


@pytest.mark.parametrize("module", [kpop, dga])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(module, seed):
    assert all(module.diagnostic(seed)["checks"].values())


def test_near_endpoint_has_finite_reverse_kl():
    old = torch.tensor([-1e-17], dtype=torch.float64)
    q = torch.tensor([-0.001], dtype=torch.float64)
    _, keep = kpop.kpop_loss(q, old, q, torch.ones_like(q), delta=0.05, lower=0.2, upper=0.2)
    assert keep.item()
    assert kpop._binary_kl(q, old).item() == pytest.approx(0.03122058)


def test_fractional_reward_tie_keeps_both_directions():
    energy = torch.tensor([[0.0, 1.0, 2.0]])
    rewards = torch.full_like(energy, 0.9)
    a, _ = dga.weights(energy, rewards, energy * 0, eta=1.0, energy_scale=1.0, format_weight=0.0)
    assert a[0, 0] > 0 and a[0, 0] == -a[0, 2]
