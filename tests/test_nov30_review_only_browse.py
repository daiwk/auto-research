"""Real review-only records retain terminal status in both browse languages."""

from hashlib import sha256
import json
from pathlib import Path
import re

import pytest

from scripts import generate_research_catalogs as zh
from scripts.english_browse_catalogs import CATALOG_PAIRS, _entry, _status, catalog_pages


ROOT = Path(__file__).resolve().parents[1]
SPEC_ROOT = ROOT / "src/auto_research/paper_specs/catalog"
RECORD_PATHS = {
    "tesr": SPEC_ROOT / "recommendation/tesr.json",
    "weakness-targeted-rwr": SPEC_ROOT / "multimodal-models/weakness-targeted-rwr.json",
}
INDEXES = {
    "tesr": "docs/reproductions/catalog/README.md",
    "weakness-targeted-rwr": "docs/multimodal-models/catalog.md",
}
VIEWS = [
    ("tesr", "docs/reproductions/catalog/by-company.md", "Meta Platforms, Inc."),
    ("tesr", "docs/reproductions/catalog/by-topic.md", "序列与图结构"),
    # Recommendation's year browse is intentionally grouped by original year-month.
    ("tesr", "docs/reproductions/catalog/by-month.md", "2025-11"),
    ("weakness-targeted-rwr", "docs/multimodal-models/catalog/by-organization.md",
     "FAIR at Meta SuperIntelligence Labs"),
    ("weakness-targeted-rwr", "docs/multimodal-models/catalog/by-topic.md", "图文联合生成与奖励后训练"),
    ("weakness-targeted-rwr", "docs/multimodal-models/catalog/by-year.md", "2026"),
]
EN_STATUS = {
    "tesr": "Not reproduced: private assets unavailable (review complete); cost unknown, no executable entry.",
    "weakness-targeted-rwr": "Not reproduced due to cost (review complete); research material only, no executable entry.",
}


def matching_rows(text, source, detail):
    target = (ROOT / "docs" / detail).resolve()
    return [
        line for line in text.splitlines() if line.startswith(("- ", "|"))
        and any(
            "://" not in href and (ROOT / source).parent.joinpath(href).resolve() == target
            for href in re.findall(r"\]\(([^)]+)\)", line)
        )
    ]


def one_paper_snapshot(text, source, detail):
    """Retain actual ancestor headings and the one actual source row, not invented prose."""
    rows = matching_rows(text, source, detail)
    assert len(rows) == 1, (source, detail)
    ancestors = {}
    for line in text.splitlines():
        heading = re.match(r"^(#{1,3}) (.+)$", line)
        if heading:
            level = len(heading[1])
            ancestors = {n: value for n, value in ancestors.items() if n < level}
            ancestors[level] = line
        if line == rows[0]:
            return "\n\n".join([*ancestors.values(), line]) + "\n", line, ancestors
    raise AssertionError((source, detail))


@pytest.fixture(scope="module")
def actual_browse(tmp_path_factory):
    """Read only two records/eight source pages; shared renderer writes nothing."""
    records = {key: json.loads(path.read_text()) for key, path in RECORD_PATHS.items()}
    root = tmp_path_factory.mktemp("nov30-review-only-browse")
    snapshots = {}
    sources = [(key, source) for key, source, _ in VIEWS] + list(INDEXES.items())
    for key, source in sources:
        text = (ROOT / source).read_text()
        snapshot, row, ancestors = one_paper_snapshot(text, source, records[key]["detail_path"])
        destination = root / source
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(snapshot)
        snapshots[source] = {"text": snapshot, "row": row, "ancestors": ancestors}
    for record in records.values():
        for name in ("README.md", "README-en.md"):
            relative = Path("docs") / Path(record["detail_path"]).with_name(name)
            destination = root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes((ROOT / relative).read_bytes())
    pairs = {source: CATALOG_PAIRS[source] for _, source in sources}
    rendered = catalog_pages(root, list(records.values()), pairs=pairs)
    assert all(not (root / target).exists() for target in rendered)
    return records, root, snapshots, rendered


