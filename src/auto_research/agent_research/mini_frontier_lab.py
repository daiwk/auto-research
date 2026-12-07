"""Mini-Frontier-Lab report §2.1: aggregation of already graded trials."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from math import fsum, isfinite
from random import Random


REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class GradedTask:
    """Two trials on a single task and GPU calibration. None marks an invalid deliverable."""

    baseline: float
    frontier: float
    trials: tuple[float | None, float | None]


@dataclass(frozen=True)
class FrontierSummary:
    frontier_score: float
    pass_at_1: float
    pass_at_2: float


def summarize_frontier(tasks: Sequence[GradedTask]) -> FrontierSummary:
    """Give each planned task equal weight and count invalid trials as failures."""
    if not tasks:
        raise ValueError("at least one graded task is required")

    task_progress = []
    task_pass_at_1 = []
    task_pass_at_2 = []
    for task in tasks:
        baseline, frontier = task.baseline, task.frontier
        if not isfinite(baseline) or not isfinite(frontier) or baseline == frontier:
            raise ValueError("baseline and frontier must be distinct finite values")
        if len(task.trials) != 2:
            raise ValueError("each task requires both planned trials")
        scores = []
        passes = []
        lower_is_better = frontier < baseline
        for score in task.trials:
            if score is None:
                scores.append(0.0)
                passes.append(False)
                continue
            if not isfinite(score):
                raise ValueError("graded scores must be finite or None for invalid deliverables")
            reaches_frontier = score <= frontier if lower_is_better else score >= frontier
            beats_baseline = score < baseline if lower_is_better else score > baseline
            passes.append(reaches_frontier)
            if reaches_frontier:
                scores.append(1.0)
            elif beats_baseline:
                gap = frontier - baseline
                if isfinite(gap):
                    scores.append((score - baseline) / gap)
                else:
                    scores.append((score / 2 - baseline / 2) / (frontier / 2 - baseline / 2))
            else:
                scores.append(0.0)
        task_progress.append(fsum(scores) / 2)
        task_pass_at_1.append(sum(passes) / 2)
        task_pass_at_2.append(any(passes))

    return FrontierSummary(
        frontier_score=fsum(task_progress) / len(tasks),
        pass_at_1=fsum(task_pass_at_1) / len(tasks),
        pass_at_2=fsum(task_pass_at_2) / len(tasks),
    )


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Exercise both metric directions, exact reaching, clipping and invalid zero."""
    if device != "cpu":
        raise ValueError("Mini-Frontier-Lab score diagnostic supports only cpu")
    shift = Random(seed).randint(0, 64)
    tasks = [
        GradedTask(shift + 8, shift + 16, (shift + 14, shift + 16)),
        GradedTask(shift + 8, shift, (shift - 2, None)),
        GradedTask(shift, shift + 8, (shift - 2, shift + 2)),
    ]
    result = summarize_frontier(tasks)
    checks = {
        "gap_scaled_and_clipped": result.frontier_score == 0.5,
        "pass_at_1_counts_all_trials": result.pass_at_1 == 1 / 3,
        "pass_at_2_counts_tasks_once": result.pass_at_2 == 2 / 3,
    }
    return {
        "seed": seed,
        "device": device,
        "evaluation_tier": "l1_mechanism",
        "diagnostic_only": True,
        "checks": checks,
        "metrics": {
            "frontier_score": result.frontier_score,
            "frontier_pass_at_1": result.pass_at_1,
            "frontier_pass_at_2": result.pass_at_2,
            "synthetic_tasks": len(tasks),
        },
    }
