"""Index bounded Dec 1 public captures; never equate capture with method review.

The portable index applies an explicit retained/changed/added delta to the
complete Nov27 schema1 baseline. Nov30 schema2 is itself a delta, not a full
identity inventory. Seven-field comparisons bind the separate raw pools.
This script performs no network requests, model calls, or source mutations.
"""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import gzip
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec01-latest"
CURRENT = ROOT / ".cache/dec01-latest"
PRIOR = ROOT / ".cache/nov30-latest"
BASELINE = ROOT / "docs/research-audits/nov27-latest/metadata-index.json"
FACT_FIELDS = ("title", "abstract", "authors", "published", "updated", "arxiv_id", "url")
INDEX_FIELDS = ("canonical_id", "title", "published", "updated")
ATOM = {"a": "http://www.w3.org/2005/Atom"}
CONTINUITY_ID = "2611.35740"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(value):
    if isinstance(value, Path):
        return sha256(value.read_bytes()).hexdigest()
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def indexed(rows):
    result = {row["canonical_id"]: row for row in rows}
    if len(result) != len(rows):
        raise ValueError("duplicate canonical identity")
    return result


def row4(row):
    return {key: row[key] for key in INDEX_FIELDS}


def verify_receipts(receipts, *, atom=False):
    """Bind capture bytes and parse counts, without claiming source recall."""
    starts, dates = [], []
    for receipt in receipts:
        path = ROOT / receipt["capture"]
        if digest(path) != receipt["sha256"]:
            raise ValueError("source capture fingerprint changed: " + relative(path))
        if atom:
            entries = ET.fromstring(path.read_bytes()).findall("a:entry", ATOM)
            if len(entries) != receipt["entries"]:
                raise ValueError("Atom entry count mismatch")
            starts.append(int(parse_qs(urlsplit(receipt["source_url"]).query)["start"][0]))
            dates.extend(entry.findtext("a:updated", namespaces=ATOM) for entry in entries)
        elif receipt.get("parse_complete") is not True or receipt["parsed_entries"] != receipt["expected_entries"]:
            raise ValueError("incomplete announcement parsing")
    if atom and starts != list(range(0, max(starts) + 1, 200)):
        raise ValueError("Atom pagination gap")
    return min(dates) if dates else None


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchor = None
        self.links = []
        self.text = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        if tag == "a":
            self.anchor = [dict(attrs).get("href", ""), []]

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1
        if tag == "a" and self.anchor:
            href, text = self.anchor
            self.links.append((href, " ".join(" ".join(text).split())))
            self.anchor = None

    def handle_data(self, text):
        if not self.skip:
            self.text.append(text)
            if self.anchor:
                self.anchor[1].append(text)


def capture_content(receipt):
    path = ROOT / receipt["capture"]
    data = path.read_bytes()
    if digest(path) != receipt["sha256"]:
        raise ValueError("priority capture fingerprint changed: " + relative(path))
    if receipt.get("bytes") != len(data):
        raise ValueError("priority capture size changed: " + relative(path))
    result = dict(receipt)
    result["transport_complete"] = receipt.get("status") == "captured"
    result["semantic_method_review_complete"] = False
    if path.suffix == ".json":
        parsed = json.loads(data)
        result["parsed_transport_json"] = True
        result["readable_content_established"] = True
        if isinstance(parsed, dict) and "items" in parsed:
            result["repository_items"] = len(parsed["items"])
            result["query_total_count"] = parsed["total_count"]
            result["query_parse_complete"] = not parsed.get("incomplete_results", False) and len(parsed["items"]) == parsed["total_count"]
        elif isinstance(parsed, list):
            result["commit_items"] = len(parsed)
        return result
    decoded = gzip.decompress(data) if data[:2] == b"\x1f\x8b" else data
    text = decoded.decode("utf-8")
    unavailable = any(marker in text.lower() for marker in (
        "sorry, this content isn't available right now", "content is not available", "access denied", "verify you are human"))
    parser = PageParser()
    parser.feed(text)
    parsed_html = "<html" in text.lower() or "<!doctype" in text.lower()
    readable = parsed_html and not unavailable and len(" ".join(parser.text).strip()) >= 500 and bool(parser.links)
    result.update(parsed_transport_html=parsed_html, unavailable_content_marker=unavailable,
                  readable_listing_established=readable, readable_content_established=readable,
                  decoded_html_bytes=len(decoded), extracted_anchor_count=len(parser.links))
    return result


