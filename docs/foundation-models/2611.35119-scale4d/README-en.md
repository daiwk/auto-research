<!-- source-sha256: cb38ad7ef95f4b7e4a58766fb89dc1855c1b18b74bd76c91c21324bffd69a0eb -->
# SCALE4D: metric multiview 4D perception and camera-asymmetric self-training

[简体中文](README.md)

> Review only, not reproduced: `deferred_high_cost`, **not reproduced for cost; review DONE**. No local model, geometry fixture, camera interface or GPU probe. The official report was already cost-reviewed on November 26; this adds formal arXiv association, not a reopened training task.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Metric 4D Modeling for Embodied Perception](https://arxiv.org/abs/2611.35119v1), method SCALE4D; [fixed HTML](https://arxiv.org/html/2611.35119v1) |
| Institutions | First author Di Liu, Reality Labs Research, Meta; also University of Virginia, from fixed-v1 bylines |
| Original publication | **arXiv v1 registration: 2026-11-25 19:00:47 UTC**. The [November 26 review](../../research-audits/nov26-latest/scale4d-primary-report.json) already knew an official November 25 report without a verified formal ID or earlier-public UTC. The captured PDF header says November 30 while HTML says November 25; header/creation dates do not replace registration or prove earliest availability |
| Author code | [Repository](https://github.com/facebookresearch/rlr_scale4d), pinned `1b15ab896e68a787d3629b3f2a55537f76fdedb8`, still says code/weights await final legal review. A readable repository/checkpoint link does not establish a released runnable implementation. Repository majority license: CC-BY-NC-4.0; paper: CC-BY-NC-ND-4.0 |
| Local adapter / key | `adapter: null`; `scale4d`; `local_operator: null`, `local_command: null` |
| Local reproduction directory | Not created: review-only documentation, no executable model/operator |

## Original paper summary

### Background and changes

Shared encoding alternates per-view spatiotemporal attention with same-time cross-view attention. Point–time queries reuse scene features to predict metric positions, trajectories and auxiliary outputs. One set of weights supports optional calibration and variable view counts, generalizing from at most three training views to ten at inference. This is neither an action policy nor a JEPA latent predictor.

MCPE runs beside RGB attention. Camera-span regulation stabilizes geometric logits while a separate original-scale embedding preserves physical units. Two-frame tokens supply two ray-frame key/value entries with shared projections; queries use the first frame, and one softmax spans tokens and frames, not separate per-frame normalizations.

```mermaid
flowchart LR
 V[Synchronized multiview RGB] --> E[Within-view and same-time cross-view encoding]
 C[Optional calibrated cameras] --> M[Span regulation plus log-scale MCPE]
 M --> E
 E --> F[Shared scene features]
 Q[Point and target-time queries] --> D[Shared decoder]
 F --> D
 D --> G[Metric geometry and trajectories]
 G --> T[Camera-on EMA teacher targets]
 T --> S[Same RGB camera-off student plus supervised replay]
```

<!-- paper-figure:start -->
### Original paper figure

[![SCALE4D Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35119v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.35119v1#page=2)，版权归原作者所有。Complete original Figure 1 and caption, no scientific edits, visually checked; [provenance](assets/provenance.json). Paper license: CC-BY-NC-ND-4.0. Not local outputs.
<!-- paper-figure:end -->

### Mechanisms and equations

$$
\Delta=\max_{j,k}\|c_j-c_k\|_2,\quad s=\max(1,\Delta/20m),\quad \bar c_j=(c_j-c_{ref})/s,\quad h=LN_{cam}(z)+\Phi(\log s).
$$

The projection $\Phi$ has no bias. Spans up to 20 m retain their metric translations; larger spans are regulated while log-scale remains explicit. Rotations/intrinsics stay unchanged. Camera-on examples with at least 5 cm displacement jointly scale camera translations and 3D targets by $\alpha\sim U(0.8,1.2)$, preserving RGB. Changing only labels or cameras is not this augmentation.

The asymmetric EMA teacher receives calibration; the student sees the same RGB without camera conditioning. Detached targets share a metric frame without GT scale/rigid alignment. Unlabeled distillation and supervised replay are sampled with probabilities 0.1/0.9, with $\theta_T\leftarrow\tau\theta_T+(1-\tau)\theta_S$. Calibration is an extra teacher observation, not future ground truth exposed to the student.

### Paper results

Table 1 reports three-view calibrated, unaligned metric AJ of 54.45/52.18/73.77/65.17 on ADT/HOT3D/DexYCB/DROID. Table 3 separately fits a GT median scale per clip; those scores are not native metric results. At 30k self-training steps, camera-off mean AJ improves 2.52 points over initialization versus 0.65 for symmetric training. These are author results, not local runs. No production A/B or robot closed-loop success evaluation.

## Review and reproduction boundaries

### Same-topic comparison

Reviewed peer [MV-JEPA](../2611.25172-mv-jepa/README.md) predicts held-out-view teacher latents from context views, withholding target-view visual content from student/predictor. SCALE4D explicitly predicts metric geometry and uses optional calibrated scale evidence; its asymmetric student is camera-off. Cross-view latent consistency, metric accuracy and action success are distinct, so a generic multiview loss cannot substitute for either method.

### Full experiment and cost decision

Section 4.2 / PDF page 7 specify 16 H100 GPU nodes, 500k steps, batch 4 per GPU and 48 frames/view at 224×224 with 1–3 views. GPUs per node are unspecified; no 128-GPU or GPU-hour total is invented. Section 4.6 and Experimental Details / page 21 add two H100 nodes, global batch 64 and a 30k-step self-training comparison. Private stereo clips are annotated with FoundationStereo/AllTracker and cross-anchor checks; Table 5 excludes them.

This exceeds one A100/A30-or-Mac capacity/budget. `not_reproduced_high_cost`, `full_experiment_review_done=true`, preserving the November 26 terminal decision. No model/data download, geometry fixture, GPU probe, retry, metrics or Evolve integration; implementation is not required to close this source/cost review.

### Sources and identity

Formal v1 PDF SHA256: `291c3fad162b2eee7ee6e9546da173c0bad7500500f92684774088423e77539c`; HTML: `8e900af1b6dc1d8cb6a506a168bfedce08de4b8421bfa3b36c40d823f4a85bd9`. Earlier official report SHA256 `38f4fda96a23cc6a47218d10bf10594366acd720992c7f4ce2aa62fcd87ba33c` remains separate, not claimed byte-identical. Rechecked formal bylines/method/cost using selected Sections 3–4.3, 4.6 and Experimental Details; first page/Figure 1 visually checked, not every appendix. One 25-second PDF retrieval timeout and one successful bounded source follow-up are recorded, not experimental probes.
