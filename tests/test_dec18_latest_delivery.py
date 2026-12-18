"""Fixed paper metadata, original figures, bounded source coverage and evidence contracts."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec18-latest"
PAPERS = (
    ("agent-research", "creative-trace", "2026-12-04T22:30:39Z", "Google DeepMind", "v1"),
    ("recommendation", "aira-retail-ads", "2026-12-12T04:09:54Z", "Google", "v1"),
    ("agent-research", "fab-prover-verifier", "2026-12-12T02:04:45Z", "Google", "v1"),
    ("agent-research", "artrl-online", "2026-12-14T10:56:54Z", "Meta Superintelligence Labs", "v1"),
    ("agent-research", "proofevolve", "2026-08-26T19:15:27Z", "Meta AI", "v1"),
    ("multimodal-models", "deformer", "2026-12-16T18:59:00Z", "FAIR at Meta", "v1"),
    ("recommendation", "apple-music-gated", "2026-12-16T09:47:33Z", "Apple", "v1"),
    ("recommendation", "cave-value", "2026-12-15T23:56:16Z", "Walmart Global Tech", "v1"),
    ("recommendation", "toposid", "2026-12-13T15:59:04Z", "Zhejiang University", "v2"),
    ("recommendation", "yuanbao-utility", "2026-12-17T16:47:51Z", "Tencent", "v1"),
)


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def spec(domain, key):
    return read(ROOT / f"src/auto_research/paper_specs/catalog/{domain}/{key}.json")


@pytest.mark.parametrize("domain,key,published,institution,version", PAPERS)
def test_paper_delivery(domain, key, published, institution, version):
    row = spec(domain, key)
    page = ROOT / "docs" / row["detail_path"]
    translated = page.with_name("README-en.md")
    cn, en = page.read_text(), translated.read_text()
    assert "## 论文信息" in cn and "## Paper information" in en
    assert row["published_at"] == published and row["published"] == published[:10]
    assert row["reviewed_version"] == version
    assert institution in cn and institution in en
    for body in (cn, en):
        assert row["paper_url"] in body and row["reviewed_version_url"] in body
        assert published[:10] in body and published[11:19] in body
        assert f"`{key}`" in body
        assert "<!-- paper-figure:start -->" in body and "mermaid" in body
        if row["code"]:
            assert row["code"] in body and row["upstream_revision"] in body
    assert "原作者代码" in cn and "Author source code" in en
    assert "本地复现代码" in cn and "Local reproduction code" in en
    assert "版权归原作者所有" in cn
    assert f"<!-- source-sha256: {digest(page)} -->" in en
    assert row["readme_sha256"] == digest(page)
    assert row["english_readme_sha256"] == digest(translated)

    provenance = read(page.parent / "assets/provenance.json")
    asset = page.parent / "assets" / provenance["image"]
    assert asset.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    assert asset.name in cn and asset.name in en
    assert digest(asset) == provenance["asset_sha256"]
    assert row["method_source_sha256"] == provenance["source_pdf_sha256"]
    assert provenance["source_url"].startswith(row["reviewed_version_url"] + "#page=")

    assert row["adapter"] is None and row["full_experiment_status"] == "not_reproduced_high_cost"
    assert row["full_experiment_review_done"] is True
    assert not any(row[name] for name in ("requires_gpu_validation", "evolve_integrated", "automatic_implementation_queue"))
    metrics_path = page.parent / "metrics/component-cpu-seeds42-44.json"
    if key == "fab-prover-verifier":
        assert row["implementation_status"] == "deferred_high_cost"
        assert row["local_operator"] is None and row["local_code_dir"] is None
        assert not metrics_path.exists()
    else:
        assert row["implementation_status"] == "component_only"
        assert row["local_operator"].endswith(".diagnostic")
        assert row["local_code_dir"] in cn and row["local_code_dir"] in en
        assert (ROOT / row["local_code_dir"]).is_file()
        metrics = read(metrics_path)
        assert metrics["manifest_ref"] == f"{domain}:{key}"
        assert [trial["seed"] for trial in metrics["per_seed"]] == [42, 43, 44]
        assert metrics["diagnostic_only"] and not metrics["formal_comparison"]


def test_release_and_production_evidence_are_precise():
    top = spec("recommendation", "toposid")
    assert top["updated_at"] == "2026-12-15T09:59:02Z" and top["code"] is None
    assert top["author_declared_repository"] == "https://github.com/StupidThree/TopoSID"
    proof = spec("agent-research", "proofevolve")
    assert proof["code"] == "https://github.com/facebookresearch/proofevolve"
    assert proof["published"] == "2026-08-26"
    aira = spec("recommendation", "aira-retail-ads")["online_ab"]
    assert aira[0]["lift_percent"] == 100 and "calibration error" in aira[0]["metric"]
    assert "generated-title winners" in aira[0]["traffic"]
    for key in ("apple-music-gated", "cave-value", "toposid", "yuanbao-utility"):
        assert spec("recommendation", key)["online_ab"]


def test_source_capture_records_partial_attempt_and_successful_partitions():
    coverage = read(AUDIT / "source-coverage.json")
    index = read(AUDIT / "metadata-index.json")
    assert len(coverage["listing_receipts"]) == 24
    assert all(row["parse_complete"] for row in coverage["listing_receipts"])
    assert not coverage["initial_atom_queries"][0]["pagination_to_eof"]
    assert coverage["initial_atom_queries"][0]["receipts"][-1]["status"] == "unavailable"
    assert all(row["pagination_to_eof"] for row in coverage["atom_queries"])
    ids = [row["canonical_id"] for row in index["identities"]]
    assert len(ids) == len(set(ids)) == coverage["observed_atom_identity_count"] == index["current_identity_count"]
    assert coverage["feed_echo_date_filter"] == "submittedDate"
    assert not coverage["revision_window_coverage_verified"] and not coverage["all_sources_exhaustive"]
    assert coverage["review_watermark"] == "2026-11-15"
    assert coverage["latest_observed_announcement"] == "2026-12-18"
    scope = read(AUDIT / "task-scope.json")
    assert scope["counts"]["cpu_components"] == 9 and scope["counts"]["review_only"] == 1
    assert scope["counts"]["papers"] == 10 and scope["counts"]["bilingual_questions"] == 40


def test_artifacts_match_portable_execution_proof():
    subprocess.run([sys.executable, "scripts/curate_dec18_latest_evidence.py", "--check"],
                   cwd=ROOT, check=True, capture_output=True, text=True)
