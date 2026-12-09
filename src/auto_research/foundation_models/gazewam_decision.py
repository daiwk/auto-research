"""Passive wrist-to-box decision evaluation for GazeWAM Appendices A and B.1."""

from __future__ import annotations

import numpy as np

REQUIRES_GPU_VALIDATION = False
REACH_METERS = 0.25
TIE_METERS = 1e-9
FUTURE_ROWS = slice(7, 32)


def minimum_wrist_box_distances(wrists, centers, rotations, half_extents):
    """Return per-sample minima to each oriented box in a shared world frame.

    The future wrists are (sample, 32 frames, two wrists, xyz). Centers and
    half-extents are (candidate, xyz); rotation columns are world-frame local axes.
    All spatial measurements are in meters. Future row zero is at 1/16 second.
    """
    wrists = np.asarray(wrists, dtype=np.float64)
    centers = np.asarray(centers, dtype=np.float64)
    rotations = np.asarray(rotations, dtype=np.float64)
    half_extents = np.asarray(half_extents, dtype=np.float64)
    if (
        wrists.ndim != 4
        or wrists.shape[1:] != (32, 2, 3)
        or not wrists.shape[0]
        or centers.ndim != 2
        or centers.shape[1] != 3
        or not centers.shape[0]
        or half_extents.shape != centers.shape
        or rotations.shape != (centers.shape[0], 3, 3)
        or (half_extents < 0).any()
        or not all(np.isfinite(x).all() for x in (wrists, centers, rotations, half_extents))
    ):
        raise ValueError("require finite 32-frame two-wrist samples and aligned nonnegative 3D boxes")
    if not np.allclose(
        rotations.swapaxes(-1, -2) @ rotations, np.eye(3), rtol=0.0, atol=1e-7
    ) or (np.linalg.det(rotations) <= 0).any():
        raise ValueError("box rotations must be proper orthonormal matrices")

    with np.errstate(over="ignore", invalid="ignore"):
        offsets = wrists[:, FUTURE_ROWS, :, None, :] - centers
        local = np.einsum("...bi,bij->...bj", offsets, rotations)
        outside = np.maximum(np.abs(local) - half_extents, 0.0)
        norms = np.hypot(np.hypot(outside[..., 0], outside[..., 1]), outside[..., 2])
    if not np.isfinite(norms).all():
        raise ValueError("world-frame wrist-box distances exceed float64 precision")
    return norms.min(axis=(1, 2))


def score_clip(min_distances, target_index: int, *, look_only: bool) -> float:
    """Average one clip's R&C@25 credits or false-reach indicators over samples."""
    distances = np.asarray(min_distances, dtype=np.float64)
    if (
        distances.ndim != 2
        or not distances.shape[0]
        or not 0 <= target_index < distances.shape[1]
        or not np.isfinite(distances).all()
        or (distances < 0).any()
    ):
        raise ValueError("require finite nonnegative (sample, candidate) distances and a target index")
    reached = distances[:, target_index] <= REACH_METERS
    if look_only:
        return float(np.mean(reached))
    tied = distances <= distances.min(axis=1, keepdims=True) + TIE_METERS
    return float(np.mean((reached & tied[:, target_index]) / tied.sum(axis=1)))


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Evaluate a coordinate-shifted synthetic fixture without a world model."""
    if device != "cpu":
        raise ValueError("GazeWAM decision diagnostic supports only cpu")
    shift = np.random.default_rng(seed).integers(-16, 17, size=3) / 16
    centers = np.array([[0.0, 0.0, 0.0], [0.375, 0.0, 0.0]]) + shift
    rotations = np.broadcast_to(np.eye(3), (2, 3, 3))
    half_extents = np.full((2, 3), 0.125)
    wrists = np.broadcast_to(shift + 3, (3, 32, 2, 3)).copy()
    wrists[0, 31, 1] = shift + [0.1875, 0.0, 0.0]
    wrists[1, 7, 0] = shift + [0.375, 0.0, 0.0]
    wrists[1, 6, 0] = shift
    wrists[2, 8, 0] = shift
    minimums = minimum_wrist_box_distances(wrists, centers, rotations, half_extents)
    rc = score_clip(minimums, 0, look_only=False)
    false_reach = score_clip(minimums, 0, look_only=True)
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "checks": {
            "early_future_ignored": bool(minimums[1, 0] == 0.25),
            "closest_tie_splits_credit": score_clip(minimums[:1], 0, look_only=False) == 0.5,
            "positive_requires_closest": rc == 0.5,
            "false_reach_uses_threshold_only": false_reach == 1.0,
        },
        "metrics": {
            "synthetic_reach_and_choose": rc,
            "synthetic_false_reach": false_reach,
            "synthetic_forecasts": len(minimums),
        },
    }
