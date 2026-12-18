# S1-SHAP: logit-link attribution under probability saturation

<!-- source-sha256: 86123a7876918479106554777a54aedfa754c77e51c5af35521eba94799c3bb9 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.12521v1) · [PDF v2](https://arxiv.org/pdf/2611.12521v2) |
| Company or author institution | Julien Delaunay, Independent Researcher. Institutions: Independent Researcher |
| Original publication date | **2026-11-09 14:58:53 UTC** (arXiv v1), fixed reviewed v2 2026-11-30 14:59:36 UTC |
| Author source code | [Public author source](https://github.com/j2launay/jev-decision-models-xai/tree/20b560e67e79fc9c023e3c5e02ae6cf292775f29); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `s1-logit-shap`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/s1_logit_shap.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Typed decision models produce probabilities. Near saturation, removing useful features can cause small probability changes even when evidence changes greatly.

~~~mermaid
flowchart LR
    A["Frozen coalitions"] --> B["Clipped probability logits"]
    B["Clipped probability logits"] --> C["Shapley kernel"]
    C["Shapley kernel"] --> D["Endpoint efficiency constraint"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2611.12521v2#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
v(z)=\log\frac{\mathrm{clip}(p_z)}{1-\mathrm{clip}(p_z)},\quad\pi(z)=\frac{M-1}{\binom M{|z|}|z|(M-|z|)},\quad\sum_i\phi_i=v(\mathbf1)-v(\mathbf0).
$$

Section 3.3.3 uses ε=1e−4 and fits a weighted surrogate on the same coalition measurements. Empty/full anchors enforce efficiency; the link does not remove nonlinear interactions.

### Evaluation in the paper

On e-SNLI Noul, the paper reports weighted median R² .028 and .333 for probability and log-odds surrogates on different targets; these are not direct performance comparisons.

## Local reproduction

### Input contract and code mapping

The CPU solver consumes fixed coalition outcomes and computes weighted constrained least squares; no model queries or token extraction.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.s1_logit_shap import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `logit_total` | 3.2 |
| `probability_total` | 0.25416739 |

logit_additivity, probability_efficiency, saturation_compresses.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Multiple typed and baseline language-model checkpoints, several datasets, black-box coalition and perturbation queries, model-specific latency and bootstrap evaluations. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

CrossIRT studies transfer across model benchmark observations; S1-SHAP estimates local feature attribution from fixed coalitions of one decision. [Related paper](../2612.04148-crossirt/README-en.md).
