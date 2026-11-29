"""Source dates, CPU evidence and learning updates must retain their real scope."""
from hashlib import sha256
import json
from pathlib import Path

import pytest

import run_nov29_latest_components as runner

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov29-latest"


def load(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("key", ["apex-prompt", "hfe"])
def test_unified_cpu_contract(key):
    item = runner.config()["components"][key]
    module = runner.load_component("auto_research." + item["module"][:-3].replace("/", "."))
    assert module.REQUIRES_GPU_VALIDATION is False
    runner._base.validate_diagnostic(module.diagnostic(42, device="cpu"), 42, key)


def test_actual_cpu_source_binding_no_cuda_claim():
    frozen = load(AUDIT / "frozen-sources.json")
    assert len(frozen["source_sha256"]) == 6
    assert frozen["source_sha256"] == runner.source_hashes()
    raw = load(AUDIT / "raw-cpu.json")
    runner.validate_raw(raw, frozen)
    with pytest.raises(ValueError, match="No CUDA"):
        runner.validate_raw(raw | {"device": "cuda"}, frozen)
    assert not (AUDIT / "raw-cuda.json").exists()


def test_historical_method_backfills_and_source_correction_are_not_today_releases():
    scope = load(AUDIT / "task-scope.json")
    assert scope["selected_scope_complete"] is True
    assert scope["counts"]["newly_cataloged_historical_papers"] == 2
    assert scope["counts"]["existing_source_corrections"] == 1
    assert scope["counts"]["new_first_publications_today"] == 0
    assert scope["watermark_advanced"] is scope["all_sources_exhaustive"] is False
    rows = {r["key"]: r for r in scope["papers"]}
    assert rows["apex-prompt"]["published_at"] == "2026-06-09T21:22:06Z"
    assert rows["hfe"]["published"] == "2026-11-24"
    assert rows["hfe"]["published_at"] is None
    assert rows["hfe"]["date_precision"] == "day"
    assert rows["hfe"]["id"] == rows["hfe"]["key"] == "hfe"
    assert "arxiv.org" not in rows["hfe"]["paper_url"]
    assert rows["verified-quantum-wiki"]["implementation_changed"] is False
    for row in rows.values():
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
        assert row["evolve_integrated"] is row["promotion_eligible"] is row["requires_gpu_validation"] is False
        page = ROOT / "docs" / row["detail_path"]
        assert f"<!-- source-sha256: {sha256(page.read_bytes()).hexdigest()} -->" in page.with_name("README-en.md").read_text()


def test_compact_capture_inheritance_and_metadata_pool_are_not_a_backlog():
    coverage = load(AUDIT / "source-coverage.json")
    assert coverage["metadata_identities"] == 923
    assert coverage["announcement_identities"] == 1157
    assert coverage["new_metadata_identities_relative_to_nov28"] == []
    assert coverage["changed_paper_fact_identities"] == []
    assert coverage["announcement_records_equal_to_nov28"] is True
    assert coverage["first_releases_in_requested_window"] == 0
    index = load(AUDIT / "metadata-index.json")
    baseline = ROOT / index["baseline"]
    assert index["baseline_sha256"] == sha256(baseline.read_bytes()).hexdigest()
    assert set(index["baseline_index_fields"]) == {"canonical_id", "title", "published", "updated"}
    assert index["historical_baseline_extra_fields"] == ["repository_status"]
    assert set(index["identity_ids"]) <= {r["canonical_id"] for r in load(baseline)["identities"]}
    assert index["raw_paper_fact_comparison"]["all_seven_fields_present_in_public_baseline"] is False
    assert index["raw_paper_fact_comparison"]["current_common_fields_sha256"] == index["raw_paper_fact_comparison"]["previous_common_fields_sha256"]
    assert index["announcement_records_equal_to_baseline"] is True


def test_new_papers_have_four_authored_levels_and_correction_keeps_ids():
    levels = {"basics", "mechanism", "comparison", "implementation"}
    for group in ("apex", "foundation"):
        papers = load(ROOT / f"docs/learning/questions/nov29-latest-{group}.json")["papers"]
        assert len(papers) == 1
        for row in papers.values():
            assert {q["level"] for q in row["questions"]} == levels
            assert len(row["questions"]) == 4
    quantum = load(ROOT / "docs/learning/questions/nov09-verified-quantum-wiki.json")["papers"]["agent-research:verified-quantum-wiki"]
    assert {q["level"] for q in quantum["questions"]} == levels
    assert len(quantum["questions"]) == 4
