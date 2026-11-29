"""Verify the fixed Nov09 evidence after one reviewed factual catalog correction.

This is not a relaxed source verifier. The original 13-file hash map and Git
proof remain authoritative, including the exact original catalog blob. Only the
Nov29 reviewed code/code_status/cost_assessment replacement is accepted for that
one catalog file; every other JSON value and every execution-file byte must
remain unchanged. Verification is offline and does not rerun any component.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Mapping

from oct18_frozen_sources import _current, verify_sources

HISTORICAL_COMMIT = "9e7827e38009b1f5d7333c3f1139e1f27f4c15cd"
SPEC_PATH = "src/auto_research/paper_specs/catalog/agent-research/verified-quantum-wiki.json"
CORRECTION_PATH = "docs/research-audits/nov29-latest/quantum-source-correction.json"
FACT_FIELDS = frozenset({"code", "code_status", "cost_assessment"})
APPROVED_FACTS_SHA256 = "0ee1b5998657f78ba471077f70c9154acd70026ac1e430a04759324e6c670f42"
HISTORICAL_HASHES = {
    "scripts/run_nov09_components.py": "90b27c91333e1762269aa3e5369ba23d84e74af59d1c9fbbb30619c12ac18ebf",
    "scripts/oct18_frozen_sources.py": "da08355049c1f6b5184ee659643c9be9decedf2041ef6a87a3dce2e4582e385a",
    "scripts/curate_nov04_components.py": "d390b21757809ed0e8a4a6a2441f92073447965a341cbd33aeece73bc0c4f050",
    "scripts/run_nov04_components.py": "61d35d574d9561e4611d2647174b8a6af07fabf8c30b6909e21e253542cf4336",
    "docs/research-audits/nov09-atom-increment/preflight.json": "b87057ca049fdf855d3389b53a4a3bbf147b724684c156014353bbc52fe18e43",
    "src/auto_research/agent_research/verified_quantum_wiki.py": "9eacc4874d9f9e6ed068f11bc8bf8f7afa876555c731c442e40548f2813e30e4",
    "src/auto_research/foundation_models/e_means.py": "0b57d3b779508e288f8604de54bedb72a64348429ece2ebb10fbf6d5c93563bc",
    "src/auto_research/agent_research/engram_consolidation.py": "f6632e88509a5fe7ee1da4f8af6ccc94d4f623b541c146221552ee85326f4b30",
    "src/auto_research/post_training/rcea.py": "b663756ec3e6fdf490dcab15a02df3d4fe3403f691bebbfbeab00ca891a86802",
    SPEC_PATH: "ebd7c5668b5700e878e1cdac876f2af517adf876787b776c7b216c12f06f2286",
    "src/auto_research/paper_specs/catalog/foundation-models/e-means.json": "b05f8a1382b2a40a40449c61a2cac5d7312b8219e036d31ebd7db0ba1ba0c10f",
    "src/auto_research/paper_specs/catalog/agent-research/engram-consolidation.json": "563364e390d068516fa3b5775c3ede63ac577e6d1bb446acc330ea116eaebc57",
    "src/auto_research/paper_specs/catalog/post-training/rcea.json": "a1564ef089be6f6d14a355fd850d93c303b23c9ae50ceb6866b83cdac6e07afe",
}

# Exact UTF-8 bytes from HISTORICAL_COMMIT:SPEC_PATH, not regenerated JSON.
# The old SHA256 and the original commit/tree proof independently bind this blob.
_HISTORICAL_SPEC = (
    "{\n"
    "  \"domain\": \"agent-research\",\n"
    "  \"key\": \"verified-quantum-wiki\",\n"
    "  \"title\": \"Discovering formally verified quantum programs with AI\",\n"
    "  \"paper_url\": \"https://arxiv.org/abs/2611.09822v1\",\n"
    "  \"reviewed_version\": \"v1\",\n"
    "  \"reviewed_version_url\": \"https://arxiv.org/html/2611.09822v1\",\n"
    "  \"detail_path\": \"agent-research/2611.09822-verified-quantum-wiki/README.md\",\n"
    "  \"topic\": [\"Harness 与自我改进\", \"形式验证\", \"跨团队共享 wiki\"],\n"
    "  \"first_author\": \"Sergey Shirobokov\",\n"
    "  \"first_author_affiliation\": \"Google DeepMind\",\n"
    "  \"verified_priority_organizations\": [\"Google DeepMind\", \"Google Quantum AI\"],\n"
    "  \"published\": \"2026-11-06\",\n"
    "  \"published_at\": \"2026-11-06T18:08:06Z\",\n"
    "  \"code\": null,\n"
    "  \"code_status\": \"本篇量子 Lean 库、冻结问题规范和已验证解未发布；v1 Code availability 声明稍后开源。通用 leanprover/comparator 是已有外部依赖，不是本篇完整代码。\",\n"
    "  \"adapter\": null,\n"
    "  \"priority\": \"P0\",\n"
    "  \"priority_reason\": \"Google DeepMind/Quantum AI 的形式验证多团队发现；核实正文与附录 B/C，独立验证与知识合并边界可低成本实现。\",\n"
    "  \"review_done\": true,\n"
    "  \"implementation_status\": \"component_only\",\n"
    "  \"evaluation_tier\": \"l1_mechanism\",\n"
    "  \"diagnostic_only\": true,\n"
    "  \"promotion_eligible\": false,\n"
    "  \"evolve_integrated\": false,\n"
    "  \"requires_gpu_validation\": false,\n"
    "  \"gpu_validation_passed\": false,\n"
    "  \"local_operator\": \"auto_research.agent_research.verified_quantum_wiki.admit\",\n"
    "  \"local_command\": \"PYTHONPATH=src python -c 'from auto_research.agent_research.verified_quantum_wiki import diagnostic; print(diagnostic(42, device=\\\"cpu\\\"))'\",\n"
    "  \"full_experiment_status\": \"not_reproduced_high_cost\",\n"
    "  \"full_experiment_review_done\": true,\n"
    "  \"review_resolution\": \"not_reproduced_high_cost\",\n"
    "  \"automatic_retry\": false,\n"
    "  \"automatic_implementation_queue\": false,\n"
    "  \"cost_assessment\": {\n"
    "    \"source_url\": \"https://arxiv.org/html/2611.09822v1\",\n"
    "    \"source_location\": \"Sections 1.1–1.2, 2.6, Code availability, Appendices B–D\",\n"
    "    \"available_resource\": \"local Mac or one NVIDIA A100/A30\",\n"
    "    \"model_scale\": \"heterogeneous multi-team LLM search and proof construction; model identities and aggregate token/API budget not fully specified\",\n"
    "    \"data_scale\": \"five quantum problems, shared QHL Lean library, fixed specifications and verified solutions not yet released\",\n"
    "    \"estimated_cost_basis\": \"multi-application repeated agent/proof search cannot be established as affordable within the bounded single-device budget; no defensible hour/dollar estimate and no costly probe launched\",\n"
    "    \"decision\": \"完整实验成本过高，不复现（审查 DONE）；只实现零模型调用 CPU admission 边界，公开材料缺失单独记录，不用夹具替代 Lean 验证\"\n"
    "  },\n"
    "  \"summary\": \"在冻结量子 Hoare 逻辑规范下，异构团队搜索程序与证明；干净沙箱外部核验后将成本足够改善或代码显著缩短且成本更低的解并入共享 wiki。\",\n"
    "  \"fidelity_note\": \"精确执行附录 C 的默认 >=5% 成本改善，或 >=20% 代码缩短且严格降低成本；附录 B 验证由可信调用方的 typed 外部结果提供。本地检查 spec/artifact/metric/cost 绑定与所报公理集合，但不验证 Lean、不鉴别 receipt 真伪、不生成量子程序、不执行共享仓库原子合并。L1 synthetic admission diagnostics only.\"\n"
    "}\n"
).encode("utf-8")


def _json_object(raw: bytes) -> dict:
    def pairs(items):
        value = {}
        for key, item in items:
            if key in value:
                raise ValueError("duplicate JSON key in historical compatibility input")
            value[key] = item
        return value

    def constant(_):
        raise ValueError("non-finite JSON number in historical compatibility input")

    try:
        value = json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("invalid JSON in historical compatibility input") from exc
    if not isinstance(value, dict):
        raise ValueError("historical compatibility input must be a JSON object")
    return value


def _canonical(value: dict) -> bytes:
    # JSON encoding is type-sensitive: False != 0 and 1 != 1.0 here.
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def verify_nov09_sources(root: Path, commit: str, hashes: Mapping[str, str], proof: dict) -> None:
    """Verify only the Nov09 snapshot or its exact reviewed Nov29 factual patch.

    Original proof/metrics are never rewritten. For the patched catalog, use
    original bytes in a disposable mirror and invoke the unchanged strict
    verifier over all 13 sources. Other current source bytes are copied exactly.
    """
    if commit != HISTORICAL_COMMIT or not isinstance(hashes, Mapping) or dict(hashes) != HISTORICAL_HASHES:
        raise ValueError("compatibility is limited to the complete original Nov09 source scope")
    if hashlib.sha256(_HISTORICAL_SPEC).hexdigest() != HISTORICAL_HASHES[SPEC_PATH]:
        raise ValueError("original Nov09 catalog snapshot differs")
    current = {path: _current(root, path) for path in HISTORICAL_HASHES}
    if current[SPEC_PATH] != _HISTORICAL_SPEC:
        original = _json_object(_HISTORICAL_SPEC)
        actual = _json_object(current[SPEC_PATH])
        correction = _json_object(_current(root, CORRECTION_PATH))
        patch = correction.get("catalog_updates")
        if (correction.get("paper") != "agent-research:verified-quantum-wiki"
                or not isinstance(patch, dict) or set(patch) != FACT_FIELDS
                or hashlib.sha256(_canonical(patch)).hexdigest() != APPROVED_FACTS_SHA256):
            raise ValueError("reviewed Nov29 factual patch differs")
        if _canonical(actual) != _canonical(original | patch):
            raise ValueError("current catalog differs outside the exact reviewed factual correction")
    with TemporaryDirectory(prefix="nov09-source-verification-") as directory:
        mirror = Path(directory)
        for path, raw in current.items():
            target = mirror / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(_HISTORICAL_SPEC if path == SPEC_PATH else raw)
        verify_sources(mirror, commit, hashes, proof)
