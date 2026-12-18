"""External evaluator for valid-world shared-memory coordination outcomes."""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Sequence
import math

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class World:
    dependent_valid: tuple[bool, bool]
    dependent_correct: tuple[bool, bool]
    any_cross_read: bool

    def __post_init__(self):
        if (
            len(self.dependent_valid) != 2
            or len(self.dependent_correct) != 2
            or any(
                type(v) is not bool
                for v in (*self.dependent_valid, *self.dependent_correct, self.any_cross_read)
            )
        ):
            raise ValueError("explicit external outcomes for the two dependent agents required")


def _wilson(success: int, total: int) -> tuple[float, float] | None:
    if not total:
        return None
    p = success / total
    z = 1.959963984540054
    den = 1 + z * z / total
    center = (p + z * z / (2 * total)) / den
    width = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / den
    return max(0.0, center - width), min(1.0, center + width)


def world_summary(worlds: Sequence[World]) -> dict:
    """Valid-world counts, Wilson intervals and all-launched attrition bounds."""
    if not worlds:
        raise ValueError("at least one launched world required")
    valid = [w for w in worlds if all(w.dependent_valid)]
    reads = sum(w.any_cross_read for w in valid)
    joint = sum(all(w.dependent_correct) for w in valid)
    excluded = len(worlds) - len(valid)
    return {
        "launched": len(worlds),
        "valid": len(valid),
        "excluded": excluded,
        "coordinating": reads,
        "joint_success": joint,
        "all_launched_reads": sum(w.any_cross_read for w in worlds),
        "coordination_wilson": _wilson(reads, len(valid)),
        "joint_wilson": _wilson(joint, len(valid)),
        "coordination_attrition_bounds": (reads / len(worlds), (reads + excluded) / len(worlds)),
    }


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("shared-memory evaluator is CPU-only")
    worlds = [
        World((True, True), (True, True), True),
        World((True, True), (True, False), True),
        World((False, True), (False, False), True),
    ]
    out = world_summary(worlds)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "valid_world_denominator": out["valid"] == 2 and out["excluded"] == 1,
            "joint_not_read": out["coordinating"] == 2 and out["joint_success"] == 1,
            "all_launched_read_distinct": out["all_launched_reads"] == 3,
            "attrition_bounds": out["coordination_attrition_bounds"] == (2 / 3, 1.0),
        },
        "metrics": {"valid_worlds": out["valid"], "joint_success": out["joint_success"]},
    }
