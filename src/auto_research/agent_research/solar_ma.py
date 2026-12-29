"""SOLAR-MA §§4.3–4.6, deterministic chunks and bounded branch repair.

A CPU diagnostic of an already emitted plan. Scheduling is serial, references
carry whole text outputs and patches replace nodes on a fixed DAG. No model,
tool generation, resource locks, or claim of end-to-end task performance.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from graphlib import TopologicalSorter
from random import Random

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class Ref:
    """A reference to one declared dependency's output."""

    node: str


@dataclass(frozen=True)
class Node:
    id: str
    kind: str
    op: str
    deps: tuple[str, ...] = ()
    args: tuple[str | Ref, ...] = ()
    retries: int = 0


@dataclass(frozen=True)
class Result:
    output: str = ""
    error: str = ""


@dataclass(frozen=True)
class RepairRequest:
    failed: str
    error: str
    ancestors: tuple[Node, ...]
    editable: tuple[Node, ...]


@dataclass(frozen=True)
class Trace:
    version: int
    results: dict[str, Result]
    attempts: dict[str, int]


def _validate(node: Node) -> None:
    if any(not isinstance(s, str) or not s.strip() for s in (node.id, node.op)):
        raise ValueError("node id and operation must be nonempty strings")
    if not isinstance(node.deps, tuple) or not all(isinstance(d, str) for d in node.deps):
        raise ValueError("expected a tuple of dependency ids")
    if len(set(node.deps)) != len(node.deps):
        raise ValueError("duplicate dependency")
    if (
        not isinstance(node.args, tuple)
        or type(node.retries) is not int
        or not 0 <= node.retries <= 8
    ):
        raise ValueError("expected tuple arguments and 0–8 retries")
    if node.kind == "tool":
        for arg in node.args:
            if not isinstance(arg, str) and not (isinstance(arg, Ref) and arg.node in node.deps):
                raise ValueError("expected text or a declared dependency reference")
    elif (
        node.kind not in ("rule", "merge")
        or node.op not in ("concat", "all_success", "any_success")
        or not node.deps
        or node.args
        or node.retries
    ):
        raise ValueError("expected a deterministic rule or merge over dependencies")


def _request(
    plan: dict[str, Node], order: tuple[str, ...], final: str, failed: str, error: str
) -> RepairRequest:
    # A join ends the editable branch. Even a single-parent node *after* a
    # join could be reached from a separate branch and must stay immutable.
    editable = {failed}
    for key in order:
        node = plan[key]
        if (
            key != final
            and node.kind != "merge"
            and len(node.deps) == 1
            and node.deps[0] in editable
        ):
            editable.add(key)
    ancestors = set(plan[failed].deps)
    for key in reversed(order):
        if key in ancestors:
            ancestors.update(plan[key].deps)
    return RepairRequest(
        failed,
        error,
        tuple(plan[k] for k in order if k in ancestors),
        tuple(plan[k] for k in order if k in editable),
    )


def _patch(request: RepairRequest, patch: Sequence[Node]) -> dict[str, Node]:
    """Validate the entire proposed edit before allowing any state change."""
    scope = {n.id: n for n in request.editable}
    changes = {}
    for node in patch:
        _validate(node)
        old = scope.get(node.id)
        if not old or node.id in changes or node.deps != old.deps or node.kind != old.kind:
            raise ValueError("patch changes scope, topology or node type")
        changes[node.id] = node
    if changes.get(request.failed, scope[request.failed]) == scope[request.failed]:
        raise ValueError("patch must change the failed node")
    return changes


def _execute(
    node: Node, results: dict[str, Result], tools: Mapping[str, Callable[..., str]]
) -> Result:
    deps = [results[k] for k in node.deps]
    successful = [r.output for r in deps if not r.error]
    if node.kind == "tool":
        tool = tools.get(node.op)
        if tool is None:
            return Result(error="missing_tool")
        args = (results[a.node].output if isinstance(a, Ref) else a for a in node.args)
        try:
            output = tool(*args)
        except TimeoutError:
            return Result(error="timeout")
        except ValueError:
            return Result(error="invalid_input")
        if not isinstance(output, str):
            return Result(error="invalid_output")
        return Result(output)
    if node.op == "concat":
        return Result("\n".join(successful))
    ok = len(successful) == len(deps) if node.op == "all_success" else bool(successful)
    return Result("true") if ok else Result(error="dependency_failed")


