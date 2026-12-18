# CFA: retaining distributions with content-free anchors

<!-- source-sha256: 00d829dfef668b9f6d32d48d30acd1ca5b8d7c66076a4f0c003e9a8b82ffd7b4 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.39202v1) · [PDF v2](https://arxiv.org/pdf/2611.39202v2) |
| Company or author institution | Ramnath Kumar, University of California, Los Angeles. Institutions: University of California, Los Angeles, Google, Google DeepMind, University of Texas at Austin, Arena |
| Original publication date | **2026-11-29 01:11:12 UTC** (arXiv v1), fixed reviewed v2 2026-12-01 04:30:16 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `cfa-anchors`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/content_free_anchors.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Single-domain RL can erase other capabilities. CFA uses uniform random token-sequence anchors with cached reference feature expectations and varentropy weights.

~~~mermaid
flowchart LR
    A["Fixed random anchors"] --> B["Reference feature means"]
    B["Reference feature means"] --> C["Varentropy weights"]
    C["Varentropy weights"] --> D["Weighted MMD"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2611.39202v2#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\mu^*=E^\top\pi^*/\sqrt d,\quad w_t=\mathrm{Var}_{v\sim\pi^*}\log\pi^*(v),\quad \tilde w_t=w_t/(\sum_s w_s+\epsilon),\quad L=\lambda\,\mathrm{mean}_{it}\tilde w_{it}\|E^\top\pi_{it}/\sqrt d-\mu^*_{it}\|^2.
$$

Section 3.4 caches low-dimensional expectations and scalar weights, not dense reference probabilities. Uniform and deterministic distributions have zero varentropy; intermediate decision forks receive weight.

### Evaluation in the paper

The authors study worst-k forgetting and retention for Qwen3-VL 2B/4B/8B across RL domains, reporting about 11% per-step overhead.

## Local reproduction

### Input contract and code mapping

The CPU component uses supplied token embeddings and small probability tensors. It calculates cached statistics and the loss without a model forward pass or RL training.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.content_free_anchors import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `weighted_anchor_loss` | 0.119999996 |
| `fork_weight` | 0.999999967 |

uniform_and_deterministic_zero, decision_fork_weight, identity_zero, feature_mmd.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Qwen3-VL 2B/4B/8B single-domain RL sweeps and held-out capability evaluation; the compute section reports eight H100 and eight B40 GPUs. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Commitment tuning reshapes gradients for low-success reasoning samples; CFA adds a separate anchor regularizer to limit drift outside the training domain. [Related paper](../2604.25907-commitment-tuning/README-en.md).
