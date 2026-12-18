# Task Operators: affine ICL attention parameters

<!-- source-sha256: 3217d6303deb62b7c882cc20d03672a90b3ca9ca1a07a297069121c686215c2d -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2610.01054v1) · [PDF v2](https://arxiv.org/pdf/2610.01054v2) |
| Company or author institution | Guangzhi Xiong, University of Virginia. Institutions: University of Virginia |
| Original publication date | **2026-10-01 04:50:17 UTC** (arXiv v1), fixed reviewed v2 2026-11-19 18:52:44 UTC |
| Author source code | [Public author source](https://github.com/gzxiong/task_operator/tree/590464fdb62c5de6b93760cd3aa65a4f95070bb6); commit and source tree verified. |
| Local adapter / key | `adapter: null`, `task-operators`, CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/task_operator_replay.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Additive task vectors summarize demonstration effects. Task Operators instead separate non-context softmax mass and demonstration value contributions.

~~~mermaid
flowchart LR
    A["ICL causal attention"] --> B["Extract w and b"]
    B["Extract w and b"] --> C["Demo-free head output"]
    C["Demo-free head output"] --> D["Output projection"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2610.01054v2#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
u=w u'+b,\quad w=\sum_{i\notin C}\alpha_i,\quad b=\sum_{i\in C}\alpha_i v_i,\quad o=W_O\mathrm{concat}_h(w_hu'_h+b_h).
$$

Section 3.1 is exact for a measured head. Section 3.2 injects frozen w,b into new zero-shot head activations, so the intervention is input-dependent.

### Evaluation in the paper

Section 4 evaluates extraction, sparsification and replay on four 3B–8B LLMs across eight tasks.

## Local reproduction

### Input contract and code mapping

CPU code uses supplied causal attention, values and a context mask to construct w,b,u' and independently verify the projected output. No model execution or test answer access.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.task_operator_replay import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `identity_max_error` | 5.55111512e-17 |

affine_identity, headwise_mass, new_head_input.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Four pretrained LLMs (Qwen3-4B/8B, Llama3.2-3B, Llama3.1-8B), eight tasks, full activation extraction, sparsification and separate held-out evaluation. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Unwrite propagates counterfactual linear-memory rows to delete a record; Task Operators replays demonstrations through softmax-attention factors. [Related paper](../2612.04321-unwrite/README-en.md).
