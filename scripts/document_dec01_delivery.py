"""Record reviewed sources and preserved execution attempts, never run models."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec01-latest"


def load(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def main():
    scope = load(AUDIT / "task-scope.json")
    replay = load(AUDIT / "hybrid-public-outcomes.json")
    reviews = [{"group": g, "review": f"{g}-primary-review.json", "sha256": sha(AUDIT / f"{g}-primary-review.json")}
               for g in ("root", "google", "meta", "post")]
    root_captures = load(ROOT / ".cache/dec01-latest/root-primary/receipts.json")
    for row in root_captures:
        if row["status"] == "captured" and sha(ROOT / row["path"]) != row["sha256"]:
            raise ValueError("primary capture changed")
    alternate = ROOT / ".cache/dec01-latest/root-primary/2611.36946v1-export.pdf"
    if sha(alternate) != "ed1c38f441eafc79a57b898c7d8bfd8f5ace9ce71d09976010facdc58efef22c":
        raise ValueError("alternate fixed MT-STAR source changed")
    root_captures.append({"id": "2611.36946", "url": "https://export.arxiv.org/pdf/2611.36946v1",
        "status": "captured", "path": alternate.relative_to(ROOT).as_posix(), "sha256": sha(alternate),
        "scope": "One alternate official fixed-v1 PDF after preserved standard-route timeout; not a retry loop."})
    dump(AUDIT / "root-source-captures.json", {"schema_version": 1, "receipts": root_captures,
        "historical_identity_capture": load(AUDIT / "selected-source-identities.json"),
        "semantics": "Paper-specific primary sources, separate from13official listing/repository transfer captures."})
    dump(AUDIT / "priority-primary-selection.json", {"schema_version": 1, "reviewed_on": "2026-12-01",
        "review_sources": reviews,
        "selected_papers": [{"paper": r["domain"] + ":" + r["key"], "published_at": r["published_at"],
            "announced_on": r.get("announced_on"), "reviewed_version_url": r["reviewed_version_url"],
            "local_scope": r["evaluation_tier"], "full_experiment_status": r["full_experiment_status"]} for r in scope["papers"]],
        "selection_priority": "Verified Google/Meta affiliations, primary method/cost evidence, then industrial production A/B and affordable defining operators.",
        "industrial_checks": {"omniprerank": "Section5.4 seven-day10%/arm production A/B; resource reduction versus combined LTR+GMV, not LTR alone.",
            "cc-rankmixer": "Five-day music user-cohort A/B, p=.1169/.1575 and business p<.20 criterion; neither p<.05, no unreported broad-deployment claim.",
            "mt-star": "Section5.2/Table7 OC+1.74%/UV_CTCVR+.26%,p<.05; undisclosed traffic fraction/duration/control details not invented.",
            "jev-gr": "Academic SystemOne/JEV application, no production A/B; explicitly not admitted as an industrial exception."},
        "source_correction": {"paper": "agent-research:fuse-evaluator", "scope": "Author code public at pinned Google monorepo commit; original identity and local executable evidence unchanged."},
        "source_limits": ["Finite17paper selection, not method review of2983newcaptures or source exhaustion.",
            "SeeSE3 comes from official source release outside the3541APIpool; original timestamp independently verified.",
            "Names alone do not establish Google/Meta affiliations. Repo pushes are not new paper counts.",
            "Meta listing unavailable and one live API-continuity exception are retained, not no-paper evidence.",
            "Fixed-v1 SeeSE3 full-log/body-frame convention conflicts with initial author implementation; local choice explicitly disclosed.",
            "ADD fixed HTML/figure read despite PDF transport failure; no complete-PDF or embedded-caption claim."],
        "all_sources_exhaustive": False, "watermark_advanced": False,
    })
    attempts = []
    for name in ("frozen-sources.json", "raw-cpu.json", "hybrid-public-outcomes.json"):
        path = AUDIT / "attempt1" / name
        attempts.append({"artifact": path.relative_to(ROOT).as_posix(), "sha256": sha(path)})
    old, new = load(AUDIT / "attempt1/raw-cpu.json"), load(AUDIT / "raw-cpu.json")
    dump(AUDIT / "execution-packaging.json", {"schema_version": 1,
        "initial_source_commit": old["code_commit"], "final_source_commit": new["code_commit"],
        "initial_attempt": "Executed diagnostics passed their then-existing cases but independent review found skipped-coverage and extreme-logit guards needing correction. Preserved as review-superseded, not erased or relabeled final.",
        "preserved_initial_artifacts": attempts,
        "preserved_initial_derived_metrics": ".cache/dec01-latest/attempt1-derived/ (all11original wrappers retained locally)",
        "final_raw_sha256": sha(AUDIT / "raw-cpu.json"),
        "final_replay_sha256": sha(AUDIT / "hybrid-public-outcomes.json"),
        "actual_final_cpu_seconds": new["elapsed_seconds"], "actual_final_replay_seconds": replay["elapsed_seconds"],
        "nominal_seed_checks_unchanged": old["components"] == new["components"],
        "full_model_experiments_executed": False, "accepted_cuda_paths": 0, "cuda_runs": 0,
        "unified_diagnostic_resource_downloads": 0, "model_download_bytes": 0, "paid_api_calls": 0,
        "separate_fixed_outcome_resource_bytes": sum(r["bytes"] for r in replay["public_sources"]),
        "independent_model_seeds_for_replay": 0,
        "interpretation": "Unlicensed public arrays cached only. Full high-cost campaigns not reproduced. Neither synthetic diagnostics nor fixed-outcome reanalysis establish model/agent capability or Evolve integration."})


if __name__ == "__main__":
    main()
