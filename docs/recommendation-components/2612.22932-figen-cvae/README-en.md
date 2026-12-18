# FiGen: bidirectional conditional generation and target-aware pooling

<!-- source-sha256: 200edf8355bb9b2595b7ca61cbd915ef9d5555bb33e5d5e61c59e9b0b0ad72f2 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.22932v1) · [PDF v1](https://arxiv.org/pdf/2612.22932v1) |
| Company or author institution | Xiaohua Qi, Kuaishou Technology. Institutions: Kuaishou Technology, Unaffiliated |
| Original publication date | **2026-12-14 18:57:03 UTC** (arXiv v1), fixed reviewed v1 2026-12-14 18:57:03 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `figen-cvae`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/figen_cvae.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Short-video pre-ranking needs two-tower efficiency with richer interaction. FiGen generates fine-grained representations in both directions using conditional VAEs.

~~~mermaid
flowchart LR
    A["Conditional Gaussian"] --> B["Reconstruction and KL"]
    B["Reconstruction and KL"] --> C["Per-relevance samples"]
    C["Per-relevance samples"] --> D["Target-key attention"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.22932v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
L_{rec}=\|\hat E-E\|_F^2/(Md),\quad L_{KL}=\frac1{2M}\sum_{ij}(\mu_{ij}^2+\sigma_{ij}^2-\log\sigma_{ij}^2-1),\quad \beta(u)=\beta_{max}\min(1,u/T_{warm}),\quad \tilde E=\sum_c\mathrm{softmax}_c(q^\top k_c/\sqrt d)v_c.
$$

Training reconstructs the target embedding with the relevance condition; serving samples the standard normal under the relevant condition and uses target-aware aggregation.

### Evaluation in the paper

Section 5 reports five-day A/A then seven-day A/B on 20% equally split traffic: AQRR −0.151%, VPD +0.232%, Top-4 strong relevance +0.143%; query-tower latency 12.43 to 12.60 ms.

## Local reproduction

### Input contract and code mapping

CPU code evaluates each directional loss from supplied reconstructs and Gaussian parameters, and target pooling on supplied projections. No CVAE or production tower training is claimed.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.figen_cvae import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `full_warm_objective` | 0.2 |
| `target_attention` | 0.957928878 |

reconstruction_exact, kl_per_sample, kl_warmup, target_specific_pooling.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Industrial LVS corpus contains about 664 million training sessions and over 13 billion query-video pairs, jointly trained towers and generators, and live Kuaishou search traffic. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

OmniPreRank reuses computation between early and late ranking; FiGen adds conditional generated interactions between the towers. [Related paper](../2611.40289-omniprerank/README-en.md).
