# AMAP CEMA behavioral alignment and structured negatives

<!-- source-sha256: 8dd9d355b9ef32bf27554835a82871c418cb303b463a44a43675a1bdf17c2f6e -->

[简体中文](README.md)

> The CPU L1 component samples structured negatives from a supplied catalog and computes behavioral weighted InfoNCE on given vectors. Full model training and production experiments exceed the local budget. Cost review is closed.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Fixed v1](https://arxiv.org/abs/2612.18101v1) · [Full text](https://arxiv.org/html/2612.18101v1) |
| Company / institution | Yi Zou and equal-contributing author Siyuan Wang list AMAP, Alibaba Group, as do the coauthors |
| First public date | **2026-12-11 07:42:42 UTC**, arXiv v1, announced in cs.IR on December 14 |
| Author source code | No public implementation found in fixed v1 or targeted title and author repository searches as of 2026-12-14 |
| Local adapter / key | `adapter: null`, `cema`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/cema_contrastive.py` · `tests/test_dec14_cema_contrastive.py` |

## Original paper

### Background and main change

AMAP retrieves experiences both from notes and from points of interest (POIs). CEMA first links notes, POIs and auxiliary products with six generative tasks. Its second stage uses later note clicks, product clicks and navigation in a session as behavioral positives. Serving fetches a daily refreshed neighbor list by trigger ID before the existing multi-channel ranker.

~~~mermaid
flowchart LR
    A[Generative tasks across notes POIs and products] --> B[Shared semantics]
    C[Later activity in the same session] --> D[Behavioral pairs and structured negatives]
    B --> E[Weighted contrastive alignment]
    D --> E
    E --> F[Refresh neighbors offline]
    F --> G[Fetch candidates by ID]
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed v1 Figure 2, semantic training, behavioral alignment and serving](assets/paper-figure-01.png)](https://arxiv.org/html/2612.18101v1#S3.F2)

Figure 2 is from the [original paper](https://arxiv.org/html/2612.18101v1#S3.F2). Copyright belongs to the authors. The article provides the caption. [Fixed HTML and original PNG fingerprints](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Section III-C uses four negatives of the positive's entity type, excluding the POIs of the anchor and positive and those linked to the anchor. It samples up to two hard negatives that share the positive's city and broad category, then fills the group from the remaining eligible catalog. Equations (4) and (5) use cosine scores of the anchor and its own five candidates:

$$
\ell_i=\log\!\left(1+\sum_{j=1}^{4} e^{(s_{ij}^{-}-s_i^{+})/\tau}\right),\qquad
\mathcal{L}_{\rm ret}=\frac{1}{B}\sum_{i=1}^B w_i\ell_i .
$$

Note clicks have weight one and product clicks and navigation have weight 0.5. Each softmax uses only its four explicit negatives. The batch denominator is the group count $B$, with temperature 0.07 by default.

### Evaluation in the paper

Section IV-E and Table IV report a five-day AMAP homepage experiment with 9% of traffic per arm. Adding CEMA-2B to the existing channels raised card impression-level CTR by 2.94%, user-level CTR by 2.25%, card clicks per user by 2.51% and feed daily active users by 2.39%. All four are marked significant. Card impressions per user fell by 0.42%, with no significance marker. Fixed v1 also reports three months of full serving on discovery, same-city and nearby feeds. These production results apply to the complete added channel.

## Local reproduction

### Input contract and code mapping

`sample_negatives` takes positive metadata, the anchor and linked POIs, unique catalog IDs and a random generator supplied by the caller. It samples eligible items without replacement, fills any missing hard slots from the remaining eligible items, and rejects catalogs that cannot provide four. `alignment_loss` uses a normalized anchor and five vectors in each group with the positive first. The event sets the weight. Session pairing, content encoding and production indexing stay with their respective upstream stages.

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cema_contrastive import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### Results, controls and cost

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json) exercise type and POI exclusion, hard-pool backfill and weighted loss with no implicit batch negatives on synthetic inputs. Section IV-A uses 32 H20 GPUs, about 260,000 instruction examples and 26,700 behavioral groups. Offline evaluation ranks against a catalog of 3.03 million notes. The actual catalog, interaction logs, daily index and production traffic exceed the resources of one A100 or A30 or a local Mac. Cost review is closed and the full experiments are not reproduced.

### Comparison in this topic

[CAMIE](../../reproductions/2608.30255-camie/README-en.md) aligns content with co-engagement item pairs through symmetric in-batch InfoNCE. CEMA weights different behavior types across notes, places and auxiliary products and draws same-city, same-category hard negatives from a structured catalog. The candidate sets and measured outcomes differ across the two systems.
