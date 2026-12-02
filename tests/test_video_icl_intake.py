"""The visual-ICL backfill closes a fixed scope, not all historical research."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/video-icl-backfill"


def load(path):
    return json.loads(path.read_text())


def test_fixed_backfill_has_one_cpu_component_and_three_review_only_papers():
    scope = load(AUDIT / "task-scope.json")
    assert scope["selected_scope_complete"] is True
    assert scope["watermark_advanced"] is False
    assert scope["counts"]["papers"] == 4
    assert scope["counts"]["cpu_l1_components"] == 1
    assert scope["counts"]["review_only"] == 3
    assert scope["counts"]["cuda_components"] == scope["counts"]["full_capability_reproductions"] == 0
    assert scope["counts"]["bilingual_questions"] == 16
    assert scope["counts"]["same_topic_deep_updates"] == 4
    for row in scope["papers"]:
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
        assert row["full_experiment_review_done"] is True
        assert "不复现（审查 DONE）" in row["deferral_reason"]
        assert not row["automatic_retry"] and not row["automatic_implementation_queue"]
        assert not row["evolve_integrated"] and not row["promotion_eligible"]
        assert not row["requires_gpu_validation"] and row["gpu_validation_artifact"] is None
        if row["key"] != "video-icl":
            assert row["local_operator"] is None and not row["component_implemented"]
        page = ROOT / "docs" / row["detail_path"]
        assert f"<!-- source-sha256: {sha256(page.read_bytes()).hexdigest()} -->" in page.with_name("README-en.md").read_text()


def test_actual_execution_is_frozen_teaching_arrays_not_proprietary_video_results():
    raw, frozen = load(AUDIT / "raw-cpu.json"), load(AUDIT / "frozen-sources.json")
    assert raw["device"] == "cpu" and raw["accelerator"] == "CPU"
    assert raw["code_commit"] == frozen["commit"]
    assert raw["source_sha256"] == frozen["source_sha256"]
    for path, digest in frozen["source_sha256"].items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest
    assert raw["seeds"] == [42, 43, 44]
    assert raw["pretrained_model_calls"] == raw["api_calls"] == 0
    assert raw["formal_comparison"] is raw["full_experiments_executed"] is False
    assert set(raw["components"]) == {"video-icl"}
    for row in raw["components"]["video-icl"]["per_seed"]:
        assert row["evaluation_tier"] == "l1_mechanism" and row["diagnostic_only"]
        assert all(row["checks"].values())
        assert row["metrics"]["fixture_noop_error_percent"] == 100
        assert row["metrics"]["fixture_exact_error_percent"] == 0


def test_capture_reconciliation_preserves_unreviewed_followups_and_old_sources():
    report = load(AUDIT / "source-selection-reconciliation.json")
    assert not report["all_history_exhaustive"] and not report["watermark_advanced"]
    assert not report["automatic_implementation_queue"]
    assert {r["id"] for r in report["records"]} == {"2602.16301", "2611.40122", "2607.06211"}
    rows = {r["id"]: r for r in report["records"]}
    assert rows["2611.40122"]["state"] == "catalogued_not_full_reproduction"
    for identity in ("2602.16301", "2607.06211"):
        assert rows[identity]["state"] == "needs_primary_review"
        assert not rows[identity]["review_done"] and rows[identity]["followup"]
    assert "2604.14615" in load(AUDIT / "open-followups.json")
    for path, digest in report["source_sha256"].items():
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest


def test_historical_related_records_are_not_all_new_implementations():
    related = load(AUDIT / "related-paper-review.json")
    assert related["bounded_candidate_count"] == len(related["papers"]) == 8
    assert related["existing_formal_reference_only"] == ["multimodal-models:frozen-forecasting"]
    assert len(related["external_reference_only"]) == 4
    assert "2509.20328" in {r["arxiv_id"] for r in related["papers"]}
