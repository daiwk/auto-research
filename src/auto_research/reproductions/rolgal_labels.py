"""RoLGaL posterior label correction with a temporal guardrail."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def adjusted_labels(
    observed: ArrayLike,
    prior: ArrayLike,
    guardrail: ArrayLike,
    *,
    variance: float,
    threshold: float,
    trust: float = 1.0,
    epsilon: float = 1e-12,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sections 4.1–4.3 using the disclosed log-odds distance."""
    y, p, g = (np.asarray(x, dtype=np.float64) for x in (observed, prior, guardrail))
    if (
        not y.size
        or y.shape != p.shape
        or y.shape != g.shape
        or any(not np.isfinite(x).all() for x in (y, p, g))
        or np.any((p < 0) | (p > 1))
        or np.any((g < 0) | (g > 1))
        or not np.isfinite(variance)
        or variance <= 0
        or not np.isfinite(threshold)
        or threshold < 0
        or not 0 <= trust <= 1
        or not 0 < epsilon < 0.5
    ):
        raise ValueError("valid observations, priors, guardrails and settings required")
    p_clip = np.clip(p, epsilon, 1 - epsilon)
    posterior_logit = np.log(p_clip) - np.log1p(-p_clip) + (2 * y - 1) / (2 * variance)
    recovered = np.exp(-np.logaddexp(0.0, -posterior_logit))
    recovered = np.where(p == 0, 0.0, np.where(p == 1, 1.0, recovered))
    rec_clip, g_clip = np.clip(recovered, epsilon, 1 - epsilon), np.clip(g, epsilon, 1 - epsilon)
    distance = np.abs(
        (np.log(rec_clip) - np.log1p(-rec_clip)) - (np.log(g_clip) - np.log1p(-g_clip))
    )
    risky = distance > threshold
    return recovered, risky, np.where(risky, trust * g + (1 - trust) * recovered, recovered)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("RoLGaL denoising diagnostic is CPU-only")
    var = 0.2 + 0.01 * (seed % 5)
    recovered, risky, adjusted = adjusted_labels(
        [1.0, 1.0], [0.1, 0.1], [0.1, 0.5], variance=var, threshold=1.5
    )
    oracle = 1 / (1 + 9 * np.exp(-1 / (2 * var)))
    _, _, mixed = adjusted_labels(
        [1.0, 1.0], [0.1, 0.1], [0.1, 0.5], variance=var, threshold=1.5, trust=0.5
    )
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "bayes_posterior": bool(np.allclose(recovered, oracle)),
            "risk_gate": bool(np.array_equal(risky, [True, False])),
            "guardrail_only_risky": bool(
                np.isclose(adjusted[0], 0.1) and np.isclose(adjusted[1], oracle)
            ),
            "soft_trust": bool(np.isclose(mixed[0], (0.1 + oracle) / 2)),
        },
        "metrics": {"soft_posterior": float(recovered[0]), "risky_adjusted": float(adjusted[0])},
    }
