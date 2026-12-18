"""CAP-AND-TRACK's refusal-driven fleet rate update on explicit counters."""

from __future__ import annotations

import math

REQUIRES_GPU_VALIDATION = False


def next_rate(
    rate: float,
    successes: int,
    refusals: int,
    dispatch_rate: float,
    *,
    frozen: bool = False,
    target: float = 0.02,
) -> float:
    """Section 4.3 and Section 5. Counts represent only success and capacity 429."""
    if (
        not math.isfinite(rate)
        or rate <= 0
        or not math.isfinite(dispatch_rate)
        or dispatch_rate < 0
        or type(successes) is not int
        or successes < 0
        or type(refusals) is not int
        or refusals < 0
        or type(frozen) is not bool
        or not 0 <= target <= 0.5
    ):
        raise ValueError("valid fleet counters and rate required")
    attempts = successes + refusals
    if frozen or not attempts:
        return rate
    share = refusals / attempts
    if share <= target:
        factor = 1.03 if dispatch_rate >= 0.75 * rate else 1.0
    elif share <= 0.5:
        factor = 0.99
    elif share <= 0.65:
        factor = 0.85
    else:
        factor = 0.5
    result = rate * factor
    if not math.isfinite(result):
        raise ValueError("rate overflow")
    return result


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("CAP-AND-TRACK controller diagnostic is CPU-only")
    rate = float(100 + seed)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "increase_at_target": math.isclose(next_rate(rate, 98, 2, rate), 1.03 * rate),
            "quiet_gate": next_rate(rate, 98, 2, 0.5 * rate) == rate,
            "three_cut_tiers": all(
                math.isclose(next_rate(rate, 100 - n, n, rate), factor * rate)
                for n, factor in [(50, 0.99), (65, 0.85), (66, 0.5)]
            ),
            "frozen_or_no_signal": next_rate(rate, 0, 100, rate, frozen=True) == rate
            and next_rate(rate, 0, 0, 0.0) == rate,
        },
        "metrics": {"rate_after_severe_cut": next_rate(rate, 0, 100, rate)},
    }
