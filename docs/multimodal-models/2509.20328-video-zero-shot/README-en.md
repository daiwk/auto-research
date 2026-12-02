# Video models are zero-shot learners and reasoners

<!-- source-sha256: bf0ea2b6f1b3207071547090d3b1cf879ffc8fd614643d514e4daf53290e389f -->

[简体中文](README.md)

> Historical paper backfill, review only. High cost: not reproduced, review DONE. No local model, task simulator, CPU capability metric or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328v1); [fixed v1](https://arxiv.org/html/2509.20328v1) |
| Authors / institutions | Thaddäus Wiedemer, Yuxuan Li, Paul Vicol, Shixiang Shane Gu, Nick Matarese, Kevin Swersky, Been Kim, Priyank Jaini and Robert Geirhos; all nine Google DeepMind, verified on v1 page1 |
| Original release | **2025-09-24 17:17:27 UTC**, v1, not the PDF header's September25. The abstract also lists v2 on September29; this method review fixes v1. December2,2026 is backfill, not publication |
| Author code | The [project](https://video-zero-shot.github.io/) provides examples. No execution-code repository found in the inspected paper/project; not an exhaustive absence claim. Veo/API weights are not locally available |
| Local adapter / key | `adapter: null`; `video-zero-shot`; `local_operator: null`; no Evolve integration |
| Local code directory | None: review-only documentation, no model/operator directory |

## Original paper summary

### Motivation and changes

The paper asks whether text-to-video generators already solve visual tasks through prompting, rather than adding perception heads. A task image is the initial frame, with a text instruction; Veo2/3 generates pixels, which are extracted and scored under task-specific rules without task-specific weight updates. Perception, modeling, manipulation and reasoning organize the examples. The62 qualitative tasks are not62 matched benchmarks.

```mermaid
flowchart LR
 X[Task image as first frame] --> G[Closed Veo2 or Veo3]
 P[Task text instruction] --> G
 G --> V[Repeated eight-second videos]
 V --> E[Task-specific extraction or human rating]
 E --> S[Single success and oracle multisample coverage]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original Figure1: Veo3 zero-shot tasks](assets/paper-figure-01.png)](https://arxiv.org/pdf/2509.20328v1#page=2)

Image from the [original paper](https://arxiv.org/abs/2509.20328v1); copyright remains with its authors. Complete v1 page2 Figure1 and caption directly rendered and visually checked. [Source, crop and SHA256](assets/provenance.json). Author qualitative ratings are not local success rates.
<!-- paper-figure:end -->

### Mechanism and evaluation limits

Weights stay fixed, with no input-output demonstrations. A task image is not automatically a few-shot example. Section2 uses Vertex AI,720p/24FPS/eight-second outputs, with an LLM prompt rewriter inside the API. The authors treat the pipeline as a black box and check standalone LLM failure on selected tasks; this does not eliminate every possible system confound.

Task criteria judge each generation. Pass@10 is oracle coverage of at least one success in ten attempts, not evidence of a deployable selector finding it. Edges, segmentation, extraction and editing use different frame selection, thresholds and scoring; one pixel-MSE function cannot replace them. Editing additionally uses human ratings and is not governed by the same ten-sample protocol as every other task.

### Published evidence

Section4 quantitatively compares Veo2/3 on seven task families; Section3 illustrates62 qualitative tasks. Veo3's zero-shot behavior is broad but uneven and often below specialized models. Pass@10 versus pass@1 is not deployed-verifier gain. Closed training data prevents excluding benchmark contamination, and prompts/postprocessing matter. No production A/B or local model result is reported.

## Local reproduction

### Data contract and mapping

Source, affiliation, date and cost review only. No Veo call, task download, video generation, code, training, runner or metrics. Deterministic line/color transformations would not implement Veo perception or reasoning.

### Same-topic comparison

[GenCeption](../2607.09024-genception/README-en.md) post-trains a video DiT on supervision, then reads tasks in one clean-latent t=0 pass. This paper instead uses a closed generator for zero-shot solving. [Video models are in-context learners](https://arxiv.org/abs/2611.40122v1) supplies input-output examples in context with fixed weights. Zero-shot prompts, weight adaptation, pure contextual ICL and VIPE's image-editing tool loop are distinct mechanisms, even when all emit pixels.

### Full-campaign cost

**High cost: not reproduced; review DONE.** AppendixB/Table1 lists17,640 quantitative videos across Veo2/3/task arms plus744 qualitative videos(62×12), totaling18,384. Closed API generation and task scoring require additional resources. Full dollar/runtime totals are undisclosed; later Veo3.1 prices and invented GPU-hours are not substituted. No paid calls, model/data downloads, probes, automatic retry or implementation queue on one A100/A30 or a Mac.

### Source review

Read fixed-v1 Sections2–5, AppendixB/Table1 and sampling/scoring passages; visually checked page1/Figure1, not every example across45 pages. Original arXiv time differs from typesetting date. This is historical backfill, not a2026 publication or exhaustive pool review. Batch audit records source hashes and related candidates.
