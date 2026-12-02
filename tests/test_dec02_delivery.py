"""Fixed CPU-only scope, failed-source semantics and bilingual evidence binding."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import index_dec02_captures as captures
import run_dec02_latest_components as runner

AUDIT = ROOT / "docs/research-audits/dec02-latest"


def load(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("key", sorted(runner.config()["components"]))
def test_cpu_components_do_not_claim_cuda_or_capability(key):
    row = runner.config()["components"][key]
    module = runner.load_component("auto_research." + row["module"][:-3].replace("/", "."))
    assert module.REQUIRES_GPU_VALIDATION is False
    runner.validate_diagnostic(module.diagnostic(42, device="cpu"), 42, key)
    with pytest.raises(ValueError):
        module.diagnostic(42, device="cuda")


def test_five_actual_runs_are_bound_to_the_same_frozen_source_and_raw():
    frozen, raw = load(AUDIT / "frozen-sources.json"), load(AUDIT / "raw-cpu.json")
    assert len(frozen["source_sha256"]) == 9
    assert runner.source_hashes() == frozen["source_sha256"]
    runner.validate_raw(raw, frozen)
    with pytest.raises(ValueError, match="No CUDA"):
        runner.validate_raw(raw | {"device": "cuda"}, frozen)
    for key, row in runner.config()["components"].items():
        spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{row['domain']}/{key}.json")
        metric = load(ROOT / "docs" / spec["detail_path"].replace("README.md", "metrics/component-cpu-seeds42-44.json"))
        assert metric["per_seed"] == raw["components"][key]["per_seed"]
        assert metric["evaluation_tier"] == row["evaluation_tier"]
        assert metric["provenance"]["executed_source_sha256"] == frozen["source_sha256"]
        assert metric["provenance"]["commit"] == raw["code_commit"] == frozen["commit"]
        assert metric["provenance"]["raw_runner_artifact_sha256"] == sha256((AUDIT / "raw-cpu.json").read_bytes()).hexdigest()
        assert metric["diagnostic_only"] is True and metric["formal_comparison"] is False
        assert metric["promotion_eligible"] is metric["evolve_integrated"] is False


def test_eight_selected_reviews_are_not_eight_today_or_full_reproductions():
    scope = load(AUDIT / "task-scope.json")
    assert scope["selected_scope_complete"] is True
    assert scope["all_sources_exhaustive"] is scope["watermark_advanced"] is False
    assert scope["review_watermark_unchanged"] == "2026-11-15"
    assert scope["counts"] == {"papers": 8, "cpu_components": 5, "cpu_l1_components": 4,
        "cpu_l0_interfaces": 1, "review_only": 3, "cuda_components": 0,
        "bilingual_questions": 32, "same_topic_deep_updates": 8,
        "full_capability_reproductions": 0, "new_first_publications_today": 0}
    assert len(set(scope["accepted_papers"])) == len(scope["papers"]) == 8
    for row in scope["papers"]:
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
        assert row["full_experiment_review_done"] is row["review_done"] is True
        assert "不复现（审查 DONE）" in row["deferral_reason"]
        assert row["automatic_retry"] is row["automatic_implementation_queue"] is False
        assert row["full_capability_reproduced"] is row["requires_gpu_validation"] is False
        page = ROOT / "docs" / row["detail_path"]
        assert f"<!-- source-sha256: {sha256(page.read_bytes()).hexdigest()} -->" in page.with_name("README-en.md").read_text()
        if not row["component_implemented"]:
            assert row["local_operator"] is row["local_command"] is None
            assert not (page.parent / "metrics").exists()


def test_failed_api_does_not_empty_or_reject_the_prior_successful_inventory():
    metadata, bulletin = load(AUDIT / "metadata-index.json"), load(AUDIT / "announcement-index.json")
    captures.validate_existing(metadata, bulletin)
    assert metadata["schema_version"] == 3
    assert len(metadata["receipts"]) == 1 and "403" in metadata["receipts"][0]["error"]
    assert metadata["current_successful_identity_count"] is None
    assert "identities" not in metadata
    assert bulletin["unique_identity_count"] == 2385
    assert bulletin["event_count"] == 3433
    assert bulletin["new_to_prior_bulletin_capture"] == 2349
    assert bulletin["announcement_dates_observed"] == ["2026-12-01"]
    assert len(bulletin["receipts"]) == 9
    coverage = load(AUDIT / "source-coverage.json")
    assert coverage["metadata_identities"] is None
    assert coverage["metadata_failure_is_no_new_paper_evidence"] is False
    assert coverage["next_metadata_overlap_floor_utc"] == "2026-11-27T00:00:00Z"
    assert coverage["watermark_advanced"] is False


@pytest.mark.parametrize("field,value", [("transport_complete", True), ("current_successful_identity_count", 0),
    ("coverage_complete_to_overlap_boundary", True), ("prior_inventory_dispositions_changed", True)])
def test_api_failure_rejects_false_completion_or_empty_population(field, value):
    metadata, bulletin = load(AUDIT / "metadata-index.json"), load(AUDIT / "announcement-index.json")
    metadata[field] = value
    with pytest.raises(ValueError):
        captures.validate_existing(metadata, bulletin)


def test_bulletin_rejects_fabricated_publication_dates_and_complete_method_review():
    metadata, bulletin = load(AUDIT / "metadata-index.json"), load(AUDIT / "announcement-index.json")
    for field in ("original_publication_dates_inferred", "semantic_method_review_complete"):
        changed = deepcopy(bulletin)
        changed[field] = True
        with pytest.raises(ValueError):
            captures.validate_existing(metadata, changed)


def test_industrial_gate_reads_experimental_setting_not_ab_keywords():
    rows = load(AUDIT / "industrial-primary-review.json")["candidates"]
    assert len(rows) == 6
    assert sum(r["decision"] == "excluded_no_production_online_evidence" for r in rows) == 5
    assert next(r for r in rows if r["id"] == "2611.40294")["decision"] == "source_exception_not_selected_this_batch"
    assert next(r for r in rows if r["id"] == "2607.08107")["version"] == "v2"
    assert all(r["automatic_retry"] is False for r in rows)


def test_four_authored_levels_and_both_language_peer_revisions():
    expected = set(load(AUDIT / "task-scope.json")["accepted_papers"])
    found = set()
    for group in ("google", "meta", "post"):
        bank = load(ROOT / f"docs/learning/questions/dec02-latest-{group}.json")["papers"]
        assert not found & set(bank)
        found.update(bank)
        for row in bank.values():
            assert len(row["questions"]) == 4
            assert {q["level"] for q in row["questions"]} == {"basics", "mechanism", "comparison", "implementation"}
            assert all(q["added"] == "2026-12-02" for q in row["questions"])
        for proposal in load(AUDIT / f"deep-dive-proposals-{group}.json")["proposals"]:
            assert set(proposal["source_revisions"]) == set(proposal["english_source_revisions"])
            for identity, digest in proposal["source_revisions"].items():
                domain, key = identity.split(":", 1)
                spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{domain}/{key}.json")
                page = ROOT / "docs" / spec["detail_path"]
                assert sha256(page.read_bytes()).hexdigest() == digest
                assert sha256(page.with_name("README-en.md").read_bytes()).hexdigest() == proposal["english_source_revisions"][identity]
    assert found == expected
