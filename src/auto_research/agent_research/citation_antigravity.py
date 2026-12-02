"""L0 interfaces from Checking Scientific Citations with Antigravity, pp5--6.

Inputs are already verified reference statuses and already segmented source text.
No bibliography matching, extraction, retrieval, NLI or claim truth is implemented.
"""
from __future__ import annotations

from dataclasses import dataclass
from numbers import Integral
from types import MappingProxyType

REQUIRES_GPU_VALIDATION = False
STATUSES = frozenset({"CORRECT", "MINOR_INCONSISTENCY", "MAJOR_INCONSISTENCY", "SKIPPED"})


@dataclass(frozen=True)
class ClaimFlags:
    unambiguously_attributed: bool
    directly_verifiable: bool

    def __post_init__(self):
        if type(self.unambiguously_attributed) is not bool or type(self.directly_verifiable) is not bool:
            raise ValueError("claim flags must be explicit booleans, not inferred truth")


def eligible_for_fulltext(status, claims, *, resource_type="paper"):
    """Paper p6 gate, consuming supplied statuses rather than deciding them."""
    if not isinstance(status, str) or status not in STATUSES:
        raise ValueError("unknown externally verified reference status")
    if not isinstance(resource_type, str) or not resource_type:
        raise ValueError("resource_type")
    if not isinstance(claims, (list, tuple)) or any(not isinstance(c, ClaimFlags) for c in claims):
        raise ValueError("claims must contain explicit ClaimFlags")
    return (resource_type == "paper"
            and status in {"CORRECT", "MINOR_INCONSISTENCY"}
            and any(c.unambiguously_attributed and c.directly_verifiable for c in claims))


@dataclass(frozen=True)
class Paragraph:
    text: str
    sentences: tuple[str, ...]

    def __post_init__(self):
        if not isinstance(self.text, str) or not self.text.strip():
            raise ValueError("source paragraph text")
        if not isinstance(self.sentences, tuple) or not self.sentences:
            raise ValueError("caller must supply segmented source sentences")
        cursor = 0
        for sentence in self.sentences:
            if not isinstance(sentence, str) or not sentence.strip():
                raise ValueError("source sentence text")
            location = self.text.find(sentence, cursor)
            if location < 0:
                raise ValueError("sentences must be verbatim, ordered spans of their paragraph")
            cursor = location + len(sentence)


@dataclass(frozen=True)
class Section:
    title: str
    paragraphs: tuple[Paragraph, ...]
    kind: str = "body"

    def __post_init__(self):
        if (not isinstance(self.title, str) or not isinstance(self.kind, str)
                or self.kind not in {"body", "abstract", "title", "bibliography"}):
            raise ValueError("section metadata")
        if not isinstance(self.paragraphs, tuple) or any(not isinstance(p, Paragraph) for p in self.paragraphs):
            raise ValueError("source paragraphs")


@dataclass(frozen=True)
class EvidenceIndex:
    _texts: object

    def resolve(self, coordinate):
        """Resolve exact paragraph or sentence text; never accept model-written quotes."""
        if not isinstance(coordinate, (tuple, list)) or len(coordinate) not in (2, 3):
            raise ValueError("coordinate must have2 or3 components")
        if any(isinstance(x, bool) or not isinstance(x, Integral) or x < 1 for x in coordinate):
            raise ValueError("coordinates are1-based positive integers")
        key = tuple(int(x) for x in coordinate)
        if key not in self._texts:
            raise ValueError("coordinate is outside the supplied indexed document")
        return self._texts[key]

    def validate_quote(self, coordinate, quote):
        if not isinstance(quote, str) or quote != self.resolve(coordinate):
            raise ValueError("quote is not the exact indexed source text")
        return quote


def build_evidence_index(sections):
    """Index caller-segmented sections in1-based inorder, omitting bibliography.

    Paragraph text is retained separately, so multi-sentence evidence preserves
    original whitespace rather than fabricating a join of sentence strings.
    Identifying section kinds and segmenting text remain upstream responsibilities.
    """
    if not isinstance(sections, (tuple, list)) or any(not isinstance(s, Section) for s in sections):
        raise ValueError("sections")
    texts, section_number = {}, 0
    for section in sections:
        if section.kind == "bibliography":
            continue
        section_number += 1
        for paragraph_number, paragraph in enumerate(section.paragraphs, 1):
            texts[(section_number, paragraph_number)] = paragraph.text
            for sentence_number, sentence in enumerate(paragraph.sentences, 1):
                texts[(section_number, paragraph_number, sentence_number)] = sentence
    return EvidenceIndex(MappingProxyType(texts))


def diagnostic(seed=42, device="cpu"):
    """Small source-interface fixtures, not semantic citation-checking capability."""
    if device != "cpu":
        raise ValueError("CPU-only interface; no CUDA/MPS path")
    if isinstance(seed, bool) or not isinstance(seed, Integral) or not 0 <= seed < 2**32:
        raise ValueError("seed")
    index = build_evidence_index([
        Section("Methods", (Paragraph("A measured value.\nA limitation.", ("A measured value.", "A limitation.")),)),
        Section("References", (Paragraph("Not evidence.", ("Not evidence.",)),), "bibliography"),
    ])
    rejected = False
    try:
        index.validate_quote((1, 1, 1), "A fabricated value.")
    except ValueError:
        rejected = True
    return {"seed": int(seed), "device": "cpu", "evaluation_tier": "l0_interface",
            "diagnostic_only": True, "formal_comparison": False,
            "promotion_eligible": False, "evolve_integrated": False,
            "checks": {
                "verified_checkable_reference_eligible": eligible_for_fulltext("CORRECT", [ClaimFlags(True, True)]),
                "no_claim_no_retrieval": not eligible_for_fulltext("CORRECT", []),
                "unverified_reference_excluded": not eligible_for_fulltext("MAJOR_INCONSISTENCY", [ClaimFlags(True, True)]),
                "sentence_exact": index.resolve((1, 1, 2)) == "A limitation.",
                "paragraph_whitespace_exact": index.resolve((1, 1)) == "A measured value.\nA limitation.",
                "fabricated_quote_rejected": rejected,
            },
            "metrics": {"eligible_fixture_references": 1.0, "indexed_fixture_units": float(len(index._texts))}}
