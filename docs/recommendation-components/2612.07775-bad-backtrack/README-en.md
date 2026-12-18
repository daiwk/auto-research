# BAD: stationary scoring instead of explicit backtracking

<!-- source-sha256: 1132188d49c8adc09d17a4939f54807534528cc2f75e6146d56032f18a689d81 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.07775v1) · [PDF v1](https://arxiv.org/pdf/2612.07775v1) |
| Company or author institution | Zhe Li, Zhejiang University. Institutions: Zhejiang University, Alibaba Group, Hangzhou City University |
| Original publication date | **2026-12-04 16:40:27 UTC** (arXiv v1), fixed reviewed v1 2026-12-04 16:40:27 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `bad-backtrack`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/bad_backtracking.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

A wrong high-level semantic-ID prefix is difficult to recover from in forward-only decoding. BAD learns a backtracking head on a frozen model and changes scores using a stationary distribution.

~~~mermaid
flowchart LR
    A["Valid prefix children"] --> B["Forward p and return q"]
    B["Forward p and return q"] --> C["Stationary solution"]
    C["Stationary solution"] --> D["Existing decoder"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.07775v1#page=3), PDF page 3, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
Z=1+\sum_v p_v/q_v,\quad \pi_f=1/Z,\quad \pi_v=(p_v/q_v)/Z.
$$

Equations 7–9 use parent-to-child probabilities p, return probabilities q and child self-loops. The paper directly uses child stationary mass, retaining the parent in normalization.

### Evaluation in the paper

The September 16–20 advertising experiment in Section 4.2 uses randomly sampled 10% eligible users per arm and reports +1.26% revenue, +1.03% CTR and +0.42% GMV, p<0.05.

## Local reproduction

### Input contract and code mapping

The operator consumes normalized p and strictly positive q over valid children. It checks stationarity, mass conservation and a reordered counterexample; the learned head and actual decoder are outside the local run.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.bad_backtracking import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `parent_mass` | 0.207633588 |
| `corrected_second_score` | 0.610687023 |

stationary, unit_mass, branch_reordered, parent_mass_retained.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Frozen generative recommender plus learned backtracking head, four public datasets and private industrial data with 3,057,460 users and 29,953,663 interactions, and live advertising traffic. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

GRAM-RR aligns intent rationales with clicked and negative items during representation training; BAD changes child-token scores at each semantic-ID decoding prefix. [Related paper](../2612.12974-gram-rr/README-en.md).
