"""StageGate-RSI empirical rulers and six-gate screening of measured outcomes."""

from __future__ import annotations

from dataclasses import dataclass
import math

REQUIRES_GPU_VALIDATION = False


def empirical_rulers(half_width: float, agreement: float, pairs: int) -> tuple[float, float, int]:
    """Equation 8 with directional 80%-power MDE."""
    if (
        not math.isfinite(half_width)
        or not 0 <= half_width <= 1
        or not 0 <= agreement <= 1
        or type(pairs) is not int
        or pairs <= 0
    ):
        raise ValueError("valid confidence half-width, agreement and cohort size required")
    mde = (1.645 + 0.842) / 1.96 * half_width
    return (
        mde,
        max(half_width / 1.96, 0.5 * mde),
        math.ceil(1.96 * math.sqrt(2 * pairs * (1 - agreement))),
    )


@dataclass(frozen=True)
class Outcome:
    recall: float
    specificity: float
    accuracy: float
    fail_rate: float
    parse_rate: float
    tokens: float

    def __post_init__(self):
        if (
            any(
                not math.isfinite(x) or not 0 <= x <= 1
                for x in (
                    self.recall,
                    self.specificity,
                    self.accuracy,
                    self.fail_rate,
                    self.parse_rate,
                )
            )
            or not math.isfinite(self.tokens)
            or self.tokens <= 0
        ):
            raise ValueError("rates in [0,1] and positive tokens required")


def screen(
    parent: Outcome,
    candidate: Outcome,
    *,
    effect: float,
    floor: float = 0.0,
    token_budget: float = 0.2,
) -> dict[str, bool]:
    """Algorithm 1, G1–G5. Parent statistics are replicate averages."""
    if (
        not 0 <= effect <= 1
        or not -1 <= floor <= 0
        or not math.isfinite(token_budget)
        or token_budget < 0
    ):
        raise ValueError("invalid preregistered gate thresholds")
    # A narrow tolerance avoids rounding artifacts at exact contractual boundaries.
    tol = 1e-12
    return {
        "G1": candidate.fail_rate == 0.0,
        "G2": candidate.parse_rate >= 0.995,
        "G3": candidate.tokens / parent.tokens - 1 <= token_budget + tol,
        "G4": candidate.recall - parent.recall >= floor - tol
        and candidate.specificity - parent.specificity >= floor - tol,
        "G5": candidate.accuracy - parent.accuracy >= effect - tol,
    }


def confirm(
    parent: Outcome,
    first: Outcome,
    independent: Outcome,
    *,
    effect: float,
    floor: float = 0.0,
    token_budget: float = 0.2,
) -> bool:
    """G6: initial pass and independent score replication, mean G4/G5."""
    if not all(
        screen(parent, first, effect=effect, floor=floor, token_budget=token_budget).values()
    ):
        return False
    mean = Outcome(
        *(
            (getattr(first, key) + getattr(independent, key)) / 2
            for key in ("recall", "specificity", "accuracy", "fail_rate", "parse_rate", "tokens")
        )
    )
    gates = screen(parent, mean, effect=effect, floor=floor, token_budget=token_budget)
    return gates["G4"] and gates["G5"]


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("StageGate statistics diagnostic is CPU-only")
    _, effect, wins = empirical_rulers(0.02, 0.86, 144)
    parent = Outcome(0.6, 0.6, 0.6, 0.0, 1.0, 100.0)
    good = Outcome(0.65, 0.65, 0.65, 0.0, 1.0, 115.0)
    regression = Outcome(0.59, 0.8, 0.695, 0.0, 1.0, 110.0)
    miss = Outcome(0.55, 0.55, 0.55, 0.0, 1.0, 115.0)
    expensive = Outcome(0.7, 0.7, 0.7, 0.0, 1.0, 121.0)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "symmetric_floor": not screen(parent, regression, effect=effect)["G4"],
            "token_gate": not screen(parent, expensive, effect=effect)["G3"],
            "confirmation_required": not confirm(parent, good, miss, effect=effect),
            "confirmed": confirm(parent, good, good, effect=effect),
        },
        "metrics": {"effect_floor": effect, "critical_net_wins": wins},
    }
