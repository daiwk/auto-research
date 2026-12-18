# CreativeTrace: idea provenance and outcomes in long meetings

<!-- source-sha256: a9b9b52fd3c7dee9e710cdad76e9098c930aa8751bfaab41ae97b79c93057804 -->

[简体中文](README.md)

> CPU L1: strict scoring of parsed answers, core-family aggregation and headroom above a baseline. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Original v1](https://arxiv.org/abs/2612.08376v1) · [Fixed full PDF](https://arxiv.org/pdf/2612.08376v1) · [HTML full text](https://arxiv.org/html/2612.08376v1) |
| Company / institution | First author Jiazheng Li, Google DeepMind / King’s College London. Institutions: Google DeepMind; Google Research; King’s College London; ETH Zurich |
| First public date | **2026-12-04 22:30:39 UTC**, arXiv v1; original bulletin date not re-established in this batch |
| Author source code | The paper describes releasing reconstruction and evaluation tools. No verified download URL was located in the fixed manuscript or [official publication page](https://deepmind.google/research/publications/275202/) as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `creative-trace`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/creative_trace.py` · `tests/test_dec18_components.py` |

## Original paper

### Background and main change

The speaker who first names an idea, the person who first advocates it, a later derivative and the final decision can differ. CreativeTrace annotates mentions, inception, lineage, assessments and outcomes for 8,667 idea units from 246 real meetings, then deterministically derives questions. Reference answers remain in the external evaluator.

~~~mermaid
flowchart LR
    A["Meeting transcripts"] --> B["Identified ideas and events"]
    B["Identified ideas and events"] --> C["Core question aspects and probes"]
    C["Core question aspects and probes"] --> D["Strict matching and family aggregation"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.08376v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
A_{\mathrm{core}}=\frac{\sum_{f\in\mathcal F_{12}}c_f}{\sum_{f\in\mathcal F_{12}}n_f},\quad
A_{\mathrm{macro}}=\frac{1}{12}\sum_{f\in\mathcal F_{12}}c_f/n_f,\qquad
h_f=\frac{A_f-b_f}{1-b_f}.
$$

The primary protocol in Appendices H–J scores the 12 core families by item-level exact match. Sets require exact membership, paths preserve order, and T-consensus requires the three role sets and the settlement channel. Parse failures count as errors and are tracked. Explicit abstention must match an annotated abstention. Q_trans is a Lineage diagnostic, and the three Reasoning probe families are reported separately. The core score weights items; macro accuracy and headroom are supplementary. Local floors are caller-supplied and fixed before scoring.

### Evaluation in the paper

Section 3 and Appendix M, Table 19 report 60.1% core accuracy for Gemini 3.7 Flash and a 32.6% aggregate trivial floor on 6,490 natural-context core test items. Strict Q_mention set equality is difficult, and supplemental set F1 changes some model rankings. The 73,974 released-item count includes 128k twins. No production A/B is reported.

## Local reproduction

### Input contract and code mapping

`exact_match` receives externally parsed identifiers, sets, paths or a role structure. `core_summary` requires every core family and aggregates correct answers and denominators. `headroom` preserves negative values below the floor. `ABSTAIN` is a local typed sentinel. Raw model parsing, label-vocabulary checking and semantic interpretation belong to the external benchmark protocol.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.creative_trace import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results and controls

Each seeded diagnostic constructs 12 correct core items, one incomplete set, one malformed path and a non-core item. Checks cover 12/14 core accuracy, 1/15 format failure and negative headroom. Controls include reordered paths, missing members and wrong roles. These are evaluator computations on constructed inputs. [Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

The reproducibility statement and Appendix L report roughly 11 billion prompt tokens for API runs of twelve models, with transcript reconstruction and the full long-context matrix. The authors describe releasing reconstruction and evaluation tools, but the fixed paper and official publication page did not yield a verified code download URL. The full comparison exceeds this batch's budget. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

CTXGAP compares recovery of important task facts from different views of the same execution, with task-level clustering. CreativeTrace asks for annotated roles, sets and lineage within meetings and weights the core by item count. The references and sampling units differ between tasks. [Related paper](../2610.20003-ctxgap/README-en.md).
