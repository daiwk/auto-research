"""Portable index checks and synthetic Atom corruption controls; no cache/network.

Private capture verification belongs to index_dec04_captures.py --check locally.
These tests import the script independently and use public JSON or tmp fixtures.
"""
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
from urllib.parse import urlencode
import xml.etree.ElementTree as ET

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("dec04_capture_index_under_test", ROOT / "scripts/index_dec04_captures.py")
index = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(index)
AUDIT = ROOT / "docs/research-audits/dec04-latest"


def read(name):
    return json.loads((AUDIT / name).read_text())


def test_public_standalone_schema1_contains_only_four_facts_per_identity():
    metadata = read("metadata-index.json")
    assert metadata["schema_version"] == 1
    assert metadata["kind"] == "standalone_compact_metadata_inventory"
    rows = metadata["identities"]
    assert len(rows) == metadata["current_identity_count"] == 3839
    assert all(set(r) == {"canonical_id", "title", "published", "updated"} for r in rows)
    assert [r["canonical_id"] for r in rows] == sorted({r["canonical_id"] for r in rows})
    assert len(metadata["categories"]) == len(set(metadata["categories"])) == 12
    assert "baseline" not in metadata  # No chained delta is needed to read these rows.
    assert metadata["metadata_inventory_is_implementation_backlog"] is False


def test_page_eof_and_requested_revision_coverage_are_distinct():
    metadata, coverage = read("metadata-index.json"), read("source-coverage.json")
    main, supplement = metadata["atom_queries"]
    assert (main["page_count"], main["identity_count"]) == (8, 3682)
    assert (supplement["page_count"], supplement["identity_count"]) == (1, 323)
    assert coverage["cross_query_duplicate_identities"] == 166
    assert 3682 + 323 - 166 == coverage["metadata_identities"]
    for query in (main, supplement):
        assert query["pagination_complete_to_query_eof"] is True
        assert query["requested_date_filter"] == "lastUpdatedDate"
        assert query["feed_reported_date_filters"] == ["submittedDate"]
        assert query["revision_window_coverage_verified"] is False
        receipts = query["receipts"]
        assert sum(r["entries"] for r in receipts) == query["identity_count"]
        assert [r["start"] for r in receipts] == list(range(0, query["identity_count"], 500))
        assert receipts[-1]["query_eof"] is True
        assert all(r["query_eof"] is False for r in receipts[:-1])
    assert metadata["raw_pool_reports_overlap_boundary_complete"] is True
    assert metadata["coverage_complete_to_overlap_boundary"] is False
    assert coverage["latest_actual_metadata_date_observed"] == "2026-12-02"
    assert coverage["next_metadata_overlap_floor_utc"] == "2026-11-27T00:00:00Z"


def test_seven_fact_delta_uses_raw_pool_not_derived_status_or_dec1_delta_as_pool():
    metadata = read("metadata-index.json")
    delta = metadata["raw_fact_comparison"]
    assert delta["fields"] == list(index.FACT_FIELDS)
    assert delta["previous_pool"]["path"] == ".cache/dec01-latest/metadata-pool.json"
    assert delta["derived_repository_status"]["included_in_original_fact_comparison"] is False
    assert delta["derived_repository_status"]["current_status_inferred_from_capture"] is False
    assert sum(delta["derived_repository_status"]["previous_counts"].values()) == 3541
    old = json.loads((ROOT / "docs/research-audits/dec01-latest/metadata-index.json").read_text())
    assert old["schema_version"] == 2
    old_ids = set(old["retained_baseline_identity_ids"]) | {r["canonical_id"] for r in old["added_four_field_rows"]}
    current_ids = {r["canonical_id"] for r in metadata["identities"]}
    assert len(old_ids) == delta["previous_identity_count"] == 3541
    assert len(old_ids & current_ids) == delta["common_identity_count"] == 1773
    assert set(delta["newly_captured_identity_ids"]) == current_ids - old_ids
    assert delta["newly_captured_identity_count"] == 2066
    absent = set(delta["absent_outside_narrower_update_floor_ids"]) | set(delta["absent_in_floor_source_continuity_unverified_ids"])
    assert absent == old_ids - current_ids
    assert len(absent) == delta["absent_prior_identity_count"] == 1768
    assert len(delta["changed_common_original_fields"]) == delta["changed_common_original_fact_count"] == 89
    assert all(set(fields) <= set(index.FACT_FIELDS) and "repository_status" not in fields
               for fields in delta["changed_common_original_fields"].values())
    assert delta["absence_is_withdrawal_or_disposition"] is False


def test_bulletin_failures_preserve_unknown_counts_and_prior_artifacts():
    metadata, bulletin, coverage = [read(n) for n in ("metadata-index.json", "announcement-index.json", "source-coverage.json")]
    index.validate_public(metadata, bulletin, coverage)
    assert len(bulletin["receipts"]) == 9
    assert all(r["status"] == "source_exception" and "400" in r["error"] for r in bulletin["receipts"])
    assert bulletin["captured_identity_count"] == 0
    assert bulletin["unique_identity_count"] is bulletin["event_count"] is bulletin["identities"] is None
    for ref in (metadata["preserved_dec02_api_failure"], metadata["previous_successful_inventory"], bulletin["last_successful_inventory"]):
        assert sha256((ROOT / ref["path"]).read_bytes()).hexdigest() == ref["sha256"]
    old_failure = json.loads((ROOT / metadata["preserved_dec02_api_failure"]["path"]).read_text())
    assert old_failure["source_status"] == "unavailable_http_403"
    assert old_failure["current_successful_identity_count"] is None
    bad = deepcopy(bulletin); bad["unique_identity_count"] = 0
    with pytest.raises(ValueError, match="empty inventory"):
        index.validate_public(metadata, bad, coverage)


