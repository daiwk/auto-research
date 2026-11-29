"""Fixed-v1 APEX numeric/control contracts, not LLM capability tests."""
from dataclasses import FrozenInstanceError
import math

import pytest

from auto_research.agent_research.apex_prompt import (
    REQUIRES_GPU_VALIDATION,
    SparseHistory,
    accept_results,
    diagnostic,
    plan_selection,
    sample_mutation,
    stratify,
)


def history():
    return SparseHistory(
        ("m0a", "m0b", "m1a", "m1b", "mu", "eu", "hu", "e1", "h0"),
        ("ancestor", "sibling", "parent"),
        ((1, 1, 0, 0, 0, 1, 0, 1, 0),
         (0, 0, 1, 1, 1, 1, 0, 1, 0),
         (0, 0, 1, 1, None, None, None, 1, 0)), "parent")


def plan(**kwargs):
    return plan_selection(stratify(history(), 3), 7,
                          **({"alpha": 0.5, "rho_mix": 0.7, "rho_all": 0.8} | kwargs))


def test_eq6_last_k_valid_not_last_k_rows():
    h = SparseHistory(("x",), ("a", "b", "c", "d", "e"),
                      ((0,), (1,), (None,), (None,), (1,)), "e")
    assert stratify(h, 3).recent_valid == ((0, 1, 1),)
    assert stratify(h, 3).tiers == ("M",)
    assert stratify(h, 2).tiers == ("E",)


def test_eq7_tiers_and_current_status_are_separate():
    strata = stratify(history(), 3)
    assert strata.bucket("M", 0) == ("m0a", "m0b")
    assert strata.bucket("M", 1) == ("m1a", "m1b")
    assert strata.bucket("M", None) == ("mu",)
    assert strata.bucket("E", None) == ("eu",)
    assert strata.bucket("H", None) == ("hu",)
    assert strata.bucket("E", 1) == ("e1",)
    assert strata.bucket("H", 0) == ("h0",)


def test_current_prompt_need_not_be_last_candidate():
    h = history()
    rejected_last = SparseHistory(h.item_ids, h.prompt_ids, h.rows, "ancestor")
    assert stratify(rejected_last, 3).bucket("M", 0) == ("m1a", "m1b", "mu")


def test_unseen_is_rejected_instead_of_implicit_mixed():
    h = SparseHistory(("unseen",), ("p",), ((None,),), "p")
    with pytest.raises(ValueError, match="unseen"):
        stratify(h)


@pytest.mark.parametrize("k", [0, -1, True, 1.0, "5"])
def test_invalid_lookback(k):
    with pytest.raises(ValueError):
        stratify(history(), k)


@pytest.mark.parametrize("bad", [True, 0.5, 2, -1, math.nan, "1"])
def test_history_accepts_only_binary_observations(bad):
    with pytest.raises(ValueError):
        SparseHistory(("x",), ("p",), ((bad,),), "p")


@pytest.mark.parametrize("items,prompts,rows,current", [
    (("x", "x"), ("p",), ((0, 1),), "p"),
    (("x",), ("p", "p"), ((0,), (1,)), "p"),
    (("x",), ("p",), ((0, 1),), "p"),
    (("x",), ("p",), ((0,),), "missing"),
    ((), ("p",), ((),), "p"),
])
def test_history_identity_and_shape_rejection(items, prompts, rows, current):
    with pytest.raises(ValueError):
        SparseHistory(items, prompts, rows, current)


def test_history_copies_mutable_inputs():
    rows = [[0]]
    h = SparseHistory(["x"], ["p"], rows, "p")
    rows[0][0] = 1
    assert h.rows == ((0,),)
    with pytest.raises(FrozenInstanceError):
        h.current_prompt = "q"


def test_eq8_unused_mixed_fail_before_hard():
    strata = stratify(history(), 3)
    first = sample_mutation(strata, 2, seed=42)
    assert set(first.item_ids) == {"m0a", "m0b"}
    assert not first.usage_reset
    second = sample_mutation(strata, 1, first.used_after, seed=42)
    assert second.item_ids == ("h0",)
    assert not second.usage_reset
    third = sample_mutation(strata, 2, second.used_after, seed=42)
    assert third.usage_reset
    assert set(third.item_ids) == {"m0a", "m0b"}
    assert third.used_after == frozenset({"m0a", "m0b"})


def test_used_resets_after_exhaustion_not_when_batch_is_partly_short():
    with pytest.raises(ValueError, match="quota"):
        sample_mutation(stratify(history(), 3), 2, ("m0a", "m0b"))
    with pytest.raises(ValueError, match="unknown"):
        sample_mutation(stratify(history(), 3), 1, ("missing",))


def test_no_observed_failures_cannot_fabricate_mutation():
    h = SparseHistory(("x",), ("p",), ((1,),), "p")
    with pytest.raises(ValueError, match="no observed failures"):
        sample_mutation(stratify(h), 1)


