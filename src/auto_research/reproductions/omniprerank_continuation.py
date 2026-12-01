"""CPU full-state continuation/cache contract, not production OmniPreRank.

Caller-supplied suffix blocks must be deterministic and candidate independent.
No EST/LCA training, GPU cache, RPC, bidding engine or measured serving gain.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import numpy as np

REQUIRES_GPU_VALIDATION = False


class CacheMiss(ValueError):
    pass


@dataclass(frozen=True)
class StateTicket:
    request: str
    revision: str
    ids: tuple[str, ...]
    states: np.ndarray
    expires_at: float


def _ids(values):
    if isinstance(values, (str, bytes)):
        raise ValueError("explicit candidate IDs required")
    values = tuple(values)
    if any(type(i) is not str or not i for i in values) or len(set(values)) != len(values):
        raise ValueError("unique nonempty string candidate IDs required")
    return values


def save_states(request, revision, ids, states, *, now, ttl):
    ids = _ids(ids)
    states = np.asarray(states)
    if (type(request) is not str or not request or type(revision) is not str or not revision
            or states.ndim != 3 or states.shape[0] != len(ids) or not ids or min(states.shape) < 1
            or states.dtype.kind != "f" or not np.isfinite(states).all()
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in (now, ttl)) or ttl <= 0 or not math.isfinite(now + ttl)):
        raise ValueError("full candidate/token/width CPU states, identity and finite positive TTL required")
    # Immutable bytes owner prevents even setflags(write=True) on the snapshot.
    snapshot = np.frombuffer(states.tobytes(), dtype=states.dtype).reshape(states.shape)
    return StateTicket(request, revision, ids, snapshot, float(now + ttl))


def resume_states(ticket, *, request, revision, retained, now):
    retained = _ids(retained)
    if (not isinstance(ticket, StateTicket) or request != ticket.request or revision != ticket.revision
            or type(now) not in (int, float) or not math.isfinite(now) or now >= ticket.expires_at):
        raise CacheMiss("missing, expired or incompatible full-state cache; use declared shallow fallback")
    mapping = {value: index for index, value in enumerate(ticket.ids)}
    if any(value not in mapping for value in retained):
        raise CacheMiss("candidate was not part of this request")
    return ticket.states[[mapping[value] for value in retained]].copy()


def continue_or_fallback(ticket, *, request, revision, retained, now, suffix, shallow_scores):
    """Whole-package fallback uses supplied shallow scores, never invented deep scores."""
    ids = _ids(retained)
    if not isinstance(shallow_scores, dict) or any(i not in shallow_scores or type(shallow_scores[i]) not in (int, float) or not math.isfinite(shallow_scores[i]) for i in ids):
        raise ValueError("finite original shallow scores for retained candidates required")
    try:
        states = resume_states(ticket, request=request, revision=revision, retained=ids, now=now)
    except CacheMiss:
        return {"mode": "shallow_fallback", "ids": ids, "scores": tuple(shallow_scores[i] for i in ids)}
    result = np.asarray(suffix(states))
    if result.shape != (len(ids),) or not np.isfinite(result).all():
        raise ValueError("suffix must return one finite score per retained candidate")
    return {"mode": "continued", "ids": ids, "scores": tuple(float(x) for x in result)}


def work_cost(candidates, retained, *, input_cost, prefix_cost, suffix_cost, bid_cost):
    if any(type(v) is not int or v < 0 for v in (candidates, retained)) or retained > candidates:
        raise ValueError("nested nonnegative candidate counts required")
    values = (input_cost, prefix_cost, suffix_cost, bid_cost)
    if any(type(v) not in (int, float) or not math.isfinite(v) or v < 0 for v in values):
        raise ValueError("finite nonnegative arithmetic costs required")
    first = candidates * (input_cost + prefix_cost + bid_cost)
    return {"single_deep": candidates * sum(values),
            "two_continue": first + retained * (suffix_cost + bid_cost),
            "two_recompute": first + retained * sum(values)}


def diagnostic(seed=42, device="cpu"):
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("CPU-only unsigned32 seed required")
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(6, 4, 8))
    w1, w2 = rng.normal(size=(8, 8)), rng.normal(size=(8, 8))
    prefix = lambda value: np.tanh(value @ w1)
    suffix = lambda value: np.tanh(value @ w2).mean((1, 2))
    ids = tuple(str(i) for i in range(6))
    ticket = save_states("q", "fixed-v1", ids, prefix(x), now=0., ttl=2.)
    retained = ("4", "1", "5")
    states = resume_states(ticket, request="q", revision="fixed-v1", retained=retained, now=1.)
    full_scores = suffix(prefix(x))[[4, 1, 5]]
    error = float(np.max(np.abs(suffix(states) - full_scores)))
    fallback = continue_or_fallback(ticket, request="q", revision="new", retained=retained, now=1.,
                                    suffix=suffix, shallow_scores={i: float(j) for j, i in enumerate(ids)})
    costs = work_cost(16000, 2000, input_cost=1., prefix_cost=2., suffix_cost=6., bid_cost=.1)
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "checks": {"full_state_equivalence": error < 1e-12, "keeps_full_token_axes": states.shape == (3, 4, 8),
                       "immutable_snapshot": not ticket.states.flags.writeable,
                       "model_mismatch_falls_back": fallback["mode"] == "shallow_fallback",
                       "no_recovered_filtered_candidate": set(retained) <= set(ids),
                       "reuse_removes_input_and_prefix": abs(costs["two_recompute"] - costs["two_continue"] - 6000) < 1e-9},
            "metrics": {"continuation_max_abs_error": error, "retained_candidates": 3.,
                        "analytical_saved_work": costs["two_recompute"] - costs["two_continue"]}}
