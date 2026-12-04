"""Frozen CPU diagnostics and fixed scored-panel reanalysis, not model runs."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/dec04-latest"
BATCH = "2026-12-04-latest-and-official-release-papers"
SEEDS = [42, 43, 44]
_spec = importlib.util.spec_from_file_location("_dec04_runner_base", ROOT / "scripts/run_nov18_latest_components.py")
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)
_base.AUDIT, _base.BATCH = AUDIT, BATCH
config, load = _base.config, _base.load


def execution_files():
    return ["scripts/run_dec04_latest_components.py", "scripts/run_nov18_latest_components.py",
        "scripts/oct18_frozen_sources.py", "docs/research-audits/dec04-latest/preflight.json",
        *("src/auto_research/" + r["module"] for r in config()["components"].values()),
        "docs/agent-research/2612.04148-crossirt/assets/frozen-48x7-scores.csv",
        "docs/agent-research/2612.04148-crossirt/assets/model-panel.csv"]


def load_component(name):
    relative = name.removeprefix("auto_research.")
    path = relative.replace(".", "/") + ".py"
    if not name.startswith("auto_research.") or path not in {r["module"] for r in config()["components"].values()}:
        raise ValueError("import outside accepted CPU source scope")
    namespace, parts = "_dec04_frozen", relative.split(".")
    for i in range(len(parts)):
        parent = ".".join([namespace, *parts[:i]])
        if parent not in sys.modules:
            package = ModuleType(parent)
            package.__path__ = [str(ROOT / "src/auto_research" / "/".join(parts[:i]))]
            sys.modules[parent] = package
    qualified = namespace + "." + relative
    if qualified not in sys.modules:
        spec = importlib.util.spec_from_file_location(qualified, ROOT / "src/auto_research" / path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[qualified] = module
        spec.loader.exec_module(module)
    return sys.modules[qualified]


_base.execution_files = execution_files
_base.importlib = SimpleNamespace(import_module=load_component)
_original_validate = _base.validate_raw


def validate_raw(raw, frozen):
    if raw.get("device") != "cpu":
        raise ValueError("No CUDA implementation accepted")
    _original_validate(raw, frozen)


_base.validate_raw = validate_raw
source_hashes = _base.source_hashes


if __name__ == "__main__":
    if "--device=cuda" in sys.argv or any(a == "--device" and b == "cuda" for a, b in zip(sys.argv, sys.argv[1:])):
        raise SystemExit("CPU-only scope; no GPU path/receipt claimed")
    _base.main()