@pytest.mark.parametrize("key", tuple(RECORD_PATHS))
def test_real_catalog_records_are_terminal_reviews_not_planned_executables(actual_browse, key):
    records, _, _, _ = actual_browse
    row = records[key]
    assert row["implementation_status"] == row["evaluation_tier"] == "review_only"
    assert row["review_done"] and row["full_experiment_review_done"]
    assert row["adapter"] is row["local_operator"] is row["local_command"] is None
    assert row["component_implemented"] is row["evolve_integrated"] is False
    assert row["automatic_retry"] is row["automatic_implementation_queue"] is False
    assert row["promotion_eligible"] is row["requires_gpu_validation"] is False
    assert _status(row) == EN_STATUS[key]
    if key == "tesr":
        assert row["full_experiment_status"] == "not_reproduced_private_assets"
        assert row["cost_unknown"] and row["cost_assessment"]["cost_unknown"]
        assert "due to cost" not in _status(row) and "high-cost" not in _status(row)
        assert "成本未知" in zh.research_only_notice(row)
        assert "成本过高" not in zh.research_only_notice(row)
    else:
        assert row["full_experiment_status"] == "not_reproduced_high_cost"
        assert "成本过高，不复现（审查 DONE）" in zh.research_only_notice(row)


@pytest.mark.parametrize("key", tuple(RECORD_PATHS))
def test_real_index_entry_and_english_status_agree_without_a_planned_key(actual_browse, key):
    records, _, snapshots, rendered = actual_browse
    source = INDEXES[key]
    original = snapshots[source]["row"].rstrip(" | ").rsplit("|", 1)[-1].strip()
    entry = _entry(records[key], original, source)
    assert EN_STATUS[key] in entry
    assert "Planned key" not in entry and "计划键" not in original
    assert "no executable entry" in entry and "review complete" in entry
    if key == "tesr":
        assert original.startswith("资料键 `tesr`")
        assert entry.startswith("Research key `tesr`")
        assert "cost unknown" in entry and "due to cost" not in entry
    else:
        assert original == "未复现（仅研究资料）"
        assert entry == _status(records[key])
    target = CATALOG_PAIRS[source]
    line = next(line for line in rendered[target].splitlines() if records[key]["title"] in line)
    assert entry in line
    assert "auto-research reproduce" not in line and "Planned key" not in line


@pytest.mark.parametrize("key,source,group", VIEWS)
def test_both_domains_keep_company_topic_and_original_year_coverage(actual_browse, key, source, group):
    records, root, snapshots, rendered = actual_browse
    row = records[key]
    snapshot = snapshots[source]
    assert group in [h.split(" ", 1)[1] for h in snapshot["ancestors"].values()]
    notice = zh.research_only_notice(row)
    assert notice in snapshot["row"]
    assert "审查 DONE" in snapshot["row"] and "无可执行入口" in snapshot["row"]
    assert "计划键" not in snapshot["row"]
    target = CATALOG_PAIRS[source]
    text = rendered[target]
    assert text.count(row["title"]) == 1
    english_row = next(line for line in text.splitlines() if row["title"] in line)
    assert EN_STATUS[key] in english_row
    assert "Planned key" not in english_row and "auto-research reproduce" not in english_row
    digest = sha256((root / source).read_bytes()).hexdigest()
    assert f"<!-- source-sha256: {digest} -->" in text
    links = re.findall(r"\]\(([^)]+README-en\.md)\)", english_row)
    expected = root / "docs" / Path(row["detail_path"]).with_name("README-en.md")
    assert len(links) == 1 and (root / target).parent.joinpath(links[0]).resolve() == expected.resolve()
    if source.endswith("by-month.md"):
        assert row["published"].startswith("2025-11") and "## 2025-11" in text
        assert "## 2026-11" not in text
    elif source.endswith("by-year.md"):
        assert row["published"].startswith("2026-01") and "## 2026" in text
