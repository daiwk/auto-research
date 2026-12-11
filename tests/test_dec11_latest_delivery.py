"""Metadata, figure, and evidence contracts for the December 11 intake."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec11-latest"
PAPERS = (
    ("agent-research", "in-context-continual-learning", "2026-12-10", "Google DeepMind", "in_context_continual_learning.py"),
    ("foundation-models", "anycontrast", "2026-12-07", "Meta", "anycontrast_objectives.py"),
    ("recommendation", "gram-rr", "2026-12-08", "JD.COM", "gram_rr.py"),
    ("post-training", "cox-opd", "2026-12-08", "University of Texas at Austin", "cox_opd.py"),
)


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


@pytest.mark.parametrize("domain,key,published,institution,module", PAPERS)
def test_paper_delivery(domain, key, published, institution, module):
    spec = read(ROOT / f"src/auto_research/paper_specs/catalog/{domain}/{key}.json")
    page = ROOT / "docs" / spec["detail_path"]
    translated = page.with_name("README-en.md")
    cn, en = page.read_text(), translated.read_text()
    assert "## 论文信息" in cn and "## Paper information" in en
    assert spec["published"] == published
    assert institution in en
    for text in (cn, en):
        for expected in (published, key, module):
            assert expected in text
        assert spec["paper_url"] in text or spec["reviewed_version_url"] in text
        if spec["code"]:
            assert spec["code"] in text
        assert "metrics/component-cpu-seeds42-44.json" in text
        assert "<!-- paper-figure:start -->" in text and "mermaid" in text
    assert spec["adapter"] is None and spec["local_operator"].endswith(".diagnostic")
    assert "作者" in cn and "code" in en.lower()
    assert f"<!-- source-sha256: {digest(page)} -->" in en
    assert spec["readme_sha256"] == digest(page)
    assert spec["english_readme_sha256"] == digest(translated)

    source = read(page.parent / "assets/provenance.json")
    asset = page.parent / "assets" / (source.get("image") or source["asset"])
    assert asset.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    assert asset.name in cn and asset.name in en
    assert digest(asset) in {
        source.get("asset_sha256"), source.get("image_sha256"), source.get("output_sha256"), source.get("sha256")
    }
    assert spec["method_source_sha256"] in {
        source.get("source_sha256"), source.get("source_pdf_sha256"), source.get("html_sha256"),
        source.get("pdf_sha256"), source.get("source_html_sha256"),
    }

    metrics = read(page.parent / "metrics/component-cpu-seeds42-44.json")
    assert metrics["manifest_ref"] == f"{domain}:{key}"
    assert [trial["seed"] for trial in metrics["per_seed"]] == [42, 43, 44]
    assert metrics["diagnostic_only"] and not metrics["formal_comparison"]
    assert spec["full_experiment_status"] == "not_reproduced_high_cost"
    assert spec["full_experiment_review_done"] is True
    assert not spec["requires_gpu_validation"] and not spec["evolve_integrated"]


def test_artifacts_match_portable_execution_proof():
    subprocess.run(
        [sys.executable, "scripts/curate_dec11_latest_evidence.py", "--check"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    )
