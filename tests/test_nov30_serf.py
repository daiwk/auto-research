"""Endpoint conditioning, independent noise and exact detached SERF targets."""
import math

import pytest
import torch

from auto_research.foundation_models.serf import diagnostic, renoise, sample_times, serf_loss


def test_renoise_formula_endpoint_boundaries_and_sampling_detachment():
    x = torch.tensor([[2., -1.], [1., 3.]], requires_grad=True)
    noise = torch.tensor([[4., 2.], [-1., 4.]], requires_grad=True)
    t = torch.tensor([.25, .75], requires_grad=True)
    result = renoise(x, t, noise)
    assert torch.equal(result, torch.tensor([[3.5, 1.25], [.5, 3.25]]))
    assert not result.requires_grad
    assert torch.equal(renoise(x, torch.zeros(2), noise), noise)
    assert torch.equal(renoise(x, torch.ones(2), noise), x)
    assert torch.equal(x, torch.tensor([[2., -1.], [1., 3.]]))


def test_expected_conditional_moments_and_independent_endpoint_reuse():
    generator = torch.Generator().manual_seed(42)
    n = 16000
    endpoint = torch.tensor([[2., -1.]], dtype=torch.float64).expand(n, -1)
    t = torch.full((n,), .3, dtype=torch.float64)
    noise = torch.randn(n, 2, generator=generator, dtype=torch.float64)
    x = renoise(endpoint, t, noise)
    assert torch.allclose(x.mean(0), endpoint[0] * .3, atol=.02)
    assert torch.allclose(x.var(0), torch.full((2,), .7**2, dtype=torch.float64), atol=.015)
    other = renoise(endpoint, t, torch.randn(n, 2, generator=generator, dtype=torch.float64))
    assert not torch.equal(x, other)
    assert abs(float(((x[:, 0] - .6) * (other[:, 0] - .6)).mean())) < .02


def test_time_inverse_cdf_and_deterministic_local_seed():
    actual = sample_times(5, seed=42)
    expected = torch.rand(5, generator=torch.Generator().manual_seed(42), dtype=torch.float64).sqrt()
    assert torch.equal(actual, expected)
    times = sample_times(20000, seed=43)
    assert float(times.mean()) == pytest.approx(2 / 3, abs=.01)
    assert float((times <= .5).double().mean()) == pytest.approx(.25, abs=.01)


def test_loss_is_batch_mean_squared_norm_and_only_velocity_is_updated():
    velocity = torch.tensor([[1., 2.], [-1., 3.]], dtype=torch.float64, requires_grad=True)
    reference = torch.zeros_like(velocity, requires_grad=True)
    gradient = torch.ones_like(velocity, requires_grad=True)
    loss = serf_loss(velocity, reference, gradient)
    assert float(loss.detach()) == pytest.approx(4.5)
    loss.backward()
    assert torch.equal(velocity.grad, torch.tensor([[0., 1.], [-2., 2.]], dtype=torch.float64))
    assert reference.grad is gradient.grad is None
    assert not torch.allclose(loss, (velocity - 1).square().mean())


def test_finite_difference_gradient_multidimensional_latents():
    velocity = torch.arange(12, dtype=torch.float64).reshape(2, 2, 3).requires_grad_()
    reference, gradient = torch.zeros_like(velocity), torch.ones_like(velocity) * .4
    serf_loss(velocity, reference, gradient).backward()
    delta = torch.zeros_like(velocity)
    delta[1, 0, 2] = 1e-6
    estimate = (serf_loss(velocity.detach() + delta, reference, gradient)
                - serf_loss(velocity.detach() - delta, reference, gradient)) / 2e-6
    assert float(estimate) == pytest.approx(float(velocity.grad[1, 0, 2]), rel=1e-7)


@pytest.mark.parametrize("times", [torch.tensor([-.1, .5]), torch.tensor([.5, 1.1]),
                                   torch.tensor([float("nan"), .5]), torch.ones(2, 1)])
def test_invalid_times_rejected(times):
    with pytest.raises(ValueError):
        renoise(torch.ones(2, 3), times, torch.zeros(2, 3))


def test_shapes_nonfinite_and_integer_tensors_rejected():
    for inputs in [(torch.ones(2), torch.ones(2), torch.ones(2)),
                   (torch.ones(2, 3), torch.ones(2, 1), torch.ones(2, 3)),
                   (torch.ones(2, 3), torch.ones(2, 3), torch.full((2, 3), float("inf"))),
                   (torch.ones(2, 3, dtype=torch.int64), torch.ones(2, 3), torch.ones(2, 3))]:
        with pytest.raises(ValueError):
            serf_loss(*inputs)
    for bad in [0, -1, True, 1.5]:
        with pytest.raises(ValueError):
            sample_times(bad, seed=42)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    result = diagnostic(seed)
    assert all(result["checks"].values())
    assert result == diagnostic(seed)
    assert result["evaluation_tier"] == "l1_mechanism" and result["diagnostic_only"]
    assert all(math.isfinite(v) for v in result["metrics"].values())


@pytest.mark.parametrize("seed,device", [(True, "cpu"), (-1, "cpu"), (2**32, "cpu"), (42, "cuda")])
def test_invalid_execution(seed, device):
    with pytest.raises(ValueError):
        diagnostic(seed, device)
