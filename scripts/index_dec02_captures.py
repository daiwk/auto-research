"""Index successful official bulletins separately from the unavailable API.

No network requests, inferred publication dates, or method-review dispositions.
The previous successful metadata inventory is referenced, never emptied by403.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec02-latest"
CACHE = ROOT / ".cache/dec02-latest"
PRIOR = ROOT / "docs/research-audits/dec01-latest/metadata-index.json"


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def validate_existing(metadata, bulletin):
    if (metadata["source_status"] != "unavailable_http_403" or metadata["transport_complete"] is not False
            or metadata["coverage_complete_to_overlap_boundary"] is not False
            or metadata["current_successful_identity_count"] is not None
            or metadata["prior_inventory_dispositions_changed"] is not False
            or metadata["last_successful_inventory"]["sha256"] != digest(PRIOR)):
        raise ValueError("failed API must not imply an empty successful inventory")
    rows = bulletin["identities"]
    if (len(rows) != bulletin["unique_identity_count"] or len({r["id"] for r in rows}) != len(rows)
            or bulletin["original_publication_dates_inferred"] is not False
            or bulletin["semantic_method_review_complete"] is not False
            or bulletin["event_count"] != sum(len(r["events"]) for r in rows)):
        raise ValueError("bulletin count/date/review semantics differ")
    observed = Counter(event[0] for row in rows for event in row["events"])
    if dict(observed) != bulletin["events_by_category"]:
        raise ValueError("bulletin category totals differ")
    if any(set(row) != {"id", "title", "version", "events"} for row in rows):
        raise ValueError("do not fabricate publication timestamps from announcements")


def build():
    api_path, bulletin_path, enriched_path = [CACHE / p for p in ("metadata-pool.json", "announcement-pool.json", "bulletin-candidates.json")]
    api, bulletin, enriched = map(load, (api_path, bulletin_path, enriched_path))
    if api["papers"] or api["coverage_complete_to_overlap_boundary"] or len(api["receipts"]) != 1:
        raise ValueError("this batch records one failed API request, no retries")
    if "403" not in api["receipts"][0]["error"]:
        raise ValueError("different failure requires a new reviewed disposition")
    for receipt in bulletin["receipts"]:
        path = ROOT / receipt["capture"]
        if (digest(path) != receipt["sha256"] or receipt.get("parse_complete") is not True
                or receipt["parsed_entries"] != receipt["expected_entries"]):
            raise ValueError("bulletin receipt changed or incomplete")
    if enriched["field_conflicts"] or {r["canonical_id"] for r in enriched["papers"]} != set(bulletin["identities"]):
        raise ValueError("bulletin enrichment conflict")
    rows = [{"id": r["canonical_id"], "title": r["title"], "version": r["arxiv_id"],
             "events": [[e["category"], e["kind"], e["announced_on"]] for e in r["events"]]}
            for r in sorted(enriched["papers"], key=lambda r: r["canonical_id"])]
    metadata = {"schema_version": 3, "kind": "unavailable_metadata_source_not_empty_inventory",
        "requested_window": api["requested_window"], "overlap_start_utc": api["overlap_start_utc"],
        "source_status": "unavailable_http_403", "transport_complete": False,
        "coverage_complete_to_overlap_boundary": False, "current_successful_identity_count": None,
        "prior_inventory_dispositions_changed": False, "receipts": api["receipts"],
        "capture": api_path.relative_to(ROOT).as_posix(), "capture_sha256": digest(api_path),
        "last_successful_inventory": {"path": PRIOR.relative_to(ROOT).as_posix(), "sha256": digest(PRIOR), "date": "2026-12-01"},
        "automatic_retry": False,
        "semantics": "403 is not no-new-paper evidence. No prior identity becomes absent, withdrawn, rejected or implemented because this request failed."}
    indexed = {"schema_version": 1, "kind": "official_announcement_events_not_publication_dates",
        "unique_identity_count": len(rows), "event_count": sum(len(r["events"]) for r in rows),
        "events_by_category": dict(Counter(e[0] for r in rows for e in r["events"])),
        "new_to_prior_bulletin_capture": sum(not r["seen_in_dec01_bulletin"] for r in enriched["papers"]),
        "announcement_dates_observed": sorted({e[2] for r in rows for e in r["events"]}),
        "original_publication_dates_inferred": False, "semantic_method_review_complete": False,
        "capture": bulletin_path.relative_to(ROOT).as_posix(), "capture_sha256": digest(bulletin_path),
        "enriched_capture_sha256": digest(enriched_path), "receipts": bulletin["receipts"], "identities": rows,
        "semantics": "New/cross-list/replacement events may refer to old papers. Capture counts are not new publication counts, reviewed methods or implementation backlog."}
    validate_existing(metadata, indexed)
    return {AUDIT / "metadata-index.json": metadata, AUDIT / "announcement-index.json": indexed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, value in build().items():
        if args.check:
            if load(path) != value:
                raise ValueError("stale source index")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps({"api_status": "unavailable_http_403", "bulletin_identities": 2385, "review_complete": False}))


if __name__ == "__main__":
    main()
