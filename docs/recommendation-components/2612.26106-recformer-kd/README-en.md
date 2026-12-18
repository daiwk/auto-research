# RecFormer: cached-teacher multi-channel distillation

<!-- source-sha256: 0ec3d735fba41979f95f4f094538752e57473c4256382037a4d52ce9472a71a1 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.26106v1) · [PDF v1](https://arxiv.org/pdf/2612.26106v1) |
| Company or author institution | Tingyu Jiang, Tencent Inc.. Institutions: Tencent Inc. |
| Original publication date | **2026-12-16 08:03:42 UTC** (arXiv v1), fixed reviewed v1 2026-12-16 08:03:42 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `recformer-kd`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/recformer_distillation.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Serving budgets limit large ad rankers. RecFormer unifies feature/sequence interactions and caches teacher soft predictions and pooled hidden states for the student.

~~~mermaid
flowchart LR
    A["Cache teacher"] --> B["Masked task KL"]
    B["Masked task KL"] --> C["Two query projections"]
    C["Two query projections"] --> D["Joint learning"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 3](assets/paper-figure-01.png)

Figure 3 from the [original paper](https://arxiv.org/pdf/2612.26106v1#page=7), PDF page 7, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
L_{KD}=\sum_{bk}m_{bk}\mathrm{KL}_{Bern}(p^T_{bk},p^S_{bk}),\quad L_h=.3\ell(h_1,t)+\ell(h_2,t),\quad\ell=\mathrm{SmoothL1Mean}+ .5(1-\cos).
$$

Appendix A weights the logit terms by unclipped teacher probabilities and clips log ratios. The later hidden branch is weighted more strongly; distillation modules are removed at serving.

### Evaluation in the paper

Section 5.6 reports GMV +2.16% and +3.12% from two upgrades. The second changes student scale and distillation together. Full-traffic rollouts occurred in September and November.

## Local reproduction

### Input contract and code mapping

CPU code evaluates the losses on supplied task masks, probabilities and already projected hidden states. It does not simulate the Transformer, query decoders or GPU serving.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.recformer_distillation import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `masked_logit_loss` | 0.334795287 |
| `second_branch_loss` | 3.5 |

mask_omits_invalid, same_probabilities_zero, alignment_zero, second_channel_higher_weight.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

11.5B teacher, 1.1B and 3.5BA1.9B students, 12K behavior sequences, private Weixin Ads and live production upgrades with GPU/FP8 serving. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

CC-RankMixer shares FFN centers during training and folds them for serving. RecFormer transfers teacher information through train-only hidden branches. [Related paper](../2611.40710-cc-rankmixer/README-en.md).
