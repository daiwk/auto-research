"""Record evidence packaging and source-review provenance, never rerun experiments."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/nov30-latest"


def load(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def main():
    scope = load(AUDIT / "task-scope.json")
    reviews = [{"group": group, "review": f"{group}-primary-review.json", "sha256": sha(AUDIT / f"{group}-primary-review.json")}
               for group in ("root", "google", "meta", "post")]
    dump(AUDIT / "priority-primary-selection.json", {
        "schema_version": 1, "reviewed_on": "2026-11-30", "review_sources": reviews,
        "selected_papers": [{"paper": r["domain"] + ":" + r["key"], "original_published_at": r["published_at"],
                            "reviewed_version_url": r["reviewed_version_url"], "local_scope": r.get("evaluation_tier", "review_only"),
                            "full_experiment_status": r["full_experiment_status"]} for r in scope["papers"]],
        "selection_priority": "Protected Google/Meta primary-affiliation and revision checks, then quantified industrial production evidence and affordable defining mechanisms.",
        "industrial_primary_checks": {"duoformer": "Section4.6 seven-day5% production A/B; private17B rows/32H20 full training not reproduced.",
            "rem": "Section4.3/Table6 two-week5% production A/B; different granularity baselines remain separate. Full teacher/student/service campaign not reproduced.",
            "tesr": "Section3.3/Table4 controlled production A/B,90% confidence intervals; Advanced launch package confounded with other production changes. Private assets unavailable; compute unknown, not fabricated high cost."},
        "identity_policy": "Original release, revision, report-to-arXiv identity association, bulletin membership and capture date remain separate. SWE/Scale4D preserve older source observations and terminal cost decisions.",
        "source_limits": ["No automatic retry of4RROW or JEP-AV coming-soon observations.",
            "Root13 direct transfer receipts and Meta wide32/eight README observations are different bounded queries, not exhaustive organization inventories.",
            "Author-name collisions are resolved by fixed-paper affiliations, not remembered prior employers.",
            "SWE/SCALE4D PDF signature dates differ from HTML/arXiv history; no invented reason or earliest global-publication timestamp.",
            "Conformal fixedv2 is available via export.arxiv.org while standard fixed routes failed; generic current-page caches are not substituted for its method.",
            "Weakness-targeted v4 direct PDF/API differs from cached genericv3 abstract; no mixed-version result.",
            "Full candidate-pool method review and all-source exhaustion are not claimed."],
        "all_sources_exhaustive": False, "watermark_advanced": False,
    })
    old_root = ROOT / ".cache/nov30-latest/post-derived-initial"
    derived = []
    for key, domain, folder in (("abstention-opsd", "post-training", "2611.36016-abstention-opsd"),
                                 ("serf", "foundation-models", "2611.36026-serf"),
                                 ("memory-descendant", "agent-research", "2611.35443-memory-descendant")):
        old = old_root / f"{key}.json"
        current = ROOT / f"docs/{domain}/{folder}/metrics/component-cpu-seeds42-44.json"
        derived.append({"key": key, "preserved_initial_derived": old.relative_to(ROOT).as_posix(), "initial_sha256": sha(old),
                        "canonical_artifact": current.relative_to(ROOT).as_posix(), "canonical_sha256": sha(current),
                        "raw_experiment_repeated": False})
    dump(AUDIT / "execution-packaging.json", {
        "schema_version": 1, "source_commit": load(AUDIT / "frozen-sources.json")["commit"],
        "raw_cpu_sha256": sha(AUDIT / "raw-cpu.json"), "actual_execution_failures": [],
        "packaging_attempt": "Strict put rejected three prematurely derived metric files. They were preserved in a named private directory, then canonical metrics were derived from the identical frozen raw output; no rerun or changed per-seed result.",
        "packaging_differences": "Dataset ID/source wording, claim-policy wrapper and dataset fingerprint packaging were standardized by the unified curator. Aggregate rounding can differ because the shared curator uses its canonical reduction; raw per-seed values remain unchanged.",
        "preserved_derived_files": derived,
    })
    for name, payload in {
        "verification.json": {"schema_version": 1, "status": "verification_in_progress", "ci": "not_submitted", "claims": "No pending check is claimed as passed."},
        "cleanup.json": {"schema_version": 1, "status": "pending_local_generated_site_cleanup", "protected": ["code", "all_results_including_failures", "Git", "fixed_primary_sources", "original_figures", "reusable_data_and_weights", "Codex_sessions"], "remote_tasks_started": 0},
    }.items():
        if not (AUDIT / name).exists():
            dump(AUDIT / name, payload)


if __name__ == "__main__":
    main()
