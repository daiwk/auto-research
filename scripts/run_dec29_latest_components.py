"""Freeze or replay the bounded December 29 CPU diagnostics."""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import math
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec29-latest"
PLAN = AUDIT / "preflight.json"


def source_hashes(plan: dict) -> dict[str, str]:
    paths = [Path(__file__).resolve(), PLAN]
    paths.extend(ROOT / "src/auto_research" / row["module"] for row in plan["components"].values())
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def freeze(plan: dict) -> dict:
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True, cwd=ROOT).strip()
    hashes = source_hashes(plan)
    for path, expected in hashes.items():
        data = subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"uncommitted source {path}")
    return {"schema_version": 1, "commit": commit, "source_sha256": hashes}


def validate(row: dict, seed: int) -> None:
    if (
        row["seed"] != seed
        or row["device"] != "cpu"
        or row["diagnostic_only"] is not True
        or row["evaluation_tier"] != "l1_mechanism"
        or not row["checks"]
        or any(v is not True for v in row["checks"].values())
        or not row["metrics"]
        or any(type(v) not in (int, float) or not math.isfinite(v) for v in row["metrics"].values())
    ):
        raise ValueError(f"diagnostic failed for seed {seed}: {row}")


def run(plan: dict, proof: dict) -> dict:
    if (
        proof["source_sha256"] != source_hashes(plan)
        or plan["seeds"] != [42, 43, 44]
        or plan["maximum_cuda_devices"]
        or plan["automatic_retry"]
        or plan["api_calls"]
        or plan["model_and_dataset_downloads"]
        or any(c["cuda"] for c in plan["components"].values())
    ):
        raise ValueError("execution inputs differ from the CPU plan")
    start = time.monotonic()
    results = {}
    for key, spec in plan["components"].items():
        file = Path(spec["module"])
        module = importlib.import_module("auto_research." + ".".join(file.with_suffix("").parts))
        if Path(module.__file__).resolve() != ROOT / "src/auto_research" / file:
            raise ValueError(f"wrong checkout for {key}")
        rows = []
        for seed in plan["seeds"]:
            row = module.diagnostic(seed, device="cpu")
            validate(row, seed)
            rows.append(row)
        results[key] = {"evaluation_tier": "l1_mechanism", "per_seed": rows}
    elapsed = time.monotonic() - start
    if elapsed > plan["maximum_run_seconds"]:
        raise TimeoutError("CPU budget exceeded")
    return {
        "schema_version": 2,
        "batch": plan["batch"],
        "device": "cpu",
        "accelerator": "CPU",
        "seeds": plan["seeds"],
        "code_commit": proof["commit"],
        "source_sha256": proof["source_sha256"],
        "components": results,
        "elapsed_seconds": elapsed,
        "diagnostic_only": True,
        "formal_comparison": False,
        "promotion_eligible": False,
        "evolve_integrated": False,
        "full_experiments_executed": False,
        "pretrained_model_calls": 0,
        "api_calls": 0,
        "automatic_retry": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--freeze", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--proof", type=Path, default=AUDIT / "frozen-sources.json")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("use a new output path to preserve earlier evidence")
    plan = json.loads(PLAN.read_text())
    result = freeze(plan) if args.freeze else run(plan, json.loads(args.proof.read_text()))
    encoded = json.dumps(result, indent=2, allow_nan=False)
    with args.output.open("x") as handle:
        handle.write(encoded + "\n")
    print(args.output, result.get("commit", result.get("elapsed_seconds")))


if __name__ == "__main__":
    main()
