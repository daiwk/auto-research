"""Published AIRA prompt circuit breaker and disclosed title-scoring arms."""

from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np
from numpy.typing import ArrayLike


REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class PromptState:
    incumbent: str
    win_rate: float
    consecutive_misses: int = 0


@dataclass(frozen=True)
class PromptDecision:
    state: PromptState
    accepted: bool
    structural_rewrite: bool


def observe_prompt(state: PromptState, candidate: str, win_rate: float) -> PromptDecision:
    """Keep the previous prompt on a failed blind evaluation.

    A three-miss streak requests a structural rewrite. The local counter is
    consumed when the notification fires, so subsequent streaks start anew.
    """
    if not (
        isinstance(state.incumbent, str) and bool(state.incumbent)
        and isinstance(candidate, str) and bool(candidate)
        and math.isfinite(state.win_rate) and 0 <= state.win_rate <= 1
        and math.isfinite(win_rate) and 0 <= win_rate <= 1
        and type(state.consecutive_misses) is int and 0 <= state.consecutive_misses < 3
    ):
        raise ValueError("valid prompt IDs, win rates and miss count required")
    if win_rate > state.win_rate:
        return PromptDecision(PromptState(candidate, win_rate), True, False)
    misses = state.consecutive_misses + 1
    trigger = misses == 3
    return PromptDecision(
        PromptState(state.incumbent, state.win_rate, 0 if trigger else misses),
        False, trigger,
    )


def public_title_scores(pctr: ArrayLike, plpe: ArrayLike) -> dict[str, np.ndarray]:
    """Table 5: score the control and the two explicitly defined candidate arms."""
    clicks = np.asarray(pctr, dtype=np.float64)
    landing = np.asarray(plpe, dtype=np.float64)
    if (clicks.ndim != 1 or not clicks.size or clicks.shape != landing.shape
        or not np.isfinite(clicks).all() or not np.isfinite(landing).all()
        or np.any((clicks < 0) | (clicks > 1)) or np.any((landing < 0) | (landing > 1))):
        raise ValueError("equal nonempty finite predicted-probability vectors required")
    return {"pctr": clicks, "additive": clicks + landing, "multiplicative": clicks * landing}


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("AIRA component diagnostic is CPU-only")
    rng = np.random.default_rng(seed)
    state = PromptState("base", .5)
    trials = []
    for n, score in enumerate((.49, .5, .48, .6, .58)):
        decision = observe_prompt(state, f"candidate-{n}", score)
        trials.append(decision)
        state = decision.state
    clicks = np.array([.9, .65])
    landing = np.array([.1, .75]) + rng.uniform(0, .01, 2)
    scores = public_title_scores(clicks, landing)
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "third_miss_requests_rewrite": [v.structural_rewrite for v in trials] == [False, False, True, False, False],
            "rollback_and_acceptance": trials[2].state.incumbent == "base"
            and state.incumbent == "candidate-3" and state.consecutive_misses == 1,
            "public_score_arms": bool(np.argmax(scores["pctr"]) == 0
                and np.argmax(scores["additive"]) == 1 and np.argmax(scores["multiplicative"]) == 1),
        },
        "metrics": {"incumbent_win_rate": state.win_rate,
                    "structural_rewrite_triggers": sum(int(v.structural_rewrite) for v in trials)},
    }
