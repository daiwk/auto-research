<!-- source-sha256: 65a351496d0085abc5668b3189569a1508be0dfd749cf34e4d690fb1d4d774bb -->
# From Relevance to Decision Value: Low-Overhead Trajectory-Grounded Memory Valuation and Selection for LLM Agents

[简体中文](README.md)

> CPU L1 bounded mechanism diagnostic. The full experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.29081v1) · [PDF v1](https://arxiv.org/pdf/2612.29081v1) |
| Institution | Hao Zhou, Samsung Research America; Samsung Electronics |
| Original publication date | **2026-12-17** |
| Upstream source code | See the fixed source review in this batch. An absent verified repository is recorded explicitly in the audit. |
| Local adapter / key | `adapter: null`, `vam-memory-selection`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/vam_memory_selection.py` |

## Paper summary

VAM estimates trajectory-grounded memory value from the outcome difference between presence and absence, then selects Top-K memories without a learned selector.

<!-- paper-figure:start -->
![Original paper figure or table](assets/paper-figure-01.png)

Image from the [fixed paper PDF](https://arxiv.org/pdf/2612.29081v1). Provenance and source hash are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Local reproduction and limits

The local diagnostic uses an explicit outcome table. It does not call an Agent, construct memories, or read gold plans. The three-seed CPU run checks the mechanism with explicit synthetic inputs. It does not establish model capability, production impact, or Evolve eligibility.

See [metrics](metrics/component-cpu-seeds42-44.json) and the [Chinese page](README.md) for the full boundary.
