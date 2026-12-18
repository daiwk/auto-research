"""CreativeTrace's strict typed-answer scoring and core aggregation (Appendix H–J)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
import math


REQUIRES_GPU_VALIDATION = False
ABSTAIN = "__abstain__"  # Local typed sentinel, supplied after parsing model output.
CORE_FAMILIES = (
    "Q_mention", "Q_origin-a", "Q_origin-b", "Q_prov", "Q_credit",
    "Q_anc", "Q_rel", "T-anc", "Q_grounds", "Q_category", "Q_outcome", "T-consensus",
)
SET_FAMILIES = {"Q_mention", "Q_anc", "Q_grounds", "Q_category"}
ORDERED_FAMILIES = {"T-anc", "T-traj"}
SUPPORTED = set(CORE_FAMILIES) | {"Q_trans", "T-traj", "T-cf", "T-constraint"}


@dataclass(frozen=True)
class Consensus:
    proposed: frozenset[str]
    challenged: frozenset[str]
    adopted: frozenset[str]
    via: str


@dataclass(frozen=True)
class RecordedAnswer:
    family: str
    prediction: object
    reference: object


def _strings(value):
    return isinstance(value, (tuple, list, set, frozenset)) and all(
        isinstance(token, str) and bool(token) for token in value
    )


def _canonical(family: str, value):
    if isinstance(value, str) and value == ABSTAIN:
        return value
    if family in SET_FAMILIES:
        return frozenset(value) if _strings(value) else None
    if family in ORDERED_FAMILIES:
        return tuple(value) if isinstance(value, (list, tuple)) and _strings(value) else None
    if family == "T-consensus":
        if isinstance(value, Consensus) and all(
            _strings(role) for role in (value.proposed, value.challenged, value.adopted)
        ) and isinstance(value.via, str) and value.via:
            return Consensus(
                frozenset(value.proposed), frozenset(value.challenged),
                frozenset(value.adopted), value.via,
            )
        return None
    if family == "T-constraint":
        if isinstance(value, Mapping) and all(
            isinstance(k, str) and k and isinstance(v, str) and v for k, v in value.items()
        ):
            return dict(value)
        return None
    return value if isinstance(value, str) and value else None


def exact_match(row: RecordedAnswer) -> tuple[bool, bool]:
    """Return (correct, typed parse valid) for one externally parsed answer."""
    if row.family not in SUPPORTED:
        raise ValueError(f"unknown CreativeTrace family: {row.family}")
    expected = _canonical(row.family, row.reference)
    if expected is None:
        raise ValueError("invalid annotated answer")
    predicted = _canonical(row.family, row.prediction)
    return predicted is not None and predicted == expected, predicted is not None


def core_summary(rows: Sequence[RecordedAnswer]) -> dict[str, float | int]:
    """Require every core family; diagnostic and reasoning families stay outside it."""
    counts = {family: [0, 0] for family in CORE_FAMILIES}
    failures = 0
    for row in rows:
        correct, valid = exact_match(row)
        failures += int(not valid)
        if row.family in counts:
            counts[row.family][0] += int(correct)
            counts[row.family][1] += 1
    if any(total == 0 for _, total in counts.values()):
        raise ValueError("all twelve core families must be represented")
    total = sum(n for _, n in counts.values())
    return {
        "core_accuracy": sum(matches for matches, _ in counts.values()) / total,
        "macro_core_accuracy": sum(match / n for match, n in counts.values()) / len(counts),
        "core_items": total,
        "format_failure_rate": failures / len(rows),
    }


def headroom(accuracy: float, floor: float) -> float:
    """Appendix J: normalized improvement above a supplied baseline floor."""
    if not (math.isfinite(accuracy) and math.isfinite(floor)
            and 0 <= accuracy <= 1 and 0 <= floor < 1):
        raise ValueError("accuracy in [0,1] and floor in [0,1) required")
    return (accuracy - floor) / (1 - floor)


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CreativeTrace scoring diagnostic is CPU-only")
    token = f"turn-{seed}"
    role = Consensus(frozenset({"a"}), frozenset(), frozenset({"b"}), "turn")
    answers = []
    for family in CORE_FAMILIES:
        if family in SET_FAMILIES:
            value = (token, "other")
            prediction = tuple(reversed(value))
        elif family in ORDERED_FAMILIES:
            value = prediction = ("root", token)
        elif family == "T-consensus":
            value = prediction = role
        else:
            value = prediction = token
        answers.append(RecordedAnswer(family, prediction, value))
    answers.append(RecordedAnswer("Q_mention", (token,), (token, "other")))
    answers.append(RecordedAnswer("T-anc", None, ("root", token)))
    answers.append(RecordedAnswer("Q_trans", "wrong", "refinement"))
    scores = core_summary(answers)
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "strict_sets_and_core_micro": math.isclose(scores["core_accuracy"], 12 / 14),
            "invalid_output_counted": math.isclose(scores["format_failure_rate"], 1 / 15),
            "ordered_paths_and_abstention": (
                exact_match(RecordedAnswer("T-anc", (token, "root"), ("root", token))) == (False, True)
                and exact_match(RecordedAnswer("Q_anc", ABSTAIN, ABSTAIN)) == (True, True)
            ),
            "negative_headroom_preserved": math.isclose(headroom(.25, .5), -.5),
        },
        "metrics": scores | {"headroom_below_floor": headroom(.25, .5)},
    }
