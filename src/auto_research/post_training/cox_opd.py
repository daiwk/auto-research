"""CPU reference for Cox-OPD credit and a fixed-rollout loss (2612.12553v2)."""

from __future__ import annotations

import math

import numpy as np
from numpy.typing import ArrayLike, NDArray


REQUIRES_GPU_VALIDATION = False


def survival_credit(
    sampled_log_ratios: ArrayLike, *, beta: float = 3.0, shape: float = 2.0,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Return survival weights and fixed advantages for one completed rollout.

    Input is the cached student-minus-teacher log probability at each sampled
    token, without prompt tokens or padding. The realized length is the horizon.
    The current token's own deviation can only influence later weights.
    """
    log_ratios = np.asarray(sampled_log_ratios, dtype=np.float64)
    if log_ratios.ndim != 1 or not log_ratios.size or not np.isfinite(log_ratios).all():
        raise ValueError("expected one nonempty rollout of finite sampled log-ratios")
    if not math.isfinite(beta) or beta < 0 or not math.isfinite(shape) or shape < 1:
        raise ValueError("beta must be finite and nonnegative, shape finite and at least one")

    steps = np.arange(1, log_ratios.size, dtype=np.float64)
    deviation = -np.expm1(-np.maximum(log_ratios[:-1], 0.0))
    with np.errstate(divide="ignore", over="ignore", under="ignore"):
        # The baseline decrement divided by the preceding survival is the
        # conditional failure probability. Keep tiny decrements in log space
        # so deviation can rescale them before rounding the hazard rate.
        log_failure_mass = shape * np.log(steps / log_ratios.size)
        log_previous_mass = np.concatenate(([-np.inf], log_failure_mass))[:-1]
        log_decrement = log_failure_mass + np.log(-np.expm1(shape * np.log1p(-1.0 / steps)))
        log_failure = log_decrement - np.log1p(-np.exp(log_previous_mass))
        failure = np.exp(log_failure)
        log_increment = np.where(failure == 0, log_failure, np.log(-np.log1p(-failure)))
        hazard = np.exp(log_increment + beta * deviation)
        cumulative = np.concatenate(([0.0], np.cumsum(hazard)))
        weights = np.exp(-cumulative)
    return weights, -weights * log_ratios


def clipped_rollout_loss(
    policy_ratios: ArrayLike, advantages: ArrayLike, *, epsilon: float = 0.2,
) -> float:
    """Return the negated clipped surrogate sum for one rollout (Eq. 3)."""
    ratios = np.asarray(policy_ratios, dtype=np.float64)
    credit = np.asarray(advantages, dtype=np.float64)
    if (
        ratios.ndim != 1 or not ratios.size or credit.shape != ratios.shape
        or not np.isfinite(ratios).all() or np.any(ratios < 0)
        or not np.isfinite(credit).all()
        or not math.isfinite(epsilon) or not 0 <= epsilon < 1
    ):
        raise ValueError("expected aligned finite vectors, nonnegative ratios and 0 <= epsilon < 1")
    # Select the smaller product by the advantage sign before multiplication.
    effective = np.where(credit >= 0, np.minimum(ratios, 1 + epsilon), np.maximum(ratios, 1 - epsilon))
    with np.errstate(over="ignore", invalid="ignore"):
        loss = -float(np.sum(effective * credit))
    if not math.isfinite(loss):
        raise ValueError("clipped loss is not representable as float64")
    return loss


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Compare with direct prefix sums and a clipping control on given scores."""
    if device != "cpu":
        raise ValueError("Cox-OPD credit is CPU-only")
    rng = np.random.default_rng(seed)
    log_ratios = rng.normal(size=7)
    ratios = rng.uniform(.4, 1.7, size=7)
    weights, advantages = survival_credit(log_ratios)
    baseline = 1 - (np.arange(7) / 7) ** 2
    increments = -np.diff(np.log(baseline))
    deviations = np.maximum(1 - np.exp(-log_ratios), 0)
    explicit = np.array([math.exp(-sum(increments[:i] * np.exp(3 * deviations[:i]))) for i in range(7)])
    changed = log_ratios.copy()
    changed[-1] += 5
    last_changed, _ = survival_credit(changed)
    loss = clipped_rollout_loss(ratios, advantages)
    direct_loss = -float(np.sum(np.minimum(ratios * -explicit * log_ratios,
                                          np.clip(ratios, .8, 1.2) * -explicit * log_ratios)))
    error = float(np.max(np.abs(explicit - weights)))
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "weights_match_explicit_prior_prefix": error < 1e-12,
            "last_deviation_cannot_change_any_weight": bool(np.array_equal(last_changed, weights)),
            "unit_first_weight_and_positive_tail": bool(weights[0] == 1 and 0 < weights[-1] < 1),
            "clipped_surrogate_matches_direct_products": abs(loss - direct_loss) < 1e-12,
        },
        "metrics": {
            "max_weight_error": error, "last_weight": float(weights[-1]),
            "clipped_rollout_loss": loss,
        },
    }
