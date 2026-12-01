"""Selected Dec1 scope, portable coverage and source-bound bilingual evidence."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
# Match a plain CI invocation: the installed package exposes src, not scripts.
# Do not rely on another test's collection order or local PYTHONPATH settings.
sys.path.insert(0, str(ROOT / "scripts"))
import run_dec01_latest_components as runner

AUDIT = ROOT / "docs/research-audits/dec01-latest"


def load(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("key", sorted(runner.config()["components"]))
def test_unified_cpu_operator_contract(key):
    item = runner.config()["components"][key]
    module = runner.load_component("auto_research." + item["module"][:-3].replace("/", "."))
    assert module.REQUIRES_GPU_VALIDATION is False
    runner.validate_diagnostic(module.diagnostic(42, device="cpu"), 42, key)


def test_frozen_execution_and_every_metric_bind_the_same_actual_raw():
    frozen, raw = load(AUDIT / "frozen-sources.json"), load(AUDIT / "raw-cpu.json")
    assert len(frozen["source_sha256"]) == 16
    assert frozen["source_sha256"] == runner.source_hashes()
    runner.validate_raw(raw, frozen)
    with pytest.raises(ValueError, match="No CUDA"):
        runner.validate_raw(raw | {"device": "cuda"}, frozen)
    assert raw["api_calls"] == raw["pretrained_model_calls"] == 0
    assert raw["full_experiments_executed"] is False
    for key, item in runner.config()["components"].items():
        spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{item['domain']}/{key}.json")
        metric = load(ROOT / "docs" / spec["detail_path"].replace("README.md", "metrics/component-cpu-seeds42-44.json"))
        assert metric["per_seed"] == raw["components"][key]["per_seed"]
        assert metric["provenance"]["executed_source_sha256"] == frozen["source_sha256"]
        assert metric["provenance"]["commit"] == raw["code_commit"] == frozen["commit"]
        assert metric["provenance"]["raw_runner_artifact_sha256"] == sha256((AUDIT / "raw-cpu.json").read_bytes()).hexdigest()
        assert metric["manifest_ref"] == item["domain"] + ":" + key
        assert metric["evaluation_tier"] == "l1_mechanism"
        assert metric["diagnostic_only"] is True and metric["formal_comparison"] is False
        assert metric["promotion_eligible"] is metric["evolve_integrated"] is False


def test_all_seventeen_are_scoped_not_seventeen_today_or_full_reproductions():
    scope = load(AUDIT / "task-scope.json")
    assert scope["selected_scope_complete"] is True
    assert scope["counts"] == {
        "papers": 17, "cpu_l1_components": 11, "review_only": 6,
        "review_only_high_cost": 6, "review_only_private_assets": 0,
        "cuda_components": 0, "bilingual_questions": 68, "same_topic_deep_updates": 18,
        "full_capability_reproductions": 0, "new_first_publications_today": 0,
        "selected_first_publications_in_requested_window": 7, "supplemental_public_outcome_replays": 1,
    }
    assert scope["all_sources_exhaustive"] is scope["watermark_advanced"] is False
    assert scope["review_watermark_unchanged"] == "2026-11-15"
    assert len(set(scope["accepted_papers"])) == 17
    for row in scope["papers"]:
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
        assert row["full_experiment_review_done"] is row["review_done"] is True
        assert row["requires_gpu_validation"] is row["promotion_eligible"] is row["evolve_integrated"] is False
        assert row["automatic_retry"] is row["automatic_implementation_queue"] is False
        assert row["full_capability_reproduced"] is False
        page = ROOT / "docs" / row["detail_path"]
        assert f"<!-- source-sha256: {sha256(page.read_bytes()).hexdigest()} -->" in page.with_name("README-en.md").read_text()
        assert "<!-- paper-figure:start -->" in page.read_text()
        if row["implementation_status"] == "review_only":
            assert row["adapter"] is row["local_operator"] is row["local_command"] is None
            assert not (page.parent / "metrics").exists()


def test_actual_public_outcome_replay_is_not_independent_model_runs():
    replay = load(AUDIT / "hybrid-public-outcomes.json")
    assert replay["code_commit"] == load(AUDIT / "frozen-sources.json")["commit"]
    assert replay["source_sha256"] == runner.source_hashes()
    assert replay["new_model_sampling"] is False and replay["independent_training_seeds"] == 0
    assert replay["policy_decisions"] == replay["fresh_exact_decisions"] == len(replay["rows"]) == 304
    assert replay["all_author_actions_matched"] is replay["all_completion_actions_match_endpoint"] is True
    assert sum(r["bytes"] for r in replay["public_sources"]) == 103106
    assert {r["public_revision"] for r in replay["public_sources"]} == {"8c2600e1326d7c21b6d30bcae66e1f932deb4020"}
    summaries = {(r["study"], r["budget"]): r for r in replay["summaries"]}
    assert summaries["Banking77-Mixed", 256]["accepted"] == 22
    assert summaries["Banking77-Mixed", 256]["deployment_gain_pp"] == pytest.approx(5.37109375)
    assert summaries["SIGMORPHON-Mixed", 334]["accepted"] == 27
    assert summaries["SIGMORPHON-Mixed", 334]["deployment_gain_pp"] == pytest.approx(4.512786865234375)
    assert 0 <= replay["elapsed_seconds"] <= 30


def test_portable_four_field_capture_reconstruction_and_live_exception():
    index = load(AUDIT / "metadata-index.json")
    baseline_path = ROOT / index["baseline"]
    assert sha256(baseline_path.read_bytes()).hexdigest() == index["baseline_sha256"]
    baseline = load(baseline_path)
    fields = {"canonical_id", "title", "published", "updated"}
    all_old = {r["canonical_id"]: r for r in baseline["identities"]}
    kept, omitted = set(index["retained_baseline_identity_ids"]), set(index["omitted_baseline_identity_ids"])
    assert len(kept) == 96 and len(omitted) == 1995
    assert not kept & omitted and kept | omitted == set(all_old)
    restored = {k: {f: all_old[k][f] for f in fields} for k in kept}
    for r in index["changed_four_field_rows"] + index["added_four_field_rows"]:
        assert set(r) == fields
        restored[r["canonical_id"]] = r
    assert len(restored) == index["current_identity_count"] == 3541
    assert len(index["added_four_field_rows"]) == 3445
    assert index["newly_captured_identity_count"] == 2983
    assert len(index["changed_common_original_fields"]) == 45
    assert index["metadata_inventory_is_implementation_backlog"] is False
    coverage = load(AUDIT / "source-coverage.json")
    assert coverage["absent_previous_metadata_identities"] == 1061
    assert coverage["absent_outside_narrower_update_floor"] == 1060
    exception, = coverage["source_continuity_exceptions"]
    assert exception["canonical_id"] == "2611.35740"
    assert exception["live_source_verified"] is True and exception["withdrawn"] is False
    assert coverage["announcement_identities"] == 1875
    assert coverage["newly_captured_announcement_identities"] == 1836
    assert coverage["first_releases_in_requested_window"] == 382
    assert coverage["selected_method_reviews"] == 17
    assert coverage["priority_direct_transport_successes"] == 13
    assert coverage["priority_direct_readable_contents"] == 12
    assert coverage["all_metadata_method_reviewed"] is coverage["all_sources_exhaustive"] is coverage["watermark_advanced"] is False


def test_historical_source_release_is_not_added_to_recent_api_pool():
    supplemental = load(AUDIT / "selected-source-identities.json")["identities"]
    row, = supplemental
    assert row["canonical_id"] == "2607.14228"
    assert row["published"] == "2026-07-15T18:00:31Z"
    assert row["new_source_event_at"] == "2026-11-30T11:04:39Z"
    spec = load(ROOT / "src/auto_research/paper_specs/catalog/foundation-models/seese3.json")
    assert spec["published_at"] == row["published"] and spec["announced_on"] is None


def test_learning_is_four_authored_levels_per_new_paper_and_one_extra_correction():
    expected = set(load(AUDIT / "task-scope.json")["accepted_papers"])
    found = set()
    for group in ("root", "google", "meta", "post"):
        bank = load(ROOT / f"docs/learning/questions/dec01-latest-{group}.json")["papers"]
        assert not found & set(bank)
        found.update(bank)
        for record in bank.values():
            assert len(record["questions"]) == 4
            assert {q["level"] for q in record["questions"]} == {"basics", "mechanism", "comparison", "implementation"}
            assert all(q["added"] == "2026-12-01" for q in record["questions"])
    assert found == expected
    proposals = [r for g in ("root", "google", "meta", "post") for r in load(AUDIT / f"deep-dive-proposals-{g}.json")["proposals"]]
    assert len(proposals) == 18 and {r["paper"] for r in proposals} == expected | {"agent-research:fuse-evaluator"}
    for proposal in proposals:
        for pid, value in proposal["source_revisions"].items():
            domain, key = pid.split(":", 1)
            spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{domain}/{key}.json")
            assert sha256((ROOT / "docs" / spec["detail_path"]).read_bytes()).hexdigest() == value


def test_industrial_significance_and_decision_model_scope_are_explicit():
    root = load(AUDIT / "paper-proposals-root.json")["papers"]
    cc = next(r for r in root if r["key"] == "cc-rankmixer")
    assert [r["p_value"] for r in cc["online_ab"]] == [.1169, .1575]
    page = (ROOT / "docs" / cc["detail_path"]).read_text()
    assert "p<.20" in page and "p<.05" in page
    jev = next(r for r in root if r["key"] == "jev-gr")
    assert jev["domain"] == "system-one" and jev["online_ab"] == []
    assert "not_industrial_ab_exception" in jev["intake_class"]


def test_fuse_source_fact_correction_preserves_original_identity():
    row = load(ROOT / "src/auto_research/paper_specs/catalog/agent-research/fuse-evaluator.json")
    assert row["code"] == "https://github.com/google-research/google-research/tree/2d2ab0b38af27aebc06361ff095b50eacf268ec0/user_mediated_social_reasoning"
    assert row["published"] == "2026-09-15" and row["adapter"] == "fuse-evaluator"
