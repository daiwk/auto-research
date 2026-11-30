"""Fixed-revision reviews must not acquire proxy implementation claims."""

from hashlib import sha256
import json
from pathlib import Path
import re

import pytest


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov30-latest"
CASES = [
    (
        "multimodal-models:weakness-targeted-rwr",
        "multimodal-models/2601.04339-weakness-targeted-rwr",
        "2601.04339", "v4", "2026-01-07T19:19:44Z", "2026-11-25T23:29:13Z", 4,
        "not_reproduced_high_cost", "multimodal-models:cv-opd",
        "reproductions/2610.13264-cv-opd/README.md", "multimodal-models/alignment-interfaces",
    ),
    (
        "recommendation:tesr", "recommendation-components/2511.21095-tesr",
        "2511.21095", "v3", "2025-11-26T06:29:18Z", "2026-11-25T18:37:35Z", 3,
        "not_reproduced_private_assets", "recommendation:sim",
        "reproductions/2006.05639-sim/README.md", "recommendation/history-ranking-backbones",
    ),
]
FIELDS = "identity,folder,arxiv,version,published,updated,page,status,peer,peerpath,card"


def load(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize(FIELDS, CASES)
def test_review_only_metadata_dates_code_and_terminal_state(
    identity, folder, arxiv, version, published, updated, page, status, peer, peerpath, card,
):
    base = ROOT / "docs" / folder
    cn, en = [(base / name).read_text() for name in ("README.md", "README-en.md")]
    spec = load(AUDIT / "paper-proposals-meta.json")["papers"][identity]
    assert "## 论文信息" in cn and "## Paper information" in en
    assert f"<!-- source-sha256: {sha256(cn.encode()).hexdigest()} -->" in en
    assert "[简体中文](README.md)" in en
    for text in (cn, en):
        assert f"https://arxiv.org/pdf/{arxiv}{version}" in text
        assert f"https://arxiv.org/abs/{arxiv}v1" in text
        assert published.replace("T", " ").replace("Z", " UTC") in text
        assert updated.replace("T", " ").replace("Z", " UTC") in text
        assert "Meta" in text and "adapter: null" in text
        assert "reproduction-code directory" in text
        assert f"full_experiment_status={status}" in text
        assert "full_experiment_review_done=true" in text
        assert spec["method_source_sha256"] in text
        assert "```mermaid" in text and "assets/provenance.json" in text
    assert "原作者开源代码" in cn and "| Author code |" in en
    assert spec["published_at"] == published and spec["updated_at"] == updated
    assert spec["announced_on"] is None and spec["reviewed_version"] == version
    assert spec["code"] is None and spec["adapter"] is None
    assert spec["review_done"] and spec["full_experiment_review_done"]
    assert spec["full_experiment_status"] == spec["review_resolution"] == status
    assert spec["implementation_status"] == spec["evaluation_tier"] == "review_only"
    for key in (
        "component_implemented", "diagnostic_only", "evolve_integrated", "promotion_eligible",
        "requires_gpu_validation", "automatic_retry", "automatic_implementation_queue",
    ):
        assert spec[key] is False
    assert spec["local_operator"] is spec["local_command"] is spec["gpu_validation_artifact"] is None
    assert not (base / "metrics").exists()
    review = next(x for x in load(AUDIT / "meta-primary-review.json")["reviews"] if x["identity"] == identity)
    assert review["source_sha256"] == spec["method_source_sha256"]
    assert review["full_experiment_status"] == status
    assert review["review_done"] and review["full_experiment_review_done"]
    assert not review["automatic_retry"]


@pytest.mark.parametrize(FIELDS, CASES)
def test_original_figure_fixed_version_and_local_links(
    identity, folder, arxiv, version, published, updated, page, status, peer, peerpath, card,
):
    base = ROOT / "docs" / folder
    provenance = load(base / "assets/provenance.json")
    spec = load(AUDIT / "paper-proposals-meta.json")["papers"][identity]
    assert provenance["source_url"] == f"https://arxiv.org/pdf/{arxiv}{version}"
    assert provenance["source_sha256"] == spec["method_source_sha256"]
    assert provenance["asset_sha256"] == sha256((base / "assets/paper-figure-01.png").read_bytes()).hexdigest()
    assert provenance["page"] == page and provenance["figure"] == "Figure 2"
    assert provenance["caption_preserved"] and provenance["visually_reviewed"]
    assert "does not" in provenance["copyright"]
    for path in (base / "README.md", base / "README-en.md"):
        for url in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if "://" not in url and not url.startswith("#"):
                assert (base / url.split("#", 1)[0]).exists(), (path, url)


@pytest.mark.parametrize(FIELDS, CASES)
def test_four_authored_levels_with_source_bound_reviewed_english(
    identity, folder, arxiv, version, published, updated, page, status, peer, peerpath, card,
):
    source = (ROOT / "docs" / folder / "README.md").read_text()
    bundle = load(AUDIT / "meta-authored-bundle.json")
    questions = bundle["papers"][identity]["questions"]
    assert len(questions) == 4
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    for q in questions:
        assert q["added"] == "2026-11-30" and q["example"].startswith("教学例")
        assert all("### " + heading in source for heading in q["source_sections"])
        unit = bundle["english_question_units"][f"qa/{identity}/{q['id']}"]
        expected = sha256(json.dumps(q, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        assert unit["source_sha256"] == expected and unit["reviewed"] is True
        assert set(unit) == {"source_sha256", "reviewed", "fields"}
        assert set(unit["fields"]) == {"question", "answer", "example"}
        assert all(isinstance(t, str) and t.strip() and not re.search(r"[\u3400-\u9fff]", t) for t in unit["fields"].values())


@pytest.mark.parametrize(FIELDS, CASES)
def test_same_topic_deep_has_current_sources_and_exact_english_field_sets(
    identity, folder, arxiv, version, published, updated, page, status, peer, peerpath, card,
):
    proposal = next(p for p in load(AUDIT / "deep-dive-proposals-meta.json")["proposals"] if p["paper"] == identity)
    assert proposal["target_card"] == card
    theme, topic = card.split("/")
    membership = next(t for t in load(ROOT / "docs/learning/topics" / (theme + ".json"))["topics"] if t["id"] == topic)
    assert peer in membership["papers"]
    for key, path in (
        (identity, ROOT / "docs" / folder / "README.md"),
        (peer, ROOT / "docs" / peerpath),
    ):
        expected = sha256(path.read_bytes()).hexdigest()
        assert proposal["source_revisions"][key] == expected
        assert proposal["update"]["source_revisions"][key] == expected
        for section in ("analysis", "question", "update"):
            assert key in proposal[section]["papers"]
    assert proposal["update"]["date"] == "2026-11-30"
    english = proposal["english"]
    assert set(english["comparison"]) == {"position", "tradeoff"}
    assert set(english["analysis"]) == {"title", "body"}
    assert set(english["question"]) == {"question", "answer", "example"}
    prose = list(english["comparison"].values()) + list(english["analysis"].values())
    prose += list(english["question"].values()) + [english["update"]]
    assert all(isinstance(t, str) and t.strip() and not re.search(r"[\u3400-\u9fff]", t) for t in prose)


def test_tesr_live_ab_is_relative_90_percent_and_package_not_isolated_effect():
    spec = load(AUDIT / "paper-proposals-meta.json")["papers"]["recommendation:tesr"]
    assert spec["cost_unknown"] and spec["cost_assessment"]["cost_unknown"]
    assert spec["cost_assessment"]["decision"] == "not_reproduced_private_assets"
    assert spec["identity_note"]["original_title"] == "Generative Early Stage Ranking"
    rows = spec["online_ab"]
    assert len(rows) == 6
    assert [r["lift_percent"] for r in rows] == [0.734, 0.288, 0.108, 0.941, 0.562, 0.174]
    assert [r["confidence_interval_half_width_percent"] for r in rows] == [0.109, 0.035, 0.019, 0.154, 0.038, 0.022]
    assert all(r["confidence_level"] == 0.9 for r in rows)
    assert all(r["lift_percent"] - r["confidence_interval_half_width_percent"] > 0 for r in rows)
    assert {r["baseline"] for r in rows[:3]} == {"Production Two Tower"}
    assert {r["baseline"] for r in rows[3:]} == {"TESR Basic"}
    assert all("not isolated" in r["causal_scope"] for r in rows[3:])
    primary = next(r for r in load(AUDIT / "meta-primary-review.json")["reviews"] if r["identity"] == "recommendation:tesr")
    assert primary["online_ab"] == rows and primary["cost_unknown"]


def test_bagel_cost_and_revision_discrepancy_do_not_claim_new_first_publication():
    spec = load(AUDIT / "paper-proposals-meta.json")["papers"]["multimodal-models:weakness-targeted-rwr"]
    assert spec["cost_assessment"]["decision"] == "成本过高，不复现（审查 DONE）"
    assert "GPU count and total GPU-hours not stated" in spec["cost_assessment"]["basis"]
    assert spec["identity_note"]["fixed_v4_pdf_self_date"] == "2026-11-30"
    assert spec["identity_note"]["generic_abs_web_snapshot_version"] == "v3"
    assert spec["published_at"].startswith("2026-01-07")
    assert spec["announced_on"] is None
