# ARI: two-hop reverse indexing for ephemeral live streams

<!-- source-sha256: 5353bda05b54a3c3b088102c25164fd44879786a8abcc0941a5cbfbdaa47c147 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.00284v1) · [PDF v1](https://arxiv.org/pdf/2612.00284v1) |
| Company or author institution | Joseph Zhu, Google LLC. Institutions: Google LLC |
| Original publication date | **2026-11-30 19:59:56 UTC** (arXiv v1), fixed reviewed v1 2026-11-30 19:59:56 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `ari-reverse`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/approx_reverse_index.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Live streams churn as broadcasts start and end. ARI maps publishing and serving through one shared static semantic seed index, avoiding exact-ID history misses.

~~~mermaid
flowchart LR
    A["Stream embeddings"] --> B["Reverse fan-out"]
    B["Reverse fan-out"] --> C["History 1-NN"]
    C["History 1-NN"] --> D["Merge and score postings"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from the [original paper](https://arxiv.org/pdf/2612.00284v1#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\hat{s}_i=\arg\max_s\cos(h_i,s),\quad \alpha_u(s)=\max_{i:\hat{s}_i=s}\cos(h_i,s),\quad R(c)=\max_s\alpha_u(s)\cos(s,c).
$$

Publishing fans out to top-K seeds with bounded postings. The serving threshold applies to hop one; repeated seeds keep the largest history weight. Hop two filters watched or ended streams and keeps the maximum product across seeds.

### Evaluation in the paper

Section V-F reports 14-day user-diverted results of +1.30% live views, +1.16% daily engaged users and +6.69% logged-out cold-start views, using one fifth as many seeds.

## Local reproduction

### Input contract and code mapping

The CPU operator uses small supplied embeddings, postings and explicit watched/ended IDs. Exact cosine replaces ScaNN. Controls cover fan-out, deduplication, products, filtering, VCD/CCD; no TTL service or traffic is simulated.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.approx_reverse_index import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `vcd` | 0.00299768437 |
| `ccd` | 0.00203875511 |
| `viewer_coverage` | 1 |
| `corpus_coverage` | 1 |

bounded_postings, long_tail_routes_by_similarity, deduplicated_key_union, max_product_score, both_coverages.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Daily live seed indexes and embeddings, a production KV store, billions-scale request/update imbalance, and tens of millions of YouTube Live daily active users in a 14-day test. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

LSER precomputes user representations nearline and serves completed vectors; ARI shifts new-content search to publishing. Both need version consistency, with different cached objects. [Related paper](../2611.26096-lser-serving/README-en.md).
