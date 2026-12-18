"""DRIC-Agent fixed-assessment data repair acceptance contract."""

from __future__ import annotations

REQUIRES_GPU_VALIDATION = False


def repair_disposition(
    adopted_failures: frozenset[str],
    candidate_failures: frozenset[str],
    *,
    adopted_version: str,
    candidate_version: str,
    structural_valid: bool,
    complete: bool,
    reevaluated_failures: frozenset[str],
) -> str:
    """Equation 4: strict subset under identical assessment conditions."""
    if (
        not adopted_version
        or not candidate_version
        or any(type(x) is not bool for x in (structural_valid, complete))
    ):
        raise ValueError("explicit assessment version and verdicts required")
    if adopted_version != candidate_version:
        return "rebaseline"
    if not structural_valid or not complete or not adopted_failures <= reevaluated_failures:
        return "retain"
    if candidate_failures < adopted_failures:
        return "adopt"
    return "retain"


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("DRIC repair diagnostic is CPU-only")
    common = dict(
        adopted_version="v1",
        candidate_version="v1",
        structural_valid=True,
        complete=True,
        reevaluated_failures=frozenset({"a", "b"}),
    )
    old = frozenset({"a", "b"})
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "strict_improvement": repair_disposition(old, frozenset({"a"}), **common) == "adopt",
            "no_new_failure": repair_disposition(old, frozenset({"c"}), **common) == "retain",
            "complete_recheck": repair_disposition(
                old, frozenset(), **(common | {"complete": False})
            )
            == "retain",
            "version_not_progress": repair_disposition(
                old, frozenset(), **(common | {"candidate_version": "v2"})
            )
            == "rebaseline",
        },
        "metrics": {"initial_failures": len(old), "accepted_failures": 1},
    }
