"""Negative controls for one offline Nov09 catalog-fact compatibility rule."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import shutil
import socket
import subprocess

import pytest

import nov09_source_compat as compat
from oct18_frozen_sources import verify_sources as strict_verify

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov09-atom-increment"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture
def frozen():
    return load(AUDIT / "frozen-sources.json")


@pytest.fixture
def workspace(tmp_path):
    # A deliberately Git-free copy: the portable historical proof must suffice.
    for relative in (*compat.HISTORICAL_HASHES, compat.CORRECTION_PATH):
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)
    assert not (tmp_path / ".git").exists()
    return tmp_path


def verify(workspace, frozen):
    compat.verify_nov09_sources(workspace, frozen["commit"], frozen["source_sha256"], frozen["proof"])


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                    encoding="utf-8")


def test_original_snapshot_and_exact_reviewed_patch_are_independently_bound(workspace, frozen):
    original = compat._HISTORICAL_SPEC
    assert sha256(original).hexdigest() == frozen["source_sha256"][compat.SPEC_PATH]
    before = json.loads(original)
    after = load(workspace / compat.SPEC_PATH)
    patch = load(workspace / compat.CORRECTION_PATH)["catalog_updates"]
    assert set(patch) == {"code", "code_status", "cost_assessment"}
    assert compat._canonical(after) == compat._canonical(before | patch)
    assert sha256(compat._canonical(patch)).hexdigest() == compat.APPROVED_FACTS_SHA256
    verify(workspace, frozen)
    # The original, unmodified snapshot needs no later correction record.
    (workspace / compat.SPEC_PATH).write_bytes(original)
    (workspace / compat.CORRECTION_PATH).unlink()
    verify(workspace, frozen)


def test_global_verifier_remains_strict_for_corrected_catalog(workspace, frozen):
    with pytest.raises(ValueError, match="current source SHA256 differs"):
        strict_verify(workspace, frozen["commit"], frozen["source_sha256"], frozen["proof"])


def test_compatibility_is_offline_and_always_uses_original_strict_proof(workspace, frozen, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("historical verification must not use Git, network, or subprocesses")

    calls = []

    def strict_spy(mirror, commit, hashes, proof):
        assert mirror != workspace and not (mirror / ".git").exists()
        assert commit == frozen["commit"] and hashes == frozen["source_sha256"] and proof == frozen["proof"]
        for path in compat.HISTORICAL_HASHES:
            expected = compat._HISTORICAL_SPEC if path == compat.SPEC_PATH else (workspace / path).read_bytes()
            assert (mirror / path).read_bytes() == expected
        calls.append(mirror)
        strict_verify(mirror, commit, hashes, proof)

    monkeypatch.setattr(subprocess, "check_output", forbidden)
    monkeypatch.setattr(subprocess, "run", forbidden)
    monkeypatch.setattr(socket, "socket", forbidden)
    monkeypatch.setattr(compat, "verify_sources", strict_spy)
    verify(workspace, frozen)
    assert len(calls) == 1 and not calls[0].exists()


def test_verification_does_not_write_original_proof_metrics_or_current_sources(workspace, frozen):
    evidence = [AUDIT / "frozen-sources.json"]
    evidence.extend((ROOT / "docs").glob("**/metrics/component-cpu-seeds42-44.json"))
    before_evidence = {path: sha256(path.read_bytes()).hexdigest() for path in evidence}
    before_sources = {path: (workspace / path).read_bytes()
                      for path in (*compat.HISTORICAL_HASHES, compat.CORRECTION_PATH)}
    verify(workspace, frozen)
    assert before_sources == {path: (workspace / path).read_bytes() for path in before_sources}
    assert before_evidence == {path: sha256(path.read_bytes()).hexdigest() for path in evidence}


@pytest.mark.parametrize("path", sorted(set(compat.HISTORICAL_HASHES) - {compat.SPEC_PATH}))
def test_every_other_frozen_source_still_requires_exact_original_bytes(workspace, frozen, path):
    target = workspace / path
    target.write_bytes(target.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="current source SHA256 differs"):
        verify(workspace, frozen)


@pytest.mark.parametrize("field,value", [
    ("requires_gpu_validation", True), ("requires_gpu_validation", 0),
    ("promotion_eligible", 0), ("full_experiment_review_done", 1),
    ("implementation_status", "full_pipeline"), ("evaluation_tier", "l2"),
    ("local_operator", "arbitrary.module.execute"), ("local_command", "execute something else"),
    ("adapter", "new-runtime-adapter"), ("full_experiment_status", "implemented"),
    ("extra_field", "unreviewed"), ("published_at", "2026-11-29T00:00:00Z"),
])
def test_any_nonapproved_value_or_json_type_change_is_rejected(workspace, frozen, field, value):
    path = workspace / compat.SPEC_PATH
    current = load(path)
    current[field] = value
    write_json(path, current)
    with pytest.raises(ValueError, match="outside the exact reviewed factual correction"):
        verify(workspace, frozen)


def test_deleting_an_execution_field_is_rejected(workspace, frozen):
    path = workspace / compat.SPEC_PATH
    current = load(path)
    del current["local_operator"]
    write_json(path, current)
    with pytest.raises(ValueError, match="outside the exact reviewed factual correction"):
        verify(workspace, frozen)


@pytest.mark.parametrize("field", sorted(compat.FACT_FIELDS))
def test_current_facts_must_equal_exact_approved_values(workspace, frozen, field):
    path = workspace / compat.SPEC_PATH
    current = load(path)
    current[field] = "unreviewed replacement"
    write_json(path, current)
    with pytest.raises(ValueError, match="outside the exact reviewed factual correction"):
        verify(workspace, frozen)


@pytest.mark.parametrize("change", ["value", "nested_cost", "missing", "extra", "paper"])
def test_review_record_tampering_cannot_authorize_a_different_patch(workspace, frozen, change):
    path = workspace / compat.CORRECTION_PATH
    correction = load(path)
    if change == "value":
        correction["catalog_updates"]["code"] += "/other"
    elif change == "nested_cost":
        correction["catalog_updates"]["cost_assessment"]["decision"] = "run full experiment"
    elif change == "missing":
        del correction["catalog_updates"]["code_status"]
    elif change == "extra":
        correction["catalog_updates"]["requires_gpu_validation"] = False
    else:
        correction["paper"] = "agent-research:some-other-paper"
    write_json(path, correction)
    with pytest.raises(ValueError, match="reviewed Nov29 factual patch differs"):
        verify(workspace, frozen)


@pytest.mark.parametrize("target", [compat.SPEC_PATH, compat.CORRECTION_PATH])
@pytest.mark.parametrize("bad", [
    b'{"key":"a","key":"a"}', b'{"key":NaN}', b'{"key":Infinity}',
    b'{"key":-Infinity}', b'[]', b'invalid JSON', b'\xff',
])
def test_ambiguous_or_nonfinite_json_inputs_are_rejected(workspace, frozen, target, bad):
    (workspace / target).write_bytes(bad)
    with pytest.raises(ValueError):
        verify(workspace, frozen)


def test_semantically_equal_json_formatting_does_not_change_execution_contract(workspace, frozen):
    path = workspace / compat.SPEC_PATH
    value = load(path)
    path.write_text(json.dumps(dict(reversed(list(value.items()))), ensure_ascii=True), encoding="utf-8")
    verify(workspace, frozen)


def test_original_catalog_snapshot_tampering_is_rejected(workspace, frozen, monkeypatch):
    monkeypatch.setattr(compat, "_HISTORICAL_SPEC", compat._HISTORICAL_SPEC + b"\n")
    with pytest.raises(ValueError, match="original Nov09 catalog snapshot differs"):
        verify(workspace, frozen)


@pytest.mark.parametrize("change", ["commit", "missing_hash", "extra_hash", "changed_hash", "proof_paths", "proof_commit", "object"])
def test_wrong_or_partial_historical_identity_is_rejected(workspace, frozen, change):
    altered = deepcopy(frozen)
    if change == "commit":
        altered["commit"] = "0" * 40
    elif change == "missing_hash":
        del altered["source_sha256"]["scripts/run_nov09_components.py"]
    elif change == "extra_hash":
        altered["source_sha256"]["arbitrary.py"] = "0" * 64
    elif change == "changed_hash":
        altered["source_sha256"][compat.SPEC_PATH] = "0" * 64
    elif change == "proof_paths":
        altered["proof"]["paths"].pop()
    elif change == "proof_commit":
        altered["proof"]["commit"] = "0" * 40
    else:
        identity = next(iter(altered["proof"]["objects"]))
        altered["proof"]["objects"][identity]["data_base64"] = "not-base64!"
    with pytest.raises(ValueError):
        verify(workspace, altered)


@pytest.mark.parametrize("target", [compat.SPEC_PATH, "scripts/run_nov09_components.py", compat.CORRECTION_PATH])
def test_missing_or_symlinked_sources_are_not_admissible(workspace, frozen, target):
    path = workspace / target
    path.unlink()
    with pytest.raises(ValueError, match="current regular file"):
        verify(workspace, frozen)
    path.symlink_to(ROOT / target)
    with pytest.raises(ValueError, match="symlinks"):
        verify(workspace, frozen)


def test_symlinked_intermediate_source_directory_is_rejected(workspace, frozen):
    path = workspace / "src/auto_research/agent_research"
    moved = path.with_name("real_agent_research")
    path.rename(moved)
    path.symlink_to(moved, target_is_directory=True)
    with pytest.raises(ValueError, match="symlinks"):
        verify(workspace, frozen)


def test_fact_fields_are_not_runtime_inputs_to_the_frozen_nov09_runner():
    import ast

    tree = ast.parse((ROOT / "scripts/run_nov09_components.py").read_text())
    used = {node.slice.value for node in ast.walk(tree)
            if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name)
            and node.value.id == "spec" and isinstance(node.slice, ast.Constant)}
    assert used and not used & compat.FACT_FIELDS
