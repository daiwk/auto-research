import pytest

from auto_research.agent_research.mini_frontier_lab import (
    FrontierSummary,
    GradedTask,
    diagnostic,
    summarize_frontier,
)


def test_frontier_aggregation_preserves_direction_and_both_denominators():
    summary = summarize_frontier([
        GradedTask(0.0, 4.0, (2.0, None)),
        GradedTask(5.0, 1.0, (1.0, 0.0)),
        GradedTask(10.0, 20.0, (9.0, 19.0)),
    ])
    assert summary.frontier_score == pytest.approx((0.25 + 1.0 + 0.45) / 3)
    assert summary.pass_at_1 == pytest.approx(1 / 3)
    assert summary.pass_at_2 == pytest.approx(1 / 3)


def test_frontier_pass_at_2_is_any_attempt_per_task():
    assert summarize_frontier([
        GradedTask(0.0, 10.0, (10.0, None)),
        GradedTask(3.0, 2.0, (None, 2.0)),
    ]) == FrontierSummary(frontier_score=0.5, pass_at_1=0.5, pass_at_2=1.0)


def test_large_finite_endpoints_keep_interior_score_finite():
    assert summarize_frontier([
        GradedTask(-1e308, 1e308, (0.0, None)),
    ]) == FrontierSummary(frontier_score=0.25, pass_at_1=0.0, pass_at_2=0.0)


@pytest.mark.parametrize("tasks", [
    [],
    [GradedTask(1.0, 1.0, (None, None))],
    [GradedTask(1.0, float("inf"), (None, None))],
    [GradedTask(0.0, 1.0, (float("nan"), None))],
    [GradedTask(0.0, 1.0, (None,))],
])
def test_rejects_incomplete_or_undefined_scoring_contract(tasks):
    with pytest.raises(ValueError):
        summarize_frontier(tasks)


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_cpu_diagnostic_contract(seed):
    result = diagnostic(seed)
    assert result["seed"] == seed
    assert result["device"] == "cpu"
    assert result["evaluation_tier"] == "l1_mechanism"
    assert result["diagnostic_only"] is True
    assert all(result["checks"].values())


def test_no_cuda_or_mps_path():
    with pytest.raises(ValueError, match="only cpu"):
        diagnostic(42, device="cuda")
