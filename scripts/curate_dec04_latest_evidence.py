"""Admit frozen CPU diagnostics, distinguishing real scored-panel reanalysis."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json

from oct18_frozen_sources import verify_sources
from run_dec04_latest_components import AUDIT, ROOT, config, load, source_hashes, validate_raw

_spec = importlib.util.spec_from_file_location("_dec04_metric_base", ROOT / "scripts/curate_nov18_latest_evidence.py")
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)
_base.AUDIT = AUDIT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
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
        payload = _base.metric(key, item, spec, raw, frozen)
        payload["dataset"]["id"] = f"synthetic:dec04-{key}-component-v1"
        if key == "crossirt":
            files = {p: h for p, h in frozen["source_sha256"].items() if p.endswith(".csv")}
            payload["dataset"] = {
                "id": "CrossIRT:author-frozen-48x7-Final-to-Final-panel",
                "kind": "public_scored_artifact_reanalysis",
                "revision": "c0bc16ca1c056a29c2b7b1b9a2394a9c8e9d30db",
                "artifact_sha256": files,
                "public_capability_benchmark": False,
                "source": "Author-published scored records; no new model/agent evaluations. Repeated seeds are deterministic controls, not independent capability trials.",
            }
            payload["fixture_demo"] = False
            payload["evaluation_protocol"]["claim_policy"] = "Fixed author-scored panel reanalysis plus mathematical controls, not a fresh agent capability comparison"
        payload["provenance"]["dataset_fingerprint"] = "sha256:" + hashlib.sha256(json.dumps(payload["dataset"], sort_keys=True).encode()).hexdigest()
        _base.put(ROOT / payload["provenance"]["artifact_path"], payload, args.check)
    print(json.dumps({"cpu_components": 7, "cuda_components": 0, "capability_promotions": 0}))


if __name__ == "__main__":
    main()
