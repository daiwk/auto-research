"""CPU reference for DAVPO's two credit horizons (fixed v1, Eqs. 6–10)."""
from __future__ import annotations

import math

import numpy as np
from numpy.typing import ArrayLike, NDArray


REQUIRES_GPU_VALIDATION = False


def _weighted_return(rewards, reliability, gamma):
    if gamma == 0:
        if np.any(reliability[0] == 0):
            raise ValueError("zero reliability mass in a return")
        return rewards[:, 0, :]
    with np.errstate(divide="ignore", under="ignore"):
        steps = np.arange(len(reliability))[:, None]
        scores = np.log(reliability) + math.log(gamma) * steps
        maxima = scores.max(axis=0)
        if not np.isfinite(maxima).all():
            raise ValueError("zero reliability mass in a return")
        weights = np.exp(scores - maxima)
        weights /= weights.sum(axis=0)
    # Normalize rewards before summation so a large but finite common
    # reward cannot overflow while evaluating a convex average.
    used = np.where(weights > 0, rewards, 0.0)
    scale = np.abs(used).max(axis=1, keepdims=True)
    scaled = np.divide(used, scale, out=np.zeros_like(used), where=scale > 0)
    mean = np.sum(scaled * weights, axis=1)
    return np.clip(mean, -1.0, 1.0) * scale[:, 0, :]


def _gated_z(returns, noise_scale, stabilizer):
    scale = np.max(np.abs(returns), axis=0)
    scale = np.where(scale > 0, scale, 1.0)
    normalized = returns / scale
    centered = normalized - normalized.mean(axis=0)
    std = np.sqrt(np.mean(centered ** 2, axis=0))
    with np.errstate(over="ignore", under="ignore"):
        gate = np.divide(std, std + noise_scale / scale,
                         out=np.zeros_like(std), where=std > 0)
        relative = np.divide(centered, std + stabilizer / scale,
                             out=np.zeros_like(centered), where=std > 0)
    return gate * relative


def dual_horizon_advantages(
    rewards: ArrayLike,
    reliability: ArrayLike,
    noise_scale: ArrayLike,
    component_mix: ArrayLike,
    *,
    window: int,
    gamma: float,
    short_scale: float,
    stabilizer: float,
    clip: float,
) -> NDArray[np.float64]:
    """Calculate [rollout, window] advantages from supplied continuation scores.

    Rewards have axes [rollout, chunk, component]. The first chunk is the start
    of the training window. Reliability is shared over rollouts and covers the
    entire continuation [chunk, component], including chunks beyond the window.
    """
    r, w, noise, mix = (np.asarray(x, dtype=np.float64)
                         for x in (rewards, reliability, noise_scale, component_mix))
    if r.ndim != 3 or r.shape[0] < 2 or not r.shape[1] or not r.shape[2]:
        raise ValueError("rewards require at least two rollouts and nonempty chunk/component axes")
    if w.shape != r.shape[1:] or noise.shape != (r.shape[2],) or mix.shape != noise.shape:
        raise ValueError("reliability and component settings must align with rewards")
    if not all(np.isfinite(x).all() for x in (r, w, noise, mix)) or any(
        np.any(x < 0) for x in (w, noise, mix)
    ):
        raise ValueError("finite rewards and finite nonnegative weights/noise required")
    if np.any(mix > 1) or not math.isclose(float(mix.sum()), 1.0, rel_tol=0, abs_tol=1e-12):
        raise ValueError("component weights must sum to one")
    if (
        type(window) is not int or not 1 <= window <= r.shape[1]
        or not all(math.isfinite(x) for x in (gamma, short_scale, stabilizer, clip))
        or not 0 <= gamma <= 1 or short_scale < 0 or stabilizer <= 0 or clip < 0
    ):
        raise ValueError("invalid window or horizon settings")

    long_z = _gated_z(_weighted_return(r, w, 1.0), noise, stabilizer)
    short_returns = np.stack([_weighted_return(r[:, i:, :], w[i:], gamma)
                              for i in range(window)], axis=1)
    short_z = _gated_z(short_returns, noise, stabilizer)
    with np.errstate(over="ignore"):
        # Mix before multiplying omega to avoid overflowing two large terms
        # which could cancel. Clipping is applied once to the combined score.
        combined = (long_z @ mix)[:, None] + short_scale * (short_z @ mix)
    return np.clip(combined, -clip, clip)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("DAVPO credit reference is CPU-only")
    rng = np.random.default_rng(seed)
    rewards = rng.normal(size=(4, 6, 2))
    reliability = rng.uniform(.25, 1, size=(6, 2))
    noise = np.array([.1, .3])
    mix = np.array([.75, .25])
    settings = dict(window=3, gamma=.4, short_scale=.6, stabilizer=.005, clip=.8)
    actual = dual_horizon_advantages(rewards, reliability, noise, mix, **settings)

    def direct(weights, values):
        mean = weights.sum(axis=0)
        u = (weights * values).sum(axis=1) / mean
        std = u.std(axis=0)
        return (std / (std + noise)) * (u - u.mean(axis=0)) / (std + .005)

    long = direct(reliability, rewards)
    manual = []
    for i in range(3):
        weights = .4 ** np.arange(6 - i)[:, None] * reliability[i:]
        manual.append(np.clip((long + .6 * direct(weights, rewards[:, i:])) @ mix, -.8, .8))
    error = float(np.max(np.abs(actual - np.stack(manual, axis=1))))
    tied = dual_horizon_advantages(np.broadcast_to(rewards[:1], rewards.shape),
                                   reliability, noise, mix, **settings)
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {"equations_match_explicit_horizons": error < 1e-12,
                   "all_tied_rollouts_have_zero_credit": bool(np.all(tied == 0))},
        "metrics": {"max_absolute_error": error, "max_abs_advantage": float(np.max(np.abs(actual))),
                    "clipped_entries": int(np.count_nonzero(np.abs(actual) == .8))},
    }