def test_eq10_required_then_priority_quotas_and_cache_calls():
    p = plan()
    assert p.required == ("mu",)
    assert set(p.positive[:2]) == {"m1a", "m1b"}
    assert p.positive[2:] == ("eu",)
    assert set(p.negative[:2]) == {"m0a", "m0b"}
    assert p.negative[2:] == ("hu",)
    assert len(set(p.evaluation_ids)) == p.budget_items == 7
    assert set(p.current_missing) == {"mu", "eu", "hu"}
    assert len(p.current_cache_hits) == 4
    assert p.evaluation_calls == 10  # Seven new + three uncached parent cells.


@pytest.mark.parametrize("alpha,mix,overall", [(0.3, 1., 1.), (1., 0.3, 1.), (1., 1., 0.3)])
def test_each_eq10_clamp_is_active(alpha, mix, overall):
    p = plan_selection(stratify(history(), 3), 5, alpha=alpha, rho_mix=mix, rho_all=overall)
    assert len(p.positive) == 1  # floor(0.3 * (5 - 1)).
    assert len(p.negative) == 3


def test_required_unknown_budget_overflow_rejected():
    h = SparseHistory(("x", "y"), ("a", "b", "p"),
                      ((0, 0), (1, 1), (None, None)), "p")
    with pytest.raises(ValueError, match="required"):
        plan_selection(stratify(h), 1, alpha=0.2, rho_mix=0.5, rho_all=0.5)


def test_short_positive_or_negative_pool_is_not_reallocated():
    for ratio in (0., 1.):
        with pytest.raises(ValueError, match="quota"):
            plan(alpha=ratio, rho_mix=1., rho_all=1.)


def test_global_budget_counts_uncached_parent_cells():
    assert plan(remaining_calls=10).evaluation_calls == 10
    with pytest.raises(ValueError, match="global call budget"):
        plan(remaining_calls=9)


@pytest.mark.parametrize("field,value", [
    ("alpha", -1), ("alpha", math.inf), ("alpha", True),
    ("alpha", 10**400),
    ("rho_mix", 1.01), ("rho_all", math.nan), ("rho_all", None),
])
def test_invalid_explicit_pass_rate_contract(field, value):
    with pytest.raises(ValueError):
        plan(**{field: value})


def test_success_updates_cache_and_alpha_without_clipping():
    p = plan(alpha=1.2, rho_mix=0.5, rho_all=0.8)
    old = p.strata.source
    result = accept_results(p, "child", {x: 1 for x in p.evaluation_ids},
                            {"mu": 0, "eu": 1, "hu": 0}, beta=0.03)
    assert result.accepted and result.alpha == 1.23
    assert result.history.current_prompt == "child"
    assert result.history.prompt_ids == old.prompt_ids + ("child",)
    assert old.current_scores[4:7] == (None, None, None)
    assert result.history.rows[2][4:7] == (0, 1, 0)
    assert result.history.rows[3][-2:] == (None, None)  # Never requested.


def test_tie_retains_parent_but_records_rejected_candidate():
    p = plan()
    missing = {"mu": 0, "eu": 1, "hu": 0}
    scores = dict(zip(p.strata.source.item_ids, p.strata.source.current_scores)) | missing
    result = accept_results(p, "tie", {x: scores[x] for x in p.evaluation_ids}, missing)
    assert not result.accepted
    assert result.alpha == p.alpha
    assert result.history.current_prompt == "parent"
    assert result.history.prompt_ids[-1] == "tie"


@pytest.mark.parametrize("which", ["missing_new", "extra_new", "missing_parent", "overwrite_cached", "partial"])
def test_result_commit_rejects_missing_extra_or_partial_scores(which):
    p = plan()
    new = {x: 1 for x in p.evaluation_ids}
    parent = {"mu": 0, "eu": 1, "hu": 0}
    if which == "missing_new":
        new.pop("mu")
    elif which == "extra_new":
        new["e1"] = 1
    elif which == "missing_parent":
        parent.pop("mu")
    elif which == "overwrite_cached":
        parent["m1a"] = 0
    else:
        new["mu"] = 0.5
    with pytest.raises(ValueError):
        accept_results(p, "child", new, parent)
    assert p.strata.source.current_scores[4:7] == (None, None, None)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic_is_cpu_only_fixed_score_control(seed):
    result = diagnostic(seed)
    assert not REQUIRES_GPU_VALIDATION
    assert result["diagnostic_only"]
    assert all(result["self_checks"].values())
    assert result["model_calls_executed"] == 0
    assert result["planned_evaluation_cells"] == 10
    assert result == diagnostic(seed)


def test_uniform_diagnostic_return_contract():
    result = diagnostic(42)
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["checks"] == result["self_checks"]
    assert all(type(value) in (int, float) and math.isfinite(value)
               for value in result["metrics"].values())
    assert all(result[key] == value for key, value in result["metrics"].items())


@pytest.mark.parametrize("kwargs", [{"device": "cuda"}, {"seed": True}, {"seed": 2**32}])
def test_diagnostic_rejects_gpu_or_invalid_seed(kwargs):
    with pytest.raises(ValueError):
        diagnostic(**kwargs)
