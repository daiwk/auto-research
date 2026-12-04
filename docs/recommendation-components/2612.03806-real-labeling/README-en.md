# REAL: evidence-driven labeling and validation-constrained rubric evolution

<!-- source-sha256: 284d9470207e1274710e6a5d10760dbe9a35d3eb0b7ffdbb39b8a9016e370542 -->
[简体中文](README.md)

> CPU L1 covers only Eq6 confusion-cell selection and Algorithm1 subset selection from external validation results. No knowledge base, LLM analysis/judgment/review or rule generation: not complete REAL labeling capability. Full experiments are too costly: not reproduced, review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance, fixed v1](https://arxiv.org/abs/2612.03806v1); [HTML](https://arxiv.org/html/2612.03806v1); [PDF](https://arxiv.org/pdf/2612.03806v1) |
| Institutions | First author Yuansu Hao: Harbin Institute of Technology; the first-page footnote says work completed during a Kuaishou Technology internship. Yi Lu, Li Wang, Xialong Liu and Peng Jiang: Kuaishou Technology. Not a Google paper |
| Original publication | **2026-12-02 13:17:15 UTC**, arXiv v1 |
| Author code | No paper-specific execution code found in fixed paper/links. MSRD/WANDS datasets and Qwen/other model links are not REAL source. No claim of exhaustive global absence |
| Local adapter / key | `adapter: null`; method key `real-labeling` (domain-qualified identity `recommendation:real-labeling`); no Evolve |
| Local implementation | `src/auto_research/reproductions/real_rubric_components.py`; `tests/test_dec04_industrial_components.py` (shared industrial-component tests) |

## Original paper

### Motivation and changes

REAL separates search relevance annotation into evidence analysis, judgment, low-confidence verification and between-batch rubric revision. Its knowledge base holds top-five historically clicked videos per query, dense video captions and versioned rules. Independent Query/Item Analyzers prevent the candidate from reshaping inferred intent or the query from biasing content descriptions. The Judge combines original inputs, evidence and applicable industry rules to output a four-grade label, rationale and confidence. Model-generated captions are supplementary evidence checked against observed frames, not facts by default.

The bottom two confidence levels trigger selective counterfactual verification: hold query/item fixed, examine evidence/rules for each alternative label and let the Final Judge compare supported alternatives with the initial judgment. Counterfactual here means alternative-label review, not an intervention or causal-effect estimate. Between batches, human-reviewed errors are diagnosed/grouped; at most three leading patterns produce rule candidates selected on independent validation, not by exposing evaluation labels to the evaluated Judge.

```mermaid
flowchart LR
 K[Click history captions versioned rubric] --> A[Independent query and item analysis]
 A --> J[Judge label rationale confidence]
 J --> V[Evidence verification for alternative labels]
 V --> L[Labels train teacher then distill student]
 J --> E[Human-reviewed errors grouped by industry and cell]
 E --> P[Up to three rule patches]
 P --> S[Fixed validation singleton filter then subsets]
 S --> K
```

<!-- paper-figure:start -->
### Original figure

[![Figure 1: judgment, verification and rubric evolution](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.03806v1#page=5)

Direct crop of fixed-v1 page 5, all three panels and complete caption visually verified without scientific edits. [Source, crop and SHA256](assets/provenance.json). Copyright remains with the authors; the complete system in the figure is not implemented locally.
<!-- paper-figure:end -->

### Equations and selection contract

For industry g, reference y and prediction $\hat y$, Eq6 assigns an off-diagonal confusion cell

$$
w_{g,y\rightarrow\hat y}=n_{g,y\rightarrow\hat y}|y-\hat y|.
$$

Select the highest-scoring nonempty, nonexcluded cell **per industry**, not a global count-only winner. The local function returns every maximal tie because the paper specifies no cell-level tie-break. Algorithm1 takes up to three externally generated, statically checked patches and defines

$$
a_g(S)=\operatorname{Acc}(\mathcal R_t\oplus S,\mathcal D_{val,g}),\quad
\mathcal Q^+=\{p:a_g(\{p\})\ge a_g(\varnothing)\},\quad
S^*\in\arg\max_{S\subseteq\mathcal Q^+}a_g(S).
$$

Only singleton-nonregressing patches enter combinations, whose scores must actually be measured rather than added. Accuracy ties prefer fewer changes; remaining equal-size ties are returned. Adoption requires strict improvement, otherwise the selected cell is excluded next round. `select_validated_patches` requires all subset `(correct,total)` counts from one fixed validation split. Equal totals cannot prove identical cases/configuration; that provenance remains the caller's responsibility.

### Published offline and online evidence

Section V-A/TableII evaluates private KVAS 6,000 pairs and seed42 public subsets of 1,000 MSRD/ESCI/WANDS pairs each. REAL accuracy is .754/.861/.581/.707. KVAS improves 9.6 pp over HIERA .658; MSRD improves 10.7 pp over LLM-Blender .754. Accuracy uses exact paired McNemar; F1/kappa use 5,000 query-cluster paired bootstrap draws, with Bonferroni across baselines per dataset/metric. These are author evaluations, not local component results.

Section V-D disables SCV and measures four rubric rounds on the same 6,000-pair KVAS set, improving .670 to .745. It does not directly test temporal-shift adaptation. Public development/validation/test are item-disjoint; 6,000 development pairs identify errors and 3,000 validation pairs compare revisions. Feedback and evaluation sources are not interchangeable.

Section V-E holds H human-labeled examples fixed while adding 10H REAL labels, using the same Qwen3.5-9B checkpoint and 5,000-pair held-out evaluation. Gains are 3.18–5.18 pp over five H budgets from 5,000 to 50,000. **Human budget is matched, but total training size increases from H to 11H; this does not isolate label quality from data expansion.**

REAL runs offline rather than scoring requests. New labels continue training a 9B teacher, which is then distilled into online BERT. Control/treatment student architecture, features and serving pipeline are unchanged. The eleven-day Kuaishou search-ad A/B assigns 26.92% of traffic to production BERT and 13.46% to the student distilled from the REAL-updated teacher. Advertising revenue increases **1.11%**. Each arm contributes 1,000 human-labeled query–ad pairs from top-eight results; grade0/1 bad-case rate falls **3 percentage points**, not a 3% relative reduction. No online significance interval/p-value is disclosed. This supports the combined additional-label/teacher-update/distillation intervention, not an isolated Agent or local selector effect.

## Local component

### Data and code contract

`select_confusion_cells` consumes external offline `(industry,human_reference,prediction)` feedback and excluded cells. `select_validated_patches` compares external integer subset counts. There is no Analyzer, Judge, Review/Final Judge, semantic error grouping, rubric generation/application, video knowledge base, teacher or BERT distillation. Gold labels belong only to isolated feedback/evaluation bookkeeping; no evaluated Agent receives them because this component executes no Agent.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.real_rubric_components import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec04_industrial_components.py -q
```

### Controls and limits

Shared tests cover per-industry weighted cells, exclusions/ties, negative-singleton filtering, strict improvement, three-patch combinations and rejection of inconsistent totals/incomplete evidence. Independent review also passes 100 randomized count tables against exhaustive subset oracles: L1 bookkeeping, not 100 capability experiments. [Structured CPU seed42/43/44 mechanism metrics](metrics/component-cpu-seeds42-44.json) bind frozen source `0520159e2af04a547fd293ee403cb61e87bcb5a7` and the unified execution receipt. Fixture count gain is not annotation accuracy or Agent capability, and seven-component total time is not method latency. CPU-only, without CUDA, GPU-validation claims or Evolve promotion.

### Same-topic comparison

The Chinese/English [Yuanbao rubric write-ups](../2611.22503-yuanbao-rubric/README-en.md) were read, with `retrieval-matching` membership verified. Yuanbao aligns retrieval, ranking and set selection using query-specific utility rubrics. REAL revises industry relevance-grade rules from annotation errors and selects versions on validation. Their mutable objects, feedback and objectives differ: REAL subset-accuracy selection is not Yuanbao set reward/GRPO or best-trajectory distillation. Local kernels cannot rank search quality.

### High-cost full experiments

**Too costly; not reproduced (review DONE)**, terminal `not_reproduced_high_cost`. Section V-A uses Qwen3.5-9B judgment, Qwen3.6-27B verification/evolution and multi-model baselines; four KVAS rounds each use approximately 10,000 human-reviewed annotations plus public development/validation and private click/caption data. Section V-E reports two servers with eight V100 GPUs each producing about50,000 labels/day, before multi-budget9B fine-tuning, teacher-to-BERT distillation and eleven days of production traffic. One A100/A30 or a Mac does not cover the full matrix. No model/data download, costly estimation trial, invented local full runtime/cost, automatic retry or full implementation queue.

### Sources

Read fixed-v1 byline, Sections III–IV, Algorithm1 and V-A–E/tables; Figure1 panels/caption visually verified. HTML SHA256 `40ae912e24164a088b553ebb4a1a14cd394656b95cd2bf3385ae1dd1605d879b`; PDF `509f1166f796fb3a459201ad8a32bfc419539c3936f02cb078031d4c408b0331`. No claim of reviewing every human label or rerunning production A/B.
