"""Cross-check the December 29 intake against fixed publication and run records."""

import csv
from hashlib import sha256
import json
from pathlib import Path

import pytest

from scripts.run_dec29_latest_components import source_hashes, validate

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec29-latest"
PAPERS = {
    "engram-sql": ("2612.41935v1", "2026-12-25", "Microsoft"),
    "solar-ma": (
        "2612.41797v1",
        "2026-12-25",
        "The Hong Kong University of Science and Technology (Guangzhou), DCAI",
    ),
    "speedcua": ("2612.41976v1", "2026-12-25", "Massachusetts Institute of Technology"),
    "opd-signs": ("2612.44503v1", "2026-12-28", "Nanjing University"),
    "sourcekv": ("2612.41824v1", "2026-12-25", "Xiamen University"),
    "codia": ("2612.44930v1", "2026-12-28", "Sun Yat-sen University"),
    "product-context": ("2612.44931v1", "2026-12-28", "Sun Yat-sen University"),
    "rank1-first": ("2612.41879v1", "2026-12-25", "GIG Intelligence, Japan"),
    "sgbc": ("2612.44833v1", "2026-12-28", "JD.com"),
    "burst-push": ("2612.44087v1", "2026-12-28", "Meta"),
    "dga": ("2612.45238v1", "2026-12-28", "Sun Yat-sen University"),
    "espot": ("2612.44975v1", "2026-12-28", "Columbia University"),
    "kpop-combined": ("2612.42394v1", "2026-12-25", "Ant Group"),
    "live-opd": ("2612.42984v1", "2026-12-26", "RadixArk"),
}
REVIEW_ONLY = {"engram-sql", "codia", "product-context"}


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
        elif spec.get("declared_code"):
            assert spec["declared_code"] in body and "404" in body
            assert spec["upstream_revision"] is None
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
    assert len({r["capture"] for r in coverage["captures"]}) == 24
    index = AUDIT / "metadata-index.tsv"
    assert coverage["metadata_index_sha256"] == digest(index)
    with index.open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len(rows) == len({r["arxiv_id"] for r in rows}) == coverage["unique_recall"]
    assert {a[0] for a in PAPERS.values()} <= {r["arxiv_id"] + "v" + r["revision"] for r in rows}


def test_production_arms_and_date_precision():
    def recommendation(key):
        return read(ROOT / f"src/auto_research/paper_specs/catalog/recommendation/{key}.json")

    holdout = recommendation("burst-push")["online_ab_review"]
    assert holdout["recovered_share_percent_under_one_minute"] == 60
    assert holdout["replication_percent"] == 63
    assert holdout["offline_relative_loss_reduction_percent"] == 44
    assert holdout["live_policy_lift_percent"] is None
    assert [r["lift_percent"] for r in recommendation("sgbc")["online_ab"]] == [1.52, 1.02]
    assert "without MGRPO" in recommendation("codia")["online_ab"][0]["metric"]
    screened = read(AUDIT / "recommendation-screening.json")["rows"]
    assert len(screened) == 20 and sum(r["online_production_comparison"] for r in screened) == 5
    assert {
        r["reviewed_arxiv_id"]
        for r in screened
        if r["online_production_comparison"] and r["scope"] == "dec25-28"
    } == {PAPERS[k][0] for k in ("burst-push", "sgbc", "codia", "product-context")}


def test_supplement_and_overlap_do_not_advance_selection():
    coverage = read(AUDIT / "source-coverage.json")
    supplement = read(AUDIT / "arxiv-supplement.json")
    delta = read(AUDIT / "index-comparison.json")
    assert coverage["queries"] == sum(row["exhausted"] for row in coverage["captures"]) == 366
    assert len(supplement["pages"]) == 14
    for category, count in supplement["category_totals"].items():
        cursor = 0
        for page in supplement["pages"]:
            if page["category"] == category:
                assert page["offset"] == cursor and page["status"] == "200"
                cursor += page["count"]
        assert cursor == count
    with (AUDIT / "metadata-index.tsv").open() as stream:
        index = {r["arxiv_id"]: r for r in csv.DictReader(stream, delimiter="\t")}
    scheduled = {k for k, r in index.items() if r["source"] in ("scheduled", "both")}
    extra = {k for k, r in index.items() if r["source"] in ("supplement", "both")}
    assert len(extra) == supplement["unique"] == 857
    assert len(scheduled) == 2618 and len(scheduled & extra) == 7
    assert len(scheduled | extra) == len(index) == 3468
    previous = ROOT / delta["previous"]
    assert digest(previous) == delta["previous_sha256"]
    with previous.open() as stream:
        old = {r["arxiv_id"] for r in csv.DictReader(stream, delimiter="\t")}
    assert set(index) - old == extra
    assert scheduled - old == set(delta["scheduled_only_comparison"]["new"])
    assert coverage["watermark"] == "2026-12-18" and coverage["overlap_start"] == "2026-12-17"
    for paper in read(AUDIT / "primary-source-receipts.json")["records"]:
        assert paper["announcements"] == []
        assert paper["published_at"] == index[paper["arxiv_id"]]["published_utc"]
