"""Actual bounded CPU evidence, version-aware dates and bilingual delivery."""
from hashlib import sha256
import json
from pathlib import Path

import pytest

import run_nov30_latest_components as runner

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov30-latest"


def load(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("key", sorted(runner.config()["components"]))
def test_unified_cpu_contract(key):
    item = runner.config()["components"][key]
    module = runner.load_component("auto_research." + item["module"][:-3].replace("/", "."))
    assert module.REQUIRES_GPU_VALIDATION is False
    runner._base.validate_diagnostic(module.diagnostic(42, device="cpu"), 42, key)


def test_actual_frozen_cpu_binding_does_not_claim_gpu_or_capability():
    frozen = load(AUDIT / "frozen-sources.json")
    assert len(frozen["source_sha256"]) == 13
    assert frozen["source_sha256"] == runner.source_hashes()
    raw = load(AUDIT / "raw-cpu.json")
    runner.validate_raw(raw, frozen)
    with pytest.raises(ValueError, match="No CUDA"):
        runner.validate_raw(raw | {"device": "cuda"}, frozen)
    assert not (AUDIT / "raw-cuda.json").exists()
    assert raw["pretrained_model_calls"] == raw["api_calls"] == 0
    assert raw["full_experiments_executed"] is False


def test_selected_scope_and_no_fabricated_cost_for_private_assets():
    scope = load(AUDIT / "task-scope.json")
    assert scope["selected_scope_complete"] is True
    assert scope["counts"] == {
        "papers": 15, "cpu_l1_components": 9, "review_only": 6,
        "review_only_high_cost": 5, "review_only_private_assets": 1,
        "cuda_components": 0, "bilingual_questions": 60,
        "same_topic_deep_updates": 15, "full_capability_reproductions": 0,
        "new_first_publications_today": 0,
    }
    assert scope["watermark_advanced"] is scope["all_sources_exhaustive"] is False
    rows = {r["key"]: r for r in scope["papers"]}
    assert rows["tesr"]["full_experiment_status"] == "not_reproduced_private_assets"
    assert rows["conformal-unlearning"]["published_at"] == "2026-02-03T17:46:50Z"
    assert rows["weakness-targeted-rwr"]["published_at"] == "2026-01-07T19:19:44Z"
    for row in rows.values():
        assert row["full_experiment_review_done"] is True
        assert row["requires_gpu_validation"] is row["evolve_integrated"] is row["promotion_eligible"] is False
        assert row.get("announced_on") is None
        page = ROOT / "docs" / row["detail_path"]
        assert f"<!-- source-sha256: {sha256(page.read_bytes()).hexdigest()} -->" in page.with_name("README-en.md").read_text()


def test_four_field_index_reconstructs_without_copying_abstracts_or_old_status():
    index = load(AUDIT / "metadata-index.json")
    baseline_path = ROOT / index["baseline"]
    assert index["baseline_sha256"] == sha256(baseline_path.read_bytes()).hexdigest()
    fields = {"canonical_id", "title", "published", "updated"}
    baseline = {r["canonical_id"]: r for r in load(baseline_path)["identities"]}
    retained = set(index["retained_baseline_identity_ids"])
    assert len(retained) == 938
    assert len(index["omitted_baseline_identity_ids"]) == 1153
    assert retained.isdisjoint(index["omitted_baseline_identity_ids"])
    assert retained | set(index["omitted_baseline_identity_ids"]) == set(baseline)
    reconstructed = {k: {f: baseline[k][f] for f in fields} for k in retained}
    for row in index["changed_four_field_rows"] + index["added_four_field_rows"]:
        assert set(row) == fields
        reconstructed[row["canonical_id"]] = row
    assert len(reconstructed) == index["current_identity_count"] == 1619
    assert len(index["added_four_field_rows"]) == index["new_to_baseline_identity_count"] == 681
    assert index["newly_captured_identity_count"] == 696
    assert len(index["new_to_previous_capture_but_already_in_baseline"]) == 15
    assert index["raw_fact_comparison"]["all_seven_fields_present_in_public_baseline"] is False
    assert len(index["changed_common_original_fields"]) == 17


def test_capture_is_not_same_day_new_papers_or_a_reviewed_backlog():
    coverage = load(AUDIT / "source-coverage.json")
    assert coverage["metadata_identities"] == 1619
    assert coverage["announcement_identities"] == 1157
    assert coverage["newly_captured_identities"] == 696
    assert coverage["newly_captured_nov26_first_publications"] == 313
    assert coverage["other_newly_captured_older_first_publications"] == 383
    assert coverage["first_releases_in_requested_window"] == 0
    assert coverage["selected_method_reviews"] == 15
    assert coverage["all_metadata_method_reviewed"] is coverage["all_sources_exhaustive"] is coverage["watermark_advanced"] is False
    assert coverage["review_watermark_unchanged"] == "2026-11-15"


def test_every_paper_has_four_individually_authored_learning_levels():
    expected = set(load(AUDIT / "task-scope.json")["accepted_papers"])
    seen = set()
    for group in ("root", "google", "meta", "post"):
        papers = load(ROOT / f"docs/learning/questions/nov30-latest-{group}.json")["papers"]
        assert not seen & set(papers)
        seen.update(papers)
        for row in papers.values():
            assert len(row["questions"]) == 4
            assert {q["level"] for q in row["questions"]} == {"basics", "mechanism", "comparison", "implementation"}
    assert seen == expected
