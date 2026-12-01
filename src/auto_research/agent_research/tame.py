"""TAME acceptance mathematics, 2611.40416v1 §§2–3 (CPU only).

Scores are externally supplied observations, not model capabilities. Statistical
bounds require the paper's iid, pairing, category-independence and secrecy
assumptions; this API cannot authenticate those data-generation conditions.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

REQUIRES_GPU_VALIDATION = False


def _positive_int(value: int, name: str) -> None:
    if type(value) is not int or value < 1:
        raise ValueError(f"{name} must be a positive integer")


def _scores(values) -> tuple[float, ...]:
    try:
        result = tuple(float(x) for x in values)
    except (TypeError, ValueError) as exc:
        raise ValueError("nonempty finite scores in [0,1] required") from exc
    if not result or any(not math.isfinite(x) or not 0 <= x <= 1 for x in result):
        raise ValueError("nonempty finite scores in [0,1] required")
    return result


def _delta(delta: float) -> None:
    if not isinstance(delta, (int, float)) or isinstance(delta, bool) or not 0 < delta < 1:
        raise ValueError("delta must lie strictly between zero and one")


def fresh_bounds(categories: int, states: int, items_per_category: int,
                 delta: float) -> tuple[float, float]:
    """Lemma 1 epsilon and nu; nu additionally needs independent categories."""
    for value, name in [(categories, "categories"), (states, "states"),
                        (items_per_category, "items_per_category")]:
        _positive_int(value, name)
    _delta(delta)
    return (math.sqrt(math.log(2 * categories * states / delta) / (2 * items_per_category)),
            math.sqrt(2 * math.log(2 / delta) / (categories * items_per_category)))


def reuse_bounds(categories: int, states: int, items_per_category: int,
                 decisions: int, max_acceptances: int, delta: float) -> tuple[float, float]:
    """Proposition 2; only accept bits may reach the proposer before refresh."""
    fresh_bounds(categories, states, items_per_category, delta)
    _positive_int(decisions, "decisions")
    if type(max_acceptances) is not int or not 0 <= max_acceptances <= decisions:
        raise ValueError("max_acceptances must be an integer in [0,decisions]")
    history = max_acceptances * math.log(decisions + 1)
    return (math.sqrt((history + math.log(2 * categories * states * decisions / delta))
                      / (2 * items_per_category)),
            math.sqrt(2 * (history + math.log(2 * states * decisions / delta))
                      / (categories * items_per_category)))


@dataclass(frozen=True)
class AnchorState:
    start: tuple[float, ...]
    records: tuple[float, ...]

    @classmethod
    def initialize(cls, initial_scores) -> "AnchorState":
        scores = _scores(initial_scores)
        return cls(scores, scores)


def step(state: AnchorState, incumbent, candidate, *, anchor: str = "start",
         tolerance: float = 0.0, margin: float = 0.0) -> tuple[AnchorState, bool]:
    """Eq. TAME: equal category weights, strict tie rejection when margin=0.

    Start estimates remain fixed; record estimates only rise on acceptance.
    Incumbent/candidate must be paired scores from the same certification items.
    The caller must prevent certification scores from reaching its proposer.
    """
    initial, records = _scores(state.start), _scores(state.records)
    old, new = _scores(incumbent), _scores(candidate)
    if not len(initial) == len(records) == len(old) == len(new):
        raise ValueError("score dimensions must agree")
    if any(r < b for r, b in zip(records, initial)):
        raise ValueError("records cannot lie below start anchors")
    if anchor not in {"start", "record", "incumbent", "none"}:
        raise ValueError("unknown anchor")
    if (isinstance(tolerance, bool) or not isinstance(tolerance, (int, float))
            or math.isnan(tolerance) or tolerance < 0):
        raise ValueError("nonnegative tolerance required")
    if (isinstance(margin, bool) or not isinstance(margin, (int, float))
            or not math.isfinite(margin) or margin < 0):
        raise ValueError("finite nonnegative margin required")
    gains = tuple(y - x for x, y in zip(old, new))
    gain = math.fsum(gains) / len(old)
    mean_ok = gain > 0 if margin == 0 else gain >= margin
    baseline = {"start": initial, "record": records, "incumbent": old,
                "none": tuple(0.0 for _ in old)}[anchor]
    category_ok = anchor == "none" or all(y >= a - tolerance for y, a in zip(new, baseline))
    accepted = mean_ok and category_ok
    if not accepted:
        return state, False
    return AnchorState(initial, tuple(max(r, y) for r, y in zip(records, new))), True


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU-only execution required")
    initial = (.8, .1)
    proposals = [(.7, .3), (.6, .5), (.5, .7)]
    states = {mode: AnchorState.initialize(initial) for mode in ["incumbent", "start", "record"]}
    current = {mode: initial for mode in states}
    accepted = {mode: 0 for mode in states}
    # Binary-exact tolerance avoids inventing tolerance slack in the rule.
    eta = .125
    for proposal in proposals:
        for mode in states:
            states[mode], keep = step(states[mode], current[mode], proposal,
                                      anchor=mode, tolerance=eta, margin=.02)
            if keep:
                current[mode] = proposal
                accepted[mode] += 1
    tied = step(AnchorState.initialize(initial), initial, initial, anchor="none")[1]
    epsilon, nu = fresh_bounds(2, 2, 1000, .01)
    reused_epsilon, reused_nu = reuse_bounds(2, 2, 1000, 10, 2, .01)
    checks = {"strict_tie_rejected": not tied,
              "incumbent_accumulates_category_loss": current["incumbent"][0] < initial[0] - eta,
              "start_anchor_stops_accumulated_loss": current["start"][0] >= initial[0] - eta,
              "record_anchor_never_decreases": all(r >= b for r, b in zip(states["record"].records, initial)),
              "reuse_bound_accounts_for_accept_history": reused_epsilon > epsilon and reused_nu > nu,
              "rejection_keeps_immutable_state": step(states["start"], current["start"], (.0, .0))[0] is states["start"]}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks,
            "metrics": {"incumbent_category_loss": initial[0] - current["incumbent"][0],
                        "start_category_loss": initial[0] - current["start"][0],
                        "fresh_epsilon": epsilon, "fresh_nu": nu,
                        "reuse_epsilon": reused_epsilon, "reuse_nu": reused_nu}}
