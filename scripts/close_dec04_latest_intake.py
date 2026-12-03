"""Close ten selected method/cost reviews, never the full recall population."""
from __future__ import annotations

import sys

import close_dec02_latest_intake as base
from run_dec04_latest_components import AUDIT, BATCH, ROOT, config, load, source_hashes, validate_raw

base.AUDIT, base.BATCH, base.ROOT = AUDIT, BATCH, ROOT
base.config, base.load = config, load
base.source_hashes, base.validate_raw = source_hashes, validate_raw
base.DATE, base.GROUPS = "2026-12-04", ("google", "meta", "other")


def build_capture_index():
    from index_dec04_captures import build
    return build()


def figure_asset(page):
    provenance = load(page.parent / "assets/provenance.json")
    name = provenance.get("image", "paper-figure-01.png")
    if not isinstance(name, str) or "/" in name or "\\" in name or not name.endswith(".png"):
        raise ValueError("expected a local original PNG basename")
    return page.parent / "assets" / name


base.build_capture_index = build_capture_index
base.figure_asset = figure_asset


if __name__ == "__main__":
    if sys.argv[1:] == ["--prepare"]:
        base.prepare()
        print("Prepared ten selected specs, not execution evidence.")
    else:
        base.main()
