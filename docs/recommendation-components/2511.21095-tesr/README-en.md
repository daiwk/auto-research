<!-- source-sha256: a1016e5c248744923b8bd296eccda83acf0ee05965c0b01c4d28aa13bb955c32 -->
# TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design

[简体中文](README.md)

> **Review only, not reproduced.** Production A/B evidence verified. Full reproduction closes because private assets are unavailable; compute cost is unknown, not asserted excessive. No local scorer, metrics or GPU implementation.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Fixed v3](https://arxiv.org/abs/2511.21095v3) / [PDF](https://arxiv.org/pdf/2511.21095v3) / [Original v1](https://arxiv.org/abs/2511.21095v1) |
| Organization | Meta Platforms, Inc.; Juhee Hong, Meng Liu and Shengzhi Wang are equal-contribution first three authors; all v3 authors have Meta affiliations |
| First publication | **2025-11-26 06:29:18 UTC (v1)**, originally titled *Generative Early Stage Ranking*; v3 revised 2026-11-25 18:37:35 UTC, not a 2026 first publication |
| Author code | No independently verified TESR method repository found in fixed v3, official abstract or bounded title search. The paper explicitly withholds user data, weights and production logs. General Triton/Inductor/SilverTorch references are not TESR source. |
| Local key / Adapter | `tesr` / `adapter: null` |
| Local reproduction-code directory | None: review-only; no reproduction-code directory or cheap scorer substituted for the production chain |
| Source fingerprint | v3 PDF SHA256 `c3e9cd850a561b0f46749e17681505db57e8cbcf1de298d47382b95ab5fe4a92` |

## Original paper

### Motivation and changes

Early-stage ranking scores hundreds or thousands of candidates. Two towers decouple request/user and item computation but limit fine-grained candidate-history interaction. Fixed v3 retains the production two-tower path and adds engagement-specific author-ID Exact ID Matching (EIM) plus candidate-query HSTU-derived cross-attention over request-shared history.

History is encoded once, item features remain cacheable and broadcast is deferred. Fused interaction kernels and Inductor AOT compilation bound repeated work. Eligible training modules use BF16; serving uses FP16 dense execution and INT8 embeddings. Different older-version precision/module descriptions are not imported into v3.

```mermaid
flowchart LR
 A["Request history encoded once"] --> B["Shared history K/V"]
 C["Cached candidate features"] --> D["Candidate Q"]
 C --> E["Per-action author-ID matching"]
 B --> F["HSTU-derived cross-attention"]
 D --> F
 E --> G["Retained two-tower scoring stack"]
 F --> G
 G --> H["Fused interactions and AOT serving"]
```

### Original figure

[![Fixed-v3 Figure 2: shared and candidate-dependent work](assets/paper-figure-01.png)](https://arxiv.org/pdf/2511.21095v3#page=3)

> Complete Figure 2, legend and caption retained. 图片来自[原论文](https://arxiv.org/pdf/2511.21095v3)，版权归原作者所有. [Provenance](assets/provenance.json). Conference-template placeholders are not treated as a verified publication venue.

### Core equations

For action $p$, $c_p=\min(M,\sum_{h\in H_p}\mathbf1[author(c)=author(h)])$. Shared embedding lookup $E[c_p+o_pS]$, with $S=M+1$, reserves disjoint action ranges; a learned compressor combines action embeddings. Serving fuses raw-ID comparisons and capped counts without materializing the complete match mask.

For encoded history $H\in\mathbb R^{L\times d}$ and candidates $C\in\mathbb R^{N\times d}$, $Q=CW_Q,K=HW_K,V=HW_V$. Layers update candidates only: history stays fixed and candidates do not attend to each other. The HSTU-derived operator uses pointwise score activation and per-sequence scaling, **not default softmax attention**. The paper does not specify every activation/normalization parameter; missing formulas are not invented.

$$
C_{TESR}=C_{2T}(N)+C_{hist}(L)+C_{EIM}(N,\{L_p\})+C_{attn}(N,L).
$$

EIM costs $O(N\sum_pL_p)$ and attention remains $O(NLd)$ arithmetic. A Triton tile activates scores and accumulates into $V$ without writing the $O(NL)$ map to global memory: reduced traffic/scheduling overhead, not sublinear attention.

### Reported offline and online results

Section 3.1 uses private short-video production data. Basic has 4 heads, 256 dimensions and 1,024 events; Advanced has 512 dimensions and 2,048 events. Table 1 relative normalized entropy, lower is better, is −0.75%/−0.40% for Basic E/C tasks and −1.10%/−0.60% for Advanced. Removing either path degrades both tasks.

Section 3.3/Table 4 verifies two controlled live-production A/B experiments. Values below are **relative lift percentages, point estimate ± 90% confidence-interval half-width**, not percentage-point gains or 95% intervals. Traffic fraction, duration and total sample count are unreported.

| Treatment and contemporaneous control | E-task | C-task | Topline |
| --- | ---: | ---: | ---: |
| Basic vs Production Two Tower | +0.734 ± 0.109% | +0.288 ± 0.035% | +0.108 ± 0.019% |
| Advanced launch package vs Basic | +0.941 ± 0.154% | +0.562 ± 0.038% | +0.174 ± 0.022% |

All reported 90% intervals exclude zero. The second package includes other production changes, so it does not isolate Advanced architecture effects. The two lifts are not added.

Table 2 reports Basic/Advanced training QPS changes of −17%/−25%, model-only inference QPS changes of −36%/−43%, and total-model FLOPs changes of −12%/−15%. Table 3 uses a distinct protocol: comparable production-derived replay, roughly 800 candidates/request, p99 ≤ 80 ms and failure ≤ 0.1%. Basic sustains +3.1% request QPS and +1.8% candidate throughput/card. Faster end-to-end service does not mean a faster model kernel. These QPS protocols cannot be directly compared or used to infer lower net energy.

## Local review and limits

### Review scope and code mapping

All six v3 pages, Section 2 co-design, Section 3 evaluations, Tables 1–4 and privacy/compute limitations were read; official v1/v3 histories checked separately. No production embeddings/cache, EIM kernel, HSTU training, Inductor graph, replay or live A/B was implemented. No local metrics or Evolve operator. Author A/B results are not local reproduction scores.

### Same-topic comparison

[SIM](../../reproductions/2006.05639-sim/README.md) retrieves a candidate-relevant subsequence from lifelong history before exact interest modeling. TESR handles broad ESR candidate pools through shared history encoding, retained two-tower work and fused candidate-dependent execution. Search-based history reduction and execution-frequency reuse are different mechanisms. A state conditioned on candidate A is not an unconditional cache for B; TESR's fixed history side defines its reuse boundary.

### Full experiment and resource decision

`full_experiment_status=not_reproduced_private_assets`, `review_done=true`, `full_experiment_review_done=true`, `cost_unknown=true`; terminal private-assets disposition, no automatic retry. Sections 3.1/4 and ethics describe private production data/infrastructure and explicitly withhold logs, user data and weights. Faithful replay and live-traffic A/B cannot currently be reconstructed. Training-set size, GPU model/count and total hours are undisclosed: no claim that one A100/A30 lacks memory, nor invented fees. Small EIM/attention arithmetic may be affordable but does not reproduce the full co-design. No substitute scorer, asset download or probe is launched.
