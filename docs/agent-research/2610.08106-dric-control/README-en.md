# DRIC-Agent: data repair under fixed assessment conditions

<!-- source-sha256: c3b5bfffbfbba51022d35a2ae48030189bff39c6303352ec09cda3843e0eeabb -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2610.08106v1) · [PDF v3](https://arxiv.org/pdf/2610.08106v3) |
| Company or author institution | Langxi Huang, City University of Hong Kong. Institutions: City University of Hong Kong, Tongji University, Hong Kong University of Science and Technology |
| Original publication date | **2026-10-06 10:31:28 UTC** (arXiv v1), fixed reviewed v3 2026-12-03 09:10:05 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `dric-control`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/dric_repair_control.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Iterative dataset, chart and question repair can silently change the original diagnostic intent. DRIC tracks assessment versions separately from adopted artifacts.

~~~mermaid
flowchart LR
    A["Current assessment and failures"] --> B["Complete same-version reassessment"]
    B["Complete same-version reassessment"] --> C["Strict subset test"]
    C["Strict subset test"] --> D["Adopt or retain"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2610.08106v3#page=3), PDF page 3, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
F_\nu(D)=\{r:V_r^\nu(D)=0\},\quad D_{t+1}=D'_t\ \text{iff }F_\nu(D'_t)\subsetneq F_\nu(D_t).
$$

Section 3.2 Eq.4 requires structural validity, complete evaluation and rechecking previous failures. Adoption repairs at least one failure without introducing a new one. A changed assessment requires a new baseline.

### Evaluation in the paper

Section 4 generates 290 diagnostic samples and reports multimodal-model and human-review results across a taxonomy.

## Local reproduction

### Input contract and code mapping

CPU code decides adoption from externally evaluated same-version failed sets and flags rebaselining. It does not create data or replace semantic review.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.dric_repair_control import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `initial_failures` | 2 |
| `accepted_failures` | 1 |

strict_improvement, no_new_failure, complete_recheck, version_not_progress.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

290 generated diagnostic samples, ten proprietary and five open-source model evaluations, repeated artifact synthesis and human diagnostic review. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Scientific Dataset Curation records field provenance and schema. DRIC adds constraints on assessment versions and failure-set changes during iterative repair. [Related paper](../google-deepmind-20261201-scientific-dataset-curation/README-en.md).
