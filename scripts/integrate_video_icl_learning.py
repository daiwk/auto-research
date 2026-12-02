"""Append one authored visual-task topic and its four reviewed bilingual papers."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from english_learning_sources import deep_dive_units, question_units, topic_units

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/video-icl-backfill"
DATE = "2026-12-02"
GROUPS = ("google", "related", "meta")
CARD = "multimodal-models/generative-visual-task-solving"


def load(path):
    return json.loads(path.read_text())


def dump(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


def translated(unit, fields):
    if set(fields) != set(unit.fields):
        raise ValueError("English fields differ")
    return {"source_sha256": unit.source_sha256, "reviewed": True, "fields": fields}


def main():
    scope, authored = load(AUDIT / "intake-scope.json"), load(AUDIT / "new-topic.json")
    expected = set(scope["accepted_papers"])
    themes = {p.stem: load(p) for p in (ROOT / "docs/learning/topics").glob("*.json")}
    if any(expected & set(t["papers"]) for theme in themes.values() for t in theme["topics"]):
        raise ValueError("append-once paper membership already exists")
    theme = themes["multimodal-models"]
    topic = authored["topic"] | {"papers": scope["accepted_papers"]}
    if any(t["id"] == topic["id"] for t in theme["topics"]):
        raise ValueError("append-once topic already exists")
    theme["topics"].append(topic)
    bank_path = ROOT / "docs/learning/deep-dives/multimodal-models.json"
    bank = load(bank_path)
    record = authored["deep_heading"] | {"updated": DATE, "reviewed_papers": scope["accepted_papers"],
        "comparisons": [], "analysis": [], "questions": [], "updates": []}
    paths = {r["domain"] + ":" + r["key"]: ROOT / "docs" / r["detail_path"]
             for r in load(ROOT / "docs/research-manifest.json")["papers"]}
    outputs, seen, proposals, translations = {}, set(), [], {}
    for group in GROUPS:
        bundle = load(AUDIT / f"{group}-authored-bundle.json")
        papers, english = bundle["papers"], bundle["english_question_units"]
        if seen & set(papers):
            raise ValueError("duplicate paper ownership")
        seen.update(papers)
        units = question_units({k: v["questions"] for k, v in papers.items()})
        if set(english) != set(units) or len(units) != 4 * len(papers):
            raise ValueError("four reviewed bilingual questions required per paper")
        for key, unit in units.items():
            if english[key] != translated(unit, english[key]["fields"]):
                raise ValueError("stale or unreviewed English question")
        outputs[ROOT / f"docs/learning/questions/video-icl-{group}.json"] = {"schema_version": 1, "papers": papers}
        outputs[ROOT / f"docs/en/learning/translations/qa-video-icl-{group}.json"] = {"schema_version": 1, "units": english}
        proposals.extend(load(AUDIT / f"deep-dive-proposals-{group}.json")["proposals"])
    if seen != expected or len(proposals) != len(expected) or {p["paper"] for p in proposals} != expected:
        raise ValueError("accepted learning scope differs")
    for row in proposals:
        if row["target_card"] != CARD or not set(row["source_revisions"]) <= expected:
            raise ValueError("peer outside new topic")
        if len(row["source_revisions"]) < 2 or set(row["source_revisions"]) != set(row["english_source_revisions"]):
            raise ValueError("both languages of at least two peers required")
        for identity, digest in row["source_revisions"].items():
            if hashlib.sha256(paths[identity].read_bytes()).hexdigest() != digest:
                raise ValueError("Chinese peer changed: " + identity)
            if hashlib.sha256(paths[identity].with_name("README-en.md").read_bytes()).hexdigest() != row["english_source_revisions"][identity]:
                raise ValueError("English peer changed: " + identity)
        for field in ("analysis", "question", "update"):
            if not set(row[field]["papers"]) <= set(row["source_revisions"]):
                raise ValueError("unfingerprinted peer")
        if row["update"]["date"] != DATE or row["paper"] not in row["update"]["papers"]:
            raise ValueError("wrong update date or identity")
        ai, ui = len(record["analysis"]), len(record["updates"])
        record["comparisons"].append({"paper": row["paper"], **row["comparison"]})
        record["analysis"].append(row["analysis"])
        record["questions"].append(row["question"])
        record["updates"].append(row["update"] | {"source_revisions": {k: row["source_revisions"][k] for k in row["update"]["papers"]}})
        units = deep_dive_units({CARD: record})
        en = row["english"]
        for key, fields in {
            f"dive/{CARD}/comparison/{row['paper']}": en["comparison"],
            f"dive/{CARD}/analysis/{ai}": en["analysis"],
            f"dive/{CARD}/question/{row['question']['id']}": en["question"],
            f"dive/{CARD}/update/{DATE}/{ui}": {"summary": en["update"]},
        }.items():
            translations[key] = translated(units[key], fields)
    units = deep_dive_units({CARD: record})
    translations[f"dive/{CARD}"] = translated(units[f"dive/{CARD}"], authored["english_deep_heading"])
    bank["topics"][topic["id"]] = record
    outputs[bank_path] = bank
    outputs[ROOT / "docs/learning/topics/multimodal-models.json"] = theme
    topic_sources = topic_units([theme])
    prefix = "theme/" + CARD
    en = authored["english"]
    outputs[ROOT / "docs/en/learning/translations/topic-video-icl.json"] = {"schema_version": 1, "units": {
        prefix: translated(topic_sources[prefix], {k: en[k] for k in topic_sources[prefix].fields}),
        prefix + "/self-test": translated(topic_sources[prefix + "/self-test"], en["self_test"])}}
    outputs[ROOT / "docs/en/learning/translations/dive-video-icl.json"] = {"schema_version": 1, "units": translations}
    for path in outputs:
        if path.name not in {"multimodal-models.json"} and path.exists():
            raise ValueError("append-once output exists: " + str(path))
    for path, payload in outputs.items():
        dump(path, payload)
    print(json.dumps({"new_topic": CARD, "bilingual_questions": 4 * len(seen), "same_topic_updates": len(proposals)}))


if __name__ == "__main__":
    main()
