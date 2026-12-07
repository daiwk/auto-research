"""Ark routed readout for one query head and its KV group (paper §3.1)."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

REQUIRES_GPU_VALIDATION = False


def routed_attention(
    exponential_queries: ArrayLike,
    exponential_keys: ArrayLike,
    linear_query_features: ArrayLike,
    linear_key_features: ArrayLike,
    values: ArrayLike,
    retain: ArrayLike,
    decay: ArrayLike,
) -> NDArray[np.float64]:
    """Read both memories with one causal normalizer, given hard route decisions.

    Queries already include the paper's score scaling. Linear inputs are
    strictly positive feature-map outputs. Decay at t applies to older
    entries only. This is a sequential CPU reference for the readout.
    """
    eq, ek, lq, lk, value = (
        np.asarray(matrix, dtype=np.float64)
        for matrix in (
            exponential_queries, exponential_keys, linear_query_features,
            linear_key_features, values,
        )
    )
    retain = np.asarray(retain)
    decay = np.asarray(decay, dtype=np.float64)
    matrices = (eq, ek, lq, lk, value)
    if any(m.ndim != 2 or not m.size or not np.isfinite(m).all() for m in matrices):
        raise ValueError("expected nonempty finite sequence matrices")
    length, value_dim = value.shape
    if eq.shape != ek.shape or lq.shape != lk.shape or any(m.shape[0] != length for m in matrices):
        raise ValueError("queries, keys and values must align")
    if retain.shape != (length,) or retain.dtype != np.bool_:
        raise ValueError("one Boolean route is required per entry")
    if decay.shape != (length,) or not np.all((decay > 0) & (decay <= 1)):
        raise ValueError("decay must be in (0, 1] at every position")
    if np.any(lq <= 0) or np.any(lk <= 0):
        raise ValueError("linear branch requires positive features")

    log_decay = np.log(decay)
    cumulative_decay = np.cumsum(log_decay)
    cached_positions = []
    state = np.zeros((lk.shape[1], value_dim))
    key_sum = np.zeros(lk.shape[1])
    log_scale = -np.inf
    outputs = np.empty_like(value)
    for t in range(length):
        log_scale += log_decay[t]
        if retain[t]:
            cached_positions.append(t)
        else:
            new_scale = np.logaddexp(log_scale, 0.0)
            carried = np.exp(log_scale - new_scale)
            added = np.exp(-new_scale)
            state = carried * state + added * np.outer(lk[t], value[t])
            key_sum = carried * key_sum + added * lk[t]
            log_scale = new_scale

        log_linear_mass = -np.inf
        linear_mean = np.zeros(value_dim)
        if np.isfinite(log_scale):
            linear_mass = lq[t] @ key_sum
            log_linear_mass = np.log(linear_mass) + log_scale
            linear_mean = (lq[t] @ state) / linear_mass

        log_exp_mass = -np.inf
        exp_mean = np.zeros(value_dim)
        if cached_positions:
            scores = ek[cached_positions] @ eq[t] + (
                cumulative_decay[t] - cumulative_decay[cached_positions]
            )
            shift = scores.max()
            weights = np.exp(scores - shift)
            mass = weights.sum()
            log_exp_mass = shift + np.log(mass)
            exp_mean = (weights / mass) @ value[cached_positions]

        log_mass = np.logaddexp(log_exp_mass, log_linear_mass)
        outputs[t] = (
            np.exp(log_exp_mass - log_mass) * exp_mean
            + np.exp(log_linear_mass - log_mass) * linear_mean
        )
    return outputs


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Compare sequential computation against the explicit causal score matrix."""
    if device != "cpu":
        raise ValueError("Ark reference diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    eq, ek, raw_lq, raw_lk = rng.normal(size=(4, 12, 5))
    lq = np.where(raw_lq >= 0, 1 + raw_lq, np.exp(raw_lq))
    lk = np.where(raw_lk >= 0, 1 + raw_lk, np.exp(raw_lk))
    value = rng.normal(size=(12, 3))
    decay = rng.uniform(.25, 1.0, size=12)
    mixed = rng.random(12) < .4
    mixed[:2] = (False, True)
    errors = {}
    for label, retain in (
        ("mixed", mixed), ("all_exponential", np.ones(12, dtype=bool)),
        ("all_linear", np.zeros(12, dtype=bool)),
    ):
        actual = routed_attention(eq, ek, lq, lk, value, retain, decay)
        dense = np.empty_like(actual)
        for t in range(len(value)):
            weights = np.where(retain[:t+1], np.exp(ek[:t+1] @ eq[t]), lk[:t+1] @ lq[t])
            for j in range(t):
                weights[j] *= np.prod(decay[j+1:t+1])
            dense[t] = (weights / weights.sum()) @ value[:t+1]
        errors[f"{label}_max_abs_error"] = float(np.max(np.abs(actual - dense)))
    checks = {key: value < 1e-12 for key, value in errors.items()}
    return {
        "seed": seed, "device": device, "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "status": "passed" if all(checks.values()) else "failed",
        "checks": checks, "metrics": errors | {"retained_entries": int(mixed.sum())},
    }
