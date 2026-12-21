"""CPU diagnostic for APEX's verifier-labelled offline RLVR projection."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def accuracy_projection(reference_probabilities: ArrayLike, correct: ArrayLike) -> np.ndarray:
    """Estimate the reference-supported accuracy projection for one prompt.

    APEX treats correct responses as retained reference mass and incorrect
    responses as mass to remove. The returned vector is a normalized diagnostic
    target, not a model policy or a fine-tuning result.
    """
    reference = np.asarray(reference_probabilities, dtype=np.float64)
    labels = np.asarray(correct, dtype=np.float64)
    if (
        reference.ndim != 1
        or labels.shape != reference.shape
        or len(reference) == 0
        or not np.isfinite(reference).all()
        or not np.isfinite(labels).all()
        or np.any(reference <= 0)
        or np.any(labels < 0)
        or np.any(labels > 1)
    ):
        raise ValueError("positive reference probabilities and binary labels required")
    retained = reference * labels
    normalizer = retained.sum()
    if normalizer <= 0:
        return np.zeros_like(reference)
    return retained / normalizer


def apex_coordinate(
    policy_probabilities: ArrayLike,
    reference_probabilities: ArrayLike,
    correct: ArrayLike,
    *,
    beta: float = 1.0,
) -> np.ndarray:
    """Compute the prompt-normalized KL reward-policy coordinate."""
    policy = np.asarray(policy_probabilities, dtype=np.float64)
    reference = np.asarray(reference_probabilities, dtype=np.float64)
    labels = np.asarray(correct, dtype=np.float64)
    if (
        policy.shape != reference.shape
        or labels.shape != reference.shape
        or policy.ndim != 1
        or not np.isfinite(policy).all()
        or not np.isfinite(reference).all()
        or not np.isfinite(labels).all()
        or np.any(policy <= 0)
        or np.any(reference <= 0)
        or np.any((labels != 0) & (labels != 1))
        or not np.isfinite(beta)
        or beta <= 0
    ):
        raise ValueError("positive probabilities, binary labels and beta are required")
    z_hat = np.mean(np.exp(labels / beta))
    return beta * np.log(policy / reference) + beta * np.log(z_hat)


def logistic_loss(coordinate: ArrayLike, correct: ArrayLike) -> float:
    values = np.asarray(coordinate, dtype=np.float64)
    labels = np.asarray(correct, dtype=np.float64)
    if values.ndim != 1 or labels.shape != values.shape or not np.isfinite(values).all():
        raise ValueError("finite coordinate and matching labels required")
    if np.any((labels != 0) & (labels != 1)):
        raise ValueError("labels must be binary")
    signed = (2 * labels - 1) * values
    return float(np.mean(np.logaddexp(0.0, -signed)))


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("APEX diagnostic is CPU-only")
    reference = np.array([0.50, 0.30, 0.20])
    policy = np.array([0.60, 0.25, 0.15])
    labels = np.array([1.0, 0.0, 1.0])
    target = accuracy_projection(reference, labels)
    coordinate = apex_coordinate(policy, reference, labels)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "incorrect_mass_removed": bool(target[1] == 0),
            "correct_mass_normalized": bool(np.isclose(target.sum(), 1.0)),
            "coordinate_finite": bool(np.isfinite(coordinate).all()),
            "loss_finite": bool(np.isfinite(logistic_loss(coordinate, labels))),
        },
        "metrics": {
            "projected_accuracy_mass": float(target[[0, 2]].sum()),
            "apex_loss": logistic_loss(coordinate, labels),
        },
    }
