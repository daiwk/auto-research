"""Remove only this backfill's generated site after a successful strict build."""
import cleanup_dec01_preview as base

base.CACHE = base.ROOT / ".cache/video-icl-backfill"
base.TARGET = base.CACHE / "site"
base.AUDIT = base.ROOT / "docs/research-audits/video-icl-backfill"
base.DATE = "2026-12-02"

if __name__ == "__main__":
    base.main()
