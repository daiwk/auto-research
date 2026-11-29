"""APEX sparse-history and evaluation-plan kernel (arXiv:2606.11459v1).

CPU L1 diagnostic only. No prompt generation, LLM/evaluator calls, hidden
answers, test-set selection or Evolve integration. Undefined paper cases
(unseen items, insufficient pools/budgets, sparse pass-rate denominators) are
not silently repaired. See the adjacent paper write-up for those boundaries.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import random
from typing import Mapping

REQUIRES_GPU_VALIDATION = False
Score = int | None


def _count(value, name: str, *, positive: bool = False) -> int:
    if type(value) is not int or value < int(positive):
        raise ValueError(f"{name} must be a {'positive' if positive else 'nonnegative'} integer")
    return value


def _real(value, name: str, *, ratio: bool = False) -> float:
    if type(value) not in (int, float):
        raise ValueError(f"{name} must be finite and nonnegative")
    try:
        number = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} exceeds finite numerical range") from exc
    if not math.isfinite(number) or number < 0:
        raise ValueError(f"{name} must be finite and nonnegative")
    if ratio and number > 1:
        raise ValueError(f"{name} must be in [0, 1]")
    return number


def _score(value, *, missing: bool = True) -> Score:
    if value is None and missing:
        return None
    if type(value) is not int or value not in (0, 1):
        raise ValueError("scores must be explicit integer 0/1 (or None only for unobserved cells)")
    return value


def _ids(values, name: str) -> tuple[str, ...]:
    if isinstance(values, (str, bytes)):
        raise ValueError(f"{name} must be a sequence of unique nonempty strings")
    try:
        result = tuple(values)
    except TypeError as exc:
        raise ValueError(f"{name} must be a sequence") from exc
    if not result or any(type(x) is not str or not x.strip() for x in result):
        raise ValueError(f"{name} must contain nonempty strings")
    if len(set(result)) != len(result):
        raise ValueError(f"{name} must be unique")
    return result


@dataclass(frozen=True)
class SparseHistory:
    """Ordered unique prompt lineage and sparse observed development scores.

    A prompt occurs once; incremental evaluations fill its existing row. This
    avoids counting the same cached outcome as multiple historical prompts.
    Prompt IDs are identifiers, not prompt text or generated answers.
    """

    item_ids: tuple[str, ...]
    prompt_ids: tuple[str, ...]
    rows: tuple[tuple[Score, ...], ...]
    current_prompt: str

    def __post_init__(self):
        items = _ids(self.item_ids, "item_ids")
        prompts = _ids(self.prompt_ids, "prompt_ids")
        try:
            rows = tuple(tuple(_score(x) for x in row) for row in self.rows)
        except TypeError as exc:
            raise ValueError("rows must be a rectangular sparse score matrix") from exc
        if len(rows) != len(prompts) or any(len(row) != len(items) for row in rows):
            raise ValueError("score matrix axes must match prompt_ids and item_ids")
        if self.current_prompt not in prompts:
            raise ValueError("current_prompt must identify an observed lineage row")
        object.__setattr__(self, "item_ids", items)
        object.__setattr__(self, "prompt_ids", prompts)
        object.__setattr__(self, "rows", rows)

    @property
    def current_scores(self) -> tuple[Score, ...]:
        return self.rows[self.prompt_ids.index(self.current_prompt)]


@dataclass(frozen=True)
class Stratification:
    source: SparseHistory
    lookback: int
    tiers: tuple[str, ...]
    recent_valid: tuple[tuple[int, ...], ...]

    def bucket(self, tier: str, status: Score) -> tuple[str, ...]:
        if tier not in ("E", "H", "M"):
            raise ValueError("tier must be E, H or M")
        _score(status)
        return tuple(item for item, actual_tier, score in zip(
            self.source.item_ids, self.tiers, self.source.current_scores
        ) if tier == actual_tier and score == status)


def stratify(history: SparseHistory, lookback: int = 5) -> Stratification:
    """Algorithm 2 / Eqs.6-7: last k valid outcomes per item, not last k rows.

    Initial EvaluateFull makes every item observed in the paper's normal
    workflow. Empty histories are outside Eq.7, so reject rather than label
    unseen as Mixed using Algorithm 2's otherwise branch.
    """
    if not isinstance(history, SparseHistory):
        raise ValueError("history must be SparseHistory")
    _count(lookback, "lookback", positive=True)
    recent, tiers = [], []
    for i, item in enumerate(history.item_ids):
        valid = tuple(row[i] for row in history.rows if row[i] is not None)[-lookback:]
        if not valid:
            raise ValueError(f"unseen item {item!r}: initial full evaluation is required")
        recent.append(valid)
        tiers.append("E" if set(valid) == {1} else "H" if set(valid) == {0} else "M")
    return Stratification(history, lookback, tuple(tiers), tuple(recent))


def _rng(seed: int) -> random.Random:
    _count(seed, "seed")
    if seed >= 2**32:
        raise ValueError("seed must fit in 32 unsigned bits")
    return random.Random(seed)


def _priority_sample(first: tuple[str, ...], second: tuple[str, ...], size: int,
                     rng: random.Random) -> tuple[str, ...]:
    if size > len(first) + len(second):
        raise ValueError("paper-priority pools cannot satisfy quota; no fallback is specified")
    head = rng.sample(first, min(size, len(first)))
    tail = rng.sample(second, size - len(head))
    return tuple(head + tail)


@dataclass(frozen=True)
class MutationBatch:
    item_ids: tuple[str, ...]
    used_after: frozenset[str]
    usage_reset: bool


def sample_mutation(strata: Stratification, batch_size: int, used=(), *, seed: int = 42) -> MutationBatch:
    """Eq.8 / Sec.4.2: unused Mixed-Fail first, then Hard-Fail.

    Reset only when the entire eligible failure pool is exhausted. A nonempty
    unused pool smaller than m is rejected: v1 gives no partial-cycle rule.
    No failure content, critique or mutation LLM is implemented.
    """
    _count(batch_size, "batch_size", positive=True)
    rng = _rng(seed)
    if isinstance(used, (str, bytes)):
        raise ValueError("used must be a collection of item IDs")
    try:
        previous = frozenset(used)
    except TypeError as exc:
        raise ValueError("used must be a collection of item IDs") from exc
    if not previous.issubset(strata.source.item_ids):
        raise ValueError("used contains unknown item IDs")
    mixed, hard = strata.bucket("M", 0), strata.bucket("H", 0)
    eligible = frozenset(mixed + hard)
    if not eligible:
        raise ValueError("no observed failures are eligible for mutation")
    reset = eligible.issubset(previous)
    active_used = frozenset() if reset else previous
    first = tuple(x for x in mixed if x not in active_used)
    second = tuple(x for x in hard if x not in active_used)
    selected = _priority_sample(first, second, batch_size, rng)
    return MutationBatch(selected, active_used.union(selected), reset)


@dataclass(frozen=True)
class SelectionPlan:
    strata: Stratification
    alpha: float
    rho_mix: float
    rho_all: float
    budget_items: int
    required: tuple[str, ...]
    positive: tuple[str, ...]
    negative: tuple[str, ...]

    @property
    def evaluation_ids(self) -> tuple[str, ...]:
        return self.required + self.positive + self.negative

    @property
    def current_missing(self) -> tuple[str, ...]:
        cached = dict(zip(self.strata.source.item_ids, self.strata.source.current_scores))
        return tuple(item for item in self.evaluation_ids if cached[item] is None)

    @property
    def current_cache_hits(self) -> tuple[str, ...]:
        missing = set(self.current_missing)
        return tuple(item for item in self.evaluation_ids if item not in missing)

    @property
    def evaluation_calls(self) -> int:
        # A new candidate has no existing cache row; each selected item is new.
        return len(self.evaluation_ids) + len(self.current_missing)


def plan_selection(strata: Stratification, budget_items: int, *, alpha: float,
                   rho_mix: float, rho_all: float, seed: int = 42,
                   remaining_calls: int | None = None) -> SelectionPlan:
    """Algorithm 1 lines8-15 / Eq.10, with exact incremental cell accounting.

    rho values must be explicitly supplied: v1 does not define the denominator
    when the current row is sparse. They are not inferred by treating missing
    outcomes as failures or by reading an unobserved oracle score matrix.
    N is a datapoint quota, not the global number of inference/evaluation calls.
    """
    _count(budget_items, "budget_items", positive=True)
    anchor = _real(alpha, "alpha")
    mix, overall = _real(rho_mix, "rho_mix", ratio=True), _real(rho_all, "rho_all", ratio=True)
    rng = _rng(seed)
    required = strata.bucket("M", None)
    remaining = budget_items - len(required)
    if remaining < 0:
        raise ValueError("required Mixed-unknown set exceeds item budget")
    kpos = math.floor(min(anchor, mix, overall) * remaining)
    kneg = remaining - kpos
    positive = _priority_sample(strata.bucket("M", 1), strata.bucket("E", None), kpos, rng)
    negative = _priority_sample(strata.bucket("M", 0), strata.bucket("H", None), kneg, rng)
    plan = SelectionPlan(strata, anchor, mix, overall, budget_items, required, positive, negative)
    if remaining_calls is not None:
        _count(remaining_calls, "remaining_calls")
        if plan.evaluation_calls > remaining_calls:
            raise ValueError("global call budget cannot cover all uncached requested cells")
    return plan


def _results(values: Mapping[str, int], required: tuple[str, ...], name: str) -> dict[str, int]:
    if not isinstance(values, Mapping) or set(values) != set(required):
        raise ValueError(f"{name} must contain exactly the requested item IDs")
    return {key: _score(values[key], missing=False) for key in required}


@dataclass(frozen=True)
class SelectionUpdate:
    history: SparseHistory
    accepted: bool
    alpha: float
    new_sum: int
    current_sum: int
    evaluation_calls: int


def accept_results(plan: SelectionPlan, new_prompt: str, new_results: Mapping[str, int],
                   current_results: Mapping[str, int], *, beta: float = 0.03) -> SelectionUpdate:
    """Algorithm 1 lines15-19 / Eq.9, using only supplied observed outcomes.

    Strictly larger mean on the identical Deval accepts; ties keep the parent.
    Incrementally update the parent cache and append the new candidate row even
    when rejected. Validate all results before constructing a new immutable
    history. No callback can access hidden answers through this numeric API.
    """
    source = plan.strata.source
    if type(new_prompt) is not str or not new_prompt.strip() or new_prompt in source.prompt_ids:
        raise ValueError("new_prompt must be a fresh nonempty prompt identifier")
    step = _real(beta, "beta")
    new = _results(new_results, plan.evaluation_ids, "new_results")
    missing = _results(current_results, plan.current_missing, "current_results")
    cached = dict(zip(source.item_ids, source.current_scores))
    cached.update(missing)
    parent_sum = sum(cached[item] for item in plan.evaluation_ids)
    new_sum = sum(new.values())
    accepted = new_sum > parent_sum
    alpha = plan.alpha + (step if accepted else 0.0)
    if not math.isfinite(alpha):
        raise ValueError("anchor update exceeds finite numerical range")
    parent_index = source.prompt_ids.index(source.current_prompt)
    rows = list(source.rows)
    rows[parent_index] = tuple(cached[item] for item in source.item_ids)
    rows.append(tuple(new.get(item) for item in source.item_ids))
    history = SparseHistory(source.item_ids, source.prompt_ids + (new_prompt,), tuple(rows),
                            new_prompt if accepted else source.current_prompt)
    return SelectionUpdate(history, accepted, alpha, new_sum, parent_sum, plan.evaluation_calls)


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    """Replay a supplied score-table control, not a prompt/LLM experiment."""
    _rng(seed)
    if device != "cpu":
        raise ValueError("APEX kernel supports CPU-only diagnostics")
    history = SparseHistory(
        ("m0a", "m0b", "m1a", "m1b", "mu", "eu", "hu", "e1", "h0"),
        ("ancestor", "sibling", "parent"),
        ((1, 1, 0, 0, 0, 1, 0, 1, 0),
         (0, 0, 1, 1, 1, 1, 0, 1, 0),
         (0, 0, 1, 1, None, None, None, 1, 0)), "parent")
    strata = stratify(history, 3)
    mutation = sample_mutation(strata, 2, seed=seed)
    reset = sample_mutation(strata, 2, used=("m0a", "m0b", "h0"), seed=seed)
    plan = plan_selection(strata, 7, alpha=0.5, rho_mix=0.7, rho_all=0.8,
                          seed=seed, remaining_calls=10)
    current = {"mu": 0, "eu": 1, "hu": 0}
    result = accept_results(plan, "child", {x: 1 for x in plan.evaluation_ids}, current)
    tie = accept_results(plan, "tied", {
        x: dict(zip(history.item_ids, history.current_scores)).get(x)
        if x not in current else current[x] for x in plan.evaluation_ids
    }, current)
    checks = {
        "mixed_fail_first": set(mutation.item_ids) == {"m0a", "m0b"},
        "exhausted_usage_reset": reset.usage_reset,
        "required_unknown_preserved": plan.required == ("mu",),
        "quota_and_fallback": len(plan.positive) == 3 and len(plan.negative) == 3
        and "eu" in plan.positive and "hu" in plan.negative,
        "cache_cell_accounting": plan.evaluation_calls == 10 and len(plan.current_cache_hits) == 4,
        "strict_better_and_anchor": result.accepted and result.alpha == 0.53,
        "ties_preserve_parent": not tie.accepted and tie.alpha == 0.5,
        "history_updated_without_duplicate_parent": len(result.history.rows) == 4
        and result.history.current_prompt == "child",
    }
    metrics = {"evaluation_items": len(plan.evaluation_ids),
            "planned_evaluation_cells": plan.evaluation_calls,
            "cached_parent_cells": len(plan.current_cache_hits),
            "positive_quota": len(plan.positive), "negative_quota": len(plan.negative),
            "anchor_after_success": result.alpha, "model_calls_executed": 0}
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks, "metrics": metrics,
            "self_checks": checks, **metrics,
            "training_executed": False, "evolve_integrated": False}
