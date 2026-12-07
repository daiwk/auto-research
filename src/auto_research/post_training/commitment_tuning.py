"""CPU numerical kernels for 2604.25907v3, Eq. (1) and GARL Algorithm 1.

Callers supply teacher-forced log likelihoods and score gradients from sampled
rationales. This module does not sample from or update a language model.
"""

from __future__ import annotations

import math

import numpy as np

REQUIRES_GPU_VALIDATION = False


def _log_probabilities(values):
    values = np.asarray(values, dtype=np.float64)
    if not values.size or not np.isfinite(values).all() or (values > 0).any():
        raise ValueError("finite, nonpositive log probabilities required")
    return values


def _check_commitment(commitment):
    if not math.isfinite(commitment) or not 0 <= commitment <= 1:
        raise ValueError("commitment must be in [0, 1]")


def commitment_loss(log_success, commitment):
    """Return per-example negative Tsallis q-log of the marginal success probability."""
    _check_commitment(commitment)
    log_success = _log_probabilities(log_success)
    if commitment == 1:
        return -log_success
    complement = 1 - commitment
    return -np.expm1(complement * log_success) / complement


def garl_gradient(log_likelihoods, rationale_scores, answer_scores, *, commitment):
    """Return the normalized Algorithm 1 gradient for one training example.

    Each score array has shape (M, parameter_count), M >= 2. Rationale scores
    differentiate the sampled rationale log probability. Answer scores
    differentiate its conditional canonical answer log probability with that
    rationale fixed. The leave-one-out baseline acts on rationale scores only.
    """
    _check_commitment(commitment)
    log_weights = _log_probabilities(log_likelihoods)
    rationale = np.asarray(rationale_scores, dtype=np.float64)
    answer = np.asarray(answer_scores, dtype=np.float64)
    if (log_weights.ndim != 1 or log_weights.size < 2 or rationale.ndim != 2
            or rationale.shape[0] != log_weights.size or rationale.shape[1] == 0
            or rationale.shape != answer.shape or not np.isfinite(rationale).all()
            or not np.isfinite(answer).all()):
        raise ValueError("at least two aligned finite sample scores required")

    sample_count = log_weights.size
    log_count = math.log(sample_count)
    log_scale = float(log_weights.max())
    centered = log_weights - log_scale
    complement = 1 - commitment
    # w_m / (mean(w)**q * M**q) = w_m / sum(w)**q. Factoring out
    # the maximum avoids cancellation for very small likelihoods at q=1.
    with np.errstate(under="ignore"):
        path = np.exp(centered + complement * log_scale
                      - commitment * np.logaddexp.reduce(centered))

        # Prefix/suffix sums avoid subtracting a dominant weight from a rounded
        # total and losing all the smaller weights in that sample's baseline.
        prefix = np.r_[-np.inf, np.logaddexp.accumulate(log_weights[:-1])]
        suffix = np.r_[np.logaddexp.accumulate(log_weights[:0:-1])[::-1], -np.inf]
        log_loo_mean = np.logaddexp(prefix, suffix) - math.log(sample_count - 1)
        baseline = np.exp(complement * log_loo_mean - commitment * log_count)

        score_coefficient = (baseline - path) / sample_count
        answer_coefficient = -path / sample_count
        gradient = score_coefficient @ rationale + answer_coefficient @ answer
    if not np.isfinite(gradient).all():
        raise ValueError("GARL gradient is not representable at float64 precision")
    return gradient


def diagnostic(seed=42, device="cpu"):
    """Exercise the local kernels with analytic scores from a tiny policy."""
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU required")
    rng = np.random.default_rng(seed)
    policy = np.array([0.2, 0.3, 0.5])
    likelihoods = np.array([0.03, 0.15, 0.60])
    sample_ids = rng.choice(3, size=32, p=policy)
    rationale = np.zeros((len(sample_ids), 6))
    rationale[:, :3] = np.eye(3)[sample_ids] - policy
    answer = np.zeros_like(rationale)
    answer[:, 3:] = np.eye(3)[sample_ids] * (1 - likelihoods[sample_ids])[:, None]
    weights = likelihoods[sample_ids]
    log_weights = np.log(weights)
    q = 0.75
    estimate = garl_gradient(log_weights, rationale, answer, commitment=q)
    loo_mean = (weights.sum() - weights) / (weights.size - 1)
    path = weights / weights.mean() ** q
    oracle = -((path - loo_mean ** (1 - q)) @ rationale + path @ answer)
    oracle /= weights.size ** (q + 1)
    oracle_error = float(np.max(np.abs(estimate - oracle)))

    rare_log_weights = np.array([-800.0, -803.0])
    rare_estimate = garl_gradient(rare_log_weights, np.zeros((2, 2)), np.eye(2), commitment=1)
    log_success = math.log(policy @ likelihoods)
    low = float(commitment_loss(log_success, 0))
    high = float(commitment_loss(log_success, 1))
    return {
        "seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True, "formal_comparison": False, "promotion_eligible": False,
        "checks": {
            "sample_estimator_matches_direct_formula": oracle_error < 1e-14,
            "both_score_terms_are_active": bool(np.any(estimate[:3]) and np.any(estimate[3:])),
            "linear_weight_underflow_recovers_nonzero_gradient": bool(
                np.all(np.exp(rare_log_weights) == 0) and np.all(rare_estimate < 0)
                and np.isclose(rare_estimate.sum(), -0.5)
            ),
            "loss_endpoints": bool(np.isclose(low, 1 - math.exp(log_success)) and high == -log_success),
        },
        "metrics": {
            "maximum_sample_estimator_error": oracle_error,
            "garl_gradient_l2": float(np.linalg.norm(estimate)),
            "rare_answer_gradient_sum_q1": float(rare_estimate.sum()),
            "loss_q0": low,
            "loss_q1": high,
        },
    }
