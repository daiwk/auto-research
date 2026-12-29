<!-- source-sha256: 4926e749e77c0687fff6cabd4246972e22f983f1a7693bc95177ba992d59fd01 -->
# Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.45238v1) · [PDF v1](https://arxiv.org/pdf/2612.45238v1) |
| Institution | Yijia Fan · Sun Yat-sen University / Snap Inc. |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 17:47:34 UTC (arXiv v1) · — |
| Author source code | [DGA](https://github.com/waltstephen/DGA) · [`02306eefe9d07c92d85ec6c70c15b762a46f00a2`](https://github.com/waltstephen/DGA/commit/02306eefe9d07c92d85ec6c70c15b762a46f00a2) |
| Local adapter / key | `adapter: null` · `dga` · CPU L1 |
| Local reproduction code | `src/auto_research/post_training/dga.py` · `tests/test_dec29_kpop_dga.py` |

## Paper summary

A diffusion language model admits many decoding orders. DGA learns a reward-aligned ordering of energies, then weights denoising objectives with energy and verifier signals.

~~~mermaid
flowchart LR
    A["Prompt groups"] --> B["Energy ranking"] --> C["Verifier sign control"] --> D["Weighted denoising loss"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 4 of the paper](https://arxiv.org/pdf/2612.45238v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equation 9 favors low energy for better answers. Equations 11–12 subtract scaled energy from reward plus a format term after within-group centering, global scaling and clipping to ±2.5. Group size times temperature softmax minus one gives the exact weight. The default uses its linear approximation. Equation 17 prevents sign reversals relative to mean reward.

### Offline and online results

In Table 3 at equal rollout counts DGA and Diffu-GRPO train for 7.4 and 9 hours with throughput of 148 and 121 tokens per second per GPU. No production comparison is reported.

## Local reproduction and limits

CPU operators implement ranking, both weight rules and the reduction in Equations 15–16. Negative weights mix caller-provided negative ELBO and negative EUBO. No bound estimation, mask generation or diffusion training runs.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.dga import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `pair_loss` | 0.7482 | 0.693709 | 1.44475 |
| `mean_ess` | 2.69839 | 1.7418 | 1.56538 |
| `bound_reduction` | -1.83949 | -1.95117 | 1.8363 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

Centering identical scalar rewards gives GRPO zero signal. DGA has no strict training pairs here either, yet learned energy differences can still shape weights. Sign control preserves these differences on ties, including miscalibration.

## Full experiment

Table 3 reports 61,440 LLaDA-8B rollouts on GSM8K. DGA uses four B200s for 7.4 hours with 73.5 GB peak memory per device. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
