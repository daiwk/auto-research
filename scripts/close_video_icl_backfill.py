"""Close four explicitly accepted papers and reconcile manual capture exclusions."""
from __future__ import annotations

import argparse
import sys

import close_dec02_latest_intake as base
from audit_capture_exclusions import build
from run_video_icl_backfill import AUDIT, BATCH, ROOT, config, load, source_hashes, validate_raw

base.AUDIT, base.BATCH = AUDIT, BATCH
base.GROUPS = ("google", "related", "meta")
base.config, base.load, base.source_hashes, base.validate_raw = config, load, source_hashes, validate_raw


def reconciliation():
    result = build([ROOT / "docs/research-audits/dec02-latest/google-primary-selection.json"],
                   load(AUDIT / "open-followups.json"), require_accounted=True)
    if not any(r["id"] == "2611.40122" and r["state"] == "catalogued_not_full_reproduction" for r in result["records"]):
        raise ValueError("VideoICL not formally catalogued")
    if load(AUDIT / "source-selection-reconciliation.json") != result:
        raise ValueError("manual-exclusion accounting missing or stale")
    return {}


base.build_capture_index = reconciliation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    if args.prepare:
        base.prepare()
        print("Prepared four selected specs; not execution evidence.")
        return
    sys.argv = [sys.argv[0]]
    base.main()


if __name__ == "__main__":
    main()
