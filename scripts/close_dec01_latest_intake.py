"""Close the fixed selected intake, not all captured metadata identities."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from PIL import Image

from oct18_frozen_sources import verify_sources
from index_dec01_captures import build as build_capture_index
from run_dec01_latest_components import AUDIT, BATCH, ROOT, config, load, source_hashes, validate_raw

DATE = "2026-12-01"
CACHE = ROOT / ".cache/dec01-latest"
GROUPS = ("root", "google", "meta", "post")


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
    supplemental = load(AUDIT / "selected-source-identities.json")["identities"]
    absent = set(load(AUDIT / "intake-scope.json")["accepted_arxiv_ids"]) - set(captures)
    if absent != {"2607.14228"} or {r["canonical_id"] for r in supplemental} != absent:
        raise ValueError("unexpected source-only historical identity scope")
    for source in supplemental:
        if digest(ROOT / source["capture"]) != source["capture_sha256"]:
            raise ValueError("historical submission-history source changed")
        captures[source["canonical_id"]] = source
    figures, papers = load(ROOT / "docs/paper-figures-manifest.json"), []
    scope = load(AUDIT / "intake-scope.json")
    for row in proposals():
        identity = re.search(r"\d{4}\.\d{4,5}", row["paper_url"]).group()
        if row["published_at"] != captures[identity]["published"]:
            raise ValueError("source publication date differs: " + identity)
        expected_status = "not_reproduced_high_cost"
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
        if digest(asset) not in {provenance.get("asset_sha256"), provenance.get("image_sha256"), provenance.get("sha256"), provenance.get("output_sha256")}:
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
    for path, value in build_capture_index().items():
        if load(path) != value:
            raise ValueError("capture index stale: " + path.name)
    coverage = load(AUDIT / "source-coverage.json")
    scope = load(AUDIT / "intake-scope.json") | {"selected_scope_complete": True, "delivery_status": "fixed_scope_complete",
        "accepted_papers": [r["domain"] + ":" + r["key"] for r in papers], "source_commit": frozen["commit"], "papers": papers,
        "counts": {"papers": len(papers), "cpu_l1_components": len(config()["components"]),
            "review_only": len(papers) - len(config()["components"]),
            "review_only_high_cost": sum(not r["component_implemented"] and r["full_experiment_status"] == "not_reproduced_high_cost" for r in papers),
            "review_only_private_assets": sum(r["full_experiment_status"] == "not_reproduced_private_assets" for r in papers),
            "cuda_components": 0,
            "bilingual_questions": 4 * len(papers), "same_topic_deep_updates": len(papers) + len(scope["documentation_corrections"]),
            "full_capability_reproductions": 0, "new_first_publications_today": sum(r["published"] == DATE for r in papers),
            "selected_first_publications_in_requested_window": sum(coverage["window"]["start"] <= r["published"] <= coverage["window"]["end"] for r in papers),
            "supplemental_public_outcome_replays": 1}}
    dump(AUDIT / "task-scope.json", scope)
    dump(ROOT / "docs/paper-figures-manifest.json", figures)
    ledger = load(ROOT / "docs/paper-discovery-ledger.json")
    ledger["batches"] = [r for r in ledger["batches"] if r.get("batch") != BATCH] + [{k: v for k, v in scope.items() if k != "papers"} | {"candidates": papers}]
    dump(ROOT / "docs/paper-discovery-ledger.json", ledger)
    print(json.dumps(scope["counts"]))


if __name__ == "__main__":
    main()
