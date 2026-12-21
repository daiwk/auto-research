<!-- source-sha256: 7d7d89af9e8313b75d40ccd28e47b326e913aa02c2415dea8402d47ddd99fa16 -->
# Consensus-Anchored Expansion for Noise-Resilient Re-ranking

[简体中文](README.md)

> CPU L1 bounded mechanism diagnostic. The full experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.27849v1) · [PDF v1](https://arxiv.org/pdf/2612.27849v1) |
| Institution | Nischal Subedi, University of Delaware; Microsoft |
| Original publication date | **2026-12-17** |
| Upstream source code | See the fixed source review in this batch. An absent verified repository is recorded explicitly in the audit. |
| Local adapter / key | `adapter: null`, `agre-rank`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/agre_rank.py` |

## Paper summary

The method seeds anchors from sparse–dense consensus, expands the query with a weighted centroid, and gates candidates against the original query direction.

<!-- paper-figure:start -->
![Original paper figure or table](assets/paper-figure-01.png)

Image from the [fixed paper PDF](https://arxiv.org/pdf/2612.27849v1). Provenance and source hash are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Local reproduction and limits

The paper reports TREC DL 2021/2022 gains with a 33M cross-encoder. The local diagnostic receives fixed retriever scores and vectors only. The three-seed CPU run checks the mechanism with explicit synthetic inputs. It does not establish model capability, production impact, or Evolve eligibility.

See [metrics](metrics/component-cpu-seeds42-44.json) and the [Chinese page](README.md) for the full boundary.
