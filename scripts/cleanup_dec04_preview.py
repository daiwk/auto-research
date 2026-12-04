"""Remove only this batch's completed, rebuildable static-site preview."""
from __future__ import annotations

import cleanup_dec01_preview as base

base.CACHE = base.ROOT / ".cache/dec04-latest"
base.TARGET = base.CACHE / "site"
base.AUDIT = base.ROOT / "docs/research-audits/dec04-latest"
base.DATE = "2026-12-04"


if __name__ == "__main__":
    base.main()
