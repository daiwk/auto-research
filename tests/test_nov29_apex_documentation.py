"""Owned APEX metadata, bilingual teaching and source-provenance checks."""
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from english_learning_sources import question_units  # noqa: E402

PAPER = ROOT / "docs/agent-research/2606.11459-apex-prompt"
AUDIT = ROOT / "docs/research-audits/nov29-latest"


def load(name):
    return json.loads((AUDIT / name).read_text())


def test_paper_information_and_historical_source_conflict():
    cn, en = (PAPER / "README.md").read_text(), (PAPER / "README-en.md").read_text()
    for value in ("2606.11459v1", "2026-06-09 21:22:06 UTC", "Google", "UCLA", "apex-prompt"):
        assert value in cn and value in en
    assert "## 论文信息" in cn and "## Paper information" in en
    assert "原作者开源代码" in cn and "| Author code |" in en
    assert "未找到作者APEX实现仓库" in cn
    assert "15.1%" in cn and "15.1%" in en
    assert "11.2" in cn and "6.8" in cn
    assert "不是新目录增量" in cn and "not new catalog growth" in en
    assert "src/auto_research/agent_research/apex_prompt.py" in cn


def test_reviewed_english_fingerprint():
    source = hashlib.sha256((PAPER / "README.md").read_bytes()).hexdigest()
    en = (PAPER / "README-en.md").read_text()
    assert re.findall(r"<!-- source-sha256: ([0-9a-f]{64}) -->", en) == [source]
    assert "[简体中文](README.md)" in en


def test_four_authored_levels_and_reviewed_english():
    bundle = load("apex-authored-bundle.json")
    questions = bundle["papers"]["agent-research:apex-prompt"]["questions"]
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    assert len(questions) == 4
    headings = set(re.findall(r"^#{1,6} (.+)$", (PAPER / "README.md").read_text(), re.M))
    units = question_units({"agent-research:apex-prompt": questions})
    assert set(units) == set(bundle["english_question_units"])
    for question in questions:
        assert question["added"] == "2026-11-29"
        assert set(question["source_sections"]) <= headings
        assert question["example"].startswith("教学例")
    for key, unit in units.items():
        translated = bundle["english_question_units"][key]
        assert translated["reviewed"] is True
        assert translated["source_sha256"] == unit.source_sha256
        assert set(translated["fields"]) == set(unit.fields)


def test_same_topic_peers_have_actual_source_fingerprints():
    proposal = load("deep-dive-proposals-apex.json")["proposals"][0]
    assert proposal["target_card"] == "agent-research/harness-and-self-improvement"
    paths = {
        "agent-research:apex-prompt": PAPER / "README.md",
        "agent-research:crop": ROOT / "docs/agent-research/2604.14214-crop/README.md",
        "agent-research:evalalloc": ROOT / "docs/agent-research/2610.37276-evalalloc/README.md",
    }
    expected = {identity: hashlib.sha256(path.read_bytes()).hexdigest() for identity, path in paths.items()}
    assert proposal["source_revisions"] == expected
    assert proposal["update"]["source_revisions"] == expected
    assert proposal["update"]["date"] == "2026-11-29"
    themes = json.loads((ROOT / "docs/learning/topics/agent-research.json").read_text())
    peers = next(t["papers"] for t in themes["topics"] if t["id"] == "harness-and-self-improvement")
    assert set(paths) - {"agent-research:apex-prompt"} <= set(peers)


def test_original_figure_and_caption_provenance():
    provenance = json.loads((PAPER / "assets/provenance.json").read_text())
    assert provenance["source_url"] == "https://arxiv.org/pdf/2606.11459v1"
    assert provenance["page"] == 3 and provenance["figure"] == "Figure 1"
    assert provenance["caption_preserved"] and provenance["visually_reviewed"]
    assert provenance["asset_sha256"] == hashlib.sha256((PAPER / "assets/paper-figure-01.png").read_bytes()).hexdigest()


def test_proposal_preserves_cpu_only_component_and_cost_terminal():
    spec = load("paper-proposals-apex.json")["papers"]["agent-research:apex-prompt"]
    assert spec["domain"] == "agent-research" and spec["key"] == "apex-prompt"
    assert spec["adapter"] is None and spec["code"] is None
    assert spec["published_at"] == "2026-06-09T21:22:06Z"
    assert spec["implementation_status"] == "component_only" and spec["diagnostic_only"]
    assert not spec["requires_gpu_validation"] and not spec["evolve_integrated"]
    assert spec["full_experiment_status"] == "not_reproduced_high_cost"
    assert spec["full_experiment_review_done"] and not spec["automatic_retry"]
    assert spec["identity_note"]["not_new_official_url"]
    assert spec["identity_note"]["not_first_identity_association"]


def test_primary_review_preserves_baseline_and_method_boundary():
    review = load("apex-primary-review.json")["reviews"][0]
    assert review["full_fixed_version_read"] and review["source_pages"] == 17
    assert review["historical_provenance"]["prior_arxiv_ids"] == ["2606.11459"]
    assert not review["historical_provenance"]["new_official_source_delta"]
    assert not review["integrity"]["training_executed"]
    assert review["verification"]["module_sha256"] == hashlib.sha256(
        (ROOT / "src/auto_research/agent_research/apex_prompt.py").read_bytes()).hexdigest()
