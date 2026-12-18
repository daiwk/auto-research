"""ArtRL binary-group rewrite directions and current-revision signal selection."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import math
from numbers import Integral


REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class GroupObservation:
    revision: int
    sequence: int       # Caller-provided ordering of finished observations.
    rewards: tuple[int, ...]


@dataclass(frozen=True)
class RefreshSignal:
    revision: int
    sequence: int
    direction: str


def rewrite_direction(rewards: Sequence[int]) -> str | None:
    if len(rewards) == 0 or any(not isinstance(r, Integral) or r not in (0, 1) for r in rewards):
        raise ValueError("a nonempty group of binary verifier rewards is required")
    if all(rewards):
        return "harder"
    if not any(rewards):
        return "easier"
    return None


def mixed_group_probability(solve_probability: float, group_size: int) -> float:
    """Section 4 probability for independent binary attempts."""
    if not (math.isfinite(solve_probability) and 0 <= solve_probability <= 1
            and type(group_size) is int and group_size > 0):
        raise ValueError("a probability and positive integral group size are required")
    p = min(solve_probability, 1 - solve_probability)
    if p == 0 or group_size == 1:
        return 0.
    return max(0., -math.expm1(group_size*math.log1p(-p)) - p**group_size)


def select_refresh(
    observations: Sequence[GroupObservation], *, current_revision: int, rewrite_in_flight: bool,
) -> RefreshSignal | None:
    """Appendix B.1: stale and superseded signals close, mixed groups cancel the pending rewrite."""
    if type(current_revision) is not int or current_revision < 0 or type(rewrite_in_flight) is not bool:
        raise ValueError("current revision and in-flight state required")
    if any(type(item.revision) is not int or item.revision < 0 or type(item.sequence) is not int
           or item.sequence < 0 for item in observations):
        raise ValueError("observations require nonnegative revision and sequence")
    if len({item.sequence for item in observations}) != len(observations):
        raise ValueError("observation sequence must be unique")
    if rewrite_in_flight:
        return None
    current = [item for item in observations if item.revision == current_revision]
    if not current:
        return None
    latest = max(current, key=lambda item: item.sequence)
    direction = rewrite_direction(latest.rewards)
    if direction is None:
        return None
    return RefreshSignal(latest.revision, latest.sequence, direction)


def revision_admissible(reference_passes: bool, untouched_passes: bool) -> bool:
    """Two external verifier outcomes from fresh containers, never the reference solution."""
    if type(reference_passes) is not bool or type(untouched_passes) is not bool:
        raise ValueError("explicit verifier verdicts required")
    return reference_passes and not untouched_passes


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("ArtRL signal diagnostic is CPU-only")
    r = seed
    stale = GroupObservation(0, r + 4, (0, 0))
    harden = GroupObservation(1, r + 1, (1, 1))
    mixed = GroupObservation(1, r + 2, (1, 0))
    easy = GroupObservation(1, r + 3, (0, 0))
    pick = select_refresh((stale, harden, mixed, easy), current_revision=1, rewrite_in_flight=False)
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "direction_and_mixed_cancel": rewrite_direction(harden.rewards) == "harder"
            and select_refresh((harden, mixed), current_revision=1, rewrite_in_flight=False) is None,
            "newest_current_only": pick == RefreshSignal(1, r + 3, "easier"),
            "one_rewrite_in_flight": select_refresh((easy,), current_revision=1, rewrite_in_flight=True) is None,
            "reference_and_negative_control": revision_admissible(True, False)
            and not revision_admissible(True, True) and not revision_admissible(False, False),
            "signal_probability": math.isclose(mixed_group_probability(.5, 4), .875)
            and mixed_group_probability(1., 4) == 0.,
        },
        "metrics": {"mixed_probability_p_half_k4": mixed_group_probability(.5, 4),
                    "mixed_probability_p_one_k4": mixed_group_probability(1., 4)},
    }
