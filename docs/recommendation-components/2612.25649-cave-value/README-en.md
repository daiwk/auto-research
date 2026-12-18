# Walmart CaVE: comparable-value ranking for heterogeneous conversions

<!-- source-sha256: 63a0c887d345d531388b9e20e45b219cb3d82a384860c49c542d8c10c8232592 -->

[简体中文](README.md)

> CPU L1: per-type label normalization, candidate-conditioned expert mixing and two inference scores. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.25649v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.25649v1) · [HTML full text](https://arxiv.org/html/2612.25649v1) |
| Company / institution | First author Keerthi Gopalakrishnan, Walmart Global Tech. Institutions: Walmart Global Tech |
| First public date | **2026-12-15 23:56:16 UTC**, arXiv v1; bulletin 2026-12-17 |
| Author source code | No method-specific public author source located in the fixed manuscript or bounded repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `cave-value`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/cave_value.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

Ranking heterogeneous conversion types in one slot combines counts, binary outcomes and continuous spending. Rich label spaces change the dispersion of supervision gaps, while conversions differ in incremental future revenue. CaVE uses a common event indicator, concave per-type label normalization and type-conditioned expert gating. Its two modes apply value during training or scoring.

~~~mermaid
flowchart LR
    A["Heterogeneous conversions"] --> B["Concave per-type label normalization"]
    B["Concave per-type label normalization"] --> C["Type-conditioned experts"]
    C["Type-conditioned experts"] --> D["Probability or utility head"]
    D["Probability or utility head"] --> E["CaVE-M pV or CaVE-V u"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.25649v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\tilde y_t=\frac{\log(1+y_t)}{\log(1+M_t)},\qquad
g_t=\operatorname{softmax}(W_g[x;e_t]),\quad h_t=\sum_k g_{t,k}E_k(x),
$$

$$
s_M=\hat p_t V_t(x),\qquad s_V=u_t.
$$

Sections 3.2–3.5 normalize each positive-ceiling label range with log1p, compressing rich tails; scalar weighting changes magnitude but preserves the gap CV. The item-conditioned gate uses type embeddings together with user features to mix shared experts. CaVE-M multiplies calibrated probability by an externally estimated conversion-conditional incremental value, enabling frozen-model retargeting. CaVE-V uses value-weighted listwise gains when training a utility head and serves its output directly. Focal calibration is trained jointly and verified empirically.

### Evaluation in the paper

Section 6, Table 3 compares deployed CaVE-V to the conversion-optimized production ranker over multiple weeks, with non-50/50 allocations undisclosed. Incremental 30-day CLTR rises 0.48%, clicks per user 16%, and multi-type converters 0.30%. High-value Conversions 1/2 rise 2.70%/1.20%, low-value binary Conversion 3 falls 0.60%, all significant; Conversion 4 rises 0.40% without significance. CaVE-M's offline vNDCG 0.762 and EV ratio 0.870 belong to another scoring configuration.

## Local reproduction

### Input contract and code mapping

`normalize_labels` transforms supplied labels with their individual ceilings. `item_conditioned_mixture` softmaxes candidate-by-expert logits and mixes supplied expert outputs. `scoring_modes` receives probabilities, external conditional incremental CLTR estimates and learned utilities and returns pV or u. It does not fit the ranking/focal objectives, calibration heads, experts or causal value pipeline.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cave_value import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

Controls check log1p on labels 0, 1, 4 and 9 with ceiling 9, and feed different candidate gate logits to the same shared-expert values. Changing V with fixed probabilities and utilities changes CaVE-M top-1 while CaVE-V continues to score from its supplied utility head. All inputs are constructed. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Sections 3–6 depend on Walmart's private heterogeneous-conversion data and exposure, external matched doubly-robust 30-day conditional incremental value estimates, calibration and a multi-week production comparison. Absolute test-set size and total compute are undisclosed; the complete rerun requires the original service and data. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

The long-term video ranking framework attributes session value and incorporates cross-day creator value. CaVE defines a common heterogeneous-conversion event and combines its probability with conditional revenue in two modes. Their value estimands, exposure candidates and horizons require separate interpretation. [Related paper](../../reproductions/2602.17058-ltv-video-ranking/README-en.md).
