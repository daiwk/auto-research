<!-- source-sha256: 0ceefc8f5d418671d834b52342a0c47b1bf5dd537ccc906d0eb79d5640abeb3a -->
# Closed-Book Thinking: Cutting the Decoding Cost of Long-Context Reasoning with Notes

[简体中文](README.md)

> Review-only entry. The experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.28085v1) · [PDF v1](https://arxiv.org/pdf/2612.28085v1) |
| Institution | Pengyu Li, Author affiliations in fixed PDF |
| Original publication date | **2026-12-17** |
| Upstream source code | The fixed source review did not treat a generic repository as method-specific source. |
| Local adapter / key | `adapter: null`, `closed-book-thinking`, review-only |
| Local reproduction code | Not implemented. |

## Paper summary

The reading protocol records notes and hides document KV blocks during later reasoning to reduce long-context decoding cost.

<!-- paper-figure:start -->
### Original paper figure

[![First-page source snapshot from the original paper](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.28085v1)

Image from page 1 of the [original paper PDF](https://arxiv.org/pdf/2612.28085v1). Copyright remains with the authors. Source and SHA256 are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Cost decision

The paper trains Qwen3.6-27B and Gemma-4-31B with SFT/RL and evaluates KV-read kernels. This is review-only under the local budget. This candidate is review DONE and is outside the automatic implementation and retry queues.

## Evidence boundary

No local training, model call, data download, paid API, production experiment or capability promotion was performed.
