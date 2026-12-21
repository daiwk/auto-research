"""Run the bounded CPU mechanisms selected from the Dec21 intake."""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec21-latest"
BATCH = "2026-12-21-latest-components"
SEEDS = [42, 43, 44]


def load(path: Path):
    return json.loads(path.read_text())


def config():
    value = load(AUDIT / "preflight.json")
    if value["batch"] != BATCH or value["seeds"] != SEEDS or value["automatic_retry"]:
        raise ValueError("invalid fixed batch scope")
    return value


def execution_files():
    cfg = config()
    return [
        "scripts/run_dec21_latest_components.py",
        "docs/research-audits/dec21-latest/preflight.json",
        *("src/auto_research/" + row["module"] for row in cfg["components"].values()),
    ]


def source_hashes():
    return {path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest() for path in execution_files()}


def validate(row, key, seed):
    cfg = config()["components"][key]
    if (
        row.get("seed") != seed
        or row.get("device") != "cpu"
        or row.get("diagnostic_only") is not True
        or row.get("evaluation_tier") != cfg["evaluation_tier"]
        or not row.get("checks")
        or any(value is not True for value in row["checks"].values())
        or not row.get("metrics")
        or any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in row["metrics"].values())
    ):
        raise ValueError(f"invalid diagnostic {key} seed {seed}")


def write_new(path: Path, value):
    if path.exists():
        raise ValueError(f"refusing to overwrite evidence {path}")
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze", action="store_true")
    parser.add_argument("--source-commit")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--frozen-proof", type=Path, default=AUDIT / "frozen-sources.json")
    args = parser.parse_args()
    cfg = config()
    hashes = source_hashes()
    if args.freeze:
        import subprocess
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
        write_new(args.frozen_proof, {"schema_version": 1, "commit": commit, "source_sha256": hashes})
        print(json.dumps({"commit": commit, "files": len(hashes)}))
        return
    if args.output is None or args.source_commit is None:
        parser.error("--output and --source-commit are required")
    frozen = load(args.frozen_proof)
    if frozen["commit"] != args.source_commit or frozen["source_sha256"] != hashes:
        raise ValueError("source drift since freeze")
    started = time.monotonic()
    components = {}
    for key, row in cfg["components"].items():
        module = importlib.import_module("auto_research." + row["module"][:-3].replace("/", "."))
        per_seed = []
        for seed in SEEDS:
            result = module.diagnostic(seed, device="cpu")
            validate(result, key, seed)
            per_seed.append(result)
        components[key] = {"evaluation_tier": row["evaluation_tier"], "per_seed": per_seed}
    elapsed = time.monotonic() - started
    if elapsed > cfg["maximum_run_seconds"]:
        raise TimeoutError("bounded CPU budget exceeded")
    raw = {
        "schema_version": 2,
        "batch": BATCH,
        "seeds": SEEDS,
        "device": "cpu",
        "accelerator": "CPU",
        "source_sha256": frozen["source_sha256"],
        "code_commit": frozen["commit"],
        "components": components,
        "elapsed_seconds": elapsed,
        "diagnostic_only": True,
        "formal_comparison": False,
        "promotion_eligible": False,
        "evolve_integrated": False,
        "full_experiments_executed": False,
        "pretrained_model_calls": 0,
        "api_calls": 0,
        "automatic_retry": False
    }
    write_new(args.output, raw)
    print(json.dumps({"components": len(components), "runs": len(components) * len(SEEDS), "elapsed_seconds": elapsed}))


if __name__ == "__main__":
    main()
