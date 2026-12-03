"""Rebind this batch's reviewed wording/format changes, never execution evidence.

Only accepted Dec04 pages and Dec04 learning-update provenance may change.
Existing peer write-ups, translation fields, questions, old-date updates and
frozen algorithm/results are not rewritten. No translation is generated here.
"""
from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re

from english_learning_sources import deep_dive_units

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec04-latest"


def load(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    expected = set(load(AUDIT / "intake-scope.json")["accepted_papers"])
    manifest = {r["domain"] + ":" + r["key"]: r for r in load(ROOT / "docs/research-manifest.json")["papers"]}
    paths = {k: ROOT / "docs" / r["detail_path"] for k, r in manifest.items()}
    outputs, documents, found = {}, {}, set()
    for group in ("google", "meta", "other"):
        path = AUDIT / f"paper-proposals-{group}.json"
        proposal = load(path)
        for row in proposal["papers"].values():
            identity = row["domain"] + ":" + row["key"]
            if identity not in expected or identity in found:
                raise ValueError("scope/ownership drift")
            found.add(identity)
            cn, en = paths[identity], paths[identity].with_name("README-en.md")
            chinese_hash = digest(cn)
            text, count = re.subn(r"(?m)^<!-- source-sha256: [a-f0-9]{64} -->$",
                                 f"<!-- source-sha256: {chinese_hash} -->", en.read_text())
            if count != 1:
                raise ValueError("one existing reviewed English marker required")
            documents[en] = text
            hashes = {"readme_sha256": chinese_hash, "english_readme_sha256": sha256(text.encode()).hexdigest()}
            row.update(hashes)
            spec_path = ROOT / f"src/auto_research/paper_specs/catalog/{row['domain']}/{row['key']}.json"
            spec = load(spec_path)
            for field in hashes:
                spec[field] = hashes[field]
            outputs[spec_path] = spec
        outputs[path] = proposal
    if found != expected:
        raise ValueError("accepted scope incomplete")
    translations_path = ROOT / "docs/en/learning/translations/dive-dec04-latest.json"
    translations = load(translations_path)
    for group in ("google", "meta", "other"):
        path = AUDIT / f"deep-dive-proposals-{group}.json"
        payload = load(path)
        for row in payload["proposals"]:
            for language, field in (("cn", "source_revisions"), ("en", "english_source_revisions")):
                for identity, old_hash in row[field].items():
                    source = paths[identity] if language == "cn" else paths[identity].with_name("README-en.md")
                    current = digest(source) if source not in documents else sha256(documents[source].encode()).hexdigest()
                    if identity not in expected and current != old_hash:
                        raise ValueError("unrelated peer changed")
                    row[field][identity] = current
                row["update"][field] = {k: row[field][k] for k in row["update"]["papers"]}
            theme, topic = row["target_card"].split("/", 1)
            bank_path = ROOT / f"docs/learning/deep-dives/{theme}.json"
            if bank_path not in outputs:
                outputs[bank_path] = load(bank_path)
            record = outputs[bank_path]["topics"][topic]
            matches = [i for i, u in enumerate(record["updates"]) if u["date"] == "2026-12-04"
                       and set(u["papers"]) == set(row["update"]["papers"]) and row["paper"] in u["papers"]]
            if len(matches) != 1:
                raise ValueError("exactly one existing current-date update required")
            i = matches[0]
            for field in ("source_revisions", "english_source_revisions"):
                record["updates"][i][field] = row["update"][field]
            key = f"dive/{row['target_card']}/update/2026-12-04/{i}"
            unit = deep_dive_units({row["target_card"]: record})[key]
            if translations["units"][key]["reviewed"] is not True:
                raise ValueError("existing reviewed translation required")
            translations["units"][key]["source_sha256"] = unit.source_sha256
        outputs[path] = payload
    outputs[translations_path] = translations
    for path, text in documents.items():
        path.write_text(text)
    for path, payload in outputs.items():
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"reviewed_documents": len(found), "execution_sources_changed": False,
                      "translation_fields_changed": False, "old_date_updates_changed": False}))


if __name__ == "__main__":
    main()
