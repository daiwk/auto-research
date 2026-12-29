<!-- source-sha256: 2d45674e175fd9e85ac25069f7e8c13fc9a15972d6b504aeeb9c0cee49996689 -->
# Rank-1 Fails First: Lower-Tail Margins in Dimension-Reduced Dense Retrieval

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.41879v1) · [PDF v1](https://arxiv.org/pdf/2612.41879v1) |
| Institution | Noriyuki Yamamoto · GIG Intelligence, Japan |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-25 07:30:47 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `rank1-first` · CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/rank1_first.py` · `tests/test_dec29_rank1.py` |

## Paper summary

A relevant document can survive embedding compression in the candidate pool yet lose the first position. The study follows individual queries to separate rank-one success from coverage available to a reranker.

~~~mermaid
flowchart LR
    A["Rank at full width"] --> B["Fix strict successes and bins"] --> C["Reduce and renormalize"] --> D["Compare first hits and coverage"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 6 of the paper](https://arxiv.org/pdf/2612.41879v1#page=6). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 1–2 subtract the strongest negative score from the strongest positive. Section 5.2 fixes strict full-width successes and five margin bins before measuring first-position failures at reduced width. The comparison predictor is the original gap between the two highest scores.

### Offline and online results

Table 1 reports relative losses of 50–66% at rank one and 13–27% at depth 100 after truncation to 32 dimensions across three encoders on SciFact and NFCorpus. In Table 2, the relevance margin leads the score gap by 0.12–0.16 AUROC on NFCorpus. No online trial is reported.

## Local reproduction and limits

Synthetic vectors exercise prefix truncation, centered document-fit PCA and Gaussian projection. The evaluator preserves input order for ties, computes stratified flips and AUROC, and implements the exact sampling probability from Appendix B. No encoder, BEIR run or answer generation was used.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.rank1_first import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `full_success_at_1` | 0.875 | 0.9125 | 0.925 |
| `strict_queries` | 70 | 73 | 74 |
| `prefix_flips` | 44 | 46 | 47 |
| `prefix_margin_auc` | 0.689685 | 0.680354 | 0.70922 |
| `prefix_success_at_10` | 0.8 | 0.7875 | 0.7875 |
| `prefix_success_at_1` | 0.35 | 0.3375 | 0.3375 |
| `pca_success_at_1` | 0.6125 | 0.5375 | 0.6125 |
| `gaussian_success_at_1` | 0.3125 | 0.275 | 0.35 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

Inferential Distance studies what inferences support new words in a hypothesis. Retrieval margins depend on candidates and judgments. Even a simple request can have many nearly identical competitors, so these strata address different questions.

## Full experiment

Pages 3–4 call for three encoders on two BEIR collections, including paid embedding calls, multiple widths and repeated projections. Appendix C omits the embedding caches, query outputs, evaluation scripts and triplet generator. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
