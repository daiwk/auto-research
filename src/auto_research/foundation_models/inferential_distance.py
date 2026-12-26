"""Offline inferential distance on supplied annotations (arXiv:2612.33079v1, §§3–4).

The caller supplies lexical novelty, minimality, source support and inference types.
This evaluator neither infers entailment nor simulates the paper's LLM annotators.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from random import Random

REQUIRES_GPU_VALIDATION = False
INFERENCE_TYPES = ("paraphrase", "common_sense", "specialized_knowledge")


@dataclass(frozen=True)
class Atom:
    """Zero-based, half-open token spans. Type labels are optional, as in §3.3."""

    premise: tuple[int, int]
    hypothesis: tuple[int, int]
    kind: str | None = None


@dataclass(frozen=True)
class Distance:
    distance: int
    type_counts: dict[str, int]


def _span(bounds: tuple[int, int], size: int) -> range:
    start, end = bounds
    if type(start) is not int or type(end) is not int or not 0 <= start < end <= size:
        raise ValueError("expected a nonempty in-bounds token span")
    return range(start, end)


def inferential_distance(
    premise_size: int,
    hypothesis_size: int,
    novel_positions: Iterable[int],
    atoms: Iterable[Atom],
    *,
    entailed: bool,
) -> Distance | None:
    """Count distinct novel atoms, with no length normalization.

    Non-entailed pairs have no distance. As in the authors' parsing.py, spans
    with no novel words do not count. We additionally check the §3.1 partition
    so a missing annotation cannot silently turn into a zero. Premise spans
    may be reused. Novel positions are token occurrences, not vocabulary IDs.
    """
    if type(entailed) is not bool:
        raise ValueError("expected a boolean entailment label")
    if not entailed:
        return None
    if any(type(n) is not int or n < 1 for n in (premise_size, hypothesis_size)):
        raise ValueError("positive token counts required")
    novel = set()
    for index in novel_positions:
        if type(index) is not int or not 0 <= index < hypothesis_size or index in novel:
            raise ValueError("expected unique, in-bounds novel positions")
        novel.add(index)

    counts = dict.fromkeys(INFERENCE_TYPES, 0)
    covered = set()
    distance = 0
    for atom in atoms:
        _span(atom.premise, premise_size)
        positions = novel.intersection(_span(atom.hypothesis, hypothesis_size))
        if not positions:
            continue
        if positions & covered:
            raise ValueError("overlapping claims on a novel token")
        covered.update(positions)
        distance += 1
        if atom.kind is not None:
            if atom.kind not in counts:
                raise ValueError("unknown inference type")
            counts[atom.kind] += 1
    if covered != novel:
        raise ValueError("uncovered novel token")
    return Distance(distance, counts)


def recall_by_distance(rows: Iterable[tuple[Distance | None, bool]]) -> dict[int, float]:
    """§4.3 and Fig. 1: positive predictions / entailed pairs in each observed bin."""
    total, hits = Counter(), Counter()
    for result, predicted_entailed in rows:
        if result is None:
            continue
        if type(predicted_entailed) is not bool:
            raise ValueError("expected a boolean prediction")
        total[result.distance] += 1
        hits[result.distance] += predicted_entailed
    return {d: hits[d] / total[d] for d in sorted(total)}


def diagnostic(seed: int, *, device: str = "cpu") -> dict:
    if device != "cpu":
        raise ValueError("inferential distance diagnostic is CPU-only")

    # Synthetic annotations: "Madrid reached forty degrees" entails
    # "Spain's capital was very hot". Two multi-token atoms, four novel tokens.
    atoms = [
        Atom((0, 1), (0, 2), "specialized_knowledge"),
        Atom((2, 4), (3, 5), "common_sense"),
    ]
    Random(seed).shuffle(atoms)
    result = inferential_distance(4, 5, [0, 1, 3, 4], atoms, entailed=True)
    copied = inferential_distance(4, 4, [], [], entailed=True)
    excluded = inferential_distance(4, 4, [], [], entailed=False)
    recall = recall_by_distance(
        [(result, True), (result, False), (copied, True), (excluded, False)]
    )
    return {
        "seed": seed,
        "device": device,
        "diagnostic_only": True,
        "evaluation_tier": "l1_mechanism",
        "checks": {
            "counts_atoms_not_words": result.distance == 2,
            "typed_once": result.type_counts
            == {"paraphrase": 0, "common_sense": 1, "specialized_knowledge": 1},
            "no_lexical_novelty": copied.distance == 0,
            "undefined_not_zero": excluded is None,
            "stratified_recall": recall == {0: 1.0, 2: 0.5},
        },
        "metrics": {
            "multiword_distance": result.distance,
            "copy_distance": copied.distance,
            "fixture_recall_d2": recall[2],
        },
    }