def build_priority():
    source = load(CURRENT / "priority/receipts.json")
    root_rows = [capture_content(row) for row in source["receipts"]]
    google_review = load(AUDIT / "google-primary-review.json")
    google_labels = {row["label"] for row in source["receipts"] if not row["label"].startswith("facebookresearch") and row["label"] != "meta-pubs"}
    google_rows = []
    for row in google_review["source_receipts"]:
        if Path(row["capture"]).stem in google_labels:
            google_rows.append(capture_content(row))
    if len(root_rows) != 13 or len(google_rows) != 10:
        raise ValueError("direct capture groups do not match their declared bounded scope")
    summary = {
        "root_transfer_captures": len(root_rows),
        "root_transport_successes": sum(row["transport_complete"] for row in root_rows),
        "root_readable_content_captures": sum(row["readable_content_established"] for row in root_rows),
        "root_readable_html_listings": sum(row.get("readable_listing_established", False) for row in root_rows),
        "root_unavailable_content_captures": sum(row.get("unavailable_content_marker", False) for row in root_rows),
        "google_agent_separate_transfer_captures": len(google_rows),
        "google_agent_readable_content_captures": sum(row["readable_content_established"] for row in google_rows),
    }
    return {"schema_version": 1, "public_sources_only": True, "window": source["window"],
            "receipts": root_rows, "google_agent_separate_receipts": google_rows, "summary": summary,
            "semantics": "Root13 and Google-agent10 are separate captures, including duplicate URLs at distinct captures. Transfer success is not readable content, full pagination or semantic method review. Meta's45-byte unavailable page is a source exception, not no-paper evidence."}


