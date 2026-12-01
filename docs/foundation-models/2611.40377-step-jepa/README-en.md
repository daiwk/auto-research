<!-- source-sha256: df526e22a6192c20820db17987ec6bfa28f5a55c66e71c57eb6aa43eb2ad80fc -->
# StepJEPA: supervising latent transitions between logical reasoning steps

[简体中文](README.md)

> **Review only; not reproduced for cost, review DONE.** No local algorithm, model, loss fixture, operator, GPU execution or capability metrics. `adapter: null`; no automatic retries.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [StepJEPA](https://arxiv.org/abs/2611.40377v1); [fixed v1](https://arxiv.org/html/2611.40377v1) |
| Authors / institutions | Ahmed Elshabrawy (MBZUAI and NICT Japan), Masao Utiyama (NICT Japan), Alham Fikri Aji (MBZUAI) |
| Original publication | **2026-11-30 03:59:21 UTC**, arXiv v1; collected 2026-12-01 |
| Author code | The paper plans code/model release pending internal approval. No released link found; a plan is not an existing open-source release |
| Local adapter / key | `adapter: null`; `step-jepa`; no executable operator |
| Local code directory | None; bilingual review documentation and audit records only, no substitute implementation |

## Original paper summary

### Background and changes

Written CoT externalizes token-by-token work. Fixed-budget latent CoT avoids text but need not directly supervise semantic step transitions. StepJEPA encodes each logical step into $K$ latent vectors. One strictly causal transformer serves as step encoder, latent predictor, step decoder and answer readout using role embeddings and structured causal masks, not four separate backbones.

Prediction matches stop-gradient step targets with SIGReg, reconstruction, answer and halting supervision, and multi-step self-rollouts. MSE alone is not StepJEPA. Gold steps supply training targets only; inference must generate its own latent chain without gold plans.

```mermaid
flowchart LR
 G[Training logical steps] --> E[Shared transformer encoding and pooling]
 E --> Z[Stop-gradient latent targets]
 X[Problem and previous latents] --> P[Shared causal predictor]
 P --> J[JEPA loss and SIGReg]
 Z --> J
 P --> H[Learned halting]
 P --> D[Shared step decoder]
 P --> A[Shared answer readout]
```

<!-- paper-figure:start -->
### Original paper figure

[![StepJEPA Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40377v1#page=2)

Image from the [original paper](https://arxiv.org/pdf/2611.40377v1#page=2); copyright remains with its authors. Complete three-part Figure 1 and caption, page 2, visually reviewed; [provenance](assets/provenance.json). Capability and latency claims belong to the authors.
<!-- paper-figure:end -->

### Core equations

Step pooling and parameter-free LayerNorm produce $z_t\in\mathbb R^{K\times d}$, and predictions are canonicalized likewise:

$$
L_{JEPA}=\frac1{TKd}\sum_{t=1}^T\|\hat z_t-sg(z_t)\|_2^2.
$$

The total objective additionally includes gold/predicted step reconstruction, halting, answer readout, SIGReg on both encoded and predicted states, and optional textual CoT. SIGReg compares empirical characteristic functions along random unit directions with a standard Gaussian; it is not simple mean/variance matching. Target encoding disables dropout. Context latents keep gradients while targets stop them; detaching every latent changes training.

Inference begins at $z_0$, predicts each step with two shared-weight draft refinements by default, and stops when $p_t^{done}>0.5$ or the budget is reached. Sequential NFE is $1+\hat T M+N_{ans}$. Jacobi updates several steps in parallel and is distinct from the default adaptive sequential mode.

### Paper results

Tables 1/4 report 99.25% on from-scratch 19M ProntoQA, versus approximately 50% for matched No-JEPA and other baselines. Checkpoints are selected on validation across 40 epochs; authors report a transition near epoch 28. Adaptive 124M GSM8k reaches 44.96%, below PCCoT's 48.60% on short problems, while deeper extrapolation comparisons favor StepJEPA. Reported 66.1ms latency uses one A100, with KV caching in some baselines but not StepJEPA. These are author results, not local throughput measurements. No production A/B test is reported.

## Local reproduction and boundaries

### Review outcome and data protocol

Only method, configuration, cost and boundary review is complete. No training data/checkpoints, 19M model or illustrative loss fixture were created. There are no local accuracy/latency measurements or GPU receipts and no Evolve operator. Training gold steps and generated inference latents remain distinct; a gold-plan-reading fixture would be diagnostic, not this capability.

### Same-topic comparison

The reviewed peer [Looped Latent Attention](../../reproductions/2607.15456-looped-latent-attention/README.md) compresses cross-loop K/V and reconstructs loop-specific caches to reduce redundancy. StepJEPA latents represent logical steps, supervised through semantic transitions, SIGReg and halting. Shared weights and the word “latent” do not make the methods equivalent. Existing negative scaled LLA results are not a StepJEPA baseline.

### Full-campaign cost decision

Table 12 reports **1.10 hours per arm** for the smallest 19M ProntoQA on one A100-40GB; No-JEPA also takes 1.10 hours and other baselines 0.63–1.62 hours each. Multiple arms/seeds already require hours. 124M iGSM takes 8.07 hours on one H200. GSM8k uses four A100s for 65.1 hours sequentially (about 260 GPU-hours), or 84.3 hours for Jacobi (about 337 GPU-hours). “19M” and one arm's 1.10 hours do not make the campaign cheap.

Available resources are one A100/A30 or a Mac, not assumed multi-GPU capacity. Published measurements suffice for terminal **not reproduced for cost; review DONE**, with no cost-proving GPU probes, automatic queues or retries. An unreleased upstream cannot be bypassed with a fake loss-only implementation. Other affordable work is not blocked.

### Source review

Reviewed fixed-v1 §3, Tables 1/4/10–12 and relevant Appendix E settings, release footnote and Figure 1, not every word of all 21 pages. HTML SHA256: `f1d9ab48ea29e43f611bfe771abf784b453099e25143843a4f9b38388ee5d9d1`. No exhaustive coverage or review-watermark advancement is claimed.
