"""Admit seed results only when the CPU execution source still matches its proof."""
from __future__ import annotations

import argparse
import hashlib
import json

import curate_nov18_latest_evidence as base
from oct18_frozen_sources import verify_sources
from run_dec18_review_supplement import AUDIT, ROOT, config, load, source_hashes, validate_raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    base.AUDIT = AUDIT
    frozen = load(AUDIT / "frozen-sources.json")
    if frozen["source_sha256"] != source_hashes():
        raise ValueError("executed source drift")
    verify_sources(ROOT, frozen["commit"], frozen["source_sha256"], frozen["proof"])
    raw = load(AUDIT / "raw-cpu.json")
    validate_raw(raw, frozen)
    for key, item in config()["components"].items():
        spec = load(ROOT / f"src/auto_research/paper_specs/catalog/{item['domain']}/{key}.json")
        if item["cuda"] or spec["requires_gpu_validation"] or spec["evaluation_tier"] != item["evaluation_tier"]:
            raise ValueError("CPU tier scope changed")
        payload = base.metric(key, item, spec, raw, frozen)
        payload["dataset"]["id"] = f"synthetic:dec18-review-closure-supplement-{key}-component-v1"
        payload["provenance"]["dataset_fingerprint"] = "sha256:" + hashlib.sha256(
            json.dumps(payload["dataset"], sort_keys=True).encode()
        ).hexdigest()
        base.put(ROOT / payload["provenance"]["artifact_path"], payload, args.check)


if __name__ == "__main__":
    main()
