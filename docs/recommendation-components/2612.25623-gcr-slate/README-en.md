# GCR: prefix-conditioned request-level slate construction

<!-- source-sha256: a7603e14fb0a34282acc735237f7fafdc7d20b48895d5e5bd13d973376a75504 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.25623v1) · [PDF v1](https://arxiv.org/pdf/2612.25623v1) |
| Company or author institution | Lawrence Liu, Meta AI. Institutions: Meta AI |
| Original publication date | **2026-12-15 23:31:12 UTC** (arXiv v1), fixed reviewed v1 2026-12-15 23:31:12 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `gcr-slate`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/gcr_slate_policy.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Pointwise scores do not express inter-item redundancy or complementarity. GCR predicts remaining-item utility conditioned on the evolving prefix of a closed candidate set.

~~~mermaid
flowchart LR
    A["Closed pool"] --> B["Prefix-conditioned scores"]
    B["Prefix-conditioned scores"] --> C["Policy constraints"]
    C["Policy constraints"] --> D["Greedy selection"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.25623v1#page=5), PDF page 5, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
PL_s(c)=P(\hat{\mathbf y}_s(c),c,O_{<s}),\quad c_s=\arg\max_{c\in C\setminus O_{<s}}PL_s(c).
$$

Section 3.3 applies a value model and prefix-dependent product constraints; infeasible items score negative infinity. Production uses an in-graph GPU implementation. Local selection uses caller-supplied conditional scores.

### Evaluation in the paper

Section 5.2.2 compares with the generator–evaluator baseline on the same pool: +0.60% watch time, +0.23% views, +2.84% reshares and +4.85% follows. Allocation is undisclosed.

## Local reproduction

### Input contract and code mapping

The CPU routine consumes a closed pool and prefix-conditioned score callback, checking reordering, uniqueness, hard constraints and early termination. The learned predictor and compiled serving are outside its scope.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.gcr_slate_policy import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `selected_count` | 3 |
| `contextual_second` | 2 |

prefix_reorders, no_repeat, hard_constraint, infeasible_tail_stops.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Learned contextual predictor and GPU-resident policy graph, private logged slates and full short-video post-ranking A/B, plus compiled serving/throughput tests. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Shopee ODT preserves explicit scores, KV and business masks in autoregressive reranking. GCR emphasizes prefix-conditioned predictions and an integrated policy graph. [Related paper](../2612.04447-shopee-odt/README-en.md).
