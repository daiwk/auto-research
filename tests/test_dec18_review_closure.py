"""Review-window coverage, source evidence and actual component reconciliation."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from auto_research.discovery import repository_paper_records, repository_paper_versions
from auto_research.discovery_watermark import audit_review_watermark, validated_protected_selections
import pytest
from scripts.oct18_frozen_sources import verify_sources

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov16-dec18-review-closure"


def read(path):
    return json.loads(path.read_bytes())


def test_watermark_preserves_prior_window_and_exact_partitions():
    state = read(AUDIT / "closed-watermark-proposal.json")
    assert state["window"] == {"start": "2026-11-16", "end": "2026-12-18"}
    assert state["review_watermark"] == "2026-12-18"
    assert state["next_scan_start_with_overlap"] == "2026-12-17"
    assert state["selection_review_complete"] and not state["method_review_complete"]
    assert not state["implementation_complete"] and not state["all_sources_exhaustive"]
    previous = ROOT / "docs" / state["previous_review_state"]
    assert sha256(previous.read_bytes()).hexdigest() == state["previous_review_state_sha256"]
    assert read(previous)["review_watermark"] == "2026-11-15"
    current = read(ROOT / "docs/paper-discovery-watermark.json")
    assert current["review_watermark"] >= state["review_watermark"]
    if current["review_watermark"] == state["review_watermark"]:
        assert current == state
    assert audit_review_watermark(ROOT) == []
    register = read(AUDIT / "paper-register.json")
    papers = {r["id"]: r for r in register["papers"]}
    assert len(papers) == len(register["papers"]) == 9111
    index = {r["id"]: r for r in read(AUDIT / "input-index.json")["records"]}
    outside = {r["id"] for r in read(AUDIT / "outside-window.json")["records"]}
    assert len(index) == 9110 and len(outside) == 2714 and not outside & index.keys()
    assert set(papers) == index.keys() | {"official:meta-universal-brain-model"}
    counts = state["coverage_scope"]["counts"]
    assert counts["raw_unique_arxiv_identities"] == len(index) + len(outside)
    assert counts["protected_pending"] == counts["accepted_low_cost_not_implemented"] == 0
    assert Counter(p["status"] for p in papers.values()) == {
        "not_selected_p2": 7820, "known": 176, "protected_selection_screened": 891,
        "reviewed_deferred": 131, "rejected_or_out_of_scope": 58,
        "accepted": 27, "archived_source_exception": 8,
    }
    assert all(not p["automatic_implementation_queue"] for p in papers.values())


def test_fixed_source_and_p2_routes_are_distinct():
    register = read(AUDIT / "paper-register.json")
    papers = {r["id"]: r for r in register["papers"]}
    p2 = read(AUDIT / "p2-selection-screen.json")["records"]
    primary = {r["id"]: r for r in read(AUDIT / "protected-primary-reviews.json")["reviews"]}
    receipts = {r["id"]: r for r in read(AUDIT / "protected-source-receipts.json")["records"]}
    assert len(p2) == 7820 and len(primary) == 1114 and len(receipts) == 1106
    assert not {r["id"] for r in p2} & primary.keys()
    assert all(r["selection_review_done"] and r["originality_not_rejected"]
               and not r["high_cost"] and not r["implementation"] and not r["method_verified"]
               and not r["fulltext_review_completed"] and not r["positive_signal_matches"] for r in p2)
    assert len(read(AUDIT / "manual-source-decisions.json")["records"]) == 276
    for identity, review in primary.items():
        assert review["review_done"] and not review["automatic_retry"]
        assert review["metadata_sha256"] == papers[identity]["metadata_sha256"]
        assert review["revision"] == papers[identity]["revision"]
        if review.get("source_exception"):
            assert identity not in receipts and not review["fulltext_review_completed"]
        else:
            receipt = receipts[identity]
            assert receipt["sha256"] == review["source_sha256"]
            assert receipt["section_count"] == len(receipt["section_index"]) > 0
            assert review["locations"] and review["primary_source_selection_completed"]
        if review["resolution"] == "not_reproduced_high_cost":
            assert review["fulltext_review_completed"] and review["method_review_completed"]
            assert review["cost_assessment"]["scale"] and not review["cost_assessment"]["local_full_campaign_measured"]
        if review["resolution"] == "primary_source_selection_not_prioritized":
            assert not review["method_review_completed"] and "cost_assessment" not in review
    for identity in ("2612.15729", "2611.26914", "2612.01686", "2612.16782", "2612.14168"):
        assert primary[identity]["verified_priority_organizations"]
        assert primary[identity]["fulltext_review_completed"]
    for identity in ("2612.06652", "2612.27628", "2612.27648"):
        assert primary[identity]["resolution"] == "industrial_online_gate_not_met"


def test_actual_recall_and_official_pages_are_reconciled():
    state = read(AUDIT / "closed-watermark-proposal.json")
    register = {r["id"] for r in read(AUDIT / "paper-register.json")["papers"]}
    captures = []
    for ref in state["retrieval_receipts"]:
        artifact = read(ROOT / "docs" / ref["artifact"])
        assert len(artifact["containing_captures"]) == 3
        captures.extend(artifact["containing_captures"])
        assert all(c["arxiv_id"] in register for c in artifact["candidates"])
        assert artifact["raw_unique_identity_count"] == len(artifact["candidates"]) + artifact["outside_window_identity_count"]
        assert all(q["state"] == "exhausted" and q["coverage_complete"] and q["transport_complete"]
                   and q["cache_fallback_pages"] == 0 for q in artifact["arxiv_transport"]["queries"])
    assert len(captures) == 24
    assert {r["source_run"] for r in captures} == {"45589174432", "47460583484", "50200302487"}
    google, deepmind, meta = (read(AUDIT / f"{s}-source-review.json") for s in ("google", "google-deepmind", "meta"))
    assert [len(a["directory_inventory"]["current"]) for a in (google, deepmind, meta)] == [709, 271, 192]
    assert len([r for r in google["pages"] if "research.google/pubs/?" in r["url"]]) == 48
    assert len([r for r in deepmind["pages"] if r["url"].endswith("/research/publications/") or "/research/publications/page/" in r["url"]]) == 10
    assert len([r for r in meta["pages"] if "ai.meta.com/results/?" in r["url"]]) == 8
    assert sum("repository_event" in r for a in (google, deepmind, meta) for r in a["records"]) == 312
    assert next(r for r in google["records"] if "searchinject-retrieval" in r["url"])["review_status"] == "known"
    archive = read(AUDIT / "exception-archive.json")
    assert archive["record_count"] == len(archive["entries"]) == 22
    assert sum(r["organization"] == "arXiv" for r in archive["entries"]) == 8
    assert all(r["status"] == "archived" and not r["blocking"] for r in archive["entries"])


def test_selected_components_have_real_frozen_cpu_evidence_and_documentation(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    from scripts import run_dec18_review_components as first
    from scripts import run_dec18_review_supplement as second

    records = []
    for runner in (first, second):
        directory = runner.AUDIT
        task = read(directory / "task-scope.json")
        raw = read(directory / "raw-cpu.json")
        frozen = read(directory / "frozen-sources.json")
        assert raw["device"] == "cpu" and raw["seeds"] == [42, 43, 44]
        assert raw["source_sha256"] == runner.source_hashes()
        verify_sources(ROOT, frozen["commit"], frozen["source_sha256"], frozen["proof"])
        runner.validate_raw(raw, frozen)
        assert task["selected_scope_complete"]
        records.extend(task["papers"])
    assert len(records) == 27
    assert {r["id"] for r in records} >= {
        "2610.01054", "2610.03198", "2610.08106", "2610.08659", "2611.12386", "2611.12412", "2611.12521"}
    for row in records:
        page = ROOT / "docs" / row["detail_path"]
        assert page.exists()
        assert sha256(page.read_bytes()).hexdigest() in page.with_name("README-en.md").read_text()
        assert row["published_at"] and row["first_author_affiliation"] and row["code_status"]
        assert row["component_implemented"] and not row["requires_gpu_validation"]
        assert not row["promotion_eligible"] and not row["evolve_integrated"]
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
    for slug in ("dec18-review-closure-closure", "dec18-review-closure-supplement-closure"):
        questions = read(ROOT / f"docs/learning/questions/{slug}.json")["papers"]
        assert all({q["level"] for q in qs["questions"]} == {"basics", "mechanism", "comparison", "implementation"} for qs in questions.values())
    assert read(AUDIT / "implementation-status.json")["accepted_counts"] == {"catalogued": 27}


def test_current_observations_keep_selection_and_unavailable_sources_distinct():
    docs = ROOT / "docs"
    versions = repository_paper_versions(docs / "paper-discovery-versions.json")
    records = repository_paper_records(docs / "research-manifest.json", docs / "paper-discovery-ledger.json")
    state = read(AUDIT / "closed-watermark-proposal.json")
    register = read(AUDIT / "paper-register.json")
    protected = validated_protected_selections(docs, state, register)
    assert len(protected) == 891
    selected = [i for i in protected if records[i]["repository_status"] == "selection-reviewed"]
    assert selected and all(records[i]["primary_source_selection_completed"] and records[i]["selection_only"] for i in selected)
    ledger = read(docs / "paper-discovery-ledger.json")
    closeout = next(b for b in ledger["batches"] if b["batch"] == "2026-12-18-selection-review-closeout")
    assert not set(protected) & {r["id"] for r in closeout["candidates"]}
    tampered = state | {"protected_primary_selection": state["protected_primary_selection"] | {"sources_sha256": "0" * 64}}
    with pytest.raises(ValueError, match="provenance changed"):
        validated_protected_selections(docs, tampered, register)
    first_p2 = read(AUDIT / "p2-selection-screen.json")["records"][0]["id"]
    if records[first_p2]["repository_status"] == "selection-reviewed":
        assert records[first_p2]["selection_only"]
    assert records["2612.21487"]["catalogued"]
    for row in read(AUDIT / "paper-register.json")["source_exceptions"]:
        baseline = versions[row["id"]]
        if baseline["revision"] == int(row["fixed_id"].split("v")[-1]):
            assert baseline["review_scope"] == "archived_primary_document_unavailable"
            assert baseline["automatic_retry"] is False
