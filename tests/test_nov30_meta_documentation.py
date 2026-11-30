"""Meta/multimodal provenance, bilingual learning and cost-boundary contracts."""
from hashlib import sha256
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov30-latest"
CASES = [
    ("foundation-models:universal-scaling", "foundation-models/2611.35517-universal-scaling", "2611.35517",
     "2026-11-26T04:15:45Z", "FAIR, Meta Superintelligence Labs", "foundation-models:data-mixing-laws",
     "reproductions/2403.16952-data-mixing-laws/README.md", "foundation-models/training-budget"),
    ("multimodal-models:sears", "multimodal-models/2611.36074-sears", "2611.36074",
     "2026-11-26T13:22:29Z", "Xidian University", "foundation-models:llava",
     "reproductions/2304.08485-llava/README.md", "multimodal-models/alignment-interfaces"),
]


def read(path):
    return json.loads(path.read_text())


@pytest.mark.parametrize("identity,folder,arxiv,published,organization,peer,peerpath,card", CASES)
def test_bilingual_metadata_and_cost_boundaries(identity, folder, arxiv, published, organization, peer, peerpath, card):
    base = ROOT / "docs" / folder
    cn, en = [(base / name).read_text() for name in ("README.md", "README-en.md")]
    assert "## 论文信息" in cn and "## Paper information" in en
    assert f"<!-- source-sha256: {sha256(cn.encode()).hexdigest()} -->" in en
    assert "[简体中文](README.md)" in en
    spec = read(AUDIT / "paper-proposals-meta.json")["papers"][identity]
    for text in [cn, en]:
        assert "https://arxiv.org/pdf/" + arxiv + "v1" in text
        assert organization in text
        assert published.replace("T", " ").replace("Z", " UTC") in text
        assert "adapter: null" in text and "diagnostic_only=true" in text
        assert "REQUIRES_GPU_VALIDATION=False" in text
        assert "not_reproduced_high_cost" in text and "full_experiment_review_done=true" in text
        assert "```mermaid" in text
        assert spec["method_source_sha256"] in text
    assert "原作者开源代码" in cn and "| Author code |" in en
    assert spec["published_at"] == published
    assert spec["adapter"] is None and spec["evaluation_tier"] == "l1_mechanism"
    assert spec["component_implemented"] and spec["diagnostic_only"]
    assert spec["full_experiment_status"] == "not_reproduced_high_cost"
    assert spec["full_experiment_review_done"]
    assert "announced_on" not in spec or spec["announced_on"] is None
    for field in ["evolve_integrated", "promotion_eligible", "requires_gpu_validation", "automatic_retry", "automatic_implementation_queue"]:
        assert spec[field] is False
    assert str(spec["local_operator"]).endswith(".diagnostic")


@pytest.mark.parametrize("identity,folder,arxiv,published,organization,peer,peerpath,card", CASES)
def test_complete_original_figure_and_source_provenance(identity, folder, arxiv, published, organization, peer, peerpath, card):
    base = ROOT / "docs" / folder
    provenance = read(base / "assets/provenance.json")
    assert provenance["source_url"] == f"https://arxiv.org/pdf/{arxiv}v1"
    assert provenance["asset_sha256"] == sha256((base / "assets/paper-figure-01.png").read_bytes()).hexdigest()
    assert provenance["page"] == 5 and provenance["figure"] == "Figure 2"
    assert provenance["caption_preserved"] and provenance["visually_reviewed"]
    assert "does not" in provenance["copyright"]
    spec = read(AUDIT / "paper-proposals-meta.json")["papers"][identity]
    assert provenance["source_sha256"] == spec["method_source_sha256"]


@pytest.mark.parametrize("identity,folder,arxiv,published,organization,peer,peerpath,card", CASES)
def test_authored_four_levels_and_reviewed_english_fingerprints(identity, folder, arxiv, published, organization, peer, peerpath, card):
    source = (ROOT / "docs" / folder / "README.md").read_text()
    bundle = read(AUDIT / "meta-authored-bundle.json")
    questions = bundle["papers"][identity]["questions"]
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    for q in questions:
        assert q["added"] == "2026-11-30" and q["example"].startswith("教学例")
        assert all("### " + heading in source for heading in q["source_sections"])
        en = bundle["english_question_units"][f"qa/{identity}/{q['id']}"]
        digest = sha256(json.dumps(q, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        assert en["source_sha256"] == digest and en["reviewed"]
        assert set(en["fields"]) == {"question", "answer", "example"}
        assert all(en["fields"].values())


@pytest.mark.parametrize("identity,folder,arxiv,published,organization,peer,peerpath,card", CASES)
def test_current_deep_dive_peer_membership_and_source_revisions(identity, folder, arxiv, published, organization, peer, peerpath, card):
    proposals = read(AUDIT / "deep-dive-proposals-meta.json")["proposals"]
    p = next(x for x in proposals if x["paper"] == identity)
    assert p["target_card"] == card
    topic = read(ROOT / "docs/learning/topics" / (card.split("/")[0] + ".json"))
    same_card = next(x for x in topic["topics"] if x["id"] == card.split("/")[1])
    assert peer in same_card["papers"]
    for key, path in [(identity, ROOT / "docs" / folder / "README.md"), (peer, ROOT / "docs" / peerpath)]:
        digest = sha256(path.read_bytes()).hexdigest()
        assert p["source_revisions"][key] == digest
        assert p["update"]["source_revisions"][key] == digest
        assert key in p["analysis"]["papers"]
    assert p["update"]["date"] == "2026-11-30"
    assert all(p["english"][k] for k in ["comparison", "analysis", "question", "update"])


def test_meta_source_observations_do_not_equate_queries_or_author_names_with_affiliation():
    primary = read(AUDIT / "meta-primary-review.json")
    assert not primary["all_sources_exhaustive"] and not primary["watermark_advanced"]
    assert primary["repository_queries"]["total_count_observed"] == 32
    assert primary["repository_queries"]["recent_pushed_at_followup_count"] == 8
    assert "4" in primary["repository_queries"]["distinction"]
    assert len(primary["readme_followups"]) == 8
    assert len({x["repository"] for x in primary["readme_followups"]}) == 8
    for x in primary["readme_followups"]:
        assert len(x["commit"]) == 40 and len(x["readme_sha256"]) == 64
        assert x["commit"] in x["readme_url"]
    assert "Tsinghua" in primary["excluded_affiliation_collision"]["observation"]
    assert all(x["announced_on"] is None for x in primary["reviews"])
