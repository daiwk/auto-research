"""Four selected papers retain bilingual metadata and source-bound learning."""
from hashlib import sha256
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov30-latest"


def load(name):
    return json.loads((AUDIT / name).read_text())


PAPERS = load("paper-proposals-google.json")["papers"]


@pytest.mark.parametrize("identity", sorted(PAPERS))
def test_bilingual_metadata_source_fingerprint_and_cost_disposition(identity):
    paper = PAPERS[identity]
    path = ROOT / "docs" / paper["detail_path"]
    cn, en = path.read_text(), path.with_name("README-en.md").read_text()
    assert "## 论文信息" in cn and "## Paper information" in en
    for field in ("首次公开日期", "作者机构", "代码", "方法键", "复现代码目录"):
        assert field in cn
    assert paper["published"] in cn and paper["published"] in en
    assert f"source-sha256: {sha256(path.read_bytes()).hexdigest()}" in en
    assert paper["full_experiment_status"] == "not_reproduced_high_cost"
    assert paper["review_done"] and paper["automatic_retry"] is False
    assert paper["evolve_integrated"] is False and paper["promotion_eligible"] is False


@pytest.mark.parametrize("identity", sorted(PAPERS))
def test_four_paper_specific_levels_have_exact_reviewed_english_units(identity):
    bundle = load("google-authored-bundle.json")
    questions = bundle["papers"][identity]["questions"]
    assert len(questions) == 4
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    source = (ROOT / "docs" / PAPERS[identity]["detail_path"]).read_text()
    for question in questions:
        assert all(f"### {s}" in source or f"## {s}" in source for s in question["source_sections"])
        assert question["added"] == "2026-11-30"
        digest = sha256(json.dumps(question, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        en = bundle["english_question_units"][f"qa/{identity}/{question['id']}"]
        assert en["reviewed"] is True and en["source_sha256"] == digest
        assert set(en["fields"]) == {"question", "answer", "example"}
        assert all(en["fields"].values())


@pytest.mark.parametrize("identity", sorted(PAPERS))
def test_original_figure_asset_and_fixed_version_fingerprints(identity):
    paper = PAPERS[identity]
    assets = (ROOT / "docs" / paper["detail_path"]).parent / "assets"
    provenance = json.loads((assets / "provenance.json").read_text())
    assert provenance["reviewed_version"] == paper["reviewed_version"]
    assert provenance["source_pdf_sha256"] == paper["method_source_sha256"]
    assert provenance["asset_sha256"] == sha256((assets / "paper-figure-01.png").read_bytes()).hexdigest()
    assert len(provenance["crop_box_pdf_points"]) == 4
    assert provenance["page"] == (5 if paper["key"] == "conformal-unlearning" else 4)


@pytest.mark.parametrize("identity", sorted(PAPERS))
def test_same_topic_deep_proposals_bind_read_peer_readmes(identity):
    rows = load("deep-dive-proposals-google.json")["proposals"]
    row, = [r for r in rows if r["paper"] == identity]
    theme, topic = row["target_card"].split("/")
    bank = json.loads((ROOT / "docs/learning/topics" / (theme + ".json")).read_text())
    members = next(r for r in bank["topics"] if r["id"] == topic)["papers"]
    peer_paths = {"multimodal-models:vimod": "multimodal-models/2610.12060-vimod/README.md",
                  "foundation-models:awq": "reproductions/2306.00978-awq/README.md",
                  "foundation-models:fuse-verifiers": "foundation-models/2604.18547-fuse-verifiers/README.md"}
    assert set(row["source_revisions"]) - {identity}
    for key, digest in row["source_revisions"].items():
        if key != identity:
            assert key in members
        path = PAPERS[key]["detail_path"] if key == identity else peer_paths[key]
        assert digest == sha256((ROOT / "docs" / path).read_bytes()).hexdigest()
    assert row["update"]["source_revisions"] == row["source_revisions"]


def test_metrics_only_for_two_cpu_components_and_not_review_only():
    for identity, paper in PAPERS.items():
        cn = (ROOT / "docs" / paper["detail_path"]).read_text()
        if paper["component_implemented"]:
            assert "metrics/component-cpu-seeds42-44.json" in cn
            assert "3f4482ef714cfd713362e4269367603c731c70b3" in cn
            assert "9个CPU组件×3seed" in cn
        else:
            assert paper["local_operator"] is None
            assert "metrics/" not in cn


def test_unlearning_revision_does_not_silently_restore_old_guarantee():
    paper = PAPERS["foundation-models:conformal-unlearning"]
    assert paper["published_at"] == "2026-02-03T17:46:50Z"
    assert paper["updated_at"] == "2026-11-26T06:06:53Z" and paper["announced_on"] is None
    assert paper["reviewed_arxiv_id"] == "2602.03787v2" and paper["local_operator"] is None
    assert paper["component_implemented"] is False
    path = ROOT / "docs" / paper["detail_path"]
    cn, en = path.read_text(), path.with_name("README-en.md").read_text()
    assert "1-\\alpha-\\epsilon" in cn and "1-\\alpha-\\epsilon" in en
    assert "内部口径冲突" in cn and "source inconsistency" in en
    assert "不创建quantile/假verifier替代实现" in cn and "without a quantile or fake-verifier substitute" in en
    assert "93%" in cn and "58%" in cn and "93%" in en and "58%" in en
