"""ProofEvolve verified-closure arithmetic on supplied kernel-accepted AND-OR DAGs."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from fractions import Fraction
from graphlib import TopologicalSorter


REQUIRES_GPU_VALIDATION = False
ProofGraph = Mapping[str, Sequence[Sequence[str]]]


def _order(graph: ProofGraph, root: str) -> tuple[str, ...]:
    if root not in graph:
        raise ValueError("proof root is missing")
    dependencies = {}
    for node, alternatives in graph.items():
        dependencies[node] = set()
        for children in alternatives:
            if len(set(children)) != len(children) or any(child not in graph for child in children):
                raise ValueError("each accepted edge must have distinct declared child states")
            dependencies[node].update(children)
    # CycleError is a ValueError; no partially computed closure can escape.
    order = tuple(TopologicalSorter(dependencies).static_order())
    return order


def _values(graph: ProofGraph, order: Sequence[str], close: str | None = None) -> dict[str, Fraction]:
    values: dict[str, Fraction] = {}
    for node in order:
        if node == close:
            values[node] = Fraction(1)
            continue
        # A verified zero-child closing edge has value one. An open leaf has no edges.
        alternatives = [
            sum((values[child] for child in children), Fraction(0)) / len(children)
            if children else Fraction(1)
            for children in graph[node]
        ]
        values[node] = max(alternatives, default=Fraction(0))
    return values


def verified_closure(graph: ProofGraph, root: str) -> Fraction:
    """Equations 8–10, with exact uniform child weights and alternative-edge max."""
    return _values(graph, _order(graph, root))[root]


def frontier_gains(graph: ProofGraph, root: str) -> dict[str, Fraction]:
    """Equation 13: counterfactually close each unresolved leaf, without changing the DAG."""
    order = _order(graph, root)
    base = _values(graph, order)[root]
    reachable = {root}
    for node in reversed(order):
        if node in reachable:
            reachable.update(child for edge in graph[node] for child in edge)
    return {node: _values(graph, order, close=node)[root] - base
            for node in order if node in reachable and not graph[node]}


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("ProofEvolve closure diagnostic is CPU-only")
    proved, open_a, open_b = f"proof-{seed}", "a", "b"
    graph = {"root": ((proved, open_a), (open_b,)), proved: ((),), open_a: (), open_b: ()}
    initial = verified_closure(graph, "root")
    gains = frontier_gains(graph, "root")
    completed = graph | {open_a: ((),)}
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "and_mean_or_max": initial == Fraction(1, 2),
            "counterfactual_gains": gains == {open_a: Fraction(1, 2), open_b: Fraction(1, 2)},
            "closed_completion": verified_closure(completed, "root") == 1 and not graph[open_a],
            "alternative_kept": verified_closure(graph | {"root": (*graph["root"], (open_a,))}, "root") == initial,
        },
        "metrics": {"partial_closure": float(initial),
                    "largest_counterfactual_gain": float(max(gains.values())),
                    "closure_after_certified_leaf": float(verified_closure(completed, "root"))},
    }
