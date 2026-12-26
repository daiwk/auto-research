<!-- source-sha256: f7c2c880aa4c4df0982a76f169b0209bdf7333bd1dae208648f51f930260733d -->
# How Much Is Inferred? Measuring Lexically-Grounded Inferential Distance in Datasets and Models

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.33079v1) · [PDF v1](https://arxiv.org/pdf/2612.33079v1) |
| Institution | Ohad Rozen (Bar-Ilan University) · Arie Cattan (Google) |
| Original publication date · first announcement · revision if applicable | 2026-12-20 09:57:28 UTC (arXiv v1) · 2026-12-22 |
| Author source code | [inferential-distance](https://github.com/ohadrozen/inferential-distance) · [`c3c0b19be3fb7099147aac72123c0b7d99d61a84`](https://github.com/ohadrozen/inferential-distance/commit/c3c0b19be3fb7099147aac72123c0b7d99d61a84) |
| Local adapter / key | `adapter: null` · `inferential-distance` · CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/inferential_distance.py` · `tests/test_dec26_inferential_distance.py` |

## Paper summary

Entailed sentence pairs may require different numbers of inferences. The authors group novel content words in the hypothesis into minimal supported atoms, distinguishing paraphrase, common sense and specialized knowledge.

~~~mermaid
flowchart LR
    A["Entailed pairs"] --> B["Novel positions"] --> C["Check partitions"] --> D["Binned recall"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 6 of the paper](https://arxiv.org/pdf/2612.33079v1#page=6). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Section 3 defines D as the count of novel atoms per entailed pair without length normalization. Cover each novel position once. Premise spans can recur. Section 4 divides detected positives by all positives within each distance bin.

### Offline and online results

Table 3 gives mean distances of 1.03, 1.78 and 2.56 on LFQA, AggreFact-XSum and SciFact. GPT-4o recall is 97.0%, 90.8% and 72.8%. Cross-dataset differences do not identify causality. No live A/B test was reported.

## Local reproduction and limits

inferential_distance validates coverage and counts supplied novel positions grouped into atoms. recall_by_distance excludes non-entailments and distinguishes undefined from zero. Semantic support, minimality and types come from external annotations.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.inferential_distance import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `multiword_distance` | 2 | 2 | 2 |
| `copy_distance` | 0 | 0 | 0 |
| `fixture_recall_d2` | 0.5 | 0.5 | 0.5 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

ProEval allocates evaluation using historical response correlations. Inferential distance stratifies by annotated structure and keeps missed positives in each bin. Filtering to correct predictions would remove the very failures recall should measure.

## Full experiment

Section 3.3 and the repository call o3-mini for novel pairs and GPT-5 for atom labels. Table 3 alone covers 2,156 entailed pairs. The retired annotator and multi-model evaluation preclude an equivalent local run. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
