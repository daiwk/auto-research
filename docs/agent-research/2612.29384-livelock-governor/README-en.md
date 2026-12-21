<!-- source-sha256: b00c02143d1af8b9edf448ded857b5edc4aed0f0ca071853cd358c8a5f081c33 -->
# Self-Induced Livelock in LLM Agent Harnesses

[简体中文](README.md)

> CPU L1 bounded mechanism diagnostic. The full experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.29384v1) · [PDF v1](https://arxiv.org/pdf/2612.29384v1) |
| Institution | Xin Xu, Carnegie Mellon University; San Francisco State University |
| Original publication date | **2026-12-17** |
| Upstream source code | See the fixed source review in this batch. An absent verified repository is recorded explicitly in the audit. |
| Local adapter / key | `adapter: null`, `livelock-governor`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/livelock_governor.py` |

## Paper summary

Repeated compaction without observable progress can trap a cooperative harness. A bounded governor detects no-progress epochs and stops forwarding after a fixed bound.

<!-- paper-figure:start -->
![Original paper figure or table](assets/paper-figure-01.png)

Image from the [fixed paper PDF](https://arxiv.org/pdf/2612.29384v1). Provenance and source hash are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Local reproduction and limits

The local diagnostic runs synthetic event traces and the governor contract. It does not run released harnesses or language models. The three-seed CPU run checks the mechanism with explicit synthetic inputs. It does not establish model capability, production impact, or Evolve eligibility.

See [metrics](metrics/component-cpu-seeds42-44.json) and the [Chinese page](README.md) for the full boundary.
