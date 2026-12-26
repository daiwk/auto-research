"""CalibFlow, arXiv:2612.38977v1, Algorithm 1 for one layer on CPU.

Inputs are a base matrix, specialist updates and per-domain activation Grams.
No model loading, forward passes or end-to-end benchmark evaluation.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class LayerResult:
    merged: np.ndarray
    update: np.ndarray
    pilot: np.ndarray
    activation_shares: np.ndarray
    weights: np.ndarray


def _bf16(x: ArrayLike) -> np.ndarray:
    """Round FP32 to nearest BF16, ties to even, keeping FP32 storage."""
    bits = np.asarray(x, dtype=np.float32).view(np.uint32)
    rounded = (bits + 0x7FFF + ((bits >> 16) & 1)) & 0xFFFF0000
    result = rounded.view(np.float32)
    if not np.isfinite(bits.view(np.float32)).all() or not np.isfinite(result).all():
        raise ValueError("finite BF16-representable weights required")
    return result


def _grams(values: ArrayLike, count: int, width: int) -> np.ndarray:
    grams = np.asarray(values, dtype=np.float32)
    if (
        grams.shape != (count, width, width)
        or not np.isfinite(grams).all()
        or not np.allclose(grams, grams.swapaxes(1, 2), atol=1e-6)
        or not np.allclose(np.trace(grams, axis1=1, axis2=2), 1)
        or np.linalg.eigvalsh(grams).min() < -1e-6
    ):
        raise ValueError("expected symmetric positive semidefinite unit-trace activation Grams")
    return grams


def _flow(initial, deltas, metrics, weights, anchor, time):
    # Eqs. (4)–(5). The zero-target general domain contributes only curvature.
    weighted = weights[:, None, None] * metrics
    curvature = weighted.sum(axis=0) + anchor
    forcing = (deltas @ weighted).sum(axis=0)
    values, vectors = np.linalg.eigh(curvature)
    values = values.clip(min=0)  # PSD up to rounding.
    gain = np.divide(
        -np.expm1(-time * values),
        values,
        out=np.full_like(values, time),
        where=values > 0,
    )
    return initial + (((forcing - initial @ curvature) @ vectors) * gain) @ vectors.T


def calibflow_layer(
    base: ArrayLike,
    updates: ArrayLike,
    activation_grams: ArrayLike,
    *,
    base_gram: ArrayLike | None = None,
    lambda_gen: float = 0.0,
    horizon: float = 2.5,
) -> LayerResult:
    """Run both solves with the smooth MAD–tanh defaults from Appendix G.

    Updates are [experts, output, input]. Grams are [experts, input, input].
    The base and supplied updates are rounded to BF16 before the FP32 solves.
    The returned update is pre-rounding. The merged layer includes both
    rounding operations in line 10.
    """
    w0, delta = _bf16(base), _bf16(updates)
    if (
        w0.ndim != 2
        or delta.ndim != 3
        or 0 in delta.shape
        or delta.shape[1:] != w0.shape
        or not np.isfinite([lambda_gen, horizon]).all()
        or min(lambda_gen, horizon) < 0
    ):
        raise ValueError("expected matching nonempty layers, nonnegative anchor and finite horizon")
    k, _, width = delta.shape
    grams = _grams(activation_grams, k, width)
    anchor = np.zeros_like(grams[0])
    if lambda_gen > 0:
        if base_gram is None:
            raise ValueError("positive lambda_gen requires a base Gram")
        anchor = lambda_gen * _grams([base_gram], 1, width)[0]

    # Dual-metric calibration. Weak proxy alignment puts more weight on activations.
    energy = np.sum(delta**2, axis=(1, 2), keepdims=True)
    if not np.isfinite(energy).all() or (energy == 0).any():
        raise ValueError("each specialist must have finite nonzero update energy")
    proxy = (delta.swapaxes(1, 2) @ delta) / energy
    alignment = np.sum(proxy * grams, axis=(1, 2)) / (
        np.linalg.norm(proxy, axis=(1, 2)) * np.linalg.norm(grams, axis=(1, 2))
    )
    mean = alignment.mean()
    shares = np.full_like(alignment, 0.42)
    if mean > 1e-8:
        shares = np.clip(0.42 + 0.75 * (mean - alignment) / mean, 0.24, 0.62)
    metrics = proxy + shares[:, None, None] * (grams - proxy)

    initial = delta.sum(axis=0)
    time = horizon * width / (k + lambda_gen)
    pilot = _flow(initial, delta, metrics, np.ones(k, dtype=np.float32), anchor, time)

    def error(x):
        return np.sum((x @ metrics) * x, axis=(1, 2))

    ratios = error(pilot - delta) / np.maximum(error(delta), 1e-12)
    logs = np.log(np.maximum(ratios, 1e-12))
    centered = logs - np.median(logs)
    scale = max(1.4826 * np.median(np.abs(centered)), 0.25)
    weights = np.exp(np.float32(np.log(1.26)) * np.tanh(centered / (2 * scale)))
    weights *= k / weights.sum()

    # Restart from the original sum, not the pilot solution.
    update = _flow(initial, delta, metrics, weights, anchor, time)
    return LayerResult(_bf16(w0 + _bf16(update)), update, pilot, shares, weights)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CalibFlow diagnostic is CPU-only")
    base = np.array([[1, 2, 3]])
    scale = int(np.random.default_rng(seed).integers(1, 10))
    updates = np.array([[[scale, 0, 0]], [[4 * scale, 0, 0]]])
    x, y = np.diag([1, 0, 0]), np.diag([0, 1, 0])
    result = calibflow_layer(base, updates, [x, y], base_gram=x, lambda_gen=2)
    zero = calibflow_layer(base, updates, [x, y], horizon=0)
    # In the only excited mode, H = 2 + w1 + .38 w2, R = s(w1 + 4 × .38 w2).
    a, b = result.weights
    h = 2 + a + 0.38 * b
    equilibrium = scale * (a + 4 * 0.38 * b) / h
    expected = equilibrium + (5 * scale - equilibrium) * np.exp(-2.5 * 3 / 4 * h)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "adaptive_mixing": bool(np.allclose(result.activation_shares, [0.24, 0.62])),
            "normalized_weights": bool(np.isclose(a + b, 2)),
            "zero_time_sum": bool(np.array_equal(zero.update, updates.sum(axis=0))),
            "kernel_preserved": bool(result.merged[0, 2] == base[0, 2]),
            "restarted_scalar_solution": bool(np.isclose(result.update[0, 0], expected, rtol=2e-5)),
        },
        "metrics": {
            "pilot_first_mode": float(result.pilot[0, 0]),
            "final_first_mode": float(result.update[0, 0]),
            "weight_sum": float(a + b),
        },
    }
