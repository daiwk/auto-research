"""REAL Eq6/Algorithm1 bookkeeping on externally evaluated validation counts.

No analyzer, semantic judge, diagnosis, rubric generation or production model.
Human labels here are offline feedback, never an evaluated agent's input.
"""
from __future__ import annotations

from itertools import combinations
from numbers import Integral
import numpy as np

REQUIRES_GPU_VALIDATION = False


def _int(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, Integral) or value < minimum:
        raise ValueError("nonnegative integer required")
    return int(value)


def select_confusion_cells(records, *, excluded=(), labels=(0, 1, 2, 3)):
    """Eq6: highest nonempty eligible off-diagonal cell PER INDUSTRY.

    Return all maximal ties: the source specifies no tie-breaking convention.
    Each input is (industry, human_reference, prediction); no LLM is evaluated.
    """
    allowed = {_int(x) for x in labels}
    if len(allowed) != len(labels) or len(allowed) < 2:
        raise ValueError("distinct ordinal labels required")
    blocked = set()
    for industry, truth, prediction in excluded:
        if not isinstance(industry, str) or not industry or truth not in allowed or prediction not in allowed or truth == prediction:
            raise ValueError("invalid excluded cell")
        blocked.add((industry, _int(truth), _int(prediction)))
    counts = {}
    for industry, truth, prediction in records:
        truth, prediction = _int(truth), _int(prediction)
        if not isinstance(industry, str) or not industry or truth not in allowed or prediction not in allowed:
            raise ValueError("invalid feedback record")
        cell = industry, truth, prediction
        if truth != prediction and cell not in blocked:
            counts[cell] = counts.get(cell, 0) + 1
    result = {}
    for cell, count in counts.items():
        industry, truth, prediction = cell
        score = count * abs(truth - prediction)
        current = result.setdefault(industry, {"score": score, "cells": []})
        if score > current["score"]:
            current.update(score=score, cells=[])
        if score == current["score"]:
            current["cells"].append({"cell": cell, "count": count})
    return result


def select_validated_patches(patches, scores):
    """Algorithm1 lines28–35; <=3 externally produced, statically checked patches.

    Scores map every subset to (correct,total) on ONE fixed validation split.
    Singleton regressions are excluded before exhaustive subset search; ties
    prefer fewer changes. Remaining equal-cardinality ties are returned, not
    silently resolved. No rubric is generated/applied, no test labels read.
    """
    if not isinstance(patches, (tuple, list)) or len(patches) > 3 or any(not isinstance(p, str) or not p for p in patches):
        raise ValueError("at most3 named patches required")
    if len(set(patches)) != len(patches):
        raise ValueError("duplicate patch")
    required = {frozenset(s) for n in range(len(patches) + 1) for s in combinations(patches, n)}
    normalized = {}
    for key, value in scores.items():
        subset = frozenset(key)
        if subset in normalized or subset not in required or len(subset) != len(key):
            raise ValueError("invalid/duplicate subset score")
        correct, total = map(_int, value)
        if total < 1 or correct > total:
            raise ValueError("invalid validation counts")
        normalized[subset] = correct, total
    if set(normalized) != required or len({n for _, n in normalized.values()}) != 1:
        raise ValueError("complete fixed-split subset evaluations required")
    baseline = normalized[frozenset()][0]
    eligible = {p for p in patches if normalized[frozenset([p])][0] >= baseline}
    candidates = [s for s in required if s <= eligible]
    best = max(normalized[s][0] for s in candidates)
    size = min(len(s) for s in candidates if normalized[s][0] == best)
    winners = [s for s in candidates if normalized[s][0] == best and len(s) == size]
    improvement = best > baseline
    return {"eligible_patch_ids": tuple(p for p in patches if p in eligible),
            "optimal_sets": tuple(tuple(p for p in patches if p in s) for s in sorted(winners, key=lambda s: tuple(p for p in patches if p in s))),
            "strict_improvement": improvement, "exclude_selected_cell": not improvement,
            "correct": best, "total": normalized[frozenset()][1]}


def diagnostic(seed=42, device="cpu"):
    if device != "cpu":
        raise ValueError("CPU bookkeeping only; no CUDA/model path")
    seed = _int(seed)
    rng = np.random.default_rng(seed)
    records = [("A", 0, 3), ("A", 0, 1), ("A", 0, 1), ("B", 2, 1)]
    selected = select_confusion_cells(records)
    base = int(rng.integers(30, 40))
    scores = {(): (base, 100), ("a",): (base + 2, 100), ("b",): (base - 1, 100), ("a", "b"): (base + 10, 100)}
    result = select_validated_patches(["a", "b"], scores)
    unchanged = select_validated_patches(["a"], {(): (base, 100), ("a",): (base, 100)})
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism", "diagnostic_only": True,
            "formal_comparison": False, "promotion_eligible": False, "evolve_integrated": False,
            "checks": {"weighted_discrepancy_not_count_only": selected["A"]["cells"][0]["cell"] == ("A", 0, 3),
                       "per_industry_selection": set(selected) == {"A", "B"},
                       "regressing_singleton_cannot_be_rescued_by_combo": result["optimal_sets"] == (("a",),),
                       "strict_improvement_required": unchanged["optimal_sets"] == ((),) and unchanged["exclude_selected_cell"]},
            "metrics": {"fixture_selected_industries": len(selected), "fixture_selected_changes": 1,
                        "fixture_validation_correct_gain": result["correct"] - base}}
