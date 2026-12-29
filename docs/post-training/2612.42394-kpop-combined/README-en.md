<!-- source-sha256: dc334eae44ac511725b168a18466c3532412e74ae3e99a3ab1635720719b0a8b -->
# Bounding Token Divergence to Unlock Stable Reinforcement Learning for Large Language Models

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.42394v1) · [PDF v1](https://arxiv.org/pdf/2612.42394v1) |
| Institution | Yan Sun · Ant Group / National University of Singapore |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-25 21:30:34 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `kpop-combined` · CPU L1 |
| Local reproduction code | `src/auto_research/post_training/kpop_combined.py` · `tests/test_dec29_kpop_dga.py` |

## Paper summary

Inference and training engines can disagree under identical weights. KPop measures the sampled token against its complement, reducing rare-token exclusions from fixed ratio windows.

~~~mermaid
flowchart LR
    A["Old engine probabilities"] --> B["Two binary divergences"] --> C["Fixed mask"] --> D["Clip combined ratio"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 1 of the paper](https://arxiv.org/pdf/2612.42394v1#page=1). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Algorithm 1 keeps a token only when both Bernoulli KL directions between old trainer p and sampler q are at most δ. For current trainer u take the smaller of the raw and clipped u/q times advantage, then minimize the negative mean.

### Offline and online results

Table 1 reports best Ring-flash-2.0 checkpoints. IcePop and symmetric KPop at δ of 0.75 score 87.97 and 88.75 on AIME25 and 5.69 and 9.88 on ARC-AGI-2. No online experiment is reported.

## Local reproduction and limits

CPU tests cover the two directions, combined clipping and gradients with masked positions retained in the denominator. Log probabilities are inputs. No training engines or model training run. This entry covers Yan Sun et al., 2612.42394v1. It separates both old probabilities from the current one and leaves the existing kpop adapter for 2606.15079 unchanged.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.kpop_combined import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `kept` | 3 | 3 | 3 |
| `rare_probability` | 0.00188227 | 0.00145397 | 0.00171959 |
| `loss` | -0.375 | -0.375 | -0.375 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

A fixed window makes identical decisions. KPop also considers complement mass, allowing the rarer token through while rejecting the common one. Neither binary comparison constrains redistribution within the complement.

## Full experiment

Section 6 uses 32 H200s and eight completions per prompt, with training across dense and mixture-of-experts models. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
