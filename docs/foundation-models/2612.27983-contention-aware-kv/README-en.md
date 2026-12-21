<!-- source-sha256: 1fba52fdcb71503ef4a3e244f298b2cf8799c9ffe246b370f897cb5de47a86db -->
# Contention-Aware On-Device LLM Inference with Quality-Predicted KV Cache Compression

[简体中文](README.md)

> Review-only entry. The experiment is high cost and is review DONE without reproduction.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.27983v1) · [PDF v1](https://arxiv.org/pdf/2612.27983v1) |
| Institution | Minyoung Go, Samsung Research / mobile systems authors |
| Original publication date | **2026-12-17** |
| Upstream source code | The fixed source review did not treat a generic repository as method-specific source. |
| Local adapter / key | `adapter: null`, `contention-aware-kv`, review-only |
| Local reproduction code | Not implemented. |

## Paper summary

A quality-cost function selects KV compression when co-running workloads create contention on a mobile device.

<!-- paper-figure:start -->
### Original paper figure

[![First-page source snapshot from the original paper](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.27983v1)

Image from page 1 of the [original paper PDF](https://arxiv.org/pdf/2612.27983v1). Copyright remains with the authors. Source and SHA256 are in [provenance](assets/provenance.json).
<!-- paper-figure:end -->

## Cost decision

The paper integrates a mobile runtime, Galaxy S25 measurements and GPU IPC. This is review-only under the local budget. This candidate is review DONE and is outside the automatic implementation and retry queues.

## Evidence boundary

No local training, model call, data download, paid API, production experiment or capability promotion was performed.
