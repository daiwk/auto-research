<!-- source-sha256: ee2122249b451838087351ff166f3b65358ec55d3c8896eda8f02a5073810db8 -->
# Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs

[简体中文](README.md)

> CPU L1 bounded mechanism diagnostic. The full experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.27979v1) · [PDF v1](https://arxiv.org/pdf/2612.27979v1) |
| Institution | Byeongho Yu, POSTECH |
| Original publication date | **2026-12-17** |
| Upstream source code | See the fixed source review in this batch. An absent verified repository is recorded explicitly in the audit. |
| Local adapter / key | `adapter: null`, `rebasis-compression`, CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/rebasis_compression.py` |

## Paper summary

ReBasis adds one rank-one write direction before reading the state, then truncates the small Gram matrix to recover the target recurrent-state rank.

<!-- paper-figure:start -->
![Original paper figure or table](assets/paper-figure-01.png)

Image from the [fixed paper PDF](https://arxiv.org/pdf/2612.27979v1). Provenance and source hash are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Local reproduction and limits

The local diagnostic uses small CPU factors. It does not run a hybrid LLM, fused kernel, benchmark, or GPU decode. The three-seed CPU run checks the mechanism with explicit synthetic inputs. It does not establish model capability, production impact, or Evolve eligibility.

See [metrics](metrics/component-cpu-seeds42-44.json) and the [Chinese page](README.md) for the full boundary.
