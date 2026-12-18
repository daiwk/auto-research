"""Tether's abstract product-label joins and policy decision composition."""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Sequence

REQUIRES_GPU_VALIDATION = False
Label = tuple[int, ...]


def join(left: Label, right: Label) -> Label:
    """A concrete finite product of ordered labels, per Section 3.1."""
    if (
        not left
        or len(left) != len(right)
        or any(type(x) is not int or x < 0 for x in (*left, *right))
    ):
        raise ValueError("equal nonnegative lattice coordinates required")
    return tuple(max(x, y) for x, y in zip(left, right, strict=True))


def policy_decision(
    local: Sequence[bool | None],
    required: Sequence[bool],
    granted: Sequence[bool],
    *,
    default: bool,
) -> bool:
    """Section 3.4: deny overrides; grants only fallback; requires are global."""
    if (
        type(default) is not bool
        or any(x is not None and type(x) is not bool for x in local)
        or any(type(x) is not bool for x in (*required, *granted))
    ):
        raise ValueError("explicit policy decisions required")
    matching = tuple(x for x in local if x is not None)
    accepted = all(matching) if matching else default or any(granted)
    return accepted and all(required)


@dataclass(frozen=True)
class State:
    taint: Label
    labels: tuple[tuple[str, Label], ...]


def monitored_transition(
    state: State,
    *,
    action: str,
    resource: str,
    allowed: bool,
    source: str | None = None,
    location: Label | None = None,
) -> State:
    """Figure 1 read, write, delete and copy contents; no actual system execution."""
    if type(allowed) is not bool or not resource:
        raise ValueError("explicit decision and resource required")
    if not allowed:
        return state
    labels = dict(state.labels)
    if len(labels) != len(state.labels):
        raise ValueError("resource labels must be unique")
    bottom = (0,) * len(state.taint)
    current = labels.get(resource, bottom)
    if action == "read":
        return State(join(state.taint, current), state.labels)
    if action == "write":
        labels[resource] = join(current, state.taint)
    elif action == "delete":
        labels[resource] = bottom
    elif action == "copy":
        if not source or location is None:
            raise ValueError("copy requires source and resolved destination location label")
        labels[resource] = join(labels.get(source, bottom), location)
    else:
        raise ValueError("unsupported abstract action")
    return State(state.taint, tuple(sorted(labels.items())))


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Tether abstract states diagnostic is CPU-only")
    initial = State((0, 0), (("data", (2, 0)), ("output", (0, 1))))
    read = monitored_transition(initial, action="read", resource="data", allowed=True)
    written = monitored_transition(read, action="write", resource="output", allowed=True)
    denied = monitored_transition(written, action="delete", resource="output", allowed=False)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "taint_join": read.taint == (2, 0),
            "attribute_join": dict(written.labels)["output"] == (2, 1),
            "deny_preserves_state": denied is written,
            "local_deny_overrides_grant": not policy_decision(
                [True, False], [], [True], default=True
            ),
            "requires_nonbypassable": not policy_decision([True], [False], [True], default=True),
            "grant_only_fallback": policy_decision([None], [], [True], default=False),
        },
        "metrics": {"output_label_sum": sum(dict(written.labels)["output"])},
    }
