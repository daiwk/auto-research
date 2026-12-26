"""Cross-check the December 26 intake against fixed publication and run records."""

import csv
from hashlib import sha256
import json
from pathlib import Path

import pytest

from scripts.run_dec26_latest_components import source_hashes, validate

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec26-latest"
PAPERS = {
    "regional-sandbox": ("2612.30146v1", "2026-12-18", "Google"),
    "rolt-action": ("2612.30082v1", "2026-12-18", "Meta"),
    "inferential-distance": ("2612.33079v1", "2026-12-20", "Bar-Ilan University"),
    "ceos": ("2612.33820v1", "2026-12-21", "Meituan"),
    "cs-opd": ("2612.36722v1", "2026-12-21", "National University of Defense Technology"),
    "calibflow": ("2612.38977v1", "2026-12-23", "Ant Group"),
    "loo-ridge": ("2612.39656v1", "2026-12-23", "University of Colorado Denver"),
    "scalpel-edit": ("2612.40698v1", "2026-12-24", "Tencent"),
    "unimixer-v2": ("2612.34300v3", "2026-12-21", "Kuaishou"),
    "s2t-po": ("2612.35210v1", "2026-12-21", "City University of Hong Kong"),
    "etsy-mint": ("2612.35836v1", "2026-12-21", "Etsy"),
}
REVIEW_ONLY = {"unimixer-v2", "s2t-po", "etsy-mint"}


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


@pytest.mark.parametrize("key", PAPERS)
def test_bilingual_publication_and_cost_record(key):
    version, published, affiliation = PAPERS[key]
    spec = read(next((ROOT / "src/auto_research/paper_specs/catalog").glob(f"*/{key}.json")))
    page = ROOT / "docs" / spec["detail_path"]
    en = page.with_name("README-en.md")
    assert spec["reviewed_arxiv_id"] == version and spec["published"] == published
    assert spec["readme_sha256"] == digest(page) and spec["english_readme_sha256"] == digest(en)
    assert f"<!-- source-sha256: {digest(page)} -->" in en.read_text()
    for path, heading, source in (
        (page, "## 论文信息", "原作者代码"),
        (en, "## Paper information", "Author source code"),
    ):
        body = path.read_text()
        assert heading in body[:350] and source in body
        for value in (
            affiliation,
            published,
            spec["paper_url"],
            spec["reviewed_version_url"],
            f"`{key}`",
            "`adapter: null`",
            "assets/paper-figure-01.png",
        ):
            assert value in body
        if spec["code"]:
            assert spec["code"] in body and spec["upstream_revision"] in body
        else:
            assert ("未找到" if path == page else "No verified author") in body
        if key not in REVIEW_ONLY:
            assert spec["local_code_dir"] in body and (ROOT / spec["local_code_dir"]).is_file()
    image = read(page.parent / "assets/provenance.json")
    assert image["asset_sha256"] == digest(page.parent / "assets" / image["image"])
    assert image["source_pdf_sha256"] == spec["method_source_sha256"]
    assert spec["full_experiment_status"] == "not_reproduced_high_cost" and spec["review_done"]
    assert not any(
        spec[field]
        for field in (
            "requires_gpu_validation",
            "automatic_retry",
            "automatic_implementation_queue",
            "evolve_integrated",
        )
    )
    metric = page.parent / "metrics/component-cpu-seeds42-44.json"
    if key in REVIEW_ONLY:
        assert spec["implementation_status"] == "deferred_high_cost"
        assert (
            not metric.exists()
            and spec["local_operator"] is None
            and spec["local_code_dir"] is None
        )
    else:
        data = read(metric)
        assert spec["component_implemented"] and data["diagnostic_only"]
        assert data["per_seed"] == read(AUDIT / "raw-cpu.json")["components"][key]["per_seed"]
        assert data["provenance"]["raw_runner_artifact_sha256"] == digest(AUDIT / "raw-cpu.json")


def test_frozen_execution_and_coverage():
    plan = read(AUDIT / "preflight.json")
    proof = read(AUDIT / "frozen-sources.json")
    raw = read(AUDIT / "raw-cpu.json")
    assert raw["source_sha256"] == proof["source_sha256"] == source_hashes(plan)
    assert raw["code_commit"] == proof["commit"]
    assert set(raw["components"]) == set(plan["components"]) == PAPERS.keys() - REVIEW_ONLY
    for block in raw["components"].values():
        for row, seed in zip(block["per_seed"], [42, 43, 44], strict=True):
            validate(row, seed)
    coverage = read(AUDIT / "source-coverage.json")
    assert not coverage["coverage_complete"] and not coverage["watermark_advanced"]
    assert len({r["capture"] for r in coverage["captures"]}) == 40
    index = AUDIT / "metadata-index.tsv"
    assert coverage["metadata_index_sha256"] == digest(index)
    with index.open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len(rows) == len({r["arxiv_id"] for r in rows}) == coverage["unique_recall"]
    assert {a[0] for a in PAPERS.values()} <= {r["arxiv_id"] + "v" + r["revision"] for r in rows}


def test_production_arms_and_date_precision():
    def recommendation(key):
        return read(ROOT / f"src/auto_research/paper_specs/catalog/recommendation/{key}.json")

    regional = recommendation("regional-sandbox")["online_ab_review"]
    assert regional["regional_lift_percent"] is None
    assert regional["random_control_approx_lift_percent"] == -5
    assert [row["lift_percent"] for row in recommendation("ceos")["online_ab"]] == [
        2.3,
        6.6,
        4.1,
        3.8,
        3.9,
        5.2,
    ]
    assert all("engaged-click" in row["metric"] for row in recommendation("etsy-mint")["online_ab"])
    mixer = recommendation("unimixer-v2")
    assert mixer["published"] == "2026-12-21" and mixer["updated_at"].startswith("2026-12-24")
    assert mixer["first_announced_on"] == "2026-12-22" and mixer["announced_on"] == "2026-12-25"
    screened = read(AUDIT / "recommendation-screening.json")["rows"]
    assert len(screened) == 13 and sum(row["online_production_comparison"] for row in screened) == 6