def run_chunk(
    nodes: Sequence[Node],
    final: str,
    tools: Mapping[str, Callable[..., str]],
    *,
    repair: Callable[[RepairRequest], Sequence[Node]] | None = None,
    max_repairs: int = 1,
) -> Trace:
    """Run a small chunk. Tools signal transient/structural faults with TimeoutError/ValueError.

    The cap bounds patch proposals across the whole chunk. A rejected edit
    terminates the failed node. Merge barriers still inspect terminal results.
    """
    if not 1 <= len(nodes) <= 64 or type(max_repairs) is not int or not 0 <= max_repairs <= 8:
        raise ValueError("expected 1–64 nodes and 0–8 repair proposals")
    for node in nodes:
        _validate(node)
    plan = {n.id: n for n in nodes}
    if (
        len(plan) != len(nodes)
        or final not in plan
        or any(d not in plan for n in nodes for d in n.deps)
    ):
        raise ValueError("duplicate id, missing final or dangling dependency")
    order = tuple(TopologicalSorter({n.id: n.deps for n in nodes}).static_order())
    if {d for n in nodes for d in n.deps} != plan.keys() - {final}:
        raise ValueError("the final node must be the only sink")
    version = 1
    results: dict[str, Result] = {}
    attempts: Counter[str] = Counter()
    for key in order:
        node = plan[key]
        if node.kind != "merge" and any(results[d].error for d in node.deps):
            results[key] = Result(error="dependency_failed")
            continue
        while True:
            node = plan[key]
            for _ in range(node.retries + 1):
                attempts[key] += 1
                result = _execute(node, results, tools)
                if result.error != "timeout":
                    break
            if not (
                result.error and key != final and node.kind == "tool" and repair and max_repairs
            ):
                break
            max_repairs -= 1
            request = _request(plan, order, final, key, result.error)
            proposal = repair(request)
            try:
                changes = _patch(request, proposal)
            except ValueError:
                result = Result(error="repair_rejected")
                break
            # Descendants are still pending in topological order. Keep all
            # completed outputs and retry just this node in the new version.
            plan.update(changes)
            version += 1
        results[key] = result
    return Trace(version, results, dict(attempts))


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    """Inject transient and structural faults, with and without a valid edit."""
    if device != "cpu":
        raise ValueError("SOLAR-MA diagnostic is CPU-only")
    rng = Random(seed)
    failures = rng.randint(1, 3)
    text = f"part-{rng.randrange(10000)}"
    nodes = (
        Node("first", "tool", "read", args=(text,), retries=failures),
        Node("second", "tool", "missing", args=("label",)),
        Node("format", "tool", "lower", ("second",), (Ref("second"),)),
        Node("join", "merge", "concat", ("format", "first")),
        Node("done", "merge", "all_success", ("format", "join")),
    )

    def trial(budget: int) -> Trace:
        remaining = failures

        def read(value: str) -> str:
            nonlocal remaining
            if remaining:
                remaining -= 1
                raise TimeoutError
            return value

        def propose(request: RepairRequest) -> tuple[Node, ...]:
            source, formatter = request.editable
            return replace(source, op="echo"), replace(formatter, op="upper")

        return run_chunk(
            nodes,
            "done",
            {"read": read, "echo": str, "upper": str.upper, "lower": str.lower},
            repair=propose,
            max_repairs=budget,
        )

    baseline, repaired = trial(0), trial(1)
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "no_repair_fails": baseline.results["done"].error == "dependency_failed",
            "failed_branch_skipped": "format" not in baseline.attempts
            and baseline.results["join"] == Result(text),
            "ordered_merge": repaired.results["join"] == Result("LABEL\n" + text),
            "only_failed_tool_rescheduled": repaired.attempts["second"] == 2
            and repaired.attempts["first"] == failures + 1,
            "accepted_edit": repaired.version == 2 and repaired.results["done"] == Result("true"),
        },
        "metrics": {
            "injected_timeouts": failures,
            "first_branch_attempts": repaired.attempts["first"],
            "failed_tool_attempts": repaired.attempts["second"],
            "accepted_repairs": repaired.version - 1,
        },
    }
