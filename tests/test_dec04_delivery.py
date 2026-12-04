"""Bounded December intake: seven CPU mechanisms, ten reviews, bilingual sources."""
from hashlib import sha256
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_dec04_latest_components as runner

AUDIT = ROOT / "docs/research-audits/dec04-latest"


def load(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("key", sorted(runner.config()["components"]))
def test_cpu_scope_rejects_cuda(key):
    row = runner.config()["components"][key]
    module = runner.load_component("auto_research." + row["module"][:-3].replace("/", "."))
    assert module.REQUIRES_GPU_VALIDATION is False
    with pytest.raises(ValueError):
        module.diagnostic(42, device="cuda")


def test_frozen_actual_results_and_scored_artifact_are_not_model_capabilities():
    frozen, raw = load(AUDIT / "frozen-sources.json"), load(AUDIT / "raw-cpu.json")
    assert len(frozen["source_sha256"]) == 13
    assert runner.source_hashes() == frozen["source_sha256"]
    runner.validate_raw(raw, frozen)
    with pytest.raises(ValueError, match="No CUDA"):
        runner.validate_raw(raw | {"device": "cuda"}, frozen)
    for key, row in runner.config()["components"].items():
        spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{row['domain']}/{key}.json")
        metric = load(ROOT / "docs" / spec["detail_path"].replace("README.md", "metrics/component-cpu-seeds42-44.json"))
        assert metric["per_seed"] == raw["components"][key]["per_seed"]
        assert metric["provenance"]["executed_source_sha256"] == frozen["source_sha256"]
        assert metric["provenance"]["commit"] == raw["code_commit"] == frozen["commit"]
        assert metric["provenance"]["raw_runner_artifact_sha256"] == sha256((AUDIT / "raw-cpu.json").read_bytes()).hexdigest()
        assert metric["diagnostic_only"] is True and metric["formal_comparison"] is False
        assert metric["promotion_eligible"] is metric["evolve_integrated"] is False
        if key == "crossirt":
            assert metric["fixture_demo"] is False
            assert metric["dataset"]["kind"] == "public_scored_artifact_reanalysis"
            assert len(metric["dataset"]["artifact_sha256"]) == 2
        else:
            assert metric["fixture_demo"] is True
            assert metric["dataset"]["id"].startswith("synthetic:dec04-")


def test_ten_reviews_are_not_ten_today_or_full_reproductions():
    scope = load(AUDIT / "task-scope.json")
    assert scope["selected_scope_complete"] is True
    assert scope["all_sources_exhaustive"] is scope["watermark_advanced"] is False
    assert scope["review_watermark_unchanged"] == "2026-11-15"
    assert scope["counts"] == {"papers": 10, "cpu_components": 7, "cpu_l1_components": 7,
        "cpu_l0_interfaces": 0, "review_only": 3, "cuda_components": 0,
        "bilingual_questions": 40, "same_topic_deep_updates": 10,
        "full_capability_reproductions": 0, "new_first_publications_today": 0}
    assert len(set(scope["accepted_papers"])) == len(scope["papers"]) == 10
    for row in scope["papers"]:
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
        assert row["full_experiment_review_done"] is row["review_done"] is True
        assert "不复现（审查 DONE）" in row["deferral_reason"]
        assert row["automatic_retry"] is row["automatic_implementation_queue"] is False
        assert row["full_capability_reproduced"] is row["requires_gpu_validation"] is False
        page = ROOT / "docs" / row["detail_path"]
        assert f"<!-- source-sha256: {sha256(page.read_bytes()).hexdigest()} -->" in page.with_name("README-en.md").read_text()
        if row["component_implemented"]:
            assert f"`{row['key']}`" in page.read_text()
        if not row["component_implemented"]:
            assert row["local_operator"] is row["local_command"] is None
            assert not (page.parent / "metrics").exists()


def test_forty_authored_bilingual_questions_and_both_language_peer_hashes():
    expected = set(load(AUDIT / "task-scope.json")["accepted_papers"])
    found = set()
    for group in ("google", "meta", "other"):
        bank = load(ROOT / f"docs/learning/questions/dec04-latest-{group}.json")["papers"]
        assert not found & set(bank)
        found.update(bank)
        for row in bank.values():
            assert {q["level"] for q in row["questions"]} == {"basics", "mechanism", "comparison", "implementation"}
            assert len(row["questions"]) == 4
        for proposal in load(AUDIT / f"deep-dive-proposals-{group}.json")["proposals"]:
            assert set(proposal["source_revisions"]) == set(proposal["english_source_revisions"])
            for identity, digest in proposal["source_revisions"].items():
                domain, key = identity.split(":", 1)
                spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{domain}/{key}.json")
                page = ROOT / "docs" / spec["detail_path"]
                assert sha256(page.read_bytes()).hexdigest() == digest
                assert sha256(page.with_name("README-en.md").read_bytes()).hexdigest() == proposal["english_source_revisions"][identity]
    assert found == expected


def test_production_evidence_is_not_inferred_from_positive_results_or_keywords():
    rows = load(AUDIT / "industrial-primary-review.json")["candidates"]
    assert len(rows) == 6
    assert sum(r["decision"].startswith("accepted_production_ab") for r in rows) == 4
    assert next(r for r in rows if r["id"] == "2612.03654")["decision"] == "excluded_no_own_production_online_evidence"
    assert "not significant" in next(r for r in rows if r["id"] == "2612.04106")["evidence"]
    assert all(r["automatic_retry"] is False for r in rows)


def test_all_ten_original_figures_bind_the_actual_asset_not_a_filename_convention():
    figures = load(ROOT / "docs/paper-figures-manifest.json")
    for row in load(AUDIT / "task-scope.json")["papers"]:
        page = ROOT / "docs" / row["detail_path"]
        matches = [f for f in figures if f["page"] == page.relative_to(ROOT).as_posix()]
        assert len(matches) == 1
        figure = matches[0]
        asset = ROOT / figure["asset"]
        provenance = load(page.parent / "assets/provenance.json")
        assert asset.name == provenance.get("image", "paper-figure-01.png")
        assert figure["asset_sha256"] == sha256(asset.read_bytes()).hexdigest()
        assert figure["asset_sha256"] in {provenance.get(k) for k in ("asset_sha256", "image_sha256", "sha256", "output_sha256")}
        assert any(provenance.get(k) for k in ("visual_review", "visually_verified_on", "visual_verification"))
        assert figure["width"] > 0 and figure["height"] > 0
        if row["domain"] in {"agent-research", "post-training"}:
            assert "图片来自[原论文]" in page.read_text()
            assert "版权归原作者所有" in page.read_text()
