"""Close only the eight accepted reviews, not the captured bulletin population."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from PIL import Image

from index_dec02_captures import build as build_capture_index
from oct18_frozen_sources import verify_sources
from run_dec02_latest_components import AUDIT, BATCH, ROOT, config, load, source_hashes, validate_raw

DATE = "2026-12-02"
GROUPS = ("google", "meta", "post")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def figure_asset(page):
    return page.parent / "assets/paper-figure-01.png"


def proposals():
    rows = []
    for group in GROUPS:
        values = load(AUDIT / f"paper-proposals-{group}.json")["papers"]
        rows.extend(values.values() if isinstance(values, dict) else values)
    expected = set(load(AUDIT / "intake-scope.json")["accepted_papers"])
    identities = [r["domain"] + ":" + r["key"] for r in rows]
    if len(rows) != len(expected) or set(identities) != expected:
        raise ValueError("fixed accepted scope differs")
    return rows


def prepare():
    for row in proposals():
        path = ROOT / f"src/auto_research/paper_specs/catalog/{row['domain']}/{row['key']}.json"
        if path.exists() and load(path) != row:
            raise ValueError("refusing catalog overwrite")
        dump(path, row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    if args.prepare:
        prepare()
        print("Prepared eight selected specs, not execution evidence.")
        return
    frozen = load(AUDIT / "frozen-sources.json")
    if frozen["source_sha256"] != source_hashes():
        raise ValueError("executed source drift")
    verify_sources(ROOT, frozen["commit"], frozen["source_sha256"], frozen["proof"])
    validate_raw(load(AUDIT / "raw-cpu.json"), frozen)
    figures, papers = load(ROOT / "docs/paper-figures-manifest.json"), []
    scope = load(AUDIT / "intake-scope.json")
    for row in proposals():
        identity = row["domain"] + ":" + row["key"]
        arxiv = re.search(r"\d{4}\.\d{4,5}", row["paper_url"])
        stable_id = arxiv.group() if arxiv else row["key"]
        if row["full_experiment_status"] != "not_reproduced_high_cost" or row["full_experiment_review_done"] is not True:
            raise ValueError("terminal full-campaign cost scope changed")
        if "不复现（审查 DONE）" not in row.get("deferral_reason", ""):
            raise ValueError("explicit terminal full-campaign reason required")
        if any(row.get(k) is not False for k in ("requires_gpu_validation", "promotion_eligible", "evolve_integrated", "automatic_retry", "automatic_implementation_queue")):
            raise ValueError("GPU/promotion/retry scope changed")
        page = ROOT / "docs" / row["detail_path"]
        if f"<!-- source-sha256: {digest(page)} -->" not in page.with_name("README-en.md").read_text():
            raise ValueError("stale English: " + identity)
        asset = figure_asset(page)
        provenance = load(asset.with_name("provenance.json"))
        if "figures" in provenance:
            provenance = next(r for r in provenance["figures"] if r.get("file") == asset.name)
        if digest(asset) not in {provenance.get(k) for k in ("asset_sha256", "image_sha256", "sha256", "output_sha256")}:
            raise ValueError("figure changed")
        width, height = Image.open(asset).size
        figure = {"page": page.relative_to(ROOT).as_posix(), "paper_url": row["paper_url"], "arxiv_id": arxiv.group() if arxiv else None,
            "figure": provenance.get("figure", "Original method figure"), "original_caption": provenance.get("caption", ""),
            "source_url": provenance.get("source_url", row["reviewed_version_url"]), "extraction": "original_source_reviewed",
            "asset": asset.relative_to(ROOT).as_posix(), "width": width, "height": height, "score": 0, "error": "", "asset_sha256": digest(asset)}
        figures = [old for old in figures if old["page"] != figure["page"]] + [figure]
        component = row["key"] in config()["components"]
        if component:
            item = config()["components"][row["key"]]
            if item["domain"] != row["domain"] or row["evaluation_tier"] != item["evaluation_tier"]:
                raise ValueError("component spec differs")
        elif identity not in scope["review_only_papers"] or row.get("local_operator") is not None:
            raise ValueError("unexecuted implementation claim")
        papers.append(row | {"id": stable_id, "doc": row["detail_path"], "status": "implemented" if component else "deferred",
            "reason": row.get("deferral_reason", row["summary"]), "component_implemented": component, "full_capability_reproduced": False,
            "resolution": "bounded_cpu_component_accepted" if component else row["full_experiment_status"],
            "review_scope": "selected_primary_method_and_cost_review"})
    for path, value in build_capture_index().items():
        if load(path) != value:
            raise ValueError("stale source index")
    scope |= {"selected_scope_complete": True, "delivery_status": "fixed_scope_complete", "source_commit": frozen["commit"], "papers": papers,
        "counts": {"papers": len(papers), "cpu_components": len(config()["components"]),
            "cpu_l1_components": sum(r["evaluation_tier"] == "l1_mechanism" for r in config()["components"].values()),
            "cpu_l0_interfaces": sum(r["evaluation_tier"] == "l0_interface" for r in config()["components"].values()),
            "review_only": len(scope["review_only_papers"]), "cuda_components": 0,
            "bilingual_questions": 4 * len(papers), "same_topic_deep_updates": len(papers),
            "full_capability_reproductions": 0,
            "new_first_publications_today": sum(r["published"] == DATE for r in papers)}}
    dump(AUDIT / "task-scope.json", scope)
    dump(ROOT / "docs/paper-figures-manifest.json", figures)
    ledger = load(ROOT / "docs/paper-discovery-ledger.json")
    ledger["batches"] = [r for r in ledger["batches"] if r.get("batch") != BATCH] + [{k: v for k, v in scope.items() if k != "papers"} | {"candidates": papers}]
    dump(ROOT / "docs/paper-discovery-ledger.json", ledger)
    print(json.dumps(scope["counts"]))


if __name__ == "__main__":
    main()