def build():
    current = load(CURRENT / "metadata-pool.json")
    prior = load(PRIOR / "metadata-pool.json")
    baseline = load(BASELINE)
    prior_delta = ROOT / "docs/research-audits/nov30-latest/metadata-index.json"
    if baseline.get("schema_version") != 1 or not isinstance(baseline.get("identities"), list):
        raise ValueError("portable baseline must be a complete schema1 identity index")
    if load(prior_delta).get("schema_version") != 2:
        raise ValueError("expected Nov30 schema2 delta; never treat it as a full pool")
    c, p, b = indexed(current["papers"]), indexed(prior["papers"]), indexed(baseline["identities"])
    common, new, absent = c.keys() & p.keys(), c.keys() - p.keys(), p.keys() - c.keys()
    retained, added, omitted = c.keys() & b.keys(), c.keys() - b.keys(), b.keys() - c.keys()
    four_changes = [row4(c[key]) for key in sorted(retained) if row4(c[key]) != row4(b[key])]
    changed_facts = {key: [field for field in FACT_FIELDS if c[key].get(field) != p[key].get(field)] for key in sorted(common)}
    changed_facts = {key: fields for key, fields in changed_facts.items() if fields}
    floor = current["overlap_start_utc"]
    outside = {key for key in absent if p[key]["updated"] < floor}
    exceptions = absent - outside
    if exceptions != {CONTINUITY_ID}:
        raise ValueError("new continuity exception requires primary-source review")
    bulletin = load(CURRENT / "announcement-pool.json")
    old_bulletin = load(PRIOR / "announcement-pool.json")
    announcements, old_announcements = bulletin["identities"], old_bulletin["identities"]
    base_announcements = baseline["announced_identities"]
    ann_common = announcements.keys() & old_announcements.keys()
    ann_new = announcements.keys() - old_announcements.keys()
    ann_retained = announcements.keys() & base_announcements.keys()
    ann_added = announcements.keys() - base_announcements.keys()
    ann_changed = {key: announcements[key] for key in sorted(ann_retained) if announcements[key] != base_announcements[key]}
    min_feed_update = verify_receipts(current["receipts"], atom=True)
    verify_receipts(bulletin["receipts"])
    continuity = {"canonical_id": CONTINUITY_ID, **row4(p[CONTINUITY_ID]),
                  "source_url": "https://arxiv.org/abs/2611.35740",
                  "current_bulletin_records": announcements.get(CONTINUITY_ID, []),
                  "primary_source_checked_on": "2026-12-01", "live_source_verified": True,
                  "subjects": ["econ.GN", "cs.AI", "cs.GT"], "withdrawn": False,
                  "decision": "Source-continuity exception: missing from this bounded API capture despite live official abstract and current cs.AI bulletin. Do not call it withdrawn, rejected or outside the update floor; no full method review is implied."}
    index = {
        "schema_version": 2, "metadata_only": True, "captured_at": current["captured_at"],
        "requested_window": current["requested_window"], "overlap_start_utc": floor,
        "categories": current["categories"], "baseline": relative(BASELINE), "baseline_sha256": digest(BASELINE),
        "baseline_schema_version": 1, "baseline_identity_count": len(b), "baseline_index_fields": list(INDEX_FIELDS),
        "previous_public_index_is_delta_not_complete": {"path": relative(prior_delta), "schema_version": 2,
                                                        "sha256": digest(prior_delta), "used_as_identity_pool": False},
        "retained_baseline_identity_ids": sorted(retained), "omitted_baseline_identity_ids": sorted(omitted),
        "changed_four_field_rows": four_changes, "added_four_field_rows": [row4(c[key]) for key in sorted(added)],
        "current_identity_count": len(c), "new_to_baseline_identity_count": len(added),
        "newly_captured_identity_count": len(new), "new_to_previous_capture_but_already_in_baseline": sorted(new & b.keys()),
        "changed_common_original_fields": changed_facts,
        "raw_fact_comparison": {"fields": list(FACT_FIELDS), "current_pool": relative(CURRENT / "metadata-pool.json"),
            "current_pool_sha256": digest(CURRENT / "metadata-pool.json"), "previous_pool": relative(PRIOR / "metadata-pool.json"),
            "previous_pool_sha256": digest(PRIOR / "metadata-pool.json"), "common_identity_count": len(common),
            "current_common_fields_sha256": digest({key: {f: c[key][f] for f in FACT_FIELDS} for key in sorted(common)}),
            "previous_common_fields_sha256": digest({key: {f: p[key][f] for f in FACT_FIELDS} for key in sorted(common)}),
            "all_seven_fields_present_in_public_baseline": False,
            "repository_status_excluded_from_fact_comparison": True},
        "absent_from_previous_capture": {"count": len(absent), "outside_narrower_update_floor_ids": sorted(outside),
                                          "source_continuity_exceptions": [continuity]},
        "receipts": current["receipts"], "announcement_receipts": bulletin["receipts"],
        "announcement_records_equal_to_baseline": announcements == base_announcements,
        "retained_baseline_announced_identity_ids": sorted(ann_retained),
        "omitted_baseline_announced_identity_ids": sorted(base_announcements.keys() - announcements.keys()),
        "added_announced_identities": {key: announcements[key] for key in sorted(ann_added)},
        "changed_announced_identities": ann_changed,
        "all_sources_exhaustive": False, "metadata_inventory_is_implementation_backlog": False,
        "semantics": "Reconstruct the current four-field capture by retaining only explicit Nov27 baseline IDs, applying changed rows, then adding new rows. The Nov30 schema2 index is not a complete baseline. Omissions are not withdrawals. Announcement deltas independently reconstruct current bulletin records. First publication, revision, announcement and capture remain distinct; metadata is not method-reviewed or an implementation backlog.",
    }
    reconstructed = {key: row4(b[key]) for key in retained}
    reconstructed.update({row["canonical_id"]: row for row in four_changes + index["added_four_field_rows"]})
    if reconstructed != {key: row4(row) for key, row in c.items()}:
        raise ValueError("portable metadata delta failed exact reconstruction")
    rebuilt_ann = {key: base_announcements[key] for key in ann_retained}
    rebuilt_ann.update(index["added_announced_identities"])
    rebuilt_ann.update(ann_changed)
    if rebuilt_ann != announcements:
        raise ValueError("portable announcement delta failed exact reconstruction")
    priority = build_priority()
    event_counts = {}
    for org in ("google-research", "google-deepmind", "facebookresearch"):
        event_counts[org] = {kind: load(CURRENT / f"priority/{org}-{kind}.json")["total_count"] for kind in ("created", "pushed")}
    date_counts = Counter(c[key]["published"][:10] for key in new)
    preflight = load(AUDIT / "preflight.json")
    cpu_count = len(preflight["components"])
    if cpu_count != 11 or any(row["cuda"] for row in preflight["components"].values()):
        raise ValueError("CPU-only accepted scope changed")
    watermark = load(ROOT / "docs/research-audits/nov15-review-closure/closed-watermark-proposal.json")["review_watermark"]
    if watermark != "2026-11-15":
        raise ValueError("this bounded batch does not authorize advancing the review watermark")
    coverage = {
        "schema_version": 1, "reviewed_on": "2026-12-01", "window": current["requested_window"],
        "metadata_identities": len(c), "previous_metadata_identities": len(p), "common_metadata_identities": len(common),
        "newly_captured_identities": len(new), "changed_common_metadata_identities": len(changed_facts),
        "absent_previous_metadata_identities": len(absent), "absent_outside_narrower_update_floor": len(outside),
        "source_continuity_exception_ids": sorted(exceptions), "source_continuity_exceptions": [continuity],
        "newly_captured_original_publication_dates": dict(sorted(date_counts.items())),
        "newly_captured_recent_first_publications": {date: date_counts[date] for date in ("2026-11-26", "2026-11-27", "2026-11-28", "2026-11-29", "2026-11-30")},
        "other_newly_captured_older_first_publications": sum(count for date, count in date_counts.items() if date < "2026-11-26"),
        "latest_original_publication_observed": max(row["published"] for row in c.values()),
        "latest_revision_observed": max(row["updated"] for row in c.values()),
        "first_releases_in_requested_window": sum(current["requested_window"]["start"] <= row["published"][:10] <= current["requested_window"]["end"] for row in c.values()),
        "metadata_feed_pagination_reached_overlap_boundary": min_feed_update < floor,
        "metadata_raw_pool_reports_overlap_boundary_complete": current["coverage_complete_to_overlap_boundary"],
        "metadata_identity_continuity_complete": False,
        "feed_boundary_semantics": "Nineteen pages reach before the narrower update floor; this is pagination evidence, not complete identity recall. One in-floor live identity remains an explicit continuity exception.",
        "announcement_identities": len(announcements), "previous_announcement_identities": len(old_announcements),
        "newly_captured_announcement_identities": len(ann_new), "common_announcement_identities": len(ann_common),
        "absent_previous_announcement_identities": len(old_announcements.keys() - announcements.keys()),
        "changed_common_announcement_records": sum(announcements[key] != old_announcements[key] for key in ann_common),
        "latest_announcement_observed": max(row["announced_on"] for rows in announcements.values() for row in rows),
        "metadata_capture_pages": len(current["receipts"]), "announcement_pages": len(bulletin["receipts"]),
        "all_announcement_pages_parse_complete": all(row["parse_complete"] for row in bulletin["receipts"]),
        "priority_direct_requests": priority["summary"]["root_transfer_captures"],
        "priority_direct_transport_successes": priority["summary"]["root_transport_successes"],
        "priority_direct_readable_contents": priority["summary"]["root_readable_content_captures"],
        "google_agent_separate_direct_requests": priority["summary"]["google_agent_separate_transfer_captures"],
        "priority_narrow_repository_events": event_counts,
        "google_monorepo_commits_since_nov30": len(load(CURRENT / "priority/google-monorepo-commits.json")),
        "selected_method_reviews": 17, "cpu_components": cpu_count, "review_only_papers": 17 - cpu_count,
        "full_experiments_high_cost": 17, "accepted_cuda_paths": 0, "cuda_runs": 0,
        "selected_scope_basis": "Explicit approved17-paper finite scope;11CPU paths independently counted in preflight. These numbers do not describe3541metadata records,2983new captures or all institution output.",
        "separate_public_outcome_replay": preflight.get("separate_public_outcome_replay"),
        "all_metadata_method_reviewed": False, "all_sources_exhaustive": False,
        "watermark_advanced": False, "review_watermark_unchanged": watermark,
        "limits": ["An API/bulletin capture is not a completed semantic-method review or implementation backlog.",
                   "Nov30's public schema2 index is a partial delta; the complete portable baseline remains Nov27 schema1.",
                   "The narrower floor accounts for1060prior omissions;2611.35740 is separately live, not withdrawn or floor-excluded.",
                   "Thirteen root transports include one unavailable Meta page; five readable HTML listings are not all-publication coverage.",
                   "The Google-agent10captures are separate observations of overlapping URLs, not10additional distinct sources or papers.",
                   "Full17-paper campaigns are terminal high-cost/not-reproduced.11CPU diagnostic kernels and supplemental fixed-outcome replay are not full capability comparisons."],
    }
    return {AUDIT / "metadata-index.json": index, AUDIT / "source-coverage.json": coverage,
            AUDIT / "priority-source-captures.json": priority}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify exact deterministic generated content without writing")
    args = parser.parse_args()
    outputs = build()
    for path, value in outputs.items():
        text = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.check:
            if not path.exists() or path.read_text() != text:
                raise SystemExit("stale capture index: " + relative(path))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    coverage = outputs[AUDIT / "source-coverage.json"]
    print(json.dumps({"status": "checked" if args.check else "written", "metadata": coverage["metadata_identities"],
                      "new_captures": coverage["newly_captured_identities"], "changed": coverage["changed_common_metadata_identities"],
                      "announcements": coverage["announcement_identities"], "continuity_exceptions": coverage["source_continuity_exception_ids"],
                      "priority_transport": coverage["priority_direct_transport_successes"], "priority_readable": coverage["priority_direct_readable_contents"]}))


if __name__ == "__main__":
    main()
