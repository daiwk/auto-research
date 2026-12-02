<!-- source-sha256: 521fa53cdf796c5eab1cbf4a747c1af78a1cf6405d6c6df8b31aa0daa084fcba -->
<!-- translation-status: reviewed -->

# Frozen Forecasting: evaluating multiple futures in task-output space

[简体中文](README.md)

> CPU L1 statistical evaluator only, consuming external trajectories and task metrics. No encoder, diffusion or readout is loaded. Full campaign high-cost: not reproduced, review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv2507.13942v2](https://arxiv.org/abs/2507.13942v2), [fixed v2 full text](https://arxiv.org/html/2507.13942v2) |
| Authors and institutions | First author Jacob C. Walker, Google DeepMind; v2 collaborators include Toyota Technological Institute at Chicago, verified on the fixed v2 byline |
| Original publication and revision | V1:2025-07-18 14:14:19 UTC; v2:2026-04-15 13:59:47 UTC. December1 is a new author-code event, not a new paper or December1 revision |
| Author code | [Pinned representations4d commit](https://github.com/google-deepmind/representations4d/commit/dd76385422bf93746a2af2cf515dbb1e10d73af1),2026-12-01 13:27:26 UTC, adds forecasting backbone/readout, video_vit and demo. Upstream code was not cloned, installed or executed |
| Local key | `frozen-forecasting`, statistics only; no full Adapter |
| Local code | [multimodal_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/multimodal_models), module `frozen_forecasting.py` |

## Original paper summary

### Background and changes

Task readouts and latent diffusion are trained on frozen visual representations; fixed readouts decode the forecast representations at inference. Section4.3 permits simultaneous training rather than a mandatory serial order. Frozen backbones do not remove readout/diffusion training. The paper conditions on4 frames and forecasts12, comparing pixels, depth, point tracks and box tracks.

~~~mermaid
flowchart LR
 P[4 observed context frames] --> E[Frozen visual encoder]
 E --> D[Trained latent diffusion]
 D --> S[10 future trajectory samples]
 S --> R[Fixed task readout]
 R --> T[Task-output trajectories]
 T --> M[Per-example metrics and squared FD]
~~~

### Statistics and equations

Section3.3 generates10 samples per example and computes mean/min/max task metrics per example. A best sample is not unconditional performance. Appendix0.A.1 uses sample means and **unbiased** covariance:

$$
\mu_g=\frac1n\sum_i g_i,\qquad \Sigma_g=\frac1{n-1}\sum_i(g_i-\mu_g)(g_i-\mu_g)^\top.
$$

Prediction covariance similarly uses$m-1$. The paper labels the following $FD^2$, Gaussian squared Wasserstein-2; do not take another scalar square root:

$$
FD^2=\|\mu_g-\mu_p\|_2^2+\operatorname{Tr}(\Sigma_g+\Sigma_p-2(\Sigma_g\Sigma_p)^{1/2}).
$$

The local equivalent symmetric PSD sandwich computes the square-root trace for singular covariances without secretly adding ridge. Evaluation uses **task outputs**, not Inception:12-frame points are24D, boxes48D, pre-downsampled14×14 dense outputs2352D. Incomplete trajectories are excluded, not imputed. Temporal variance first varies over time, then averages every other axis; it is not across-sample or spatial variance. Descriptive sample/time variance uses population normalization, distinct from the unbiased FD covariance.

### Paper results

The authors compare frozen image/video backbones, task readouts and diffusion, reporting correlations between short-horizon forecasting and perception and changes over time. This is not an arbitrary long-horizon guarantee. Distribution FD, best/mean task metrics and perception scores are different quantities. No production A/B, robot closed-loop gain or local pretrained-model result is claimed.

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v2 Frozen Forecasting Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2507.13942v2#page=3)

Image from the [original paper](https://arxiv.org/pdf/2507.13942v2#page=3); copyright remains with its authors. Complete original figure and caption visually checked, not redrawn. [Source, crop and SHA](assets/provenance.json). The illustrated models are not local statistical-kernel implementations.
<!-- paper-figure:end -->

## Local reproduction

### Inputs and mapping

`gaussian_frechet_squared` fits Gaussians to external task vectors with n−1/m−1 covariance. `ten_sample_statistics` requires exactly10 samples and an explicit metric direction. `temporal_variance` takes an explicit time axis. `complete_trajectory_vectors` keeps only external trajectories valid across all12 frames. Dense inputs must already follow the task protocol; RGB channels, resizing, visibility and model outputs are not guessed.

### Evidence and controls

The47 joint unit tests include a closed-form noncommuting2D covariance oracle, singular FD, translation, sample-count and missing-frame controls. Frozen commit `10f3c04cd829b4a66bb3ad41b814a99a21822757` passed CPU42/43/44: a teaching shift$[1,2,-1]$ gives$FD^2$≈6, and a12-point linear time series gives variance$143/12$. These are synthetic identities, not video forecasts. [Structured three-seed L1 evidence](metrics/component-cpu-seeds42-44.json) retains frozen bindings. No separate component timing, capability leaderboard or Evolve promotion.

### Same-topic comparison

Reviewed [SCALE4D](../../foundation-models/2611.35119-scale4d/README-en.md) in world-state-actions: it predicts metric multiview positions/trajectories and evaluates AJ/native metric geometry. Frozen Forecasting compares future distributions and sample metrics. Present perception, physical-scale correctness and multifuture distribution matching do not imply one another; incompatible dataset/protocol numbers are not ranked.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Section4.3 records40k steps/batch32, or160k/batch4 for memory-heavy SigLIP, totaling about144 TPU-v5/v6 chip-days across experiments. The new code README lists a767M/3.0GB Forecasting checkpoint and ScanNet video demo, before other backbones/readouts and task arms. One A100/A30 or a Mac cannot cover the full matrix. No model/data download, trial campaign or automatic retry; statistics do not replace encoder training or diffusion sampling.
