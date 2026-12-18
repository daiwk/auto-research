"""LoopMap adaptive stopping from consecutive camera and image latents."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False


def latent_change(
    previous_camera: ArrayLike, camera: ArrayLike, previous_images: ArrayLike, images: ArrayLike
) -> float:
    """Section 3.5: mean per-token RMS for each of two disjoint token sets."""

    def change(before, after):
        a, b = (np.asarray(x, dtype=np.float64) for x in (before, after))
        if (
            a.ndim != 2
            or not all(a.shape)
            or a.shape != b.shape
            or not np.isfinite(a).all()
            or not np.isfinite(b).all()
        ):
            raise ValueError("matching finite token matrices required")
        return float(np.mean(np.sqrt(np.mean((a - b) ** 2, axis=-1))))

    result = change(previous_camera, camera) + change(previous_images, images)
    if not np.isfinite(result):
        raise ValueError("latent change overflow")
    return result


def stop_iteration(changes: ArrayLike, *, gamma: float = 0.2, maximum: int = 32) -> int:
    """changes[0] is the change observed at iteration 2."""
    c = np.asarray(changes, dtype=np.float64)
    if (
        type(maximum) is not int
        or maximum < 2
        or c.ndim != 1
        or not np.isfinite(c).all()
        or np.any(c < 0)
        or not np.isfinite(gamma)
        or gamma < 0
    ):
        raise ValueError("valid nonnegative latent changes and stopping budget required")
    for iteration, delta in enumerate(c[: maximum - 1], 2):
        if delta < gamma or iteration == maximum:
            return iteration
    raise ValueError("no stopping decision yet: more consecutive latent states required")


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("LoopMap latent stopping diagnostic is CPU-only")
    a = np.full((2, 3), 0.01 * seed)
    b = np.zeros((4, 3))
    delta = latent_change(a, a + 0.1, b, b + 0.05)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "sum_of_means": bool(np.isclose(delta, 0.15)),
            "first_eligible_two": stop_iteration([delta], maximum=6) == 2,
            "strict_threshold": stop_iteration([0.2, 0.1], maximum=6) == 3,
            "cap": stop_iteration([0.9, 0.8, 0.7], maximum=4) == 4,
        },
        "metrics": {"latent_change": delta},
    }
