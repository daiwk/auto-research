<!-- source-sha256: 52db96c78b0d894a0a8c27c06d3988419c40065b063c49d22646ac55af8036a4 -->
# MobileLLM-R2: connecting pre-training to agent post-training

[简体中文](README.md)

> `review_only`. Full experiments are not reproduced for cost, review DONE. No local model, loss fixture, capability metrics or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [MobileLLM-R2](https://arxiv.org/abs/2611.39870v1); [fixed full text](https://arxiv.org/html/2611.39870v1) |
| Institution | First author Changsheng Zhao; all eight authors: Meta AI, verified on the PDF title page |
| Original publication | 2026-11-29 16:55:26 UTC; reviewed 2026-12-01. Model-repository updates are separate events |
| Author code | [Model repository](https://huggingface.co/facebook/MobileLLM-R2-2.5B), metadata revision `de2f4b43fc62e409848016ee579d19072f93ed12`, includes modeling/configuration and vLLM source; manual gated. [Project](https://facebookresearch.github.io/MobileLLM/R2/). Complete R2 training-chain source was not verified; old [MobileLLM](https://github.com/facebookresearch/MobileLLM) code does not establish it |
| Local adapter / key | `adapter: null`; `mobilellm-r2`; no executable operator |
| Local reproduction code | None created; this directory contains review documentation only |

## Original paper summary

### Background and changes

The recipe recursively selects pre-/mid-training mixtures, adds cross-domain bridge data, predicts post-training readiness, then combines long reasoning and multi-turn agentic SFT before teacher KL distillation. Till-End teacher continuations from student-visited states remain cross-entropy SFT data, distinct from final KL-based OPD.

```mermaid
flowchart LR
 D[Mixtures and bridge data] --> P[1.2T pre-training]
 P --> M[Two mid-training phases]
 M --> S[General and agentic SFT]
 S --> K[Teacher KL on student rollouts]
 P --> R[Early-calibrated readiness]
```

<!-- paper-figure:start -->
### Original paper figure

[![MobileLLM-R2 Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.39870v1#page=3)

Fixed v1 page 3, original figure and complete caption, visually checked; copyright belongs to the authors. [Provenance](assets/provenance.json). This is not an executed local pipeline.
Image from the [original paper](https://arxiv.org/abs/2611.39870v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Core equations

$\Delta_{16,t}=\mathrm{pass}@16_t-\mathrm{pass}@1_t$ measures additional reachable correctness, not behavioral diversity directly. Mixture ranking averages within and then across six categories. A ridge readiness predictor $\hat B_t=R(\mathbf x_t,\Delta_{16,t})$ uses post-trained BFCL calibration only before 500k steps and is frozen for later checkpoints. Coefficient shares are predictive associations, not causal contributions. Final OPD uses full-vocabulary teacher-to-student forward KL on student prefixes, after protocol and trajectory alignment.

### Paper results

Table 9 reports AIME24 59.4%, LiveCodeBench 47.3%, SWE-Bench Verified 30.9%, versus the table's strongest SWE baseline at 15.6%. Not every score leads: BFCL V4 50.6% is below Nemotron's 53.8%. Table 6 shows template alignment alone reaches only 36.8% mean AIME after OPD; 25% teacher rewriting raises it to 54.9%. No production A/B test is reported. M4 Max memory measurements are not phone deployment or safety evidence.

## Local review

### Data and code contract

Only public paper/project/README/model metadata were read. No gated acceptance, weights, datasets or upstream execution. A generic KL or regression kernel is not substituted for the training chain.

### Related mechanisms

[Data Mixing Laws](../../reproductions/2403.16952-data-mixing-laws/README.md) fits mixture-to-loss scaling; this recipe additionally ties data choices to post-training readiness and trajectory support. Equal category averages, learned predictor weights and mixing-law coefficients are not interchangeable. Evaluation contamination must be prevented before data interventions.

### Full experiment and cost

The source pool exceeds 15T tokens/194 sources; one mixture run costs about 2000 CPU-hours and proxy runs each train on 50B tokens. Table 11 uses a 2.49B student and 30B teacher, 1.2T-token/600k-step pre-training on 256 GPUs, then 128-GPU stages including two 105B-token phases and 2.4M/8.8M/812K post-training examples, 32k contexts and up to 30k generated tokens. This exceeds one A100/A30 or Mac: terminal `not_reproduced_high_cost`, review DONE, no automatic retry. No total time, accelerator type or monetary cost is invented.

### Sources

PDF SHA256: `2d17e6ef94dd0d449fa20166cd3832b7281a3d5494e07613046105814d76662c`. Read §§2–5, Tables 6/7/9/11, Appendices D/E and official submission history; not independent validation of every recipe/checkpoint.
