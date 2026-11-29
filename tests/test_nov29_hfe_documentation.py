"""HFE official identity, original-figure provenance and reviewed learning text."""
from hashlib import sha256
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov29-latest"
FOLDER = ROOT / "docs/foundation-models/hfe"
IDENTITY = "foundation-models:hfe"
REPORT = "https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf"
SOURCE_SHA = "85e79e40d23a12f8834e6f3e8608cf698388b4a9aa9570a13ce2548ff0623ba5"


def read(path):
    return json.loads(path.read_text())


def test_hfe_bilingual_paper_information_and_day_precision_identity():
    chinese = (FOLDER / "README.md").read_text()
    english = (FOLDER / "README-en.md").read_text()
    assert "## 论文信息" in chinese and "## Paper information" in english
    assert f"<!-- source-sha256: {sha256(chinese.encode()).hexdigest()} -->" in english
    assert "[简体中文](README.md)" in english
    for text in (chinese, english):
        assert REPORT in text and SOURCE_SHA in text
        assert "Oran Kelly" in text and "Google DeepMind" in text
        assert "Google Cloud" in text and "Google Research" in text
        assert "2026-11-24" in text and "2026-11-29" in text
        assert "published_at: null" in text and "adapter: null" in text
        assert "src/auto_research/foundation_models/hfe.py" in text
        assert "not_reproduced_high_cost" in text and "full_experiment_review_done=true" in text
        assert "```mermaid" in text and "\\binom" in text
        assert "PENDING" not in text and not re.search(r"https://arxiv.org/(?:abs|pdf)/", text)
        assert "图片来自[原论文]" in text and "版权归原作者所有" in text
    assert "原作者开源代码" in chinese and "| Author code |" in english
    spec = read(AUDIT / "paper-proposals-foundation.json")["papers"][IDENTITY]
    assert spec["paper_url"] == REPORT and spec["published_at"] is None
    assert spec["published"] == "2026-11-24" and spec["publication_date_precision"] == "day"
    assert spec["code"] is None
    assert "未找到可独立核实的作者源码仓库" in spec["code_status"]
    assert "不将未核到写成确定未发布" in spec["code_status"]
    assert spec["adapter"] is None and spec["diagnostic_only"] and spec["component_implemented"]
    for field in ("evolve_integrated", "promotion_eligible", "requires_gpu_validation", "automatic_retry", "automatic_implementation_queue"):
        assert spec[field] is False
    assert spec["full_experiment_status"] == "not_reproduced_high_cost"
    assert spec["full_experiment_review_done"] is True
    assert spec["identity_note"]["not_today_first_publication"]
    assert spec["identity_note"]["arxiv_identity"] is None


def test_hfe_complete_original_figure_caption_and_copyright():
    provenance = read(FOLDER / "assets/provenance.json")
    assert provenance["source_url"] == REPORT and provenance["source_sha256"] == SOURCE_SHA
    assert provenance["asset_sha256"] == sha256((FOLDER / "assets/paper-figure-01.png").read_bytes()).hexdigest()
    assert provenance["page"] == 7 and provenance["figure"] == "Figure 3"
    assert provenance["visually_reviewed"] and provenance["caption_preserved"]
    assert "All rights reserved" in provenance["copyright"]
    assert "does not" in provenance["copyright"]
    review = read(AUDIT / "foundation-primary-review.json")["reviews"][0]
    assert review["source_sha256"] == SOURCE_SHA
    assert review["figure_review"]["complete_caption_preserved"]
    assert review["figure_review"]["visually_reviewed"]


def test_hfe_four_authored_levels_and_reviewed_english_fingerprints():
    source = (FOLDER / "README.md").read_text()
    bundle = read(AUDIT / "foundation-authored-bundle.json")
    questions = bundle["papers"][IDENTITY]["questions"]
    assert {q["level"] for q in questions} == {"basics", "mechanism", "comparison", "implementation"}
    assert len({q["id"] for q in questions}) == len(questions)
    for q in questions:
        assert q["added"] == "2026-11-29" and q["example"].startswith("教学例")
        assert q["source_sections"] and all("### " + s in source for s in q["source_sections"])
        english = bundle["english_question_units"][f"qa/{IDENTITY}/{q['id']}"]
        expected = sha256(json.dumps(q, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        assert english["reviewed"] and english["source_sha256"] == expected
        assert set(english["fields"]) == {"question", "answer", "example"}
        assert all(english["fields"].values())


def test_hfe_deep_dive_peer_is_read_and_source_revisions_are_current():
    proposal = read(AUDIT / "deep-dive-proposals-foundation.json")["proposals"][0]
    peer = "foundation-models:proeval"
    assert proposal["target_card"] == "foundation-models/evaluation-and-evidence"
    assert peer in proposal["analysis"]["papers"] and IDENTITY in proposal["analysis"]["papers"]
    topic = read(ROOT / "docs/learning/topics/foundation-models.json")
    assert "evaluation-and-evidence" in json.dumps(topic)
    assert peer in json.dumps(topic)
    for identity, path in [(IDENTITY, FOLDER / "README.md"),
                           (peer, ROOT / "docs/foundation-models/2604.23099-proeval/README.md")]:
        digest = sha256(path.read_bytes()).hexdigest()
        assert proposal["source_revisions"][identity] == digest
        assert proposal["update"]["source_revisions"][identity] == digest
    assert proposal["update"]["date"] == "2026-11-29"
    assert all(proposal["english"][name] for name in ("comparison", "analysis", "question", "update"))
