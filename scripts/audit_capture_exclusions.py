"""Check manual source-selection exclusions against real catalog/review state."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from auto_research.discovery import repository_paper_records
from auto_research.discovery_review import audit_capture_exclusions

ROOT = Path(__file__).resolve().parents[1]


def build(inputs, followups, *, require_accounted=False):
    records, fingerprints = [], {}
    for path in inputs:
        path = Path(path)
        payload = json.loads(path.read_text())
        relative = path.resolve().relative_to(ROOT).as_posix()
        fingerprints[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
        for i, entry in enumerate(payload["exclusions"]):
            records.append(entry | {"source_record": f"{relative}#/exclusions/{i}"})
    known = repository_paper_records(ROOT / "docs/research-manifest.json", ROOT / "docs/paper-discovery-ledger.json")
    return {"schema_version": 1, "scope": "explicit_manual_capture_exclusions_only",
        "source_sha256": fingerprints, "all_history_exhaustive": False, "watermark_advanced": False,
        "automatic_implementation_queue": False,
        "records": audit_capture_exclusions(records, known, followups, require_accounted=require_accounted)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", action="append", type=Path, required=True)
    parser.add_argument("--followups", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--require-accounted", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = build(args.input, json.loads(args.followups.read_text()), require_accounted=args.require_accounted)
    if args.check:
        if json.loads(args.output.read_text()) != result:
            raise ValueError("stale source-selection reconciliation")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"capture_only_records": len(result["records"]),
                      "primary_review_still_needed": sum(not r["review_done"] for r in result["records"])}))


if __name__ == "__main__":
    main()
