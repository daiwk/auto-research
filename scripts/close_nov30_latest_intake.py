"""Close the fixed selected intake, not all captured metadata identities."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from PIL import Image

from oct18_frozen_sources import verify_sources
from prepare_nov18_priority_sources import parsed_capture_fields
from run_nov30_latest_components import AUDIT, BATCH, ROOT, config, load, source_hashes, validate_raw

DATE = "2026-11-30"
CACHE = ROOT / ".cache/nov30-latest"
GROUPS = ("root", "google", "meta", "post")
FACTS = ("title", "abstract", "authors", "published", "updated", "arxiv_id", "url")
INDEX_FIELDS = ("canonical_id", "title", "published", "updated")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def proposals():
    rows = []
    for group in GROUPS:
        values = load(AUDIT / f"paper-proposals-{group}.json")["papers"]
        rows.extend(values.values() if isinstance(values, dict) else values)
    expected = set(load(AUDIT / "intake-scope.json")["accepted_arxiv_ids"])
    ids = [re.search(r"\d{4}\.\d{4,5}", row["paper_url"]).group() for row in rows]
    if len(rows) != len(expected) or len(set(ids)) != len(expected) or set(ids) != expected:
        raise ValueError("fixed accepted identity scope differs")
    return rows


def prepare():
    for row in proposals():
        path = ROOT / f"src/auto_research/paper_specs/catalog/{row['domain']}/{row['key']}.json"
        if path.exists() and load(path) != row:
            raise ValueError("refusing catalog overwrite: " + row["key"])
        dump(path, row)
    print("Prepared fixed-scope specs; this is not execution evidence.")


def capture_index():
    current_path, prior_path = CACHE / "metadata-pool.json", ROOT / ".cache/nov29-latest/metadata-pool.json"
    current, prior = load(current_path), load(prior_path)
    now, old = ({r["canonical_id"]: r for r in obj["papers"]} for obj in (current, prior))
    if not set(old) <= set(now):
        raise ValueError("capture no longer covers the previous overlap identity set")
    new = sorted(set(now) - set(old))
    changed = {key: [field for field in FACTS if now[key].get(field) != old[key].get(field)]
               for key in sorted(old) if any(now[key].get(field) != old[key].get(field) for field in FACTS)}
    baseline_path = ROOT / "docs/research-audits/nov27-latest/metadata-index.json"
    baseline = {r["canonical_id"]: r for r in load(baseline_path)["identities"]}
    if not set(old) <= set(baseline):
        raise ValueError("previous capture is not contained in portable baseline")
    project = lambda row: {key: row[key] for key in INDEX_FIELDS}
    retained = sorted(set(now) & set(baseline))
    added = [project(now[key]) for key in sorted(set(now) - set(baseline))]
    updates = [project(now[key]) for key in retained
               if any(now[key].get(field) != baseline[key].get(field) for field in INDEX_FIELDS)]
    def fingerprint(rows):
        data = [{"canonical_id": key, **{field: rows[key].get(field) for field in FACTS}} for key in sorted(old)]
        return hashlib.sha256(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    announcement = load(CACHE / "announcement-pool.json")
    previous_announcement = load(ROOT / ".cache/nov29-latest/announcement-pool.json")
    if announcement["identities"] != previous_announcement["identities"]:
        raise ValueError("new announcement events need separate review before this closure")
    index = {"schema_version": 2, "metadata_only": True, "captured_at": current["captured_at"],
        "requested_window": current["requested_window"], "overlap_start_utc": current["overlap_start_utc"],
        "baseline": baseline_path.relative_to(ROOT).as_posix(), "baseline_sha256": digest(baseline_path),
        "baseline_index_fields": INDEX_FIELDS, "added_four_field_rows": added, "changed_four_field_rows": updates,
        "retained_baseline_identity_ids": retained,
        "omitted_baseline_identity_ids": sorted(set(baseline) - set(now)),
        "current_identity_count": len(now), "newly_captured_identity_count": len(new),
        "new_to_baseline_identity_count": len(added),
        "new_to_previous_capture_but_already_in_baseline": sorted((set(now) - set(old)) & set(baseline)),
        "changed_common_original_fields": changed,
        "raw_fact_comparison": {"fields": FACTS, "current_pool": current_path.relative_to(ROOT).as_posix(),
            "current_pool_sha256": digest(current_path), "previous_pool": prior_path.relative_to(ROOT).as_posix(),
            "previous_pool_sha256": digest(prior_path), "current_common_fields_sha256": fingerprint(now),
            "previous_common_fields_sha256": fingerprint(old), "all_seven_fields_present_in_public_baseline": False},
        "announcement_records_equal_to_baseline": announcement["identities"] == load(baseline_path)["announced_identities"],
        "receipts": current["receipts"], "announcement_receipts": announcement["receipts"],
        "semantics": "Portable four-field index: first retain the explicit baseline identity subset, then apply changed rows and add new-to-baseline rows. Omitted Nov27 rows are outside this narrower overlap capture, not removed papers. Newly captured versus Nov29 (696) differs from new-to-Nov27-baseline (681). Abstract/authors/version/URL comparisons separately bind raw pools. Neither captured identities nor unselected metadata are a reviewed-method inventory or implementation backlog."}
    restored = {key: project(baseline[key]) for key in retained}
    restored.update({r["canonical_id"]: r for r in updates + added})
    if restored != {key: project(row) for key, row in now.items()}:
        raise ValueError("portable four-field reconstruction differs from current capture")
    dump(AUDIT / "metadata-index.json", index)
    primary = load(CACHE / "priority/receipts.json")
    for row in primary["receipts"]:
        if row["status"] != "captured":
            continue
        path = ROOT / row["capture"]
        if digest(path) != row["sha256"]:
            raise ValueError("public source capture changed")
        if path.suffix == ".html":
            decoded = parsed_capture_fields(path.read_bytes())
            row["parsed_transport_html"] = decoded["parse_complete"]
            raw = path.read_bytes().lower()
            row["unavailable_content_marker"] = any(term in raw for term in (b"sorry, this content", b"content isn't available", b"temporarily unavailable"))
            row["readable_listing_established"] = decoded["parse_complete"] and not row["unavailable_content_marker"]
    dump(AUDIT / "priority-source-captures.json", primary)
    by_date = {}
    for key in new:
        date = now[key]["published"][:10]
        by_date[date] = by_date.get(date, 0) + 1
    coverage = {"schema_version": 1, "reviewed_on": DATE, "window": current["requested_window"],
        "metadata_identities": len(now), "announcement_identities": len(announcement["identities"]),
        "newly_captured_identities": len(new), "newly_captured_original_publication_dates": by_date,
        "newly_captured_nov26_first_publications": by_date.get("2026-11-26", 0),
        "other_newly_captured_older_first_publications": len(new) - by_date.get("2026-11-26", 0),
        "changed_common_metadata_identities": len(changed), "latest_original_publication_observed": max(r["published"] for r in now.values()),
        "latest_revision_observed": max(r["updated"] for r in now.values()),
        "first_releases_in_requested_window": sum(current["requested_window"]["start"] <= r["published"][:10] <= current["requested_window"]["end"] for r in now.values()),
        "metadata_coverage_complete_to_overlap_boundary": current["coverage_complete_to_overlap_boundary"],
        "announcement_records_equal_to_nov29": True,
        "priority_direct_requests": len(primary["receipts"]), "priority_direct_transport_successes": sum(r["status"] == "captured" for r in primary["receipts"]),
        "priority_narrow_repository_events": {org: {event: load(CACHE / f"priority/{org}-{event}.json")["total_count"] for event in ("created", "pushed")}
            for org in ("google-research", "google-deepmind", "facebookresearch")},
        "google_monorepo_commits_since_nov29": len(load(CACHE / "priority/google-monorepo-commits.json")),
        "selected_method_reviews": len(proposals()), "cpu_components": len(config()["components"]),
        "review_only_papers": len(load(AUDIT / "intake-scope.json")["review_only_arxiv_ids"]),
        "full_experiments_high_cost": sum(r["full_experiment_status"] == "not_reproduced_high_cost" for r in proposals()),
        "full_experiments_private_assets_unavailable": sum(r["full_experiment_status"] == "not_reproduced_private_assets" for r in proposals()),
        "all_metadata_method_reviewed": False, "all_sources_exhaustive": False, "watermark_advanced": False,
        "review_watermark_unchanged": "2026-11-15",
        "limits": ["Finite high-value selection, not closure of all696 newly captured identities or all313 November26 first publications.",
            "Latest bulletin remains November26; metadata can arrive before a corresponding bulletin. Do not infer no papers from an unchanged bulletin.",
            "Captured November30 is not published November30. Seventeen existing identities changed metadata; these are not seventeen new papers.",
            "13 transport captures do not imply all page content/readme/methods were reviewed. Meta wide32 query/eight README followups differ from root narrow4; no false exact equivalence.",
            "Unavailable pages and source-only coming-soon frameworks are not no-paper evidence or high-cost full-method DONE."]}
    dump(AUDIT / "source-coverage.json", coverage)
    return coverage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    if args.prepare:
        prepare()
        return
    frozen = load(AUDIT / "frozen-sources.json")
    if frozen["source_sha256"] != source_hashes():
        raise ValueError("executed source drift")
    verify_sources(ROOT, frozen["commit"], frozen["source_sha256"], frozen["proof"])
    validate_raw(load(AUDIT / "raw-cpu.json"), frozen)
    captures = {r["canonical_id"]: r for r in load(CACHE / "metadata-pool.json")["papers"]}
    figures, papers = load(ROOT / "docs/paper-figures-manifest.json"), []
    for row in proposals():
        identity = re.search(r"\d{4}\.\d{4,5}", row["paper_url"]).group()
        if row["published_at"] != captures[identity]["published"]:
            raise ValueError("source publication date differs: " + identity)
        expected_status = "not_reproduced_private_assets" if identity == "2511.21095" else "not_reproduced_high_cost"
        if row["full_experiment_status"] != expected_status or row["full_experiment_review_done"] is not True:
            raise ValueError("cost scope changed")
        if any(row.get(k) is not False for k in ("requires_gpu_validation", "promotion_eligible", "evolve_integrated", "automatic_retry", "automatic_implementation_queue")):
            raise ValueError("GPU/promotion/retry scope changed")
        page = ROOT / "docs" / row["detail_path"]
        if f"<!-- source-sha256: {digest(page)} -->" not in page.with_name("README-en.md").read_text():
            raise ValueError("stale English: " + row["key"])
        asset = page.parent / "assets/paper-figure-01.png"
        provenance = load(asset.with_name("provenance.json"))
        if "figures" in provenance:
            provenance = next(r for r in provenance["figures"] if r.get("file") == asset.name)
        if digest(asset) not in {provenance.get("asset_sha256"), provenance.get("image_sha256"), provenance.get("sha256")}:
            raise ValueError("figure changed: " + row["key"])
        width, height = Image.open(asset).size
        figure = {"page": page.relative_to(ROOT).as_posix(), "paper_url": row["paper_url"], "arxiv_id": identity,
            "figure": provenance.get("figure", "Original method figure"), "original_caption": provenance.get("caption", ""),
            "source_url": provenance.get("source_url", row["reviewed_version_url"]), "extraction": "original_source_reviewed",
            "asset": asset.relative_to(ROOT).as_posix(), "width": width, "height": height, "score": 0, "error": "", "asset_sha256": digest(asset)}
        figures = [old for old in figures if old["page"] != figure["page"]] + [figure]
        component = row["key"] in config()["components"]
        if component:
            item = config()["components"][row["key"]]
            if item["domain"] != row["domain"] or row["evaluation_tier"] != "l1_mechanism":
                raise ValueError("component spec differs")
        elif identity not in load(AUDIT / "intake-scope.json")["review_only_arxiv_ids"] or row.get("local_operator") is not None:
            raise ValueError("unexecuted implementation claim")
        papers.append(row | {"id": identity, "doc": row["detail_path"], "status": "implemented" if component else "deferred",
            "reason": row.get("deferral_reason", row["summary"]), "component_implemented": component, "full_capability_reproduced": False,
            "resolution": "bounded_cpu_component_accepted" if component else row["full_experiment_status"],
            "review_scope": "selected_primary_method_and_cost_review"})
    coverage = capture_index()
    scope = load(AUDIT / "intake-scope.json") | {"selected_scope_complete": True, "delivery_status": "fixed_scope_complete",
        "accepted_papers": [r["domain"] + ":" + r["key"] for r in papers], "source_commit": frozen["commit"], "papers": papers,
        "counts": {"papers": len(papers), "cpu_l1_components": len(config()["components"]),
            "review_only": len(papers) - len(config()["components"]),
            "review_only_high_cost": sum(not r["component_implemented"] and r["full_experiment_status"] == "not_reproduced_high_cost" for r in papers),
            "review_only_private_assets": sum(r["full_experiment_status"] == "not_reproduced_private_assets" for r in papers),
            "cuda_components": 0,
            "bilingual_questions": 4 * len(papers), "same_topic_deep_updates": len(papers),
            "full_capability_reproductions": 0, "new_first_publications_today": coverage["first_releases_in_requested_window"]}}
    dump(AUDIT / "task-scope.json", scope)
    dump(ROOT / "docs/paper-figures-manifest.json", figures)
    ledger = load(ROOT / "docs/paper-discovery-ledger.json")
    ledger["batches"] = [r for r in ledger["batches"] if r.get("batch") != BATCH] + [{k: v for k, v in scope.items() if k != "papers"} | {"candidates": papers}]
    dump(ROOT / "docs/paper-discovery-ledger.json", ledger)
    print(json.dumps(scope["counts"]))


if __name__ == "__main__":
    main()
