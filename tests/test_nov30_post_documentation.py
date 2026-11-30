"""Three post/agent/flow papers: truthful identity, figures, learning and frozen CPU evidence."""
from hashlib import sha256
import json
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov30-latest"
CASES = [
    ("post-training:abstention-opsd", "post-training/2611.36016-abstention-opsd", "2026-11-26T12:39:34Z", "post_training/abstention_opsd.py"),
    ("foundation-models:serf", "foundation-models/2611.36026-serf", "2026-11-26T12:46:50Z", "foundation_models/serf.py"),
    ("agent-research:memory-descendant", "agent-research/2611.35443-memory-descendant", "2026-11-26T02:52:14Z", "agent_research/memory_descendant.py"),
]
COMMIT = "3f4482ef714cfd713362e4269367603c731c70b3"


def read(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("identity,folder,published,module", CASES)
def test_bilingual_identity_boundaries_figures_and_actual_cpu_evidence(identity, folder, published, module):
    path = ROOT / "docs" / folder
    chinese, english = (path / "README.md").read_text(), (path / "README-en.md").read_text()
    assert "## 论文信息" in chinese and "## Paper information" in english
    assert f"<!-- source-sha256: {sha256(chinese.encode()).hexdigest()} -->" in english
    assert "[简体中文](README.md)" in english
    spec = read(AUDIT / "paper-proposals-post.json")["papers"][identity]
    assert spec["published_at"] == published and spec["announced_on"] is None
    assert spec["adapter"] is None and spec["component_implemented"]
    assert spec["full_experiment_status"] == "not_reproduced_high_cost"
    for field in ("promotion_eligible", "evolve_integrated", "requires_gpu_validation", "automatic_retry", "automatic_implementation_queue"):
        assert spec[field] is False
    for text in (chinese, english):
        assert COMMIT in text and "0.18743933364748955" in text
        assert "src/auto_research/" + module in text
        assert "adapter: null" in text and "not_reproduced_high_cost" in text
        assert "full_experiment_review_done=true" in text
        assert "图片来自[原论文]" in text and "版权归原作者所有" in text
        assert "```mermaid" in text and "PENDING" not in text
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if not re.match(r"(?:https?://|#)", link):
                assert (path / link.split("#")[0]).exists(), link
    provenance = read(path / "assets/provenance.json")
    assert provenance["source_sha256"] == spec["method_source_sha256"]
    assert provenance["asset_sha256"] == sha256((path / "assets/paper-figure-01.png").read_bytes()).hexdigest()
    assert provenance["caption_preserved"] and provenance["visually_reviewed"]
    metrics = read(path / "metrics/component-cpu-seeds42-44.json")
    raw = read(AUDIT / "raw-cpu.json")
    assert metrics["per_seed"] == raw["components"][spec["key"]]["per_seed"]
    assert metrics["provenance"]["commit"] == COMMIT
    assert metrics["provenance"]["raw_runner_artifact_sha256"] == sha256((AUDIT / "raw-cpu.json").read_bytes()).hexdigest()
    source = "src/auto_research/" + module
    assert metrics["provenance"]["executed_source_sha256"][source] == sha256((ROOT / source).read_bytes()).hexdigest()


@pytest.mark.parametrize("identity,folder,published,module", CASES)
def test_authored_levels_reviewed_english_and_real_peer_fingerprints(identity, folder, published, module):
    bundle = read(AUDIT / "post-authored-bundle.json")
    questions = bundle["papers"][identity]["questions"]
    page = ROOT / "docs" / folder / "README.md"
    source = page.read_text()
    assert len(questions) == 4 and len({q["id"] for q in questions}) == 4
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    for q in questions:
        assert q["added"] == "2026-11-30" and q["example"].startswith("教学例")
        assert all("### " + section in source for section in q["source_sections"])
        translated = bundle["english_question_units"][f"qa/{identity}/{q['id']}"]
        expected = sha256(json.dumps(q, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        assert translated["source_sha256"] == expected and translated["reviewed"]
        assert set(translated["fields"]) == {"question", "answer", "example"}
        assert all(translated["fields"].values())
    proposal = next(p for p in read(AUDIT / "deep-dive-proposals-post.json")["proposals"] if p["paper"] == identity)
    assert proposal["source_revisions"][identity] == sha256(page.read_bytes()).hexdigest()
    assert proposal["update"]["source_revisions"] == proposal["source_revisions"]
    for peer, digest in proposal["source_revisions"].items():
        if peer == identity:
            continue
        paths = {"post-training:gkd":"post-training/2306.13649-gkd/README.md",
                 "foundation-models:data-space-iteration":"foundation-models/2610.12102-data-space-iteration/README.md",
                 "agent-research:memgpt":"agent-research/2310.08560-memgpt/README.md"}
        assert digest == sha256((ROOT / "docs" / paths[peer]).read_bytes()).hexdigest()
        assert peer in (ROOT / proposal["peer_membership_verified_in"]).read_text()
    assert all(proposal["english"][key] for key in ("comparison", "analysis", "question", "update"))


def test_reapo_is_not_an_implemented_fixture_or_claimed_full_review():
    audit = read(AUDIT / "post-primary-review.json")
    assert audit["selected_scope_complete"]
    row = audit["unselected_primary_followup"][0]
    assert row["id"] == "2611.36061" and row["selection_decision"] == "not_selected_in_this_batch"
    assert row["cataloged"] is row["full_text_done"] is row["automatic_implementation_queue"] is False
    assert audit["all_sources_exhaustive"] is audit["watermark_advanced"] is False


REVIEW_ONLY = [
    ("agent-research:swe-sweep", "agent-research/2611.35250-swe-sweep", "2026-11-25T21:43:50Z",
     "agent-research:gaia", "agent-research/2311.12983-gaia/README.md"),
    ("foundation-models:scale4d", "foundation-models/2611.35119-scale4d", "2026-11-25T19:00:47Z",
     "foundation-models:mv-jepa", "foundation-models/2611.25172-mv-jepa/README.md"),
]


@pytest.mark.parametrize("identity,folder,published,peer,peer_doc", REVIEW_ONLY)
def test_historical_priority_backfills_remain_review_only_with_date_and_license_limits(identity, folder, published, peer, peer_doc):
    path = ROOT / "docs" / folder
    chinese, english = (path / "README.md").read_text(), (path / "README-en.md").read_text()
    spec = read(AUDIT / "paper-proposals-post.json")["papers"][identity]
    assert spec["published_at"] == published and spec["announced_on"] is None
    assert spec["implementation_status"] == "deferred_high_cost"
    assert spec["component_implemented"] is False
    assert spec["local_operator"] is spec["local_command"] is spec["adapter"] is None
    assert spec["identity_association_backfill"] and spec["earlier_publication_unverified"]
    assert spec["prior_cost_terminal_preserved"] and (ROOT / spec["prior_source_review"]).exists()
    assert spec["full_experiment_status"] == "not_reproduced_high_cost" and spec["full_experiment_review_done"]
    assert spec["promotion_eligible"] is spec["evolve_integrated"] is spec["automatic_retry"] is False
    assert not (path / "metrics").exists()
    assert f"<!-- source-sha256: {sha256(chinese.encode()).hexdigest()} -->" in english
    assert "Nov30" in chinese and "Nov25" in chinese
    assert "November 30" in english and "November 25" in english
    for text in (chinese, english):
        assert "adapter: null" in text and "local_operator: null" in text
        assert "not_reproduced_high_cost" in text and "full_experiment_review_done=true" in text
        assert "图片来自[原论文]" in text and "版权归原作者所有" in text
        assert spec["method_source_sha256"] in text and "PENDING" not in text
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if not re.match(r"(?:https?://|#)", link):
                assert (path / link.split("#")[0]).exists(), link
    provenance = read(path / "assets/provenance.json")
    assert provenance["source_sha256"] == spec["method_source_sha256"]
    assert provenance["asset_sha256"] == sha256((path / "assets/paper-figure-01.png").read_bytes()).hexdigest()
    assert provenance["caption_preserved"] and provenance["visually_reviewed"]
    if identity.endswith("swe-sweep"):
        assert "2026-10-01" in chinese and "review-only" in chinese
        assert "不称普通开源授权" in spec["code_status"]
        assert "仍限匿名投稿审查" in spec["code_status"]
    else:
        assert "16 H100 GPU nodes" in chinese and "每node卡数" in chinese
        assert "final legal review" in chinese and "未创建" in chinese
        assert spec["prior_official_report_sha256"] in chinese


@pytest.mark.parametrize("identity,folder,published,peer,peer_doc", REVIEW_ONLY)
def test_review_only_papers_have_four_authored_bilingual_levels_and_same_topic_reviews(identity, folder, published, peer, peer_doc):
    bundle = read(AUDIT / "post-authored-bundle.json")
    questions = bundle["papers"][identity]["questions"]
    page = ROOT / "docs" / folder / "README.md"
    source = page.read_text()
    assert len(questions) == 4
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    for q in questions:
        assert q["added"] == "2026-11-30" and q["example"].startswith("教学例")
        assert all("### " + name in source for name in q["source_sections"])
        unit = bundle["english_question_units"][f'qa/{identity}/{q["id"]}']
        expected = sha256(json.dumps(q,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()
        assert unit["source_sha256"] == expected and unit["reviewed"]
        assert set(unit["fields"]) == {"question", "answer", "example"}
        assert all(unit["fields"].values())
    proposal = next(p for p in read(AUDIT / "deep-dive-proposals-post.json")["proposals"] if p["paper"] == identity)
    assert proposal["source_revisions"] == proposal["update"]["source_revisions"]
    assert proposal["source_revisions"][identity] == sha256(page.read_bytes()).hexdigest()
    assert proposal["source_revisions"][peer] == sha256((ROOT / "docs" / peer_doc).read_bytes()).hexdigest()
    assert peer in (ROOT / proposal["peer_membership_verified_in"]).read_text()
    assert proposal["target_card"].split("/")[-1] in (ROOT / proposal["peer_membership_verified_in"]).read_text()
    assert all(proposal["english"][key] for key in ("comparison", "analysis", "question", "update"))


def test_post_group_has_five_papers_and_preserves_old_scale4d_cost_record():
    specs = read(AUDIT / "paper-proposals-post.json")["papers"]
    bundle = read(AUDIT / "post-authored-bundle.json")
    assert len(specs) == len(bundle["papers"]) == 5
    assert sum(len(value["questions"]) for value in bundle["papers"].values()) == 20
    assert len(read(AUDIT / "deep-dive-proposals-post.json")["proposals"]) == 5
    old = read(ROOT / "docs/research-audits/nov26-latest/scale4d-primary-report.json")
    assert old["arxiv_id"] is None and old["full_experiment_status"] == "not_reproduced_high_cost"
    assert old["automatic_retry"] is False
    assert old["cost_assessment"]["full_training"]["accelerator_description_as_reported"] == "16 H100 GPU nodes"
