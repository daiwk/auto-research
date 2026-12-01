"""Independent implementation of 2611.41071v1 Eqs.4,7 / Algorithm1.

Exact rational binomial tails and deterministic endpoint-preserving completion.
No upstream source copied. No models, training, or capability comparison.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb
import random

REQUIRES_GPU_VALIDATION = False


def _count(value, name: str) -> int:
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} must be a nonnegative integer")
    return value


def _cutoff(cutoff) -> Fraction:
    if isinstance(cutoff, bool):
        raise ValueError("cutoff must be a rational in (0,1)")
    try:
        result = Fraction(cutoff)
    except (ValueError, TypeError, ZeroDivisionError) as exc:
        raise ValueError("cutoff must be a rational in (0,1)") from exc
    if not 0 < result < 1:
        raise ValueError("cutoff must be a rational in (0,1)")
    return result


@lru_cache(maxsize=65536, typed=True)
def exact_tail(repairs: int, regressions: int) -> Fraction:
    """Full one-sided fair-binomial tail. No discordance gives p=1."""
    b, c = _count(repairs, "repairs"), _count(regressions, "regressions")
    n = b + c
    return Fraction(sum(comb(n, r) for r in range(b, n + 1)), 1 << n)


def completion(repairs: int, regressions: int, unread_zero: int,
               unread_one: int, fresh_pairs: int, cutoff=Fraction(1, 20)) -> str:
    """Return accept/reject only if all legal completions have that action."""
    b, c = _count(repairs, "repairs"), _count(regressions, "regressions")
    u0, u1, f = (_count(unread_zero, "unread_zero"), _count(unread_one, "unread_one"),
                 _count(fresh_pairs, "fresh_pairs"))
    threshold = _cutoff(cutoff)
    if exact_tail(b, c + u1 + f) <= threshold:
        return "accept"
    if exact_tail(b + u0 + f, c) > threshold:
        return "reject"
    return "continue"


def _binary(value) -> int:
    if type(value) not in (int, bool) or value not in (0, 1):
        raise ValueError("binary correctness outcome required")
    return int(value)


def audit(parent_scores, child_score, *, fresh_pairs: int = 0,
          fresh_pair=None, cutoff=Fraction(1, 20)) -> dict:
    """Lazy fixed-order S→F audit; each reused call costs1, fresh pair costs2.

    Callbacks expose only queried outcomes. Horizons, potential children and
    query order must be fixed before observing child scores. Statistical
    selected-winner validity needs the separate assumptions in Theorem3.3.
    """
    parents = tuple(_binary(x) for x in parent_scores)
    f = _count(fresh_pairs, "fresh_pairs")
    threshold = _cutoff(cutoff)
    if not callable(child_score) or (f and not callable(fresh_pair)):
        raise ValueError("outcome callbacks required")
    b = c = calls = index = fresh_index = 0
    u0, u1 = parents.count(0), parents.count(1)
    while True:
        action = completion(b, c, u0, u1, f, threshold)
        if action != "continue":
            return {"action": action, "calls": calls, "repairs_observed": b,
                    "regressions_observed": c, "reused_queried": index,
                    "fresh_queried": fresh_index}
        if index < len(parents):
            y, z = parents[index], _binary(child_score(index))
            index += 1
            calls += 1
            u0 -= y == 0
            u1 -= y == 1
        else:
            pair = tuple(fresh_pair(fresh_index))
            if len(pair) != 2:
                raise ValueError("one atomic parent/child pair required")
            y, z = map(_binary, pair)
            fresh_index += 1
            f -= 1
            calls += 2
        b += y == 0 and z == 1
        c += y == 1 and z == 0


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative seed and CPU-only execution required")
    equivalent = costs_legal = True
    cases = 0
    for parents in product((0, 1), repeat=3):
        for children in product((0, 1), repeat=3):
            for pair in product((0, 1), repeat=2):
                result = audit(parents, lambda i: children[i], fresh_pairs=1,
                               fresh_pair=lambda i: pair)
                pairs = list(zip(parents, children)) + [pair]
                b = sum(y == 0 and z == 1 for y, z in pairs)
                c = sum(y == 1 and z == 0 for y, z in pairs)
                endpoint = "accept" if exact_tail(b, c) <= Fraction(1, 20) else "reject"
                equivalent &= result["action"] == endpoint
                costs_legal &= result["calls"] == result["reused_queried"] + 2 * result["fresh_queried"]
                cases += 1
    # A seeded order affects query savings, never the endpoint result.
    order = [0] * 8 + [1] * 4
    random.Random(seed).shuffle(order)
    early = audit(order, lambda i: 1)
    null_sizes = [sum(Fraction(comb(n, b), 1 << n) for b in range(n + 1)
                      if exact_tail(b, n - b) <= Fraction(1, 20)) for n in range(13)]
    checks = {"all_small_completions_equal_endpoint": equivalent,
              "atomic_cost_accounting": costs_legal,
              "conditional_null_size_control": all(p <= Fraction(1, 20) for p in null_sizes),
              "zero_discordance_never_accepts": exact_tail(0, 0) == 1,
              "genuine_repair_stream_accepts": early["action"] == "accept",
              "completion_saves_calls": early["calls"] < len(order)}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks,
            "metrics": {"exhaustive_completed_streams": cases,
                        "max_conditional_null_rejection": float(max(null_sizes)),
                        "seeded_repair_stream_calls": early["calls"],
                        "seeded_repair_stream_saved_calls": len(order) - early["calls"]}}
