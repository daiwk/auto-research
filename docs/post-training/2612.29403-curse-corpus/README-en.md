<!-- source-sha256: cbde6c4c57cddfffccab8aad78d2bf51ded9cdb95d63470c100a5d5595a3b0f5 -->
# Curse of Corpus: Do Models Reason Beyond Counting and Composition?

[简体中文](README.md)

> CPU L1 bounded mechanism diagnostic. The full experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.29403v1) · [PDF v1](https://arxiv.org/pdf/2612.29403v1) |
| Institution | Subrata Ashe, Meta |
| Original publication date | **2026-12-17** |
| Upstream source code | See the fixed source review in this batch. An absent verified repository is recorded explicitly in the audit. |
| Local adapter / key | `adapter: null`, `curse-corpus`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/curse_corpus_audit.py` |

## Paper summary

A_hazard restricts first-error comparisons to the same corpus, position and solution length, isolating corpus-composition and position shortcuts.

<!-- paper-figure:start -->
![Original paper figure or table](assets/paper-figure-01.png)

Image from the [fixed paper PDF](https://arxiv.org/pdf/2612.29403v1). Provenance and source hash are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Local reproduction and limits

The local diagnostic contrasts the restricted metric with pooled AUROC on synthetic scores. It does not train or query a verifier. The three-seed CPU run checks the mechanism with explicit synthetic inputs. It does not establish model capability, production impact, or Evolve eligibility.

See [metrics](metrics/component-cpu-seeds42-44.json) and the [Chinese page](README.md) for the full boundary.
