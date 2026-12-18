"""FLEx next-token logit extrapolation and clean-context plausibility mask."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def guided_logits(
    clean: ArrayLike, failed: ArrayLike, strength: float, alpha: float, *, reverse: bool = False
) -> np.ndarray:
    """Section 2.2 and Appendix A.5, using fixed paired model predictions."""
    c, f = (np.asarray(x, dtype=np.float64) for x in (clean, failed))
    if (
        c.ndim != 1
        or not c.size
        or c.shape != f.shape
        or not np.isfinite(c).all()
        or not np.isfinite(f).all()
        or not np.isfinite(strength)
        or strength < 0
        or not 0 < alpha <= 1
    ):
        raise ValueError("finite equal vocabulary logits and valid guidance parameters required")
    base, contrast = (f, c) if reverse else (c, f)
    guided = base + strength * (base - contrast)
    if not np.isfinite(guided).all():
        raise ValueError("guidance overflow")
    # The reported reversed orientation still gates on clean-context logits.
    plausible = c >= c.max() + np.log(alpha)
    return np.where(plausible, guided, -np.inf)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("FLEx logits diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    offset = rng.normal()
    clean = np.array([3.0, 2.5, -20.0]) + offset
    failed = np.array([5.0, 1.5, -40.0]) + offset
    zero = guided_logits(clean, failed, 0.0, 0.01)
    steered = guided_logits(clean, failed, 0.8, 0.01)
    reverse = guided_logits(clean, failed, 0.8, 0.01, reverse=True)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "zero_strength": bool(np.allclose(zero[:2], clean[:2])),
            "extrapolates_away": bool(np.argmax(steered) == 1),
            "plausibility_blocks_unlikely": bool(np.isneginf(steered[2])),
            "reverse_keeps_clean_mask": bool(
                np.isneginf(reverse[2])
                and np.allclose(reverse[:2], 1.8 * failed[:2] - 0.8 * clean[:2])
            ),
            "formula": bool(np.allclose(steered[:2], 1.8 * clean[:2] - 0.8 * failed[:2])),
        },
        "metrics": {"guided_margin": float(steered[1] - steered[0])},
    }
