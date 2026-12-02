"""A repeated capture is not a catalog entry or a substantive terminal review."""
import json

import pytest

from auto_research.discovery import DiscoveredPaper, queries_for_track, repository_paper_records, triage_candidates
from auto_research.discovery_review import (
    CAPTURE_ONLY_SELECTION_DECISIONS, classify_candidate, disposition_rank,
    audit_capture_exclusions, metadata_only_disposition, unresolved_candidates,
)
from auto_research.models import Paper
from scripts.record_discovery_review import build_batch


def candidate(**overrides):
    return {"arxiv_id": "2611.40122", "title": "Video models are in-context learners",
        "abstract": "Generative video models use examples without weight updates.",
        "repository_status": "new", "matched_queries": ["video-in-context"],
        "source_provenance": [{"source_url": "https://deepmind.google/research/publications/285811/"}],
        **overrides}


def paths(tmp_path, decisions, papers=()):
    manifest, ledger = tmp_path / "manifest.json", tmp_path / "ledger.json"
    manifest.write_text(json.dumps({"papers": list(papers)}))
    ledger.write_text(json.dumps({"batches": [{"candidates": decisions}]}))
    return manifest, ledger


@pytest.mark.parametrize("decision", sorted(CAPTURE_ONLY_SELECTION_DECISIONS))
def test_capture_only_exclusion_cannot_suppress_an_uncatalogued_paper(tmp_path, decision):
    record = {"id": "2611.40122", "status": "rejected", "decision": decision,
        "review_done": True, "reason": "v1 already captured; no current revision",
        "full_text_review": {"scope": "full-text", "source_locations": ["Methods"]}}
    assert metadata_only_disposition(record)
    assert disposition_rank(record) == 0
    assert repository_paper_records(*paths(tmp_path, [record])) == {}
    observed = Paper("Video models are in-context learners", "video model in-context learning", ["A"],
        "2026-11-29T22:34:50Z", "https://arxiv.org/abs/2611.40122v1", "2611.40122v1")
    row = triage_candidates([DiscoveredPaper(observed, ("priority-org-google-deepmind",))], {},
        repository_versions={"2611.40122": {"revision": 1, "metadata_sha256": "previous-capture"}})[0]
    assert row["review_required"] and row["priority_review_required"]
    assert not row["revision_review_required"]  # No invented new paper version.


@pytest.mark.parametrize("status", ["captured", "metadata-only", "seen-in-capture"])
def test_capture_status_remains_in_the_unresolved_priority_queue(status):
    row = classify_candidate("foundation-model", candidate(repository_status=status))
    assert row["review_bucket"] == "priority-fulltext-review"
    assert row["full_text_review_required"] and row["historical_review_required"]
    assert unresolved_candidates([{"candidates": [row]}]) == [row]


@pytest.mark.parametrize("resolution,reason", [
    ("not_reproduced_high_cost", "Published full campaign exceeds one accelerator"),
    ("source_exception_archived", "Primary full text unavailable; archived"),
    (None, "成本过高，不复现（审查 DONE）"),
])
def test_real_cost_or_source_closure_is_not_reopened_by_capture_metadata(tmp_path, resolution, reason):
    record = {"id": "2611.40122", "status": "deferred", "decision": "already_captured", "reason": reason}
    if resolution:
        record["resolution"] = resolution
    assert not metadata_only_disposition(record)
    assert repository_paper_records(*paths(tmp_path, [record]))["2611.40122"]["repository_status"] == "reviewed"
    row = classify_candidate("foundation-model", candidate(repository_status="captured", **record))
    assert row["review_bucket"] == "already-closed"
    assert not row.get("capture_only_observation")


def test_real_catalog_entry_wins_and_never_means_full_reproduction(tmp_path):
    records = repository_paper_records(*paths(tmp_path,
        [{"id": "2611.40122", "status": "rejected", "decision": "already_captured"}],
        [{"paper_url": "https://arxiv.org/abs/2611.40122v1", "implementation_status": "component_only"}]))
    assert records["2611.40122"]["catalogued"] is True
    assert records["2611.40122"]["implementation_status"] == "component_only"
    assert records["2611.40122"]["automatic_implementation_queue"] is False
    row = classify_candidate("foundation-model", candidate(
        repository_status="catalogued", decision="already_captured", catalogued=True))
    assert row["review_bucket"] == "already-closed"
    assert row["full_text_review_required"] is False


def test_recording_gate_rejects_capture_as_a_terminal_decision():
    decision = {"id": "2611.40122", "status": "rejected", "priority": "P0",
        "decision": "not_selected_already_captured_old_v1_no_new_release", "reason": "already captured"}
    with pytest.raises(ValueError, match="metadata-only"):
        build_batch({"track": "foundation-model", "candidates": [candidate()]},
                    {"decisions": [decision]}, batch_name="capture-not-closure")


def test_nonpriority_capture_still_requires_review_without_automatic_acceptance():
    row = classify_candidate("foundation-model", candidate(
        repository_status="seen-in-capture", source_provenance=[]))
    assert row["review_bucket"] == "historical-fulltext-review"
    assert "implementation_status" not in row
    assert "automatic_implementation_queue" not in row


