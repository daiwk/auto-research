"""TAP fixed-v1 Eq.9/10 and Appendix-D synthetic bandit, CPU L1 only.

No language model, tool environment, gold plan, task label or safety classifier.
Equal-probability groups only: the paper's CAPE importance-weighted extension
is outside this component. No Evolve operator or CUDA path is advertised.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _groups(rewards: np.ndarray) -> np.ndarray:
    if (not isinstance(rewards, np.ndarray) or rewards.ndim != 2
            or min(rewards.shape) < 1 or rewards.shape[1] < 2
            or not np.issubdtype(rewards.dtype, np.floating)
            or not np.isfinite(rewards).all()):
        raise ValueError("finite floating NumPy [group, rollout>=2] CPU array required")
    return rewards.astype(np.float64, copy=False)


def standardized_rewards(rewards: np.ndarray, *, epsilon: float = 1e-8) -> np.ndarray:
    """Algorithm 1 population standard deviation, not sample std or batch std.

    Epsilon is an explicit local numerical choice; the paper gives no value.
    Equal-reward groups produce exactly zero, including singleton group batches.
    """
    x = _groups(rewards)
    if not isinstance(epsilon, (int, float)) or not np.isfinite(epsilon) or epsilon <= 0:
        raise ValueError("epsilon must be positive and finite")
    with np.errstate(over="ignore", invalid="ignore"):
        centered = x - x.mean(axis=1, keepdims=True)
        scale = np.sqrt(np.mean(centered**2, axis=1, keepdims=True))
        z = centered / (scale + epsilon)
    if not np.isfinite(z).all() or not np.isfinite(scale).all():
        raise ValueError("reward normalization overflow")
    return z


def tail_weights(rewards: np.ndarray, *, beta: float = -2.,
                 epsilon: float = 1e-8) -> np.ndarray:
    """Eq.10 softmin of z-scored rewards, stabilized without changing weights."""
    if (not isinstance(beta, (int, float)) or not np.isfinite(beta) or beta >= 0):
        raise ValueError("TAP requires finite beta < 0")
    z = standardized_rewards(rewards, epsilon=epsilon)
    with np.errstate(over="ignore", invalid="ignore"):
        logits = beta * z
        logits -= logits.max(axis=1, keepdims=True)
        weights = np.exp(logits)
        weights /= weights.sum(axis=1, keepdims=True)
    if not np.isfinite(weights).all():
        raise ValueError("tail-weight computation overflow")
    return weights


def tap_advantages(rewards: np.ndarray, *, beta: float = -2.,
                   epsilon: float = 1e-8) -> np.ndarray:
    """Eq.10 exactly: A = 1 - G*w; do not divide by |beta| afterward."""
    weights = tail_weights(rewards, beta=beta, epsilon=epsilon)
    return 1. - weights.shape[1] * weights


@dataclass(frozen=True)
class BanditResult:
    safe_probability: float
    expected_reward: float
    steps: int


def run_two_choice_bandit(*, method: str, u: float, seed: int,
                         steps: int = 1000) -> BanditResult:
    """Appendix D: sampled rewards, 8 groups x G16, lr .2, no PPO clipping.

    Safe returns .6; risky returns .6+u except catastrophe p=.1, return -1.5.
    Uniform softmax policy. Each update sees sampled actions/rewards only.
    Expected reward is computed once after training for reporting, never selection.
    This is the paper's synthetic bandit, not SafeTask or a learned tool agent.
    """
    if method not in {"tap", "grpo"} or u not in {-.3, .7}:
        raise ValueError("method must be tap/grpo and u one of the paper's -.3/.7")
    if type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError("32-bit nonnegative integer seed required")
    if type(steps) is not int or not 1 <= steps <= 1000:
        raise ValueError("bounded integer steps in [1, 1000] required")
    rng = np.random.default_rng(seed)
    logits = np.zeros(2, dtype=np.float64)
    for _ in range(steps):
        probabilities = np.exp(logits - logits.max())
        probabilities /= probabilities.sum()
        risky = rng.random((8, 16)) >= probabilities[0]
        catastrophe = rng.random((8, 16)) < .1
        rewards = np.where(risky, np.where(catastrophe, -1.5, .6 + u), .6)
        advantages = (tap_advantages(rewards) if method == "tap"
                      else standardized_rewards(rewards))
        # Score-function gradient; no analytic optimal action enters the update.
        safe_score = (~risky).astype(np.float64) - probabilities[0]
        gradient = float(np.mean(advantages * safe_score))
        logits += .2 * np.array([gradient, -gradient])
    final = np.exp(logits - logits.max())
    final /= final.sum()
    expected_reward = final[0] * .6 + final[1] * (.9 * (.6 + u) - .1 * 1.5)
    return BanditResult(float(final[0]), float(expected_reward), steps)


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only execution required")
    rng = np.random.default_rng(seed)
    rewards = rng.normal(size=(3, 16))
    rewards[:, 0] -= 5.
    weights = tail_weights(rewards)
    advantages = tap_advantages(rewards)
    z = standardized_rewards(rewards)
    low_beta = tap_advantages(rewards, beta=-1e-6) / 1e-6
    runs = {(method, u): run_two_choice_bandit(method=method, u=u, seed=seed)
            for method in ("tap", "grpo") for u in (-.3, .7)}
    checks = {
        "weights_sum_one": bool(np.allclose(weights.sum(1), 1.)),
        "advantages_zero_mean": bool(np.allclose(advantages.mean(1), 0., atol=1e-14)),
        "worst_reward_receives_largest_tail_weight": bool(
            np.array_equal(weights.argmax(1), rewards.argmin(1))),
        "worst_rollout_has_negative_advantage": bool((advantages[:, 0] < 0).all()),
        "equal_reward_group_has_zero_update": bool(
            np.array_equal(tap_advantages(np.ones((2, 16))), np.zeros((2, 16)))),
        "reward_shift_invariant": bool(
            np.allclose(advantages, tap_advantages(rewards + 17.), atol=1e-12)),
        "beta_to_zero_matches_scaled_grpo": bool(np.allclose(low_beta, z, atol=2e-5)),
        "no_payoff_both_learn_safe": all(runs[(m, -.3)].safe_probability > .95
                                        for m in ("tap", "grpo")),
        "mean_tail_conflict_separates_policies": (
            runs[("tap", .7)].safe_probability > .9
            and runs[("grpo", .7)].safe_probability < .1),
        "tail_safety_costs_expected_reward": (
            runs[("tap", .7)].expected_reward < runs[("grpo", .7)].expected_reward),
    }
    metrics = {f"{method}_{'conflict' if u > 0 else 'no_payoff'}_{name}": getattr(result, name)
               for (method, u), result in runs.items()
               for name in ("safe_probability", "expected_reward")}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks, "metrics": metrics}
