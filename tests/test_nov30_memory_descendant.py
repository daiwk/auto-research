"""Exhaustive Boolean certificates, sequential/simultaneous audits and negative controls."""
from itertools import product

import pytest

from auto_research.agent_research.memory_descendant import (
    CertificateMemory, Rule, diagnostic, is_certificate, minimal_certificate, value_agreement,
)

OR = Rule(("a", "b"), (False, True, True, True))
AND = Rule(("a", "b"), (False, False, False, True))
XOR = Rule(("a", "b"), (False, True, True, False))


def test_overdetermined_or_has_certificate_but_no_but_for_edges():
    values = {"a": True, "b": True}
    assert value_agreement(OR, values) == ("a", "b")
    assert minimal_certificate(OR, values) == ("a",)
    assert not is_certificate(OR, values, ())
    assert OR.evaluate(values | {"a": False}) == OR.evaluate(values)
    assert OR.evaluate(values | {"b": False}) == OR.evaluate(values)
    with pytest.raises(ValueError, match="certificate"):
        CertificateMemory(values, {"z": OR}, values | {"z": True}, {"z": ()})


def test_full_parent_rederivation_restores_omitted_support_and_old_state_unchanged():
    original = CertificateMemory.create({"a": True, "b": True}, {"z": OR}, mode="minimal_certificate")
    before = original.snapshot()
    first = original.audit({"a": False})
    assert first.recomputed == ("z",)
    assert first.state.snapshot()["values"]["z"] is True
    assert first.state.snapshot()["edges"]["z"] == ("b",)
    second = first.state.audit({"b": False})
    assert second.state.snapshot()["values"]["z"] is False
    assert original.snapshot() == before
    external = original.snapshot()
    external["values"]["z"] = False
    assert original.snapshot() == before


def test_all_two_parent_boolean_rules_have_exact_minimal_certificates():
    for table in product((False, True), repeat=4):
        rule = Rule(("a", "b"), table)
        for pair in product((False, True), repeat=2):
            values = dict(zip(rule.parents, pair, strict=True))
            certificate = minimal_certificate(rule, values)
            assert is_certificate(rule, values, certificate)
            try:
                support = value_agreement(rule, values)
            except ValueError:
                assert table in ((False, True, True, False), (True, False, False, True))
            else:
                assert is_certificate(rule, values, support)


@pytest.mark.parametrize("mode", ["value_agreement", "minimal_certificate"])
def test_exhaustive_three_root_dag_all_sequential_and_joint_corrections(mode):
    rules = {"z": OR, "out": Rule(("z", "c"), (False, False, False, True))}
    for start in product((False, True), repeat=3):
        initial = CertificateMemory.create(dict(zip(("a", "b", "c"), start, strict=True)), rules, mode=mode)
        for finish in product((False, True), repeat=3):
            corrections = dict(zip(("a", "b", "c"), finish, strict=True))
            joint = initial.audit(corrections).state
            sequential = initial
            for key, value in reversed(list(corrections.items())):
                sequential = sequential.audit({key: value}).state
            expected = CertificateMemory.create(corrections, rules, mode=mode)
            assert joint.snapshot()["values"] == sequential.snapshot()["values"] == expected.snapshot()["values"]


def test_negative_polarity_and_constant_rules():
    negative_and = Rule(("a", "b"), (False, True, False, False))  # not a and b
    assert value_agreement(negative_and, {"a": False, "b": True}) == ("a", "b")
    constant = Rule(("a", "b"), (True,) * 4)
    assert value_agreement(constant, {"a": False, "b": False}) == ()
    assert minimal_certificate(Rule((), (False,)), {}) == ()
    with pytest.raises(ValueError, match="unate"):
        value_agreement(XOR, {"a": False, "b": True})


def test_initial_local_error_bad_provenance_and_cycle_rejected():
    with pytest.raises(ValueError, match="local correctness"):
        CertificateMemory({"a": True, "b": False}, {"z": OR},
                          {"a": True, "b": False, "z": False}, {"z": ("a",)})
    with pytest.raises(ValueError, match="cycle or missing"):
        CertificateMemory.create({}, {"a": Rule(("b",), (False, True)), "b": Rule(("a",), (False, True))})
    with pytest.raises(ValueError, match="cycle or missing"):
        CertificateMemory.create({}, {"z": OR})
    with pytest.raises(ValueError):
        is_certificate(OR, {"a": True, "b": False}, ("bogus",))
    with pytest.raises(ValueError):
        is_certificate(OR, {"a": True, "b": False}, ("a", "a"))


@pytest.mark.parametrize("parents,table", [(("a", "a"), (False,) * 4), (("a",), (0, 1)),
                                           (("a",), (True,)), (("",), (False, True))])
def test_invalid_rules(parents, table):
    with pytest.raises(ValueError):
        Rule(parents, table)


def test_invalid_correction_is_atomic_and_noop_does_no_work():
    state = CertificateMemory.create({"a": True, "b": False}, {"z": OR})
    old = state.snapshot()
    for invalid in [{"a": 1}, {"unknown": False}, {"z": False}]:
        with pytest.raises(ValueError):
            state.audit(invalid)
        assert state.snapshot() == old
    assert state.audit({"a": True}).recomputed == ()


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_diagnostic(seed):
    result = diagnostic(seed)
    assert all(result["checks"].values()) and result == diagnostic(seed)
    assert result["diagnostic_only"] and result["evaluation_tier"] == "l1_mechanism"


@pytest.mark.parametrize("seed,device", [(True, "cpu"), (-1, "cpu"), (2**32, "cpu"), (42, "cuda")])
def test_invalid_execution(seed, device):
    with pytest.raises(ValueError):
        diagnostic(seed, device)
