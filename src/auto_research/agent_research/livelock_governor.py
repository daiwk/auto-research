"""CPU diagnostic for self-induced livelock detection and bounded stopping."""

from __future__ import annotations

from dataclasses import dataclass

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class GovernorConfig:
    context_capacity: int
    summary_tokens: int
    working_set_tokens: int
    epochs_without_progress: int = 3
    minimum_new_characters: int = 64
    minimum_new_fraction: float = 0.10


def predict_livelock(config: GovernorConfig) -> bool:
    if (
        min(config.context_capacity, config.summary_tokens, config.working_set_tokens) <= 0
        or config.epochs_without_progress <= 0
        or config.minimum_new_characters <= 0
        or not 0 < config.minimum_new_fraction <= 1
    ):
        raise ValueError("positive context and governor settings are required")
    return config.summary_tokens + config.working_set_tokens >= config.context_capacity


def governor_stop(
    events: list[tuple[str, str]],
    config: GovernorConfig,
) -> tuple[bool, int]:
    """Return whether the bounded governor stops a no-progress event stream."""
    if not events:
        raise ValueError("at least one harness event is required")
    consecutive = 0
    epochs = 0
    last_text = ""
    for kind, text in events:
        if kind not in {"agent", "summary"} or not isinstance(text, str):
            raise ValueError("event kind and text are invalid")
        new_text = text.replace(last_text, "", 1) if last_text and text.startswith(last_text) else text
        changed = len(new_text) >= config.minimum_new_characters
        if last_text and len(text) >= len(last_text):
            changed = changed or len(new_text) / max(len(text), 1) >= config.minimum_new_fraction
        if changed:
            consecutive = 0
        else:
            consecutive += 1
        if kind == "agent":
            epochs += 1
        last_text = text
        if consecutive >= config.epochs_without_progress:
            return True, epochs
    return False, epochs


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("livelock governor diagnostic is CPU-only")
    loop_config = GovernorConfig(100, 35, 70, epochs_without_progress=3)
    control_config = GovernorConfig(100, 20, 30, epochs_without_progress=3)
    loop_events = [("agent", "same summary") for _ in range(3)]
    control_events = [("agent", "x" * 80), ("summary", "y" * 80), ("agent", "z" * 80)]
    loop_stop, loop_epochs = governor_stop(loop_events, loop_config)
    control_stop, control_epochs = governor_stop(control_events, control_config)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "working_set_over_floor_predicts_loop": predict_livelock(loop_config),
            "governor_stops_no_progress": loop_stop and loop_epochs <= 3,
            "progress_keeps_control_running": not control_stop and control_epochs == 2,
            "bounded_epochs": loop_epochs <= loop_config.epochs_without_progress,
        },
        "metrics": {
            "loop_stop_epoch": float(loop_epochs),
            "control_epochs": float(control_epochs),
        },
    }
