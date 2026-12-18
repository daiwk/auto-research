# CMLE: evaluation with constrained judge error rates

<!-- source-sha256: 934d902b73b7cea0b5cea86cf6ff3f98b48cfc8a38ee51c059a2102f4e3a3f18 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2604.03257v1) · [PDF v2](https://arxiv.org/pdf/2604.03257v2) |
| Company or author institution | Minghe Shen, University College London. Institutions: University College London, Google DeepMind |
| Original publication date | **2026-03-11 21:48:40 UTC** (arXiv v1), fixed reviewed v2 2026-11-19 16:14:08 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `bounded-judge-cmle`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/bounded_judge_cmle.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Human labels are scarce while judge labels are plentiful. CMLE jointly estimates true failure rate θ and judge TPR/FPR within defensible constraints.

~~~mermaid
flowchart LR
    A["Paired counts"] --> B["Judge-only counts"]
    B["Judge-only counts"] --> C["Joint likelihood"]
    C["Joint likelihood"] --> D["Projected gradient"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2604.03257v2#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
q=\theta t+(1-\theta)f,\quad L=n_1\log\theta+n_0\log(1-\theta)+n_{11}\log t+\cdots+m_1\log q+m_0\log(1-q).
$$

Section 4 connects paired and judge-only likelihoods through marginal q. Projected gradient ascent keeps θ and judge rates within fixed bounds; misspecified constraints can introduce bias.

### Evaluation in the paper

Section 7 compares MSE, bias and variance on classifier/judge data and synthetic distributions, including stratified labeling budgets.

## Local reproduction

### Input contract and code mapping

The CPU input is a paired 2×2 table and a two-class judge-only table. Controls check gradient finite differences, projected bounds and likelihood increase.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.bounded_judge_cmle import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `estimated_failure_rate` | 0.298225445 |
| `log_likelihood_increase` | 93.6651718 |

analytic_gradient, bounded_judge, likelihood_increase, probability.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

The estimator itself is cheap on counts. Full reported benchmark obtains human and judge-only measurements with multiple Qwen/Llama classifiers and an 8B judge, budget sweeps and stratified repeats. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

RankCert produces a partial order via simultaneous bounds and weak-judge audits; CMLE gives constrained point estimates for failure and judge error. [Related paper](../2612.04061-rankcert/README-en.md).
