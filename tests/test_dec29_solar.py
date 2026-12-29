"""SOLAR-MA deterministic chunk and repair-scope checks."""

from dataclasses import replace

import pytest

from auto_research.agent_research.solar_ma import Node, Ref, Result, diagnostic, run_chunk


def test_reference_and_merge_follow_declared_order_even_when_plan_is_unsorted():
    nodes = (
        Node("final", "merge", "concat", ("b", "a")),
        Node("a", "tool", "echo", args=("left",)),
        Node("b", "tool", "join", ("a",), ("right", Ref("a"))),
    )
    trace = run_chunk(nodes, "final", {"echo": str, "join": lambda *args: "-".join(args)})
    assert trace.results["final"] == Result("right-left\nleft")
    assert trace.attempts == {"a": 1, "b": 1, "final": 1}


def test_scoped_repair_stops_at_join_and_keeps_other_branch_results():
    nodes = (
        Node("source", "tool", "echo", args=("abcd",)),
        Node("other", "tool", "echo", args=("x",)),
        Node("bad", "tool", "unknown", ("source",), (Ref("source"),)),
        Node("down", "tool", "lower", ("bad",), (Ref("bad"),)),
        Node("join", "rule", "concat", ("down", "other")),
        Node("shared", "tool", "echo", ("join",), (Ref("join"),)),
        Node("final", "merge", "concat", ("shared",)),
    )

    def repair(req):
        assert req.failed == "bad" and req.error == "missing_tool"
        assert req.ancestors == (nodes[0],)
        assert req.editable == nodes[2:4]
        bad, down = req.editable
        return [replace(bad, op="echo"), replace(down, op="upper")]

    trace = run_chunk(nodes, "final", {"echo": str, "upper": str.upper}, repair=repair)
    assert trace.version == 2 and trace.results["final"] == Result("ABCD\nx")
    assert trace.attempts == {n.id: (2 if n.id == "bad" else 1) for n in nodes}


@pytest.mark.parametrize(
    "illegal",
    [
        Node("other", "tool", "upper"),
        Node("join", "merge", "any_success", ("bad", "other")),
        Node("after", "tool", "upper", ("join",)),
        Node("final", "rule", "concat", ("after",)),
        Node("new", "tool", "upper"),
        Node("bad", "tool", "echo"),
    ],
)
def test_repair_is_atomic_and_cannot_rewrite_a_contract_or_cross_a_merge(illegal):
    nodes = (
        Node("bad", "tool", "missing"),
        Node("other", "tool", "echo", args=("ok",)),
        Node("join", "merge", "concat", ("bad", "other")),
        Node("after", "tool", "echo", ("join",), (Ref("join"),)),
        Node("final", "rule", "concat", ("after",)),
    )
    trace = run_chunk(
        nodes,
        "final",
        {"echo": str},
        repair=lambda req: [replace(req.editable[0], op="echo"), illegal],
    )
    assert trace.version == 1 and trace.attempts["bad"] == 1
    assert trace.results["bad"].error == "repair_rejected"
    assert trace.results["final"] == Result("ok")


def test_retry_exhaustion_and_global_repair_budget():
    def timeout():
        raise TimeoutError

    def repair(req):
        return [replace(req.editable[0], op="other_missing")]

    nodes = (
        Node("a", "tool", "slow", retries=2),
        Node("b", "tool", "missing"),
        Node("z", "merge", "any_success", ("a", "b")),
    )
    trace = run_chunk(nodes, "z", {"slow": timeout}, repair=repair, max_repairs=1)
    assert trace.version == 2 and trace.attempts == {"a": 4, "b": 1, "z": 1}
    assert trace.results["z"].error == "dependency_failed"


def test_terminal_failures_skip_rules_and_are_visible_at_a_merge():
    def invalid():
        raise ValueError

    nodes = (
        Node("a", "tool", "invalid", retries=3),
        Node("b", "tool", "echo", args=("pass",)),
        Node("c", "rule", "concat", ("a",)),
        Node("z", "merge", "any_success", ("c", "b")),
    )
    trace = run_chunk(nodes, "z", {"invalid": invalid, "echo": str})
    assert trace.results["a"].error == "invalid_input"
    assert trace.results["c"].error == "dependency_failed"
    assert trace.attempts == {"a": 1, "b": 1, "z": 1}
    assert trace.results["z"] == Result("true")


@pytest.mark.parametrize(
    "bad",
    [
        Node("bad", "llm", "plan", ("a",)),
        Node("bad", "tool", "echo", ("a",), (Ref("b"),)),
        Node("bad", "tool", "echo", ("missing",)),
        Node("bad", "tool", "echo", ("bad", "a")),
        Node("bad", "tool", "echo", ("a", "a")),
        Node("bad", "tool", "echo", ("a",), retries=-1),
        Node("bad", "tool", "echo", ("a",), retries=9),
        Node("bad", "tool", "echo", ("a",), retries=True),
        Node("bad", "rule", "unknown", ("a",)),
        Node("bad", "tool", "echo"),
        Node("a", "tool", "echo"),
    ],
)
def test_invalid_chunk_rejected_before_tool_calls(bad):
    with pytest.raises(ValueError):
        run_chunk((Node("a", "tool", "echo"), bad), "bad", {"echo": pytest.fail})


@pytest.mark.parametrize(
    "change",
    [
        Node("bad", "tool", "echo", ("side",)),
        Node("bad", "tool", "echo", args=(Ref("side"),)),
        Node("bad", "tool", "missing"),
        Node("bad", "tool", "echo", ("bad",)),
    ],
)
def test_patch_cannot_rewire_or_leave_the_failure_unchanged(change):
    nodes = (
        Node("bad", "tool", "missing"),
        Node("side", "tool", "echo"),
        Node("z", "merge", "all_success", ("bad", "side")),
    )
    trace = run_chunk(nodes, "z", {"echo": str}, repair=lambda _: [change])
    assert trace.results["bad"].error == "repair_rejected" and trace.version == 1


def test_diagnostic_cpu_controls_only():
    counts = set()
    for seed in (42, 43, 44):
        row = diagnostic(seed, device="cpu")
        assert row["seed"] == seed and row["device"] == "cpu"
        assert row["diagnostic_only"] is True and row["evaluation_tier"] == "l1_mechanism"
        assert all(check is True for check in row["checks"].values())
        assert row["metrics"]["accepted_repairs"] == 1
        counts.add(row["metrics"]["injected_timeouts"])
    assert counts == {1, 2, 3}
    with pytest.raises(ValueError):
        diagnostic(42, device="cuda")
