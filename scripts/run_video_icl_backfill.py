"""Run the fixed CPU evaluator slice; never instantiate a video model."""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "docs/research-audits/video-icl-backfill"
BATCH = "2026-12-02-video-icl-history-backfill"
SEEDS = [42, 43, 44]
_spec = importlib.util.spec_from_file_location("_video_icl_runner_base", ROOT / "scripts/run_nov18_latest_components.py")
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)
_base.AUDIT, _base.BATCH = AUDIT, BATCH
config, load = _base.config, _base.load


def execution_files():
    return ["scripts/run_video_icl_backfill.py", "scripts/run_nov18_latest_components.py",
            "scripts/oct18_frozen_sources.py", "docs/research-audits/video-icl-backfill/preflight.json",
            "src/auto_research/multimodal_models/video_icl.py"]


def load_component(name):
    if name != "auto_research.multimodal_models.video_icl":
        raise ValueError("outside fixed CPU evaluator scope")
    namespace = "_video_icl_frozen"
    for suffix, directory in (("", ""), (".multimodal_models", "multimodal_models")):
        if namespace + suffix not in sys.modules:
            package = ModuleType(namespace + suffix)
            package.__path__ = [str(ROOT / "src/auto_research" / directory)]
            sys.modules[namespace + suffix] = package
    qualified = namespace + ".multimodal_models.video_icl"
    if qualified not in sys.modules:
        spec = importlib.util.spec_from_file_location(qualified, ROOT / execution_files()[-1])
        module = importlib.util.module_from_spec(spec)
        sys.modules[qualified] = module
        spec.loader.exec_module(module)
    return sys.modules[qualified]


_base.execution_files = execution_files
_base.importlib = SimpleNamespace(import_module=load_component)
_original_validate = _base.validate_raw


def validate_raw(raw, frozen):
    if raw.get("device") != "cpu":
        raise ValueError("No CUDA path accepted")
    _original_validate(raw, frozen)


_base.validate_raw = validate_raw
source_hashes = _base.source_hashes


if __name__ == "__main__":
    if any(a == "--device=cuda" or (a == "--device" and i + 1 < len(sys.argv) and sys.argv[i + 1] == "cuda")
           for i, a in enumerate(sys.argv)):
        raise SystemExit("CPU-only evaluator scope; no CUDA implementation or receipt claimed")
    _base.main()
