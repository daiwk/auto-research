"""DCDN's residual cross operator with masked, stabilized reciprocal anchors."""
from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def cross_division(
    original: ArrayLike,
    current: ArrayLike,
    product_weight: ArrayLike,
    product_bias: ArrayLike,
    division_weight: ArrayLike,
    division_bias: ArrayLike,
    denominator_mask: ArrayLike,
    epsilon: float = 0.01,
) -> np.ndarray:
    """Equation 3 with the denominator-eligible mask from Section 3.2."""
    x0, x, w, b, u, c = (
        np.asarray(value, dtype=np.float64)
        for value in (original, current, product_weight, product_bias, division_weight, division_bias)
    )
    mask = np.asarray(denominator_mask)
    if x0.ndim < 1 or x0.shape != x.shape or not x0.size:
        raise ValueError("original and current features must have the same nonempty shape")
    d = x0.shape[-1]
    if (
        w.shape != (d, d) or u.shape != (d, d) or b.shape != (d,) or c.shape != (d,)
        or mask.shape != (d,) or mask.dtype != np.bool_
        or not np.isfinite(epsilon) or epsilon <= 0
        or any(not np.isfinite(value).all() for value in (x0, x, w, b, u, c))
    ):
        raise ValueError("invalid cross parameters, denominator mask or epsilon")
    reciprocal = np.where(mask, np.sign(x0) / np.maximum(np.abs(x0), epsilon), 0.0)
    result = x + x0 * (x @ w.T + b) + reciprocal * (x @ u.T + c)
    if not np.isfinite(result).all():
        raise ValueError("cross interaction overflow")
    return result


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("DCDN mechanism diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    a = float(rng.uniform(2, 5))
    x = np.array([[a, 2.0, 0.001], [a, -2.0, -0.001]])
    w = np.zeros((3, 3))
    u = np.zeros_like(w)
    w[0, 1] = u[1, 0] = u[2, 0] = 1.0
    b = np.zeros(3)
    y = cross_division(x, x, w, b, u, b, np.array([False, True, True]))
    masked = cross_division(x, x, w, b, u, b, np.array([False, False, False]))
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "product": bool(np.allclose(y[:, 0] - x[:, 0], a * x[:, 1])),
            "ratio": bool(np.allclose(y[:, 1] - x[:, 1], a / x[:, 1])),
            "signed_clamp": bool(np.allclose(y[:, 2] - x[:, 2], [100 * a, -100 * a])),
            "denominator_mask": bool(np.allclose(masked[:, 1:], x[:, 1:])),
            "zero_weights_residual": bool(np.array_equal(
                cross_division(x, x, np.zeros_like(w), b, np.zeros_like(w), b, np.ones(3, dtype=bool)), x
            )),
        },
        "metrics": {"positive_ratio": float(y[0, 1] - x[0, 1])},
    }