def test_visual_icl_has_explicit_recall_queries_and_anchor():
    names = {q.name for q in queries_for_track("foundation-model")}
    assert {"visual-in-context", "video-in-context", "video-model-reasoning"} <= names
    row = classify_candidate("foundation-model", candidate(source_provenance=[]))
    assert "video model" in row["matched_track_anchors"]
    assert row["review_bucket"] != "query-collision"


def test_manual_selection_gate_requires_catalog_terminal_review_or_explicit_open_followup():
    entry = {"id": "2611.40122", "decision": "already_captured"}
    with pytest.raises(ValueError, match="unaccounted"):
        audit_capture_exclusions([entry], {}, {}, require_accounted=True)
    rows = audit_capture_exclusions([entry], {}, {"2611.40122": "Primary method/cost review remains open"}, require_accounted=True)
    assert rows[0]["state"] == "needs_primary_review" and not rows[0]["review_done"]
    assert not rows[0]["automatic_implementation_queue"]
    rows = audit_capture_exclusions([entry], {"2611.40122": {"catalogued": True}}, {}, require_accounted=True)
    assert rows[0]["state"] == "catalogued_not_full_reproduction"


def test_manual_selection_gate_does_not_reopen_real_cost_but_rejects_generic_known():
    entry = {"id": "2611.40122", "decision": "already_captured"}
    closed = {"status": "deferred", "repository_status": "reviewed", "resolution": "not_reproduced_high_cost"}
    assert audit_capture_exclusions([entry], {"2611.40122": closed}, {}, require_accounted=True)[0]["review_done"]
    with pytest.raises(ValueError, match="unaccounted"):
        audit_capture_exclusions([entry], {"2611.40122": {"repository_status": "reviewed", "status": "rejected", "resolution": "known"}}, {}, require_accounted=True)


@pytest.mark.parametrize("resolution,reason", [
    ("not_reproduced_high_cost", "Full campaign exceeds a single accelerator"),
    ("source_exception_archived", "Fixed primary source unavailable"),
    (None, "成本过高，不复现（审查 DONE）"),
    ("out_of_scope", "Non-ML hardware domain"),
])
def test_selection_gate_consumes_actual_repository_mapping(tmp_path, resolution, reason):
    record = {"id": "2611.40122", "status": "rejected", "reason": reason,
        "full_text_review": {"scope": "full-text", "source_locations": ["Methods"]}}
    if resolution:
        record["resolution"] = resolution
    known = repository_paper_records(*paths(tmp_path, [record]))
    result = audit_capture_exclusions([{"arxiv_id": "2611.40122v1", "decision": "already_captured"}], known, {}, require_accounted=True)
    assert result[0]["state"] == "substantive_terminal_review" and result[0]["review_done"]


def test_real_generic_known_mapping_does_not_close_selection(tmp_path):
    known = repository_paper_records(*paths(tmp_path, [{"id": "2611.40122", "status": "rejected", "resolution": "known"}]))
    with pytest.raises(ValueError, match="unaccounted"):
        audit_capture_exclusions([{"id": "2611.40122", "decision": "already_captured"}], known, {}, require_accounted=True)


def test_new_terminal_mapping_closes_stale_capture_flags_but_not_a_real_revision(tmp_path):
    stale = classify_candidate("foundation-model", candidate(decision="already_captured"))
    known = repository_paper_records(*paths(tmp_path, [{"id": "2611.40122", "status": "deferred", "resolution": "not_reproduced_high_cost"}]))["2611.40122"]
    row = classify_candidate("foundation-model", stale | known)
    assert row["review_bucket"] == "already-closed" and not row["full_text_review_required"]
    assert not row["historical_review_required"] and not row["capture_only_observation"]
    assert unresolved_candidates([{"candidates": [row]}]) == []
    revision = classify_candidate("foundation-model", stale | known | {"revision_review_required": True})
    assert revision["review_bucket"] == "revision-fulltext-review"
    assert revision["full_text_review_required"]


def test_high_cost_full_campaign_does_not_erase_accepted_affordable_component():
    row = classify_candidate("foundation-model", candidate(repository_status="accepted-unimplemented",
        full_experiment_resolution="not_reproduced_high_cost"))
    assert row["review_bucket"] == "accepted-unimplemented"


def test_canonical_catalog_closes_stale_capture_but_keeps_revision_review(tmp_path):
    stale = classify_candidate("foundation-model", candidate(repository_status="captured", decision="already_captured"))
    known = repository_paper_records(*paths(tmp_path, [], [{"paper_url": "https://arxiv.org/abs/2611.40122v1"}]))["2611.40122"]
    row = classify_candidate("foundation-model", stale | known)
    assert row["review_bucket"] == "already-closed"
    assert not row["historical_review_required"] and not row["capture_only_observation"]
    assert unresolved_candidates([{"candidates": [row]}]) == []
    assert classify_candidate("foundation-model", stale | known | {"revision_review_required": True})["review_bucket"] == "revision-fulltext-review"
