# Function-coordinate endpoint forecasting

<!-- source-sha256: 5d721e2716b78c095923f18c19c7c6ee1e6b0dcc6ac4b51bf7bd796817ef018d -->
[简体中文](README.md)

> This CPU L1 component implements Equations (1)–(3). Given aligned logits from completed training runs, it forecasts the remaining change of a partially observed model. The full experiment is too costly for this intake, and cost review is complete.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Predicting Final Model Behavior with Function Coordinates is Feasible, fixed v1](https://arxiv.org/abs/2612.07984v1) · [Full text](https://arxiv.org/html/2612.07984v1) |
| Institutions | First author George Stoica lists Georgia Institute of Technology and University of Washington. The fixed first page also lists UC Irvine |
| Original publication | **2026-12-04 18:59:56 UTC**, arXiv v1. The cs.LG announcement was December 7 |
| Author code | [Public MIT source](https://github.com/gstoica27/PredictingModelBehavior/tree/bcc98a490cdac1a74c5b03e11994745d3f06da9e), with probe code, a synthetic demo notebook and run inventory |
| Local adapter / key | `adapter: null`, method key `function-coordinate-forecast` |
| Local code | `src/auto_research/foundation_models/function_coordinate_forecast.py` · `tests/test_function_coordinate_forecast.py` |

## Original paper

### Motivation and changes

The paper forecasts the final class distribution of the target model for each fixed example. Checkpoints are represented using the same ordered examples and classes. The pool stores coordinates both at a comparable training fraction and at the endpoint. The delta estimator uses the whole-matrix distance to assign one weight per historical run. It adds a weighted combination of their remaining displacements to the current target coordinate. The paper also applies causal EMA and selects the smoothing coefficient and weight perplexity using completed runs only.

```mermaid
flowchart LR
  P[Historical logits at matched fraction] --> C[Convert rows to function coordinates]
  O[Observed target logits] --> C
  C --> W[Whole-matrix distance and perplexity constraint]
  P --> D[Remaining historical displacement]
  E[Historical endpoint logits] --> D
  W --> F[Add weighted displacement to the target coordinate]
  D --> F
  F --> S[Recover class distributions with row softmax]
```

<!-- paper-figure:start -->
### Original paper figure

[![Figure 2: endpoint distributions in the matched-architecture and dataset setting](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.07984v1#page=6)

An original render of page 6 with Figure 2 and its full caption. Copyright remains with the authors under CC BY 4.0. [Provenance and fingerprint](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

The centered log ratio of each probability row is $\operatorname{clr}(p)_c=\log p_c-\operatorname{mean}_k\log p_k$. It is equivalent to centering the logits row by row. Let $O_f$ be the coordinates at training fraction $f$:

$$
d_j=\|O_f^{(h)}-O_f^{(j)}\|_2,\quad
w_j=\frac{\exp(-d_j/\tau)}{\sum_i\exp(-d_i/\tau)},\quad
\exp\bigl(-\sum_j w_j\log w_j\bigr)=P.
$$

$$
\widehat O_1^{(h)}=O_f^{(h)}+\sum_j w_j\bigl(O_1^{(j)}-O_f^{(j)}\bigr).
$$

Distance uses the full aligned matrix, and the same run weight applies to all examples and classes. Row softmax recovers distributions from the forecast coordinates.

### Published evidence

At 20% observed training, Figure 2 reports about 0.5–0.7 nats of KL from endpoint to forecast in the matched-architecture and dataset setting, compared with about 1.8–2.1 nats for using the observed checkpoint directly. Figure 3 reports about 0.7–1.1 nats for forecasting larger architectures from smaller ones on DataComp 1B. The paper reports no production A/B test. The authors' repository corrects one detail in v1. The implemented confusion-matrix normalization sums the whole matrix to one, which is equivalent to averaging row-wise total variation on their class-balanced validation set.

## Local reproduction

### Data and code mapping

`forecast_endpoint` receives observed target logits, the historical logits at matched fractions and endpoints, and a caller-frozen perplexity. The caller must exclude the target run from the historical pool, since arrays alone cannot attest run identity. It runs CLR, Euclidean distance, temperature bisection, displacement transfer and softmax. With $k$ nearest ties, the minimum feasible perplexity is $k$. The pool size is the maximum, with uniform weights. Out-of-range settings are rejected.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.function_coordinate_forecast import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and limits

The [three-seed metrics](metrics/component-cpu-seeds42-44.json) use four synthetic historical runs and five examples to check a known shared displacement and the requested weight perplexity. Tests also cover unequal displacements, perplexity limits, ties, row offsets, saturated logits and centering a constant row at the float64 limit. Local execution excludes EMA, checkpoint alignment, pool-wise leave-one-out selection, and real ImageNet or confusion-matrix evaluation. The estimator receives no target endpoint. The authors used 1,061 CLIP pretraining runs, over 15,500 checkpoints, 13 ViT configurations and three pretraining corpora. Their repository describes several TB of full logits. The single-GPU or Mac budget covers small CPU arrays only. No checkpoints or training data were downloaded, no model API was called, and no Evolve operator is registered.

### Related approaches and limits

[Universal Scaling](../2611.35517-universal-scaling/README-en.md) fits normalized curves, offsets and endpoint power laws within a fixed scaling family. This paper estimates endpoint class distributions per example using the remaining displacements of completed runs. The former covers multiple times along a curve, while the latter supports multiple derived endpoint metrics. Both isolate target runs, while their prediction units and input assumptions differ.
