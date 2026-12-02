"""Append reviewed Google method backfills and one source-fact correction once."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from english_learning_sources import deep_dive_units, question_units

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec01-latest"
DATE = "2026-12-01"
GROUPS = ("root", "google", "meta", "post")
SLUG = "dec01-latest"


def load(path):
    return json.loads(path.read_text())


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def main():
    scope = load(AUDIT / "intake-scope.json")
    expected = set(scope["accepted_papers"])
    outputs, found = {}, set()
    for group in GROUPS:
        bundle = load(AUDIT / f"{group}-authored-bundle.json")
        papers, english = bundle["papers"], bundle["english_question_units"]
        if found & set(papers):
            raise ValueError("duplicate ownership")
        found.update(papers)
        units = question_units({k: v["questions"] for k, v in papers.items()})
        if set(english) != set(units) or len(units) != 4 * len(papers):
            raise ValueError("four question levels with reviewed English required")
        for key, unit in units.items():
            row = english[key]
            if row.get("reviewed") is not True or set(row["fields"]) != set(unit.fields) or row.get("source_sha256") != unit.source_sha256:
                raise ValueError("unreviewed/stale question: " + key)
        outputs[ROOT / f"docs/learning/questions/{SLUG}-{group}.json"] = {"schema_version": 1, "papers": papers}
        outputs[ROOT / f"docs/en/learning/translations/qa-{SLUG}-{group}.json"] = {"schema_version": 1, "units": english}
    if found != expected:
        raise ValueError("authored question scope differs")
    proposals = [r for group in GROUPS for r in load(AUDIT / f"deep-dive-proposals-{group}.json")["proposals"]]
    targets = expected | set(scope["documentation_corrections"])
    if len(proposals) != len(targets) or {r["paper"] for r in proposals} != targets:
        raise ValueError("deep-dive scope differs")
    themes = {p.stem: load(p) for p in (ROOT / "docs/learning/topics").glob("*.json")}
    banks = {p.stem: load(p) for p in (ROOT / "docs/learning/deep-dives").glob("*.json")}
    paths = {p["domain"] + ":" + p["key"]: ROOT / "docs" / p["detail_path"] for p in load(ROOT / "docs/research-manifest.json")["papers"]}
    translations = {}
    for row in proposals:
        paper, card = row["paper"], row["target_card"]
        theme, topic = card.split("/", 1)
        record = banks[theme]["topics"][topic]
        members = next(x for x in themes[theme]["topics"] if x["id"] == topic)["papers"]
        if paper in expected and any(paper in x["papers"] for t in themes.values() for x in t["topics"]):
            raise ValueError("new paper already assigned")
        if paper in scope["documentation_corrections"] and paper not in members:
            raise ValueError("correction moved to an unrelated topic")
        if not set(row["source_revisions"]) - {paper} <= set(members):
            raise ValueError("peer outside topic")
        for identity, digest in row["source_revisions"].items():
            if hashlib.sha256(paths[identity].read_bytes()).hexdigest() != digest:
                raise ValueError("README changed: " + identity)
        for field in ("analysis", "question", "update"):
            if not set(row[field]["papers"]) <= set(row["source_revisions"]):
                raise ValueError("unfingerprinted source")
        if row["update"]["date"] != DATE or paper not in row["update"]["papers"]:
            raise ValueError("update date/scope differs")
        if paper not in members:
            members.append(paper)
        if paper not in record["reviewed_papers"]:
            record["reviewed_papers"].append(paper)
        record["updated"] = DATE
        comparison = {"paper": paper, **row["comparison"]}
        matches = [i for i, value in enumerate(record["comparisons"]) if value["paper"] == paper]
        if len(matches) > 1:
            raise ValueError("duplicate comparison")
        if matches:
            record["comparisons"][matches[0]] = comparison
        else:
            record["comparisons"].append(comparison)
        ai, ui = len(record["analysis"]), len(record["updates"])
        record["analysis"].append(row["analysis"])
        record["questions"].append(row["question"])
        record["updates"].append(row["update"] | {"source_revisions": {k: row["source_revisions"][k] for k in row["update"]["papers"]}})
        units = deep_dive_units({card: record})
        en = row["english"]
        fields = {f"dive/{card}/comparison/{paper}": en["comparison"],
                  f"dive/{card}/analysis/{ai}": en["analysis"],
                  f"dive/{card}/question/{row['question']['id']}": en["question"],
                  f"dive/{card}/update/{DATE}/{ui}": {"summary": en["update"]}}
        for key, value in fields.items():
            if set(value) != set(units[key].fields):
                raise ValueError("English deep fields differ")
            translations[key] = {"source_sha256": units[key].source_sha256, "reviewed": True, "fields": value}
    target = ROOT / f"docs/en/learning/translations/dive-{SLUG}.json"
    outputs[target] = {"schema_version": 1, "units": translations}
    if any(path.exists() for path in outputs):
        raise ValueError("append-once output already exists")
    # A revised existing comparison replaces that single English unit, while
    # dated analyses/questions/updates remain append-only history.
    for path in (ROOT / "docs/en/learning/translations").glob("dive-*.json"):
        old = load(path)
        overlap = set(old.get("units", {})) & set(translations)
        for key in overlap:
            if "/comparison/" not in key:
                raise ValueError("refusing to overwrite historical deep unit")
            old["units"][key] = translations.pop(key)
        if overlap:
            outputs[path] = old
    outputs[target] = {"schema_version": 1, "units": translations}
    outputs.update({ROOT / f"docs/learning/topics/{k}.json": v for k, v in themes.items()})
    outputs.update({ROOT / f"docs/learning/deep-dives/{k}.json": v for k, v in banks.items()})
    for path, value in outputs.items():
        dump(path, value)
    print(json.dumps({"new_bilingual_questions": 4 * len(expected), "same_topic_updates": len(proposals), "new_english_deep_units": len(translations)}))


if __name__ == "__main__":
    main()
