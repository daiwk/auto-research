"""SERF Eq.5 / Algorithm 1 CPU endpoint-target kernel (2611.36026v1).

Independent re-noising and detached reference + endpoint-gradient regression.
The analytic constant-velocity control is not an image generator, learned
reward, SD3.5 fine-tuning, stochastic-control optimum or capability evidence.
"""
from __future__ import annotations

import torch

REQUIRES_GPU_VALIDATION = False


def _finite_cpu(value: torch.Tensor, name: str) -> None:
    if (not isinstance(value, torch.Tensor) or value.device.type != "cpu"
            or not value.is_floating_point() or not torch.isfinite(value).all()):
        raise ValueError(f"{name} must be a finite floating CPU tensor")


def _seed(seed: int) -> int:
    if type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError("seed must be a 32-bit nonnegative integer")
    return seed


def sample_times(batch_size: int, *, seed: int) -> torch.Tensor:
    """Inverse-CDF sampling for paper default p(t)=2t, not uniform t."""
    if type(batch_size) is not int or batch_size < 1:
        raise ValueError("positive integer batch size required")
    generator = torch.Generator(device="cpu").manual_seed(_seed(seed))
    return torch.rand(batch_size, generator=generator, dtype=torch.float64).sqrt()


def renoise(endpoints: torch.Tensor, times: torch.Tensor, noise: torch.Tensor) -> torch.Tensor:
    """Draw x_t=t*x_1+(1-t)*epsilon with independent externally supplied noise.

    Independence and current-policy origin are caller responsibilities.
    Sampling inputs are detached as in Alg.1; no trajectory BPTT is created.
    """
    for value, name in [(endpoints, "endpoints"), (times, "times"), (noise, "noise")]:
        _finite_cpu(value, name)
    if endpoints.ndim < 2 or min(endpoints.shape) < 1 or noise.shape != endpoints.shape:
        raise ValueError("nonempty [batch, ...features] endpoints and matching noise required")
    if times.shape != (endpoints.shape[0],) or not ((times >= 0) & (times <= 1)).all():
        raise ValueError("one time in [0,1] per endpoint required")
    t = times.detach().reshape((-1,) + (1,) * (endpoints.ndim - 1))
    return t * endpoints.detach() + (1 - t) * noise.detach()


def serf_loss(predicted_velocity: torch.Tensor, reference_velocity: torch.Tensor,
              endpoint_reward_gradient: torch.Tensor) -> torch.Tensor:
    """Eq.5: batch mean squared Euclidean norm with fully detached targets."""
    for value, name in [(predicted_velocity, "velocity"), (reference_velocity, "reference"),
                        (endpoint_reward_gradient, "reward gradient")]:
        _finite_cpu(value, name)
    if (predicted_velocity.ndim < 2 or min(predicted_velocity.shape) < 1
            or predicted_velocity.shape != reference_velocity.shape
            or predicted_velocity.shape != endpoint_reward_gradient.shape):
        raise ValueError("all velocity/gradient tensors must have matching nonempty [batch,...] shape")
    target = (reference_velocity + endpoint_reward_gradient).detach()
    return (predicted_velocity - target).square().flatten(1).sum(1).mean()


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    _seed(seed)
    if device != "cpu":
        raise ValueError("CPU-only execution required")
    generator = torch.Generator(device="cpu").manual_seed(seed)
    noise0 = torch.randn(8, 2, generator=generator, dtype=torch.float64)
    reference = torch.tensor([.2, -.1], dtype=torch.float64, requires_grad=True)
    theta = torch.zeros(2, dtype=torch.float64, requires_grad=True)
    # Analytic ODE dx/dt=reference+theta from t=0 to 1, no model inference.
    endpoints = (noise0 + reference.detach() + theta.detach()).requires_grad_()
    reward_direction = torch.tensor([.4, -.3], dtype=torch.float64)
    gradient = torch.autograd.grad((endpoints * reward_direction).sum(), endpoints,
                                   create_graph=True)[0].clone().requires_grad_()
    times = sample_times(8, seed=seed)
    noise1 = torch.randn(8, 2, generator=generator, dtype=torch.float64)
    noise2 = torch.randn(8, 2, generator=generator, dtype=torch.float64)
    state1, state2 = renoise(endpoints, times, noise1), renoise(endpoints, times, noise2)
    velocity = (reference.detach() + theta).expand_as(endpoints)
    loss = serf_loss(velocity, reference.expand_as(endpoints), gradient)
    loss.backward()
    updated = theta.detach() - .1 * theta.grad
    after = serf_loss((reference.detach() + updated).expand_as(endpoints),
                      reference.expand_as(endpoints), gradient)
    expected = 2 * (theta.detach() - reward_direction)
    checks = {
        "analytic_gradient_exact": bool(torch.allclose(theta.grad, expected)),
        "reference_frozen": reference.grad is None,
        "reward_target_frozen": gradient.grad is None,
        "endpoint_sampling_frozen": endpoints.grad is None and not state1.requires_grad,
        "fresh_noise_changes_intermediate_state": not torch.equal(state1, state2),
        "endpoint_reused_without_mutation": bool(torch.equal(endpoints.detach(), noise0 + reference.detach())),
        "gradient_step_reduces_surrogate": bool(after < loss),
        "t_zero_is_noise": bool(torch.equal(renoise(endpoints, times * 0, noise1), noise1)),
        "t_one_is_endpoint": bool(torch.equal(renoise(endpoints, times * 0 + 1, noise1), endpoints.detach())),
    }
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks,
            "metrics": {"surrogate_before": float(loss.detach()), "surrogate_after": float(after.detach()),
                        "independent_state_distance": float((state1 - state2).square().sum().sqrt()),
                        "sampled_time_mean": float(times.mean())}}
