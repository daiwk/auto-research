# First-order in-context Shapley: a directed sample influence graph

<!-- source-sha256: d2b1406efb044311556ca995b1cb9c464a9264d52eb5a67ebc65dcfddaedc98b -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2607.22766v1) · [PDF v2](https://arxiv.org/pdf/2607.22766v2) |
| Company or author institution | Yunting Song, Google. Institutions: Google |
| Original publication date | **2026-07-24 03:31:44 UTC** (arXiv v1), fixed reviewed v2 2026-10-08 20:38:14 UTC |
| Author source code | [Public author source](https://github.com/google-research/in-context-data-valuation/tree/23fee36290d30b5ec7f1b32d8f10aee7ac2d7038); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `in-context-shapley`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/in_context_shapley.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

A demonstration may improve or harm neighboring predictions. The paper uses one-shot versus zero-shot likelihood changes on a directed kNN graph as first-order Shapley terms.

~~~mermaid
flowchart LR
    A["Directed target/demo edges"] --> B["Likelihood difference"]
    B["Likelihood difference"] --> C["Incoming/outgoing means"]
    C["Incoming/outgoing means"] --> D["Local z-scores and uniqueness"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2607.22766v2#page=3), PDF page 3, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\Delta LL_{ij}=LL_{probe}(i,j)-LL_{base}(i),\quad e_i=\operatorname{mean}_{j\in N_{in}(i)}\Delta LL_{ij},\quad\delta_i=\operatorname{mean}_{m\in N_{out}(i)}\Delta LL_{mi},\quad OOK_i=1-|N_{out}|/|N_{in}|.
$$

Section 3.2 normalizes each raw influence over incoming neighbors plus the target. An empty outgoing neighborhood has undefined active influence. High OOK marks a rare graph position.

### Evaluation in the paper

Appendix A.2 reports 9.69 A100 GPU-hours for 160,800 HH-RLHF records plus 8,500 Gemini arbitration calls, with downstream DPO evaluation.

## Local reproduction

### Input contract and code mapping

The CPU component takes directed neighbors and frozen zero/one-shot likelihoods. It computes means, local z-scores and OOK, marking zero-variance/empty-outgoing cases undefined.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.in_context_shapley import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `anchor_outgoing` | -2 |
| `isolated_ook` | 1 |

directed_influence, isolated_undefined, passive_active_not_equal, local_z.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

HH-RLHF 160,800 rows, 16 forward passes per row with Qwen3.5-9B, 9.69 A100 GPU-hours on four cards plus 8,500 Gemini calls, and downstream DPO retraining. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

FEAST allocates rollout budget from training history and current clusters. First-order influence instead gives evidence for data curation from fixed prediction changes. [Related paper](../2611.33827-feast/README-en.md).
