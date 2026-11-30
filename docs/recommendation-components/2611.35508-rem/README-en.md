<!-- source-sha256: 0356bd95d8618a02e63a0b1f30b742fb08f5d2b0da4a053a13289c1a22158850 -->
# REM: from visual similarity to specification-level exact matching

[简体中文](README.md)

> `component_only`, CPU L1: AVF-IPF factor scores, constrained policies and lexicographic fusion. No VLM, teacher, behavior mining or production search. The complete experiment is **not reproduced because of high cost (review DONE)**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](https://arxiv.org/abs/2611.35508v1), fixed v1; method name REM |
| Company / institution | First author Qing Liu, equal contribution with Lianyu Du and Qiuyu Zhao; Taobao & Tmall Group of Alibaba |
| First publication | **2026-11-26 04:08:13 UTC**; captured November 30, not a same-day release |
| Author code | No dedicated author-code repository in fixed v1; no independently verified method code found in this review. Unverified does not mean definitely unreleased |
| Local adapter / stable key | `adapter: null`; `rem`; `auto_research.reproductions.rem_components.diagnostic` |
| Local implementation | `src/auto_research/reproductions/rem_components.py`; `tests/test_nov30_industrial_components.py` |

## Original method

### Motivation and changes

200mL and 250mL packages may look almost identical without being the same SKU. REM combines product content and historical search/filter evidence in a teacher that separates useful attribute keys from factually supported values, then distills a content-only student. A query VLM selects attributes from retrieved closed schemas. An intent-specific policy modulates AVF-IPF weights, the priority and granularity of visual/attribute tiers, with personalization breaking ties only inside the finest joint tier.

```mermaid
flowchart LR
 A[Product content and historical behavior] --> B[Dual-view teacher]
 B --> C[Content-only student and schema]
 D[Query image] --> E[Retrieved-schema VLM]
 C --> E
 E --> F[AVF-IPF compatibility]
 G[Offline intent-policy cache] --> H[Lexicographic tiered reranking]
 F --> H
 I[Visual and personalization scores] --> H
```

<!-- paper-figure:start -->
### Original figure

[![REM Figure 2: behavior supervision, online schema prediction and tiered fusion](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35508v1#page=3)

Original **Figure 2**, PDF page 3. The full diagram and caption were visually checked; only unrelated text was cropped. Copyright remains with the authors: arXiv's nonexclusive distribution license is not a CC license for this figure. [Source, coordinates and hashes](assets/provenance.json). The diagram shows the authors' system, not locally reproduced LLM/VLM stages.
<!-- paper-figure:end -->

### Equations

Eqs.7–9 count **products containing a pair**, not duplicate inventory rows:

$$
\operatorname{IPF}(p)=\log\frac{|P|+1}{N(p,P)+1},\quad
\operatorname{AVF}(p,Q)=\log\frac{|C_Q|+1}{N(p,C_Q)+1},\quad W=\operatorname{IPF}\operatorname{AVF}.
$$

Eqs.10–12 sum only query/product pair intersections, with factor multiplier $\rho_{Q,a}$. Policy $\pi=(\rho,o,\mathcal G)$ constrains $\rho\in[0,5]$, o to the two vis/attr permutations and each granularity to 2/3/4/5/8. Eq.14 sorts **ascending lexicographically**:

$$
\operatorname{key}(c)=(L_{o_1}(c),L_{o_2}(c),-S_{pers}(c)).
$$

Lower tiers are better, higher personalization is better. A lower-priority axis can only reorder ties on preceding tiers; this is not weighted score summation. The paper does not specify $Q^g$ thresholds, so none are invented locally.

### Reported results

Table 3 reports +5.54 percentage points in Top-1 exact-match relevance over 2,500 queries. Table 4 improves attribute F1 from 82.11% to 89.25% with retrieval, at an additional 33ms P50. These are different evaluations, not local gains.

Each Section 4.3 experiment runs two weeks on 5% of eligible traffic against its contemporaneous production baseline. Table 6's hierarchical fusion versus its weighted-summation baseline reports CTR **+1.19%**, CVR **+1.87%**, transactions **+2.16%**, GMV **+4.11%**. Attribute-granularity rows use their own baselines; do not add all lifts. The authors report p<.01 for reranking comparisons but no confidence intervals; no intervals or local significance are fabricated.

## Local implementation and limits

### Protocol and code

`attribute_pairs` accepts explicit schema key/value pairs, not a guessed string parser. Each product is a set for occurrence counting. `avf_ipf` executes Eqs.7–9; `factor_scores` executes Eqs.10–12 from supplied query pairs and catalog inventories. **No gold relevance or selection oracle is accepted.** `Policy` checks constraints and `hierarchical_rank` implements Eq.14.

Callers supply both already-quantized tier mappings, integer values in [0,g), without choosing thresholds from test labels. Local 4/4 defaults are an API example, not a claim about the authors' static configuration. Equal complete keys retain input order, an explicitly local deterministic tie convention. Teachers, students, query VLMs, retrieval, intent clustering, policy generation/validation selection and CTR/CVR prediction are absent. There is no executable Evolve mapping.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rem_components import diagnostic; print(diagnostic(42))'
PYTHONPATH=src python -m pytest tests/test_nov30_industrial_components.py -q
```

### Results and negative controls

In three teaching products, red is universal and receives zero weight; only one has 200mL, yielding $(\log2)^2$ on that match. Swapping visual/attribute priority can change the top result, while arbitrarily large personalization cannot cross a higher-priority tier. [Three-seed metrics](metrics/component-cpu-seeds42-44.json) and [raw execution](../../research-audits/nov30-latest/raw-cpu.json) bind source. Repeating identical controls under three seeds is not a recommendation capability comparison.

Tests cover product-level deduplication, missing/universal zero contributions, rho=0, lexicographic versus weighted-sum behavior, both axis orders and stable full ties. They reject missing/duplicate candidate IDs, string-shaped fake pairs, invalid tiers, policy bounds and non-CPU calls. No product, image or behavior data were downloaded; supplied tiers do not demonstrate model understanding.

### Full-experiment cost decision

Section 4.1 creates 1.1M product SFT instances across a year and 8,000+ categories, uses a Qwen3.7-Max API teacher and trains a 30B-A3B student for five epochs. Query-VLM training uses 4.2M pairs, 30 epochs and **32 H20 GPUs**; serving uses 50 H20s. Roughly 12,000 intent clusters each receive eight policy proposals selected on isolated day-t+1 replay; the final annotated reporting set is not used for selection. Private data, multi-stage models/API calls and production infrastructure exceed one A100/A30 or Mac. Total hours are undisclosed. The complete experiment is **not reproduced because of high cost (review DONE)**, with no downloads, probes or retries. A CPU sorting kernel is not a substitute training pipeline.
