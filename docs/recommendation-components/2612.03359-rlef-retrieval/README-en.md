# RLEF: ecosystem feedback over a frozen retrieval index

<!-- source-sha256: e6c7c21f0719cac35d7b3557ea72f940420d07e8153b429cf437b2432f1a45ce -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.03359v1) · [PDF v1](https://arxiv.org/pdf/2612.03359v1) |
| Company or author institution | Ziwei Guan, Meta Platforms, Inc.. Institutions: Meta Platforms, Inc., University of Virginia |
| Original publication date | **2026-12-02 08:05:31 UTC** (arXiv v1), fixed reviewed v1 2026-12-02 08:05:31 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `rlef-retrieval`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/rlef_retrieval.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

A semantic profile can be close to a target vector without ranking it ahead of competitors. RLEF evaluates generated profiles using the same frozen index used in serving.

~~~mermaid
flowchart LR
    A["Generate profile"] --> B["Frozen index ranking"]
    B["Frozen index ranking"] --> C["Weighted DR-DCG"]
    C["Weighted DR-DCG"] --> D["Group mean centering"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.03359v1#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
r=\sum_{k}\frac{g(c_k)}{\log_2(k+1)},\quad R=\mathrm{clip}((r-\mu_0)/\max(\sigma_0,10^{-3}),-10,10)-P_{out},\quad A_i=R_i-\bar R.
$$

Normalized target gains are discounted by rank; non-target competitors contribute zero but displace targets. Reference μ=.0682 and σ=.012 remain fixed. The output schema has independent penalties, and Dr.GRPO mean-centers without dividing by group standard deviation.

### Evaluation in the paper

Section 6 reports user-randomized 14-day stages: +2.1% topline for the zero-shot path, then another +2.79% for the RLEF generator with updated ordering.

## Local reproduction

### Input contract and code mapping

CPU code consumes a complete fixed ranking, target weights and external format counts to compute DR-DCG, calibrated output reward and centered advantages; no production encoder, logs or policy is run.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rlef_retrieval import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `rank_reward_gap` | 0.370797033 |
| `format_penalty` | 2.9 |

hard_negatives_displace, fixed_format_penalty, center_without_variance_scaling.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Private attributed conversion and engagement logs, frozen serving encoder/index, 3,000 SFT examples, 8 rollouts per seed with 256 rollouts per optimizer step, five runs and two 14-day production tests. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Yuanbao uses collection utility across retrieval, ranking and evidence selection; RLEF rewards ecosystem-weighted target ranks in a fixed app index. [Related paper](../2612.29115-yuanbao-utility/README-en.md).
