# Shibboleth: passive evaluation of observed telemetry

<!-- source-sha256: d44ebc14e8f55e24c93506c6645d85ef853301dd021e91c0a116a264b3279abf -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.12386v1) · [PDF v2](https://arxiv.org/pdf/2611.12386v2) |
| Company or author institution | Dario Pasquini, Cracken Reworr / MATS. Institutions: Cracken Reworr, MATS, George Mason University, IEEE, ZDC Observatory |
| Original publication date | **2026-11-09 13:27:13 UTC** (arXiv v1), fixed reviewed v2 2026-11-18 19:35:33 UTC |
| Author source code | The fixed manuscript links the [author repository](https://github.com/SayShibboleth/Shibboleth); public source could not be retrieved. |
| Local adapter / key | `adapter: null`, `shibboleth-metrics`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/shibboleth_passive_metrics.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Model and harness configurations can influence observed actions. The paper characterizes separation of observed distributions and evaluates classification accuracy.

~~~mermaid
flowchart LR
    A["Existing grouped observations"] --> B["Empirical TV"]
    B["Empirical TV"] --> C["Frozen rankings"]
    C["Frozen rankings"] --> D["Top-k evaluation"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 9](assets/paper-figure-01.png)

Figure 9 from the [original paper](https://arxiv.org/pdf/2611.12386v2#page=13), PDF page 13, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\delta(g)=\mathbb E_{c\ne c'}\big[\tfrac12\sum_x|P_c(x)-P_{c'}(x)|\big],\quad A_k=n^{-1}\sum_i\mathbf1[y_i\in\hat Y_i^{(k)}].
$$

Section IV defines separation through total variation across configurations. Section VII-B fits learned quantities on training folds only and counts missing observations as failures.

### Evaluation in the paper

Table IV separates same-distribution, leave-one-task-out and leave-one-harness-out results and reports top-1/top-3. The paper also evaluates declaration reliability.

## Local reproduction

### Input contract and code mapping

Local code computes TV over supplied anonymous categorical observations and scores externally fixed prediction rankings. It does not create traps, configurations, attacks or collection mechanisms.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.shibboleth_passive_metrics import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `separation` | 0.5 |
| `top2_accuracy` | 0.666666667 |

identical_zero, disjoint_one, empirical_tv, missing_is_error, top_one.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Full research runs controlled live honeypot experiments across fifteen model configurations, harnesses, tasks and repeated agent/API calls; local scope is passive scoring of supplied observations. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

CrossIRT studies transfer of benchmark evidence across model results; Shibboleth's passive scope scores observed anonymous configuration outcomes. [Related paper](../2612.04148-crossirt/README-en.md).
