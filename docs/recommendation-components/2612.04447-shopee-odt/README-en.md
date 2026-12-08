<!-- source-sha256: 093bd024bda1f4498f0e384d6ed8241a6cec7d7101bd2cc17c059c1187acafce -->
<!-- translation-status: reviewed -->

# Shopee's business-controllable reranker: deep candidate queries attend to selected context

[简体中文](README.md)

> CPU L1 mechanism component for Off-Diagonal Transformer (ODT) Eq. 8, the empty-context branch, and appending selected KV. The complete industrial training, serving tests and production A/B were not reproduced because of cost. Review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv:2612.04447v1](https://arxiv.org/abs/2612.04447v1) · [fixed full text](https://arxiv.org/html/2612.04447v1) |
| Authors and institution | First author Lele Chang. All seven authors list Shopee Pte. Ltd. in v1 |
| First public date | arXiv v1 records **2026-12-02 13:11:32 UTC**, with the cs.IR bulletin on **2026-12-04**. The authors mention a prior on-hold submission, whose earlier public date was not verified. Conference and DOI fields on the first page are template placeholders |
| Author code | No public author implementation found. The fixed text has no author repository link, and searches by title and author did not confirm a release |
| Local adapter / stable key | No full adapter. CPU L1 key `shopee-odt` |
| Local code | `shopee_odt_components.py` in [reproductions/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/reproductions) |

## Original paper summary

### Background and main changes

Shopee's Product Detail Page (PDP) selects 16 items from roughly 300 mixed candidates. Each autoregressive round predicts CTR/CVR against the current slate prefix, combines business terms, applies feasibility masks, and selects an item. A static TensorFlow graph runs these operations together while retaining explicit candidate scores. First-layer candidate content projections can be reused across rounds. Deeper inputs evolve with the prefix, so ODT projects only candidate queries there. Deeper-layer K/V for the selected item is computed once after selection and added to the next round's shared cache. [Sections 3.1–3.5](https://arxiv.org/html/2612.04447v1#S3)

~~~mermaid
flowchart LR
  C[Current candidate states] --> Q[Deep candidate queries]
  P[Stable prefix and selected item KV] --> A[Candidate queries shared context]
  Q --> A
  A --> B[Residual and pointwise predictions]
  B --> M[Business scores and feasibility mask]
  M --> S[Select this round's item]
  S --> U[Project the selected item KV]
  U --> P
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Original Shopee ODT Figure 6](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.04447v1#page=8)

Image from the [original paper](https://arxiv.org/pdf/2612.04447v1#page=8). Copyright remains with the authors. Figure 6 shows deep-layer round computation and retains its complete caption. [Crop and fingerprints](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

Remaining candidates share context $P_t$, which contains the stable prefix $G$ and items already selected. In head $h$, $m_t$ is the context length and $d_h$ the head width. Equation 8 normalizes along the context axis.

$$
\alpha_{ij}^{(h)} =
\frac{\exp(q_i^{(h)\top} k_j^{(h)}/\sqrt{d_h})}
{\sum_{k=1}^{m_t}\exp(q_i^{(h)\top} k_k^{(h)}/\sqrt{d_h})},
\qquad a_i^{(h)}=\sum_{j=1}^{m_t}\alpha_{ij}^{(h)}v_j^{(h)}.
$$

Empty context returns zero. The residual, pointwise FFN and heads still carry candidate information. Subtracting the self contribution from vanilla output would leave its old denominator, so the remaining weights must be renormalized. Figure 6 compares the two operations that change per deep layer and round. K/V projection falls from $O(N_tD^2)$ to $O(D^2)$, and attention from $O(N_t(N_t+m_t)D)$ to $O(N_tm_tD)$. Query and output projections and the FFN remain. [Section 3.5, Eq. 8–9 and Figure 6](https://arxiv.org/html/2612.04447v1#S3.SS5)

### Reported offline and online outcomes

Table 2 reports that the full three-layer system improves request-level CTR/CVR GAUC by 0.53/0.79 percentage points over the single-layer production autoregressive Transformer. In each of six PDP regions, Table 4 compares 3% of real production traffic in treatment against two pooled baseline groups for one week. The authors report that every region's user-clustered 95% Order interval lies above zero. Numerical intervals, p-values, sample sizes and assignment units are undisclosed. The results below apply to the complete system, subsequently deployed to 100% of PDP production traffic.

| Region | Order | GMV | Revenue |
| --- | ---: | ---: | ---: |
| PH | +4.00% | +4.14% | +0.95% |
| TH | +2.68% | +2.89% | +1.72% |
| ID | +2.58% | +5.80% | +2.76% |
| TW | +3.87% | +2.38% | +2.04% |
| SG | +4.66% | +3.54% | +1.47% |
| MY | +2.73% | +2.51% | +1.22% |

A separate Philippine model-switching test reports ODT changes of +0.87% order/UU, +2.98% GMV and +3.48% revenue in Table 5. Its allocation and duration are undisclosed. The Indonesia Daily Discover rollout is a separate surface. Authors report mean serving latency of 6.76 ms and evening peak latency under 7.5 ms on the L40S path. [Sections 4.1 and 4.4, Tables 2, 4 and 5](https://arxiv.org/html/2612.04447v1#S4.SS4)

## Local reproduction

### Input protocol and code map

`odt_context_attention` accepts already projected head-major arrays, with queries shaped `(head, candidate, width)` and shared K/V shaped `(head, slot, width)`. It computes Eq. 8 with stable softmax and returns the head outputs. Empty context returns zero directly. `append_selected_context` takes one already selected KV slot, returns a larger cache and preserves the input. The complete paper system supplies selection, K/V projections, the residual and output layers, optional sinks, business-score fusion and static-graph serving.

### Results, controls and scope

Three synthetic CPU seeds exercise two-head scaling, candidate query isolation, zero for empty context, and the single-slot append. An independent per-query reference checks Eq. 8. The inputs are small sampled arrays, with no local measurement of CTR, CVR, order, GMV or production latency. [CPU evidence for seeds 42/43/44](metrics/component-cpu-seeds42-44.json).

### Same-topic comparison

[SORT-Gen](../../reproductions/2505.07197-sort-gen/README-en.md) uses a causal Transformer with ordered regression to estimate prefix-conditioned marginal value, then queues and masks to reduce the search set. Shopee's ODT changes sources of deep-layer KV while retaining a distinct query for every remaining candidate. Search-set size, business feasibility and attention support are separate choices.

### Complete experiment and cost decision

The production setup selects 16 of 300 items using three layers at width 128, private production features and CTR/CVR training logs, a static graph, L40S serving tests and six regional traffic experiments. The report does not quantify total training GPU hours or data bytes, and does not ship its serving image. One local Mac or single A100/A30 lacks the production assets and serving environment. **Not reproduced because of high cost. Review DONE.** The local result runs only a CPU attention component, with no model or experimental dataset downloads, paid API, GPU or Evolve integration.
