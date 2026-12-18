# Fuxi: role-conditioned depth residual readout

<!-- source-sha256: 1a1fe908b6b5e9a7291368d67a3d281dc632c5437ec4696fd851a968c1db912e -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.09674v1) · [PDF v1](https://arxiv.org/pdf/2612.09674v1) |
| Company or author institution | Yatai Ji, University of Hong Kong. Institutions: University of Hong Kong, Meta |
| Original publication date | **2026-12-06 12:23:24 UTC** (arXiv v1), fixed reviewed v1 2026-12-06 12:23:24 UTC |
| Author source code | [Public author source](https://github.com/facebookresearch/fuxi/tree/d2b7a5be4655c6b38f5dacf959c28902890148b9); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `fuxi-role`, CPU L1 |
| Local reproduction code | `src/auto_research/multimodal_models/fuxi_role_residual.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Understanding and generation tokens may need different layers of information in a shared backbone. Fuxi coordinates depth, width and representation; the depth branch uses role-dependent source queries.

~~~mermaid
flowchart LR
    A["Depth sources"] --> B["Role queries"]
    B["Role queries"] --> C["RMSNorm keys and source softmax"]
    C["RMSNorm keys and source softmax"] --> D["Mix raw values"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from the [original paper](https://arxiv.org/pdf/2612.09674v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\alpha_{n,i}^{r}=\mathrm{softmax}_i((q_n^r)^\top\mathrm{RMSNorm}_n(s_i)),\qquad x_n^r=\sum_i\alpha_{n,i}^r s_i.
$$

Section 4.1 normalizes matching keys, softmaxes across sources and mixes unnormalized source values. Role-pooled MoE and unified VAE form separate paths.

### Evaluation in the paper

Section 7 evaluates all three levels together, with controlled ablations starting from a 1.5B base and image/video tasks.

## Local reproduction

### Input contract and code mapping

CPU code accepts depth residuals, token roles, role queries and norm gain, computing exact weights and mixtures. MoE, VAE and backbone training remain outside this component.

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal_models.fuxi_role_residual import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `first_role_source_mass` | 0.945664552 |

role_changes_source, source_axis_normalized, uses_original_values, mixed_by_role.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Unified understanding/generation backbone with a Qwen2.5-1.5B ablation base, separate depth/width/VAE interventions, image and text pretraining global batches 3,072 and 1,024, multi-model evaluations. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

DeepCrossAttention constructs separate Q/K/V from depth history. Fuxi selects residual sources according to token role and retains raw values. [Related paper](../../foundation-models/2502.06785-deep-cross-attention/README-en.md).
