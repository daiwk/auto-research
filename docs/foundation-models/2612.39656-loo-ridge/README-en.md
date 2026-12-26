<!-- source-sha256: c42724047f6f0ef57a59faf622899e67fd60572e578b68f17f87794d761fd33b -->
# Calibration Without a Calibration Set: Analytic Leave-One-Out Temperature Scaling for Ridge Classifiers

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.39656v1) · [PDF v1](https://arxiv.org/pdf/2612.39656v1) |
| Institution | Farhad Pourkamali-Anaraki (University of Colorado Denver) · Nisar R. Ahmed (University of Colorado Boulder) |
| Original publication date · first announcement · revision if applicable | 2026-12-23 18:15:10 UTC (arXiv v1) · 2026-12-24 |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `loo-ridge` · CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/loo_ridge.py` · `tests/test_dec26_loo_ridge.py` |

## Paper summary

A ridge classifier can pick the right class yet understate its probability after softmax. The authors select regularization and inverse temperature using leave-one-out predictions within training, then fold the scale into the full-fit weights.

~~~mermaid
flowchart LR
    A["Training features"] --> B["Triangular solves"] --> C["LOO selection"] --> D["Scale full fit"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1.1](assets/paper-figure-01.png)

Figure 1.1 from [page 3 of the paper](https://arxiv.org/pdf/2612.39656v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 3.5–3.10 use the regularized training Gram factor L to compute leverage hᵢ = ‖L⁻¹xᵢ‖². The deleted score is (sᵢ − hᵢyᵢ)/(1 − hᵢ). Minimize leave-one-out NLL per penalty without building a full hat matrix.

### Offline and online results

Table 4.2 gives accuracy 0.9740 and NLL 0.0891 on AIDERv2 with Swin-V2-T. Table 4.4 gives accuracy 0.9602 and NLL 0.1294 on EuroSAT with ViT-B/16. No live A/B test was reported.

## Local reproduction and limits

fit_calibrated_ridge uses 36 synthetic five-dimensional training rows, nine penalties and a local inverse-temperature interval of 0.01 to 100. Explicit deletion and refitting validate the analytic solution. No test data or image encoder enters the fit.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.loo_ridge import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `regularization` | 10 | 100 | 0.0001 |
| `inverse_temperature` | 8.34713 | 16.0795 | 4.00356 |
| `loo_nll` | 0.507012 | 0.686465 | 0.695731 |
| `unit_scale_loo_nll` | 0.899355 | 1.03668 | 0.887942 |
| `max_refit_error` | 2.22045e-16 | 1.52656e-16 | 6.66134e-16 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

Fuse-Verifiers estimates latent correctness from multiple verifier scores. Ridge calibration has training labels but each calibration score must remove its own row’s direct influence. Leave-one-out likelihood selects settings. Generalization requires separate tests.

## Full experiment

Section 4 uses 16,723 and 27,000 images, four pretrained backbones, nine regularizers and multiple linear probes. The head fits on CPU. Full downloads and the comparison grid exceed this batch budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
