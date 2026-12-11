# GRAM-RR: linking ad retrieval and ranking with multiple intent vectors

<!-- source-sha256: 014d8a890da84037f6ff9704448a10a96f8577c26cb659f94246dd49d4c18c89 -->

[简体中文](README.md)

> **CPU L1 mechanism diagnostic.** This component checks negative construction, per-item contrastive alignment and relative preference loss in fixed v1. The complete training and production experiments are too costly to reproduce. Review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [GRAM-RR: Generative Rationale Alignment for Multi-Intent Retrieval and Ranking in E-commerce Search, fixed v1](https://arxiv.org/abs/2612.12974v1) · [Full text](https://arxiv.org/html/2612.12974v1) |
| Institutions | First author Chunyuan Yuan and all six coauthors list JD.COM. |
| Original publication | **2026-12-08 11:29:55 UTC**, arXiv v1 submission. The cs.IR announcement and initial production-evidence review were on December 9. This batch continues that review. |
| Author code | No verifiable author source repository was found as of 2026-12-11 in the fixed-v1 abstract, paper or targeted title and first-author searches. |
| Local adapter / key | `adapter: null`, stable key `gram-rr`, domain-qualified identity `recommendation:gram-rr`. |
| Local code | `src/auto_research/reproductions/gram_rr.py` and `tests/test_gram_rr.py`. |

## Original paper

### Background and main changes

Short e-commerce queries can express several product intents. A single vector can obscure some of them. Offline, GRAM-RR uses a frozen teacher to summarize behavioral evidence. A student distills that reasoning from the request-time history and query. Joint training anchors branches to retained clicked products' leaf categories and randomly masks the reasoning text. Serving predicts multiple category tokens from an empty reasoning block and independently encodes continuous vectors. Each branch searches the same full item index. Overlapping results keep the strongest score with no backfill. Ranking uses the highest-similarity branch that retrieved the candidate. Training logs lack current-index provenance, so ranker training considers all predicted branches.

~~~mermaid
flowchart LR
  T[Frozen teacher summarizes offline behavior] --> S[Student distills using request history]
  S --> E[Jointly learn category anchors and continuous states]
  E --> L[Align and order individual retained clicks]
  E --> F[Predict intent vectors in parallel from an empty reasoning block]
  F --> A[Search a shared index and retain strongest provenance]
  A --> M[Rank with candidate-specific intent]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 2: reasoning distillation, joint training and serving](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.12974v1#page=4)

Figure 2 on page 4 of the [original paper](https://arxiv.org/pdf/2612.12974v1#page=4), visually checked with the complete caption. Copyright remains with the authors. [Provenance and crop](assets/provenance.json).
<!-- paper-figure:end -->

### Equations and negative selection

Section 3.4 unions exposed nonclicks and other requests' retained click targets. It excludes every current click from the union, including clicks outside the retention limit. The paper uses no randomly sampled catalog negatives. Each retained item uses its category branch $z_c$. Let $s_i$ be the item's cosine score and $s_j$ a negative score under the same branch. Its two terms are

$$
\ell_{\mathrm{align}}(i)=\log\left(1+\sum_{j\in\mathcal B^-}\exp\bigl((s_j-s_i)/\tau\bigr)\right),\qquad
\ell_{\mathrm{rpa}}(i)=\frac1{|\mathcal B^-|}\sum_{j\in\mathcal B^-}\log\left(1+\exp(s_j-s_i)\right).
$$

Average each term over retained items and sum them for Eq. (5). Two positives in one category get separate contrastive denominators and do not compete with each other. The contrastive temperature does not scale the pairwise RPA term. Equation (7) averages generation, retrieval and ranking losses equally across requests. A no-click request contributes ranking only.

### Published offline and production results

In Table 2, the $N=4$ configuration versus the replayed production cascade reports R@50 of 0.6373 versus 0.5918, R@100 of 0.7457 versus 0.7246 and CTR GAUC of 0.6456 versus 0.6238. Table 3's offline ablation without RPA reports R@100 of 0.7275 and GAUC of 0.6368. The final-day test set is held out from selection, and branch count is selected on separate validation data. [Sections 4.1–4.5](https://arxiv.org/html/2612.12974v1#S4)

Section 4.6 Table 6 reports a nine-day request-randomized JD.COM search-advertising A/B using 5% of live search traffic in total. The existing control combines keyword channels, dense retrieval and an optimized DIN ranker. The complete retrieval and ranking replacement improves impressions by 0.32%, CTR by 0.30%, CPC by 0.51% and advertising revenue by 1.15%. The separate w/o ICR arm changes those metrics by +0.56%, −0.17%, +0.21% and +0.61%, respectively, against the same control. The authors report $p<0.05$ from paired $t$ tests over nine daily pairs per metric. Per-arm shares, exact p-values, confidence intervals and full-traffic rollout are undisclosed. The w/o ICR arm also changes the ranking architecture, which limits attribution to any individual feature, including the local Eq. (5) loss. [Section 4.6 and Table 6](https://arxiv.org/html/2612.12974v1#S4.SS6)

## Local reproduction

### Data and code contract

`context_negatives` takes current exposures, all clicks and other requests' retained click IDs, and computes the deduplicated union with clicks excluded. `context_retrieval_loss` takes the retained item-to-category mapping and caller-supplied embeddings. It computes stable cosine scores, per-target contrastive loss and pairwise RPA. The RPA mean is undefined when a clicked request has no negative pair, so that input is rejected. A no-click request has zero retrieval loss and reads no embeddings. The component does not include retained-target selection, rationale generation, training, indexing, MoE or live data.

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.gram_rr import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_gram_rr.py
~~~

### Results, controls and limits

Twenty-three targeted tests cover exclusion of nonretained clicks, duplicate negatives, multiple targets per category, per-item averaging, RPA temperature independence, extreme finite vector normalization, stability at small temperature and zero retrieval loss for impression-only cases. [Structured CPU results for seeds 42/43/44](metrics/component-cpu-seeds42-44.json) check formulas with synthetic IDs and small vectors. No embeddings were learned, and no CTR, latency or live A/B was measured.

### Same-topic comparison

[EGR](../../reproductions/2607.23038-egr/README-en.md) is also in `generative-retrieval-reasoning` and retrieves directly with continuous vectors. EGR jointly learns item representations and next-item prediction through a shared encoder. GRAM-RR uses several category-anchored states and a per-click relative preference loss, and supplies candidate-specific branch states to its ranker. The papers use different training supervision and production settings, which precludes direct comparison of their production results.

### High-cost full experiments

**Too costly to reproduce (review DONE).** Sections 4.1 and 4.4 describe 10 million reasoning interactions and 119 million search impressions, a frozen Qwen3-32B teacher, three separate Qwen3-0.6B models and a daily refreshed IVF index. The production data and traffic are private, and the paper gives no training GPU hours. The complete matrix exceeds a single A100/A30 or a local Mac. This batch did not download model or task data, run GPUs, call model APIs or promote an Evolve operator.
