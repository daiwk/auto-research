"""Yuanbao Search v1 document and set utility (Sections 3.1.2–3.1.3, Eqs. 1–9)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import math

import numpy as np


REQUIRES_GPU_VALIDATION = False


@dataclass(frozen=True)
class Rubric:
    criterion_weights: tuple[float, ...]
    subcriteria_counts: tuple[int, ...]
    essential: frozenset[int]
    authority_required: tuple[bool, ...]
    freshness_required: tuple[bool, ...]
    cap: float
    authority_coverage_threshold: float
    freshness_half_life: float
    freshness_sensitivity: float
    freshness_threshold: float
    conflict_penalty: float
    redundancy_penalty: float

    def __post_init__(self):
        weights, counts = self.criterion_weights, self.subcriteria_counts
        if (not weights or len(weights) != len(counts)
            or any(not math.isfinite(w) or w <= 0 for w in weights)
            or not math.isclose(sum(weights), 1., rel_tol=0, abs_tol=1e-9)
            or any(type(n) is not int or n < 1 for n in counts)
            or any(type(i) is not int or i < 0 or i >= len(weights) for i in self.essential)):
            raise ValueError("positive normalized criterion weights and declared subcriteria required")
        for requirement in (self.authority_required, self.freshness_required):
            if len(requirement) != sum(counts) or any(type(v) is not bool for v in requirement):
                raise ValueError("one explicit requirement per subcriterion is required")
        if not (
            0 <= self.cap < self.authority_coverage_threshold <= 1
            and math.isfinite(self.freshness_half_life) and self.freshness_half_life > 0
            and 0 <= self.freshness_sensitivity <= 1 and 0 <= self.freshness_threshold <= 1
            and math.isfinite(self.conflict_penalty) and math.isfinite(self.redundancy_penalty)
            and self.conflict_penalty > self.redundancy_penalty >= 0
        ):
            raise ValueError("invalid utility parameters")

    def weights(self) -> np.ndarray:
        return np.repeat(np.asarray(self.criterion_weights)/self.subcriteria_counts, self.subcriteria_counts)

    def cap_if_missing(self, value: float, covered: np.ndarray) -> float:
        groups = np.split(covered, np.cumsum(self.subcriteria_counts)[:-1])
        return min(value, self.cap) if any(not groups[i].any() for i in self.essential) else value

    def freshness(self, age: float) -> float:
        if not math.isfinite(age) or age < 0:
            raise ValueError("age must be a nonnegative finite value")
        return max(0., 1. - (age/self.freshness_half_life)/2.)


@dataclass(frozen=True)
class DocumentEvidence:
    document_id: str
    matched: tuple[bool, ...]
    contradicts: tuple[bool, ...]
    authority_bonus: float
    age_days: float
    quality_ok: bool


@dataclass(frozen=True)
class DocumentUtility:
    coverage: float
    capped_coverage: float
    freshness: float
    authority_bonus: float
    utility: float


@dataclass(frozen=True)
class SetUtility:
    coverage: float
    conflicts: float
    redundancy: float
    net: float
    utility: float


def _evidence(rubric: Rubric, doc: DocumentEvidence) -> tuple[np.ndarray, np.ndarray]:
    matches, contradictions = np.asarray(doc.matched), np.asarray(doc.contradicts)
    if (not isinstance(doc.document_id, str) or not doc.document_id
        or any(v.dtype != np.bool_ or v.shape != (sum(rubric.subcriteria_counts),)
               for v in (matches, contradictions))
        or not math.isfinite(doc.authority_bonus) or not 0 <= doc.authority_bonus <= 1
        or not math.isfinite(doc.age_days) or doc.age_days < 0 or type(doc.quality_ok) is not bool):
        raise ValueError("explicit typed evidence, authority, age and quality verdict required")
    return matches, contradictions


def document_utility(rubric: Rubric, doc: DocumentEvidence) -> DocumentUtility:
    matched, _ = _evidence(rubric, doc)
    coverage = float(np.clip(rubric.weights() @ matched, 0., 1.))
    capped = rubric.cap_if_missing(coverage, matched)
    fresh = rubric.freshness(doc.age_days)
    multiplier = 1-rubric.freshness_sensitivity*(1-fresh)
    bonus = doc.authority_bonus if capped >= rubric.authority_coverage_threshold else 0.
    utility = float(doc.quality_ok) * float(np.clip(capped*multiplier+bonus, 0., 1.))
    return DocumentUtility(coverage, capped, fresh, bonus, utility)


def set_utility(rubric: Rubric, documents: Sequence[DocumentEvidence]) -> SetUtility:
    if len({doc.document_id for doc in documents}) != len(documents):
        raise ValueError("selected documents must represent a set of unique IDs")
    n = sum(rubric.subcriteria_counts)
    covered = np.zeros(n, dtype=bool)
    match_counts = np.zeros(n, dtype=np.int64)
    conflict_count = 0
    for doc in documents:
        matched, contradicts = _evidence(rubric, doc)
        fresh = rubric.freshness(doc.age_days)
        qualified = (
            matched & doc.quality_ok
            & (~np.asarray(rubric.authority_required) | (doc.authority_bonus > 0))
            & (~np.asarray(rubric.freshness_required) | (fresh >= rubric.freshness_threshold))
        )
        covered |= qualified
        match_counts += matched
        conflict_count += int(contradicts.sum())
    coverage = float(np.clip(rubric.weights() @ covered, 0., 1.))
    conflicts = rubric.conflict_penalty*conflict_count
    redundancy = rubric.redundancy_penalty*int(np.maximum(0, match_counts-1).sum())
    net = float(np.clip(coverage-conflicts-redundancy, 0., 1.))
    return SetUtility(coverage, conflicts, redundancy, net, rubric.cap_if_missing(net, covered))


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("Yuanbao utility diagnostic is CPU-only")
    rubric = Rubric((.6, .4), (2, 1), frozenset({0}), (True, True, False),
                    (True, False, False), .25, .5, 10., .5, .5, .2, .05)
    review = DocumentEvidence(f"review-{seed}", (False, False, True), (False,)*3, .2, 0., True)
    official = DocumentEvidence("official", (True, True, False), (False,)*3, .2, 0., True)
    duplicate = DocumentEvidence("duplicate", (True, False, False), (False, False, True), 0., 30., True)
    single = document_utility(rubric, review)
    joint = set_utility(rubric, [review, official])
    penalized = set_utility(rubric, [review, official, duplicate])
    return {
        "seed": seed, "device": device, "diagnostic_only": True, "evaluation_tier": "l1_mechanism",
        "checks": {
            "essential_cap_blocks_authority": math.isclose(single.utility, .25) and single.authority_bonus == 0.,
            "joint_union": math.isclose(joint.utility, 1.),
            "raw_redundancy_and_conflict": math.isclose(penalized.utility, .75)
            and math.isclose(penalized.coverage, 1.),
            "freshness_half_life": math.isclose(rubric.freshness(10.), .5) and rubric.freshness(20.) == 0.,
        },
        "metrics": {"essential_missing_utility": single.utility, "complementary_set_utility": joint.utility,
                    "contradiction_and_redundancy_utility": penalized.utility},
    }
