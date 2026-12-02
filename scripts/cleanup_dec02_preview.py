"""Delete only this batch's generated static site; preserve all research evidence."""
import cleanup_dec01_preview as base

base.CACHE = base.ROOT / ".cache/dec02-latest"
base.TARGET = base.CACHE / "site"
base.AUDIT = base.ROOT / "docs/research-audits/dec02-latest"
base.DATE = "2026-12-02"

if __name__ == "__main__":
    base.main()
