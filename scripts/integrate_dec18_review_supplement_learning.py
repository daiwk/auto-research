"""Append two reviewed bilingual learning updates once, checking both languages."""
from __future__ import annotations

import hashlib

import integrate_dec01_learning as base

base.DATE = "2026-12-18"
base.SLUG = "dec18-review-closure-supplement"
base.AUDIT = base.ROOT / "docs/research-audits/nov16-dec18-review-closure/supplement"
base.GROUPS = ("closure",)


def main():
    paths = {p["domain"] + ":" + p["key"]: base.ROOT / "docs" / p["detail_path"]
             for p in base.load(base.ROOT / "docs/research-manifest.json")["papers"]}
    for group in base.GROUPS:
        for row in base.load(base.AUDIT / f"deep-dive-proposals-{group}.json")["proposals"]:
            english = row["english_source_revisions"]
            if set(english) != set(row["source_revisions"]):
                raise ValueError("both reviewed language scopes must agree")
            for identity, digest in english.items():
                if hashlib.sha256(paths[identity].with_name("README-en.md").read_bytes()).hexdigest() != digest:
                    raise ValueError("English peer source drift: " + identity)
    base.main()


if __name__ == "__main__":
    main()
