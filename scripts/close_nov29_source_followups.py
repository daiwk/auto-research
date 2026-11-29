"""Close two Google historical method backfills and one code-release correction."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from PIL import Image

from oct18_frozen_sources import verify_sources
from run_nov29_latest_components import AUDIT, BATCH, ROOT, load, source_hashes, validate_raw

DATE = "2026-11-29"
CACHE = ROOT / ".cache/nov29-latest"
GROUPS = ("apex", "foundation")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def proposals():
    rows = []
    for group in GROUPS:
        value = load(AUDIT / f"paper-proposals-{group}.json")["papers"]
        rows.extend(value.values() if isinstance(value, dict) else value)
    expected = set(load(AUDIT / "intake-scope.json")["accepted_papers"])
    if len(rows) != 2 or {r["domain"] + ":" + r["key"] for r in rows} != expected:
        raise ValueError("accepted method scope changed")
    return rows


def prepare():
    for row in proposals():
        path = ROOT / f"src/auto_research/paper_specs/catalog/{row['domain']}/{row['key']}.json"
        if path.exists() and load(path) != row:
            raise ValueError("refusing new-spec overwrite")
        dump(path, row)
    correction = load(AUDIT / "quantum-source-correction.json")
    if correction["paper"] != "agent-research:verified-quantum-wiki":
        raise ValueError("wrong correction identity")
    updates = correction["catalog_updates"]
    allowed = {"code", "code_status", "upstream_commit", "upstream_source_scope", "code_release_note",
               "reviewed_on", "cost_assessment", "deferral_reason", "fidelity_note", "source_release",
               "upstream_repository", "upstream_branches", "source_reviewed_on"}
    if set(updates) - allowed:
        raise ValueError("correction attempts non-factual runtime change: " + repr(set(updates) - allowed))
    path = ROOT / "src/auto_research/paper_specs/catalog/agent-research/verified-quantum-wiki.json"
    dump(path, load(path) | updates)
    print("Installed two CPU-only specs and source-fact correction; no execution claim.")


def coverage():
    api = load(CACHE / "metadata-pool.json")
    announcement = load(CACHE / "announcement-pool.json")
    old_pool = ROOT / ".cache/nov28-latest/metadata-pool.json"
    old = {r["canonical_id"]: r for r in load(old_pool)["papers"]}
    fields = ("title", "abstract", "authors", "published", "updated", "arxiv_id", "url")
    added = [r["canonical_id"] for r in api["papers"] if r["canonical_id"] not in old]
    changed = [r["canonical_id"] for r in api["papers"] if r["canonical_id"] in old and any(r.get(k) != old[r["canonical_id"]].get(k) for k in fields)]
    baseline_path = ROOT / "docs/research-audits/nov27-latest/metadata-index.json"
    baseline = load(baseline_path)
    if added or changed or announcement["identities"] != baseline["announced_identities"]:
        raise ValueError("unchanged capture scope changed; review the new delta before closing")
    def facts(rows):
        values = [{"canonical_id": r["canonical_id"], **{k: r.get(k) for k in fields}} for r in sorted(rows, key=lambda r: r["canonical_id"])]
        return hashlib.sha256(json.dumps(values, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    current_facts, old_facts = facts(api["papers"]), facts([old[r["canonical_id"]] for r in api["papers"]])
    if current_facts != old_facts:
        raise ValueError("paper-fact comparison changed")
    old_index = {r["canonical_id"]: r for r in baseline["identities"]}
    index_fields = ["canonical_id", "title", "published", "updated"]
    if any(r.get(k) != old_index[r["canonical_id"]].get(k) for r in api["papers"] for k in index_fields):
        raise ValueError("public index inheritance changed")
    status_delta = [{"canonical_id": r["canonical_id"], "previous": old_index[r["canonical_id"]].get("repository_status"), "current": r.get("repository_status")}
                    for r in api["papers"] if r.get("repository_status") != old_index[r["canonical_id"]].get("repository_status")]
    dump(AUDIT / "metadata-index.json", {"schema_version": 2, "metadata_only": True,
        "captured_at": api["captured_at"], "requested_window": api["requested_window"],
        "identity_ids": sorted(r["canonical_id"] for r in api["papers"]),
        "baseline": baseline_path.relative_to(ROOT).as_posix(), "baseline_sha256": digest(baseline_path),
        "baseline_index_fields": index_fields, "historical_baseline_extra_fields": ["repository_status"],
        "derived_repository_status_delta": status_delta, "added_identity_ids": added,
        "changed_original_fact_identity_ids": changed, "added_announcement_identity_ids": [],
        "announcement_records_equal_to_baseline": True,
        "raw_paper_fact_comparison": {"fields": fields, "current_pool": (CACHE / "metadata-pool.json").relative_to(ROOT).as_posix(),
            "current_pool_sha256": digest(CACHE / "metadata-pool.json"), "previous_pool": old_pool.relative_to(ROOT).as_posix(),
            "previous_pool_sha256": digest(old_pool), "current_common_fields_sha256": current_facts,
            "previous_common_fields_sha256": old_facts, "raw_captures_retained_privately": True,
            "all_seven_fields_present_in_public_baseline": False},
        "receipts": api["receipts"], "announcement_receipts": announcement["receipts"],
        "continuation": "Compact delta: inherit only four listed index facts and identical announcement records. Historical repository status has explicit derived deltas. Public baseline lacks abstract/authors/arxiv_id/url; their equality is bound separately to private raw pools and canonical UTF8 JSON seven-field fingerprints. Not a full new index or implementation backlog."})
    priority = load(CACHE / "priority/receipts.json")
    for receipt in priority["receipts"]:
        if receipt["status"] == "captured" and digest(ROOT / receipt["capture"]) != receipt["sha256"]:
            raise ValueError("primary capture differs")
    dump(AUDIT / "priority-source-captures.json", priority)
    values = {"schema_version": 1, "reviewed_on": DATE, "window": api["requested_window"],
        "metadata_identities": len(api["papers"]), "announcement_identities": len(announcement["identities"]),
        "new_metadata_identities_relative_to_nov28": added, "changed_paper_fact_identities": changed,
        "compared_original_fields": fields, "announcement_records_equal_to_nov28": announcement["identities"] == load(ROOT / ".cache/nov28-latest/announcement-pool.json")["identities"],
        "latest_original_publication_observed": max(r["published"] for r in api["papers"]),
        "latest_revision_observed": max(r["updated"] for r in api["papers"]),
        "first_releases_in_requested_window": sum(api["requested_window"]["start"] <= r["published"][:10] <= api["requested_window"]["end"] for r in api["papers"]),
        "announcement_dates_observed": sorted({r.get("announced_on") for r in announcement["receipts"] if r.get("announced_on")}),
        "metadata_coverage_complete_to_overlap_boundary": api["coverage_complete_to_overlap_boundary"],
        "priority_direct_requests": len(priority["receipts"]), "priority_direct_successes": sum(r["status"] == "captured" for r in priority["receipts"]),
        "priority_direct_exceptions": sum(r["status"] != "captured" for r in priority["receipts"]),
        "all_sources_exhaustive": False, "watermark_advanced": False, "review_watermark_unchanged": "2026-11-15",
        "limits": ["Finite official-source/history follow-up, not today's release count or exhaustive Google/Meta census.",
            "APEX had a prior date-only identity review; this is method/catalog backfill, not first identity discovery or a changed arXiv paper.",
            "HFE's November24 official blog/report supplies day precision only; no fabricated UTC timestamp/arXiv ID.",
            "Verified Quantum source was published earlier; source-state correction does not reopen its costly discovery campaign.",
            "Direct directory failures and web-visible bounded listings are reported separately, not treated as full directory completion."]}
    dump(AUDIT / "source-coverage.json", values)
    return values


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
    figures = load(ROOT / "docs/paper-figures-manifest.json")
    rows = []
    for row in proposals():
        if row["requires_gpu_validation"] or row["evaluation_tier"] != "l1_mechanism" or row["full_experiment_status"] != "not_reproduced_high_cost" or row["full_experiment_review_done"] is not True:
            raise ValueError("cost/tier/device scope differs")
        page = ROOT / "docs" / row["detail_path"]
        if f"<!-- source-sha256: {digest(page)} -->" not in page.with_name("README-en.md").read_text():
            raise ValueError("stale English")
        asset = page.parent / "assets/paper-figure-01.png"
        provenance = load(asset.with_name("provenance.json"))
        if "figures" in provenance:
            provenance = next(r for r in provenance["figures"] if r["file"] == asset.name)
        if digest(asset) not in {provenance.get("asset_sha256"), provenance.get("image_sha256"), provenance.get("sha256")}:
            raise ValueError("figure differs")
        width, height = Image.open(asset).size
        match = re.search(r"\d{4}\.\d{4,5}", row["paper_url"])
        figure = {"page": page.relative_to(ROOT).as_posix(), "paper_url": row["paper_url"],
            "arxiv_id": match.group() if match else None, "figure": provenance.get("figure", "Original figure"),
            "original_caption": provenance.get("caption", ""), "source_url": provenance.get("source_url", row["paper_url"]),
            "extraction": "original_source_reviewed", "asset": asset.relative_to(ROOT).as_posix(),
            "width": width, "height": height, "score": 0, "error": "", "asset_sha256": digest(asset)}
        figures = [x for x in figures if x["page"] != figure["page"]] + [figure]
        # Non-arXiv reports use the documented local key, not an invented paper ID.
        rows.append(row | {"id": match.group() if match else row["key"], "status": "implemented",
            "resolution": "bounded_component_accepted", "reason": row["summary"], "component_implemented": True,
            "full_capability_reproduced": False, "doc": row["detail_path"], "review_scope": "selected_primary_method_and_cost_review"})
    correction = load(ROOT / "src/auto_research/paper_specs/catalog/agent-research/verified-quantum-wiki.json")
    page = ROOT / "docs" / correction["detail_path"]
    if f"<!-- source-sha256: {digest(page)} -->" not in page.with_name("README-en.md").read_text():
        raise ValueError("stale corrected translation")
    rows.append(correction | {"id": "2611.09822", "status": "implemented", "resolution": "source_state_corrected",
        "reason": "Earlier released official main/discoveries source now verified; existing L1 implementation/evidence unchanged, full experiment remains high-cost not reproduced.",
        "doc": correction["detail_path"], "component_implemented": True, "full_capability_reproduced": False,
        "implementation_changed": False, "review_scope": "source_release_fact_correction"})
    scope = load(AUDIT / "intake-scope.json") | {"selected_scope_complete": True, "delivery_status": "fixed_scope_complete",
        "source_commit": frozen["commit"], "papers": rows,
        "counts": {"newly_cataloged_historical_papers": 2, "new_cpu_l1_components": 2, "existing_source_corrections": 1,
            "new_bilingual_questions": 8, "same_topic_deep_dive_updates": 3, "cuda_components": 0,
            "full_capability_reproductions": 0, "new_first_publications_today": 0}}
    dump(AUDIT / "task-scope.json", scope)
    dump(ROOT / "docs/paper-figures-manifest.json", figures)
    ledger = load(ROOT / "docs/paper-discovery-ledger.json")
    ledger["batches"] = [b for b in ledger["batches"] if b.get("batch") != BATCH] + [{k: v for k, v in scope.items() if k != "papers"} | {"candidates": rows}]
    dump(ROOT / "docs/paper-discovery-ledger.json", ledger)
    print(json.dumps({"scope": scope["counts"], "source": coverage()["metadata_identities"]}))


if __name__ == "__main__":
    main()
