"""Build compact, standalone Dec04 capture indexes without network or review edits.

Successful Atom pagination is verified against bytes, OpenSearch counts and EOF.
The returned feeds echo submittedDate despite requested lastUpdatedDate: this
is recorded, never promoted to verified coverage of older-paper revisions.
Seven original facts are compared to Dec1 RAW pools; repository_status remains
a separate derived observation. Failed bulletins are unavailable, not empty.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
AUDIT_REL = Path("docs/research-audits/dec04-latest")
CACHE_REL = Path(".cache/dec04-latest")
FACT_FIELDS = ("title", "abstract", "authors", "published", "updated", "arxiv_id", "url")
INDEX_FIELDS = ("canonical_id", "title", "published", "updated")
MAIN_CATEGORIES = ("cs.AI", "cs.CL", "cs.LG", "cs.CV", "cs.RO", "cs.IR", "cs.MA", "cs.MM", "stat.ML")
EXTRA_CATEGORIES = ("cs.SE", "cs.SD", "cs.DC")
NS = {"a": "http://www.w3.org/2005/Atom", "o": "http://a9.com/-/spec/opensearch/1.1/"}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def digest(value):
    data = value.read_bytes() if isinstance(value, Path) else json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    return sha256(data).hexdigest()


def canonical(arxiv_id):
    if not isinstance(arxiv_id, str) or not arxiv_id:
        raise ValueError("nonempty arXiv ID required")
    return re.sub(r"v\d+$", "", arxiv_id)


def facts(rows):
    result = {}
    for row in rows:
        if any(field not in row for field in FACT_FIELDS):
            raise ValueError("all seven original facts are required")
        key = canonical(row["arxiv_id"])
        if key in result:
            raise ValueError("duplicate canonical identity: " + key)
        if "canonical_id" in row and row["canonical_id"] != key:
            raise ValueError("canonical ID disagrees with original arXiv ID")
        result[key] = {field: row[field] for field in FACT_FIELDS}
    return result


def _entry(entry):
    def text(path):
        return (entry.findtext(path, default="", namespaces=NS) or "").strip()
    url = text("a:id")
    if "api/errors" in url or text("a:title").lower() == "error":
        raise ValueError("Atom API error is not a successful empty page")
    return {"title": " ".join(text("a:title").split()),
            "abstract": " ".join(text("a:summary").split()),
            "authors": [(a.findtext("a:name", default="", namespaces=NS) or "").strip()
                        for a in entry.findall("a:author", NS)],
            "published": text("a:published"), "updated": text("a:updated"),
            "arxiv_id": url.rstrip("/").split("/")[-1], "url": url}


def verify_atom_pool(root, pool, categories):
    """Verify one query's contiguous pages, all seven facts and total/EOF.

    Returns verified rows plus public receipts, without importing the capture
    programs (the supplement has network side effects at module import).
    """
    expected_categories = set(categories)
    rows, receipts, total, next_start = {}, [], None, 0
    reported_filters = set()
    for receipt in pool["receipts"]:
        if receipt.get("status") != "captured":
            raise ValueError("Atom transport failed; cannot certify pagination")
        path = root / receipt["capture"]
        data = path.read_bytes()
        if digest(path) != receipt["sha256"] or len(data) != receipt["bytes"]:
            raise ValueError("Atom capture SHA/size mismatch")
        query = parse_qs(urlsplit(receipt["url"]).query)
        start, limit = int(query["start"][0]), int(query["max_results"][0])
        if start != next_start or limit < 1:
            raise ValueError("Atom pagination gap/overlap")
        requested = query["search_query"][0]
        if set(re.findall(r"cat:([\w.]+)", requested)) != expected_categories:
            raise ValueError("query category coverage changed")
        if query.get("sortBy") != ["lastUpdatedDate"] or query.get("sortOrder") != ["descending"]:
            raise ValueError("unexpected Atom ordering")
        xml = ET.fromstring(data)
        if xml.tag != "{" + NS["a"] + "}feed":
            raise ValueError("Atom feed root required")
        page_total = int(xml.findtext("o:totalResults", namespaces=NS))
        page_start = int(xml.findtext("o:startIndex", namespaces=NS))
        page_size = int(xml.findtext("o:itemsPerPage", namespaces=NS))
        entries = xml.findall("a:entry", NS)
        if page_total < 0 or page_start != start or page_size != limit:
            raise ValueError("OpenSearch pagination metadata mismatch")
        if total is None:
            total = page_total
        if page_total != total or len(entries) != min(limit, max(0, total - start)):
            raise ValueError("Atom total/count mismatch or incomplete page")
        title = xml.findtext("a:title", default="", namespaces=NS)
        filters = sorted(set(re.findall(r"\b(lastUpdatedDate|submittedDate):", title)))
        if not filters:
            raise ValueError("feed does not report its date filter")
        reported_filters.update(filters)
        for entry in entries:
            row = _entry(entry)
            key = canonical(row["arxiv_id"])
            if key in rows:
                raise ValueError("duplicate identity across Atom pages")
            rows[key] = row
        next_start = start + len(entries)
        receipts.append({**receipt, "entries": len(entries), "start": start, "max_results": limit,
                         "opensearch_total_results": total, "feed_reported_date_filters": filters,
                         "requested_date_filter": "lastUpdatedDate",
                         "reported_filter_matches_request": filters == ["lastUpdatedDate"],
                         "query_eof": next_start == total})
        if next_start == total and len(receipts) != len(pool["receipts"]):
            raise ValueError("unexpected pages after query EOF")
    if total is None or next_start != total or len(rows) != total:
        raise ValueError("Atom pagination did not reach declared EOF")
    if facts(pool["papers"]) != rows:
        raise ValueError("raw pool differs from Atom original facts")
    if pool.get("coverage_complete_to_overlap_boundary") is not True:
        raise ValueError("raw pool did not declare completed bounded retrieval")
    return rows, {"categories": list(categories), "identity_count": len(rows), "page_count": len(receipts),
                  "pagination_complete_to_query_eof": True,
                  "requested_date_filter": "lastUpdatedDate", "feed_reported_date_filters": sorted(reported_filters),
                  "revision_window_coverage_verified": reported_filters == {"lastUpdatedDate"}, "receipts": receipts}


def fact_delta(current, prior_rows, floor):
    prior = facts(prior_rows)
    common, added, absent = current.keys() & prior.keys(), current.keys() - prior.keys(), prior.keys() - current.keys()
    changed = {key: [field for field in FACT_FIELDS if current[key][field] != prior[key][field]] for key in sorted(common)}
    changed = {key: fields for key, fields in changed.items() if fields}
    outside = sorted(key for key in absent if prior[key]["updated"] < floor)
    inside = sorted(set(absent) - set(outside))
    statuses = Counter(row.get("repository_status", "not_present") for row in prior_rows)
    return {"previous_identity_count": len(prior), "common_identity_count": len(common),
            "newly_captured_identity_count": len(added), "newly_captured_identity_ids": sorted(added),
            "changed_common_original_fields": changed,
            "changed_common_original_fact_count": len(changed),
            "current_common_original_facts_sha256": digest({key: current[key] for key in sorted(common)}),
            "previous_common_original_facts_sha256": digest({key: prior[key] for key in sorted(common)}),
            "absent_prior_identity_count": len(absent), "absent_outside_narrower_update_floor_ids": outside,
            "absent_in_floor_source_continuity_unverified_ids": inside,
            "absence_is_withdrawal_or_disposition": False,
            "derived_repository_status": {"source": "previous raw pool only", "previous_counts": dict(sorted(statuses.items())),
                                          "included_in_original_fact_comparison": False,
                                          "current_status_inferred_from_capture": False}}


def reference(root, path, **extra):
    path = Path(path)
    return {"path": path.as_posix(), "sha256": digest(root / path), **extra}


def _selected_scope(root, audit):
    scope = load(audit / "intake-scope.json")
    selected, sources = {}, []
    if set(scope["groups"]) != {"google", "meta", "other"}:
        raise ValueError("three explicit review ownership groups required")
    for group in scope["groups"]:
        path = audit / f"paper-proposals-{group}.json"
        content = load(path)["papers"]
        entries = content.values() if isinstance(content, dict) else content
        group_ids = []
        for row in entries:
            key = row["domain"] + ":" + row["key"]
            if key in selected or row.get("review_done") is not True:
                raise ValueError("duplicate or unfinished selected primary review")
            selected[key] = row
            group_ids.append(key)
        sources.append({"ownership_group": group, "papers": sorted(group_ids),
                        "proposal": reference(root, path.relative_to(root)),
                        "primary_review": reference(root, (audit / f"{group}-primary-review.json").relative_to(root))})
    if set(selected) != set(scope["accepted_papers"]) or len(selected) != 10:
        raise ValueError("ten-paper selected scope differs from three proposal groups")
    components = sum(row.get("component_implemented") is True for row in selected.values())
    return {"selected_method_reviews": len(selected), "cpu_components": components,
            "review_only_papers": len(selected) - components, "selected_identity_ids": sorted(selected),
            "review_groups": sources,
            "ownership_groups_are_institution_affiliations": False,
            "selected_reviews_are_the_metadata_inventory": False}


def validate_public(metadata, bulletin, coverage):
    rows = metadata["identities"]
    if metadata["schema_version"] != 1 or len(rows) != metadata["current_identity_count"]:
        raise ValueError("standalone schema1 metadata count differs")
    if len({r["canonical_id"] for r in rows}) != len(rows) or any(set(r) != set(INDEX_FIELDS) for r in rows):
        raise ValueError("compact index must contain exactly four original fields")
    if (bulletin["source_status"] != "unavailable_http_400" or bulletin["transport_complete"] is not False
            or bulletin["unique_identity_count"] is not None or bulletin["identities"] is not None):
        raise ValueError("failed bulletins must not become a successful empty inventory")
    if any(coverage[key] is not False for key in ("all_sources_exhaustive", "all_metadata_method_reviewed", "watermark_advanced")):
        raise ValueError("capture indexes cannot advance semantic review")
    if coverage["review_watermark_unchanged"] != "2026-11-15" or coverage["next_metadata_overlap_floor_utc"] != "2026-11-27T00:00:00Z":
        raise ValueError("bounded capture must preserve watermark/overlap")


def build(root=ROOT):
    root = Path(root)
    cache, audit = root / CACHE_REL, root / AUDIT_REL
    main, supplement, combined = [load(cache / name) for name in ("metadata-pool.json", "metadata-supplement.json", "metadata-combined.json")]
    first, first_report = verify_atom_pool(root, main, MAIN_CATEGORIES)
    extra, extra_report = verify_atom_pool(root, supplement, EXTRA_CATEGORIES)
    overlap = first.keys() & extra.keys()
    if any(first[key] != extra[key] for key in overlap) or combined.get("cross_query_conflicts"):
        raise ValueError("cross-query original-fact conflict")
    current = first | extra
    if (len(current) != 3839 or facts(combined["papers"]) != current
            or combined["categories"] != list(MAIN_CATEGORIES + EXTRA_CATEGORIES)
            or combined["receipts"] != main["receipts"] + supplement["receipts"]):
        raise ValueError("3839-identity twelve-category merged inventory changed")
    if (combined["requested_window"] != main["requested_window"] or combined["requested_window"] != supplement["requested_window"]
            or combined["overlap_start_utc"] != "2026-11-27T00:00:00Z"):
        raise ValueError("retrieval window/overlap changed")
    prior_path = Path(".cache/dec01-latest/metadata-pool.json")
    prior = load(root / prior_path)
    delta = fact_delta(current, prior["papers"], combined["overlap_start_utc"])
    revision_verified = first_report["revision_window_coverage_verified"] and extra_report["revision_window_coverage_verified"]
    captured_at = max(r["retrieved_at"] for r in combined["receipts"])
    public_rows = [{"canonical_id": key, **{f: current[key][f] for f in INDEX_FIELDS[1:]}} for key in sorted(current)]
    previous_public = Path("docs/research-audits/dec01-latest/metadata-index.json")
    failed_api = Path("docs/research-audits/dec02-latest/metadata-index.json")
    metadata = {"schema_version": 1, "metadata_only": True, "kind": "standalone_compact_metadata_inventory",
        "captured_at": captured_at, "requested_window": combined["requested_window"],
        "overlap_start_utc": combined["overlap_start_utc"], "categories": combined["categories"],
        "current_identity_count": len(current), "identities": public_rows,
        "transport_complete": True, "pagination_complete_to_query_eof": True,
        "coverage_complete_to_overlap_boundary": revision_verified,
        "raw_pool_reports_overlap_boundary_complete": combined["coverage_complete_to_overlap_boundary"],
        "revision_window_coverage_verified": revision_verified, "atom_queries": [first_report, extra_report],
        "raw_pool": reference(root, CACHE_REL / "metadata-combined.json"),
        "capture_programs": [reference(root, CACHE_REL / n) for n in ("capture_scan.py", "capture_supplement.py")],
        "previous_successful_inventory": reference(root, previous_public, schema_version=load(root / previous_public)["schema_version"],
                                                   is_complete_standalone_index=False),
        "preserved_dec02_api_failure": reference(root, failed_api, source_status=load(root / failed_api)["source_status"],
                                                prior_inventory_dispositions_changed=False),
        "raw_fact_comparison": {"fields": list(FACT_FIELDS), "current_pool": reference(root, CACHE_REL / "metadata-combined.json"),
                                "previous_pool": reference(root, prior_path), **delta},
        "all_sources_exhaustive": False, "semantic_method_review_complete": False,
        "metadata_inventory_is_implementation_backlog": False,
        "semantics": "Standalone four-field rows require no delta reconstruction. Seven-fact changes compare Dec1 raw pools, excluding derived repository_status. Requested lastUpdatedDate differs from feed-echoed submittedDate: complete query EOF does not verify older-paper revision coverage. Missing prior IDs are not withdrawals or changed dispositions; captured identities are not method reviews or a backlog."}
    raw_bulletin_path = CACHE_REL / "announcement-pool.json"
    raw_bulletin = load(root / raw_bulletin_path)
    receipts = raw_bulletin["receipts"]
    if (raw_bulletin["papers"] or len(receipts) != 9 or {r["category"] for r in receipts} != set(MAIN_CATEGORIES)
            or any(r.get("status") != "source_exception" or "400" not in r.get("error", "") for r in receipts)):
        raise ValueError("expected nine unavailable HTTP400 bulletin requests, not empty success")
    bulletin = {"schema_version": 1, "kind": "unavailable_announcement_source_not_empty_inventory",
        "source_status": "unavailable_http_400", "transport_complete": False,
        "captured_identity_count": 0, "unique_identity_count": None, "event_count": None, "identities": None,
        "requested_categories": list(MAIN_CATEGORIES), "receipts": receipts,
        "capture": reference(root, raw_bulletin_path), "automatic_retry": False,
        "original_publication_dates_inferred": False, "semantic_method_review_complete": False,
        "prior_inventory_dispositions_changed": False,
        "last_successful_inventory": reference(root, Path("docs/research-audits/dec02-latest/announcement-index.json"), date="2026-12-02"),
        "preserved_dec01_raw_inventory": reference(root, Path(".cache/dec01-latest/announcement-pool.json")),
        "semantics": "Nine failed400 requests produced no successful bulletin inventory. Null counts are unknown, not zero announced papers. Keep Dec2 and Dec1 successful records; neither their absence here nor API capture dates establishes withdrawal, original publication or announcement dates."}
    selected = _selected_scope(root, audit)
    if load(root / "docs/research-audits/nov15-review-closure/closed-watermark-proposal.json")["review_watermark"] != "2026-11-15":
        raise ValueError("review watermark changed outside this bounded index task")
    coverage = {"schema_version": 1, "reviewed_on": "2026-12-04", "capture_as_of_utc": captured_at,
        "window": {"start": "2026-12-02", "end": "2026-12-04"}, "metadata_requested_window": combined["requested_window"],
        "metadata_identities": len(current), "categories": combined["categories"], "metadata_capture_pages": len(combined["receipts"]),
        "main_query_identities": len(first), "supplement_query_identities": len(extra), "cross_query_duplicate_identities": len(overlap),
        "pagination_complete_to_query_eof": True, "metadata_revision_window_coverage_verified": revision_verified,
        "requested_date_filter": "lastUpdatedDate", "feed_reported_date_filters": sorted(set(first_report["feed_reported_date_filters"] + extra_report["feed_reported_date_filters"])),
        "latest_original_publication_observed": max(r["published"] for r in current.values()),
        "latest_revision_observed": max(r["updated"] for r in current.values()),
        "latest_actual_metadata_date_observed": max(max(r["published"], r["updated"]) for r in current.values())[:10],
        "previous_metadata_identities": delta["previous_identity_count"], "common_metadata_identities": delta["common_identity_count"],
        "newly_captured_identities": delta["newly_captured_identity_count"],
        "changed_common_original_fact_identities": delta["changed_common_original_fact_count"],
        "absent_previous_metadata_identities": delta["absent_prior_identity_count"],
        "announcement_source_status": "unavailable_http_400", "announcement_requests": 9,
        "announcement_successful_inventory_identities": None, "announcement_successful_pages": 0,
        "prior_announcement_inventory_preserved": True, "prior_review_dispositions_changed": False,
        **selected, "all_metadata_method_reviewed": False, "all_sources_exhaustive": False,
        "watermark_advanced": False, "review_watermark_unchanged": "2026-11-15",
        "next_metadata_overlap_floor_utc": "2026-11-27T00:00:00Z",
        "metadata_inventory_is_implementation_backlog": False,
        "limits": ["3839 cross-listed/deduplicated metadata identities are recall inventory, not3839 method-reviewed papers or pending implementation jobs.",
                   "The ten selected reviews and three ownership-group JSONs cover only accepted primary sources; group names do not assign company affiliations.",
                   "Eight main pages plus one supplement reached declared OpenSearch totals/EOF with matching SHA/counts. Feed echoed submittedDate, so requested older-paper revision coverage remains unverified.",
                   "Nine400 bulletin failures are unavailable sources, not zero announcements. Preserve Dec2 bulletin and failed API index plus Dec1 raw/index evidence; do not turn missing IDs into withdrawal or exclusion.",
                   "Newest actual metadata date is December2, despite a requested December4 end. Capture success is neither temporal coverage through future dates nor all-source/method closure.",
                   "Review watermark staysNovember15; conservative next overlap remainsNovember27. No old deferred decision is reopened or automatically queued."]}
    validate_public(metadata, bulletin, coverage)
    return {audit / "metadata-index.json": metadata, audit / "announcement-index.json": bulletin, audit / "source-coverage.json": coverage}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check deterministic generated indexes without writing")
    args = parser.parse_args(argv)
    outputs = build()
    for path, value in outputs.items():
        text = json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n"
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                raise SystemExit("stale Dec04 capture index: " + path.relative_to(ROOT).as_posix())
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    print(json.dumps({"status": "checked" if args.check else "written", "metadata_identities": 3839,
                      "announcement_status": "unavailable_http_400", "revision_window_coverage_verified": False,
                      "review_watermark": "2026-11-15"}))


if __name__ == "__main__":
    main()
