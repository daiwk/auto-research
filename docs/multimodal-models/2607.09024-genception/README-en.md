# GenCeption: adapting video generation into single-pass generalist perception

<!-- source-sha256: 176b8e9c33df1742d9d23f8eae6ef06e3626d3e626f3609afcdfdd52176ce49d -->

[简体中文](README.md)

> Historical backfill, review only. High cost: not reproduced, review DONE. No local DiT, RGB task substitute, CPU capability metric or Evolve operator.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Video Generation Models are General-Purpose Vision Learners](https://arxiv.org/abs/2607.09024v1), method GenCeption; [fixed v1](https://arxiv.org/html/2607.09024v1) |
| Institutions | Letian Wang: Google DeepMind/University of Toronto;12 authors include Google DeepMind, Toronto, UCL, Oxford, MIT and Lund. Steven Waslander is Toronto only, verified from PDF superscripts rather than malformed HTML associations |
| Original release | **2026-07-10 01:09:06 UTC**, v1, not the PDF's July13 header. December2,2026 is historical backfill |
| Author code | The [project](https://genception.github.io/) links [google-deepmind/representations4d](https://github.com/google-deepmind/representations4d). Captured author README lists GenCeption/demo and1.3B/14B checkpoints. Release provenance only; no installation or execution, and an upstream link is not local implementation |
| Local adapter / key | `adapter: null`; `genception`; `local_operator: null`; no Evolve integration |
| Local code directory | None: review-only documents, no model/loss-proxy directory |

## Original paper summary

### Motivation and changes

GenCeption does not temporarily specify tasks to an off-the-shelf generator through demonstrations. It supervised-post-trains WAN2.1 for multiple perception tasks, retaining native VAE/text/DiT structure, replacing iterative generation with one-pass perception and unifying targets/objectives. RGB layouts or a negation function alone cannot replace the trained network.

```mermaid
flowchart LR
 V[RGB input video] --> E[Frozen VAE encoding]
 E --> D[Post-trained DiT clean latent t0]
 T[Task text prompt] --> D
 D --> N[Negate velocity output]
 N --> R[Shared VAE dense decoding]
 Q[Per-frame learnable tokens] --> D
 D --> M[Sparse tokens and MLP coordinates]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original GenCeption Figure4](assets/paper-figure-01.png)](https://arxiv.org/pdf/2607.09024v1#page=6)

Image from the [original paper](https://arxiv.org/abs/2607.09024v1); copyright remains with its authors. Complete v1 page6 Figure4 and caption directly rendered and visually reviewed. [Source, crop and SHA256](assets/provenance.json). The diagram does not imply a locally implemented model.
<!-- paper-figure:end -->

### Equations and training contract

Section3.2 uses the original Rectified Flow convention $v=\epsilon-x_0$: feed clean video latents at t=0, run once and negate DiT output. This sign/time convention is not a universal diffusion interface:

$$
z_{in}=E_{VAE}(V),\qquad \hat z=-\mathrm{DiT}_{\theta}(z_{in},t=0,e_{text}),\qquad \hat Y=D_{VAE}(\hat z).
$$

Dense tasks encode depth/segmentation/normals in three-channel RGB and use latent L2 supervision. Six-channel camera raymaps are spatially packed into central/peripheral regions, not truncated. Sparse outputs use a learnable token per frame and an MLP. Spatial RoPE positions are learned; temporal positions interpolate into compressed latent time. Sparse supervision uses output-space L2.

Depth is normalized by per-video scene median, then mapped as $d'=\mathrm{clip}(\alpha\log(d+1),0,1)$. Task customization moves into representation and data mixtures, not an undeclared scale-invariant loss. Relative normalized depth is not unconditional metric depth, and arbitrary constants cannot replace unknown encodings. Training clips gradients and drops batches with excessively large norms.

### Published evidence

The paper compares dense/sparse tasks and pretraining paradigms, reporting single-pass transfer and preliminary data/model scaling. Its7–500× downstream-data comparison excludes foundation pretraining and is not500× less total data. Synthetic-human to real/animal transfer is post-training OOD generalization, not absence of perception training or inference-time ICL. No production A/B or local result.

## Local reproduction

### Data contract and mapping

Source, formula and cost review only. No checkpoint,VAE,DiT,sparse-token training,synthetic generator or evaluator; no run command or metrics. RGB transforms, fake latents or missing-backbone fixtures do not implement the defining algorithm.

### Same-topic comparison

[Video models are zero-shot learners and reasoners](../2509.20328-video-zero-shot/README-en.md) prompts fixed Veo weights through generation. GenCeption changes weights through supervised post-training and uses single-pass perception. [Later video ICL](https://arxiv.org/abs/2611.40122v1) puts input-output examples in context rather than gradients; VIPE edits task images through tools. These all concern generative visual task solving but differ in weight updates, call chains and selector information. Unmatched tables do not establish a ranking.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Fixed-v1 implementation uses256 v6e TPUs,batch64,15,000steps,81frames at480×832/24FPS and WAN2.1. Synthetic preparation uses800 RenderPeople assets and200 CMU motions for7,500 videos, plus TartanAir,VirtualKITTI,MVSSynth and referring-segmentation data. Asset rights and preprocessing add costs. No total GPU-hour/dollar conversion is invented. No model,asset/data download,probe or automatic retry on one A100/A30 or a Mac; this terminal review is not an implementation TODO.

### Source review

Read fixed-v1 Sections3.1–3.5,implementation/data/scaling discussion; visually checked PDF page1/Figure4, not every table across19 pages. PDF superscripts resolve HTML affiliation errors; arXiv publication and typesetting dates stay separate. Batch audit fixes source hashes and eight related candidates.
