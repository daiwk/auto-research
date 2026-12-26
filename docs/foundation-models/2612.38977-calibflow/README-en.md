<!-- source-sha256: 38707b0f4601ec04e6bf514f11e60dd2afe7c51b0d17c84683cbe2a063756cee -->
# CalibFlow: Self-Calibrated Spectral Flow for Training-Free Model Merging

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.38977v1) · [PDF v1](https://arxiv.org/pdf/2612.38977v1) |
| Institution | Yan Hong (Ant Group) · Ziheng Peng (Renmin University of China) · Yujie Zhou (Shanghai Jiao Tong University) |
| Original publication date · first announcement · revision if applicable | 2026-12-23 12:23:15 UTC (arXiv v1) · 2026-12-24 |
| Author source code | [Uni-merge](https://github.com/inclusionAI/Uni-merge) · [`b96a0a972cb6e31450fe37e6120e4df589bb5230`](https://github.com/inclusionAI/Uni-merge/commit/b96a0a972cb6e31450fe37e6120e4df589bb5230) |
| Local adapter / key | `adapter: null` · `calibflow` · CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/calibflow.py` · `tests/test_dec26_calibflow.py` |

## Paper summary

When specialists share a base, weight deltas identify changed directions and prompt activations indicate which are used. CalibFlow mixes the two according to alignment and uses a pilot solve to adjust expert weights.

~~~mermaid
flowchart LR
    A["Deltas and Grams"] --> B["Mix metrics"] --> C["Pilot"] --> D["Restart weighted flow"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 3 of the paper](https://arxiv.org/pdf/2612.38977v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Algorithm 1 mixes unit-trace weight and activation Grams per domain. With weighted curvature H and forcing R, the evolution obeys dD/dt = R − DH. Both passes start from the summed updates for tₛ times input width divided by expert count plus base weight. The base adds curvature only.

### Offline and online results

For six Qwen3.5-9B specialists in Table 2, retention and absorption reach 97.81% and 96.99%. WUDI reports 96.61% and 95.53%. No live A/B test was reported.

## Local reproduction and limits

calibflow_layer takes layer updates and supplied Grams. Log relative errors and median absolute deviation set second-pass weights. Tests cover zero time, the shared kernel and a scalar solution. BF16 rounding is simulated with FP32 solves. No checkpoints are loaded.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.calibflow import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `pilot_first_mode` | 0.753087 | 3.76543 | 5.27161 |
| `final_first_mode` | 0.775822 | 3.87911 | 5.43075 |
| `weight_sum` | 2 | 2 | 2 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

DoReMi adjusts future training proportions using proxy excess loss against a reference. CalibFlow measures layer errors against trained experts and reweights curvature and forcing in a second solve without scheduling training samples.

## Full experiment

Table 2 merges six 9B experts and evaluates 25 tasks. Appendix A reports 3,765.48 seconds and 75 GB peak for a four-expert cold replay alone. The checkpoint and evaluation matrix exceeds budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
