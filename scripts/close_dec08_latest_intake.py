"""Bind four selected method reviews to the figures, specs, ledger and run."""
from __future__ import annotations

import sys

import close_dec02_latest_intake as base
from run_dec08_latest_components import AUDIT, BATCH, ROOT, config, load, source_hashes, validate_raw

base.AUDIT, base.BATCH, base.ROOT = AUDIT, BATCH, ROOT
base.config, base.load = config, load
base.source_hashes, base.validate_raw = source_hashes, validate_raw
base.DATE, base.GROUPS = "2026-12-08", ("google", "meta", "other", "root")


def figure_asset(page):
    provenance = load(page.parent / "assets/provenance.json")
    name = provenance.get("image") or provenance.get("asset")
    if not isinstance(name, str) or "/" in name or "\\" in name or not name.endswith(".png"):
        raise ValueError("expected local original figure basename")
    return page.parent / "assets" / name


base.figure_asset = figure_asset
# Discovery transport receipts are archived separately; the fixed selection
# can be validated offline without recapturing a mutable arXiv feed.
base.build_capture_index = dict

if __name__ == "__main__":
    if sys.argv[1:] == ["--prepare"]:
        base.prepare()
        print("Prepared four selected specs, not execution evidence.")
    else:
        base.main()
