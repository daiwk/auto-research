<!-- source-sha256: 0a4ea59a8f28dd11e4527c52a7df7cbb9c73e2bcdd7a49d51237584895ea5938 -->
# APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR

[简体中文](README.md)

> CPU L1 bounded mechanism diagnostic. The full experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.28864v1) · [PDF v1](https://arxiv.org/pdf/2612.28864v1) |
| Institution | Junbin Qiu, HKUST-GZ |
| Original publication date | **2026-12-17** |
| Upstream source code | See the fixed source review in this batch. An absent verified repository is recorded explicitly in the audit. |
| Local adapter / key | `adapter: null`, `apex-projection`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/apex_projection.py` |

## Paper summary

APEX builds a reference-supported accuracy projection from verifier labels, a KL reward-policy coordinate and a prompt-level normalizer.

<!-- paper-figure:start -->
![Original paper figure or table](assets/paper-figure-01.png)

Image from the [fixed paper PDF](https://arxiv.org/pdf/2612.28864v1). Provenance and source hash are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Local reproduction and limits

The local diagnostic computes the projection, coordinate and logistic objective on fixed probabilities. It does not train a language model or run GSM8K/Search-R1. The three-seed CPU run checks the mechanism with explicit synthetic inputs. It does not establish model capability, production impact, or Evolve eligibility.

See [metrics](metrics/component-cpu-seeds42-44.json) and the [Chinese page](README.md) for the full boundary.
