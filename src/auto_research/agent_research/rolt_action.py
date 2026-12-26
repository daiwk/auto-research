"""RoLT §3.1, CPU diagnostic of the LIBERO sparse action text representation.

Inputs are commanded poses already expressed relative to the chunk anchor. The
time-aligned RDP split and spherical rotation decoding follow the authors'
rolt/libero/plan_codec.py at 2b9abdaadc6c97acf938318ba8d22c8f689bf9b4.
No robot policy, vision model, environment rollout or controller is evaluated.
"""

from __future__ import annotations

import re

import numpy as np
from numpy.typing import ArrayLike

REQUIRES_GPU_VALIDATION = False
_MAX_STEPS = 2000
_GRIP = {"open": -1, "close": 1}


def _keyframes(scaled: np.ndarray, grip: np.ndarray) -> list[int]:
    """Split at every gripper transition, then at the worst residual above one."""
    switches = np.flatnonzero(np.diff(grip)) + 1
    anchors = sorted({0, len(grip) - 1, *switches.tolist()})
    pending = list(zip(anchors, anchors[1:]))
    indices = set(anchors)
    while pending:
        start, end = pending.pop()
        if end - start == 1:
            continue
        line = np.linspace(scaled[start], scaled[end], end - start + 1)
        errors = np.linalg.norm(scaled[start + 1 : end] - line[1:-1], axis=1)
        worst = int(errors.argmax())
        if errors[worst] > 1.0:
            split = start + worst + 1
            indices.add(split)
            pending.extend(((start, split), (split, end)))
    return sorted(indices)


def encode_actions(
    relative_poses: ArrayLike,
    gripper: ArrayLike,
    *,
    position_mm: float = 25.0,
    rotation_deg: float = 12.5,
) -> str:
    """Encode (T, 6) mm/degree rotation-vector poses and -1/+1 grip states.

    Include the zero anchor at t=0. Only time is relative to the previous
    keyframe. The error test applies before integer rounding and decoding.
    """
    poses = np.asarray(relative_poses, dtype=float)
    grip = np.asarray(gripper, dtype=float)
    if poses.ndim != 2 or poses.shape[1] != 6 or not 1 <= len(poses) - 1 <= _MAX_STEPS:
        raise ValueError("expected an anchor and 1–2000 six-dimensional commands")
    if not np.isfinite(poses).all() or np.any(poses[0]):
        raise ValueError("finite poses relative to the zero anchor are required")
    if grip.shape != (len(poses),) or not np.isin(grip, [-1, 1]).all():
        raise ValueError("each pose needs an open (-1) or closed (+1) gripper")
    scale = np.repeat(np.array([position_mm, rotation_deg], dtype=float), 3)
    if not np.isfinite(scale).all() or np.any(scale <= 0):
        raise ValueError("positive finite tolerances are required")
    with np.errstate(over="ignore"):
        scaled = poses / scale
    if not np.isfinite(scaled).all() or np.any(np.abs(np.rint(poses)) > 9999):
        raise ValueError("poses exceed the numeric range of the action format")
    indices = _keyframes(scaled, grip)
    states = np.where(grip < 0, "open", "close")
    commands = [str(states[0])]
    for prev, now in zip(indices, indices[1:]):
        fields = [str(now - prev), *map(str, np.rint(poses[now]).astype(int))]
        if grip[now] != grip[prev]:
            fields.append(states[now])
        commands.append(" ".join(fields))
    return "; ".join(commands)


def decode_actions(text: str) -> tuple[np.ndarray, np.ndarray]:
    """Decode a complete valid chunk, including its anchor. Reject invalid plans."""
    from scipy.spatial.transform import Rotation, Slerp

    start, *commands = (field.strip() for field in text.split(";"))
    if start not in _GRIP or not commands:
        raise ValueError("expected an initial gripper state and at least one command")
    times = [0]
    poses = [[0] * 6]
    states = [_GRIP[start]]
    for command in commands:
        fields = command.split()
        switch = _GRIP[fields.pop()] if fields and fields[-1] in _GRIP else states[-1]
        if len(fields) != 7 or any(not re.fullmatch(r"-?[0-9]{1,4}", x) for x in fields):
            raise ValueError("expected a step count and six integer pose values")
        dt, *pose = map(int, fields)
        if dt <= 0 or times[-1] + dt > _MAX_STEPS:
            raise ValueError("invalid action duration")
        times.append(times[-1] + dt)
        poses.append(pose)
        states.append(switch)

    steps = np.arange(times[-1] + 1)
    keys = np.array(poses, dtype=float)
    xyz = [np.interp(steps, times, axis) for axis in keys[:, :3].T]
    rotations = Rotation.from_rotvec(keys[:, 3:], degrees=True)
    angles = Slerp(times, rotations)(steps).as_rotvec(degrees=True)
    grip = np.array(states)[np.searchsorted(times, steps, side="right") - 1]
    return np.column_stack([*xyz, angles]), grip


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Round-trip a jittered turn and contrast it with endpoint-only motion."""
    if device != "cpu":
        raise ValueError("RoLT diagnostic is CPU-only")
    time = np.arange(13)
    poses = np.zeros((len(time), 6))
    poses[:, 0] = 20 * np.minimum(time, 6)
    poses[:, 1] = 20 * np.maximum(time - 6, 0)
    poses[:, 5] = 2 * time
    jitter = np.random.default_rng(seed).uniform(-1, 1, size=(len(time), 3))
    jitter[[0, 6, 9, 12]] = 0
    poses[:, :3] += jitter
    grip = np.where(time < 9, -1, 1)
    text = encode_actions(poses, grip)
    decoded, switches = decode_actions(text)
    error = np.linalg.norm(decoded[:, :3] - poses[:, :3], axis=1).max()
    chord = np.linspace(poses[0, :3], poses[-1, :3], len(time))
    direct_error = np.linalg.norm(chord - poses[:, :3], axis=1).max()
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "turn_switch_and_end_only": text.count(";") == 3,
            "gripper_timing_preserved": np.array_equal(switches, grip),
            "rotation_reconstructed": np.allclose(decoded[:, 3:], poses[:, 3:]),
            "endpoint_only_misses_turn": bool(error < 25 < direct_error),
        },
        "metrics": {
            "dense_steps": len(time) - 1,
            "sparse_commands": text.count(";"),
            "max_position_error_mm": float(error),
            "endpoint_only_max_position_error_mm": float(direct_error),
        },
    }