def test_selected_ten_are_separate_from_metadata_and_watermark():
    coverage = read("source-coverage.json")
    assert coverage["selected_method_reviews"] == 10
    assert coverage["cpu_components"] == 7 and coverage["review_only_papers"] == 3
    assert len(set(coverage["selected_identity_ids"])) == 10
    assert {r["ownership_group"] for r in coverage["review_groups"]} == {"google", "meta", "other"}
    assert coverage["ownership_groups_are_institution_affiliations"] is False
    assert coverage["selected_reviews_are_the_metadata_inventory"] is False
    for key in ("all_metadata_method_reviewed", "all_sources_exhaustive", "watermark_advanced", "prior_review_dispositions_changed"):
        assert coverage[key] is False
    assert coverage["review_watermark_unchanged"] == "2026-11-15"


def paper(number=1, **changes):
    return {"arxiv_id": f"2612.{number:05d}v1", "title": "Title", "abstract": "Original abstract",
            "authors": ["Author"], "published": "2026-12-02T00:00:00Z", "updated": "2026-12-02T00:00:00Z",
            "url": f"http://arxiv.org/abs/2612.{number:05d}v1", **changes}


def atom_pool(tmp_path, *, echoed_filter="submittedDate"):
    all_rows = [paper(i) for i in (1, 2, 3)]
    receipts = []
    for start in (0, 2):
        rows = all_rows[start:start + 2]
        feed = ET.Element("{" + index.NS["a"] + "}feed")
        ET.SubElement(feed, "{" + index.NS["a"] + "}title").text = f"arXiv Query: cat:cs.AI AND {echoed_filter}:[202611270000 TO 202612042359]"
        for tag, value in (("totalResults", 3), ("startIndex", start), ("itemsPerPage", 2)):
            ET.SubElement(feed, "{" + index.NS["o"] + "}" + tag).text = str(value)
        for row in rows:
            entry = ET.SubElement(feed, "{" + index.NS["a"] + "}entry")
            for tag, key in (("id", "url"), ("title", "title"), ("summary", "abstract"), ("published", "published"), ("updated", "updated")):
                ET.SubElement(entry, "{" + index.NS["a"] + "}" + tag).text = row[key]
            author = ET.SubElement(entry, "{" + index.NS["a"] + "}author")
            ET.SubElement(author, "{" + index.NS["a"] + "}name").text = row["authors"][0]
        path = tmp_path / f"page-{start}.xml"; path.write_bytes(ET.tostring(feed))
        url = "https://export.arxiv.org/api/query?" + urlencode({"search_query": "cat:cs.AI AND lastUpdatedDate:[202611270000 TO 202612042359]", "start": start, "max_results": 2, "sortBy": "lastUpdatedDate", "sortOrder": "descending"})
        receipts.append({"status": "captured", "capture": path.name, "sha256": index.digest(path), "bytes": path.stat().st_size, "url": url})
    return {"papers": all_rows, "receipts": receipts, "coverage_complete_to_overlap_boundary": True}


def test_atom_verifier_binds_bytes_counts_eof_and_all_seven_facts(tmp_path):
    pool = atom_pool(tmp_path)
    rows, report = index.verify_atom_pool(tmp_path, pool, ("cs.AI",))
    assert len(rows) == 3 and report["pagination_complete_to_query_eof"] is True
    assert report["revision_window_coverage_verified"] is False
    changed = deepcopy(pool); changed["papers"][0]["abstract"] = "Changed original fact"
    with pytest.raises(ValueError, match="original facts"):
        index.verify_atom_pool(tmp_path, changed, ("cs.AI",))
    changed = deepcopy(pool); changed["receipts"] = changed["receipts"][:1]
    with pytest.raises(ValueError, match="EOF"):
        index.verify_atom_pool(tmp_path, changed, ("cs.AI",))
    path = tmp_path / pool["receipts"][0]["capture"]; path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(ValueError, match="SHA/size"):
        index.verify_atom_pool(tmp_path, pool, ("cs.AI",))


def test_matching_echo_is_required_before_revision_filter_is_verified(tmp_path):
    pool = atom_pool(tmp_path, echoed_filter="lastUpdatedDate")
    _, report = index.verify_atom_pool(tmp_path, pool, ("cs.AI",))
    assert report["revision_window_coverage_verified"] is True
    with pytest.raises(ValueError, match="category"):
        index.verify_atom_pool(tmp_path, pool, ("cs.CL",))


def test_repository_status_is_not_an_original_fact_and_omissions_are_not_dispositions():
    old = [paper(1, repository_status="reviewed"), paper(2, repository_status="deferred")]
    current = index.facts([paper(1, repository_status="new"), paper(3)])
    delta = index.fact_delta(current, old, "2026-11-27T00:00:00Z")
    assert delta["changed_common_original_fields"] == {}
    assert delta["derived_repository_status"]["previous_counts"] == {"deferred": 1, "reviewed": 1}
    assert delta["absent_in_floor_source_continuity_unverified_ids"] == ["2612.00002"]
    assert delta["absence_is_withdrawal_or_disposition"] is False
    with pytest.raises(ValueError, match="duplicate canonical"):
        index.facts([paper(1), paper(1, arxiv_id="2612.00001v2")])
