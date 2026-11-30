"""Certificate-containing provenance repair, 2611.35443v1 §3.

CPU Boolean DAG state kernel relative to trusted supplied roots/rules only.
No LLM attribution, truth discovery, retrieval, source audit or agent exists.
Guarantees require fixed DAG/rules, locally correct writes, certificates and
full-structural-parent re-derivation; incomplete support is rejected.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, product
from typing import Mapping

REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class Rule:
    parents: tuple[str, ...]
    table: tuple[bool, ...]

    def __post_init__(self):
        if (type(self.parents) is not tuple or len(self.parents) > 10
                or any(not isinstance(x, str) or not x for x in self.parents)
                or len(set(self.parents)) != len(self.parents)):
            raise ValueError("unique nonempty parent IDs required; local Boolean limit is 10")
        if (type(self.table) is not tuple or len(self.table) != 2 ** len(self.parents)
                or any(type(x) is not bool for x in self.table)):
            raise ValueError("complete Boolean truth table required")

    def evaluate(self, values: Mapping[str, bool]) -> bool:
        if any(p not in values or type(values[p]) is not bool for p in self.parents):
            raise ValueError("all structural parent values must be supplied as booleans")
        index = 0
        for parent in self.parents:
            index = 2 * index + values[parent]
        return self.table[index]


def is_certificate(rule: Rule, values: Mapping[str, bool], support) -> bool:
    """Finite-domain certificate: retained values force the current output."""
    output = rule.evaluate(values)
    support = tuple(support)
    if len(set(support)) != len(support) or not set(support) <= set(rule.parents):
        raise ValueError("support must be a subset of structural parents")
    omitted = [p for p in rule.parents if p not in support]
    for assignment in product((False, True), repeat=len(omitted)):
        candidate = dict(values)
        candidate.update(zip(omitted, assignment, strict=True))
        if rule.evaluate(candidate) != output:
            return False
    return True


def minimal_certificate(rule: Rule, values: Mapping[str, bool]) -> tuple[str, ...]:
    """Small exact teaching-domain certificate, not LLM material support."""
    for count in range(len(rule.parents) + 1):
        for subset in combinations(rule.parents, count):
            if is_certificate(rule, values, subset):
                return subset
    raise AssertionError("the full parent set is always a certificate")


def value_agreement(rule: Rule, values: Mapping[str, bool]) -> tuple[str, ...]:
    """Formation-time signed-value support for unate Boolean rules (§3.4)."""
    output = rule.evaluate(values)
    selected = []
    for parent in rule.parents:
        changes = set()
        others = [p for p in rule.parents if p != parent]
        for assignment in product((False, True), repeat=len(others)):
            context = dict(zip(others, assignment, strict=True))
            changes.add(int(rule.evaluate(context | {parent: True}))
                        - int(rule.evaluate(context | {parent: False})))
        if 1 in changes and -1 in changes:
            raise ValueError("value-agreement support requires a unate rule")
        if 1 in changes and values[parent] == output:
            selected.append(parent)
        elif -1 in changes and (not values[parent]) == output:
            selected.append(parent)
    result = tuple(selected)
    if not is_certificate(rule, values, result):
        raise AssertionError("unate signed-value support must contain a certificate")
    return result


def _order(roots: Mapping[str, bool], rules: Mapping[str, Rule]) -> tuple[str, ...]:
    if (not isinstance(roots, Mapping) or not isinstance(rules, Mapping)
            or any(not isinstance(k, str) or not k or type(v) is not bool for k, v in roots.items())
            or any(not isinstance(k, str) or not k or not isinstance(v, Rule) for k, v in rules.items())
            or set(roots) & set(rules)):
        raise ValueError("disjoint named Boolean roots and Rule nodes required")
    known = set(roots)
    pending = set(rules)
    ordered = []
    while pending:
        ready = sorted(v for v in pending if set(rules[v].parents) <= known)
        if not ready:
            raise ValueError("DAG has a cycle or missing structural parent")
        ordered.extend(ready)
        pending.difference_update(ready)
        known.update(ready)
    return tuple(ordered)


@dataclass(frozen=True)
class Repair:
    state: "CertificateMemory"
    recomputed: tuple[str, ...]


class CertificateMemory:
    """Immutable-by-interface snapshot; each audit constructs a fresh state."""

    def __init__(self, roots: Mapping[str, bool], rules: Mapping[str, Rule],
                 values: Mapping[str, bool], edges: Mapping[str, tuple[str, ...]], *,
                 mode: str = "value_agreement"):
        self._order = _order(roots, rules)
        if mode not in ("value_agreement", "minimal_certificate"):
            raise ValueError("unknown certificate mode")
        if set(values) != set(roots) | set(rules) or set(edges) != set(rules):
            raise ValueError("complete values and provenance are required")
        if any(type(v) is not bool for v in values.values()) or any(values[k] != v for k, v in roots.items()):
            raise ValueError("stored roots must match trusted Boolean root input")
        for node in self._order:
            if rules[node].evaluate(values) != values[node]:
                raise ValueError("local correctness is required, not repaired by provenance")
            if not is_certificate(rules[node], values, edges[node]):
                raise ValueError("recorded edges omit a sufficient certificate")
        self._roots, self._rules = dict(roots), dict(rules)
        self._values = dict(values)
        self._edges = {node: tuple(support) for node, support in edges.items()}
        self._mode = mode

    @classmethod
    def create(cls, roots: Mapping[str, bool], rules: Mapping[str, Rule], *,
               mode: str = "value_agreement") -> "CertificateMemory":
        order = _order(roots, rules)
        if mode not in ("value_agreement", "minimal_certificate"):
            raise ValueError("unknown certificate mode")
        values, edges = dict(roots), {}
        chooser = value_agreement if mode == "value_agreement" else minimal_certificate
        for node in order:
            values[node] = rules[node].evaluate(values)
            edges[node] = chooser(rules[node], values)
        return cls(roots, rules, values, edges, mode=mode)

    def snapshot(self) -> dict:
        return {"roots": dict(self._roots), "values": dict(self._values),
                "edges": dict(self._edges)}

    def audit(self, corrections: Mapping[str, bool]) -> Repair:
        if (not isinstance(corrections, Mapping) or not set(corrections) <= set(self._roots)
                or any(type(value) is not bool for value in corrections.values())):
            raise ValueError("corrections must update known roots with Boolean values")
        changed = {k for k, value in corrections.items() if value != self._roots[k]}
        reachable = set(changed)
        for node in self._order:
            if reachable.intersection(self._edges[node]):
                reachable.add(node)
        recomputed = tuple(node for node in self._order if node in reachable)
        roots = self._roots | dict(corrections)
        values, edges = self._values | dict(corrections), dict(self._edges)
        chooser = value_agreement if self._mode == "value_agreement" else minimal_certificate
        for node in recomputed:
            # Omitted provenance parents are STILL consulted for re-derivation.
            values[node] = self._rules[node].evaluate(values)
            edges[node] = chooser(self._rules[node], values)
        state = CertificateMemory(roots, self._rules, values, edges, mode=self._mode)
        return Repair(state, recomputed)


def diagnostic(seed: int = 42, device: str = "cpu") -> dict:
    if type(seed) is not int or not 0 <= seed < 2**32 or device != "cpu":
        raise ValueError("32-bit nonnegative integer seed and CPU-only execution required")
    rules = {"or": Rule(("a", "b"), (False, True, True, True)),
             "out": Rule(("or", "c"), (False, False, False, True))}
    initial = CertificateMemory.create({"a": True, "b": True, "c": False}, rules)
    original = initial.snapshot()
    first = initial.audit({"a": False})
    second = first.state.audit({"b": False, "c": True})
    oracle = CertificateMemory.create(second.state.snapshot()["roots"], rules)
    no_change = second.state.audit({"a": False})
    minimal = CertificateMemory.create(original["roots"], rules, mode="minimal_certificate")
    checks = {
        "input_snapshot_unchanged": initial.snapshot() == original,
        "redundant_or_stays_true": first.state.snapshot()["values"]["or"],
        "omitted_parent_can_skip_child": "out" not in first.recomputed,
        "simultaneous_correction_matches_full_rebuild": second.state.snapshot()["values"] == oracle.snapshot()["values"],
        "sequential_refreshes_support": first.state.snapshot()["edges"]["or"] == ("b",),
        "no_op_audit_does_no_work": not no_change.recomputed,
        "minimal_certificate_is_sufficient": is_certificate(rules["or"], original["values"], minimal.snapshot()["edges"]["or"]),
    }
    return {"seed": seed, "device": "cpu", "evaluation_tier": "l1_mechanism",
            "diagnostic_only": True, "checks": checks,
            "metrics": {"first_recomputed_nodes": len(first.recomputed),
                        "second_recomputed_nodes": len(second.recomputed),
                        "recorded_edges": sum(map(len, original["edges"].values()))}}
