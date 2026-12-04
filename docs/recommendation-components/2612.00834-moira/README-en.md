# Moira: scenario-aware capacity and value-tiered traffic allocation

<!-- source-sha256: ae8c6383e912b5e36480a375585aec80a3bbe2121bd37209ddafdd99b046ea21 -->

[简体中文](README.md)

> CPU `component_only`, `l1_mechanism`. Only Eqs.2–6 gating, per-token projection, fixed sparse sampling/prefixes, R/Q and QPS-capacity arithmetic are implemented. This is not a complete MoMixer or Moira ranking model. Full industrial campaigns are not reproduced for cost; review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](https://arxiv.org/abs/2612.00834v1); [fixed v1](https://arxiv.org/html/2612.00834v1) |
| Organization | Tencent; Cuiwen Che and all coauthors list Tencent Inc., not Google/Meta |
| Original publication | **2026-12-01 03:20:42 UTC**, arXiv v1; collection date is not the original date |
| Author code | No author-code link in fixed v1; no dedicated public repository found/verified in this source review. This does not prove one was never released. |
| Local adapter / key | `adapter: null`; `moira`; no Evolve integration |
| Local code | `src/auto_research/reproductions/moira_components.py` |

## Original paper summary

### Motivation and changes

Tencent PCAD serves over ten thousand ad slots across platforms, scenarios and media. Slots covering about 20% of requests contribute over 80% of revenue. Uniform scaling spends inference resources on all traffic while rare scenario signals can be overwhelmed. Moira combines an explicit scenario pathway in MoMixer with value-tiered allocation of full-branch compute.

Full/lite branches share embeddings within one training graph. **Both train on all samples and backpropagate into shared embeddings**; training only on their respective tiers would introduce selection bias and distribution shifts when slots change tier. Online, separate exported inference graphs are independently deployed with one embedding service. This is not per-request expert activation inside one large graph.

```mermaid
flowchart LR
 H[Past 30-day slot revenue and requests] --> V[R/Q ranking and request-mass tiers]
 V --> F[High-value requests to full]
 V --> L[Low-value requests to lite]
 E[All samples and shared embeddings] --> S[Scenario gate and token projections]
 S --> M[Fixed sparse regrouping and prefixes]
 M --> B[Paper PFFNs and residual blocks]
 B --> F
 B --> L
```

Dual-branch training, PFFNs, residuals and serving in this diagram belong to the paper's complete system, not the local implementation.

<!-- paper-figure:start -->
### Original paper figure

[![Original Moira Fig.3: MoMixer architecture](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.00834v1#page=4)

Complete original Fig.3 and caption directly rendered from page 4; authors retain copyright. No scientific redrawing. Boundaries, arrows, dedicated e_g/e_p inputs and all modules were visually checked; the crop is complete and needed no adjustment. [Source, crop and SHA256](assets/provenance.json). PFFNs and task towers in the figure are not locally implemented.
<!-- paper-figure:end -->

### Core equations

Scenario features use dedicated embedding tables rather than the ordinary input table. Eqs.2–4 give:

$$
\delta=2\,\mathrm{Sigmoid}(\mathrm{ReLU}(e_gW_1)W_2),\quad
e'=\delta\odot e,\quad x_t=\mathrm{Proj}_t(e'_t).
$$

Split e′ into T equal segments, each with a separate projection. The local API receives explicit projection matrices, not a trained embedding system. Gates lie in (0,2); zero logits give exactly 1. Gamma 2 does not guarantee mean gate 1 for arbitrary inputs.

Eq.5 flattens the current tokens and selects D_m elements per output token. **Indices are independently drawn once per token at initialization, without replacement within each row, then reused at every forward. Different output tokens may reuse the same source element.** This is neither forward-time resampling nor sparse-MoE routing.

Eq.6 prefixes sampled scenario coordinates from e_p:

$$
x'_t=\mathrm{Concat}(\mathrm{Sample}_t(e_p,D_p),\mathrm{Sample}_t(x,D_m)),\qquad D_p+D_m=D.
$$

e_p uses the same scenario features as e_g but a **different embedding table**. Preserving width keeps PFFN inputs/parameter count comparable. Complete blocks also apply LN(X+X′), PFFN, another residual/normalization, mean pooling and task towers; none of those are implemented here.

Slot value is v_s=R_s/Q_s over the past n=30 days, updated daily. The high tier covers the top 20% of **request volume**, not 20% of slots. `request_value` checks and divides supplied historical aggregates; it does not verify timestamps, rank/select slots or perform routing.

Under comparable hardware, headroom, candidate counts and SLAs, Eq.8 estimates serving resources from QPS capacity:

$$
\frac{N_{new}}{N_{base}}=\frac{0.2}{1-0.5418}+\frac{0.8}{1+0.175}\approx1.117.
$$

The 11.7% increase is a **request-weighted reciprocal-capacity** calculation, not a weighted parameter count. Uniform full serving would require about 1/0.4582=2.182 times resources. The paper also changes FP32 baseline inference to FP16, so QPS differences cannot be attributed entirely to architecture or routing.

### Published evidence

Private Tencent logs span May 2025–September 2026, with hundreds of millions of daily samples and over 1,000 features, chronologically split into train/validation/test. At comparable scale, authors report relative AUC gains of 0.03%–0.05% for MoMixer-58M over RankMixer-55M. These are not local comparisons. The formula kernel trains no model and measures no AUC, GMV or effective rank.

The production control is the existing PNN/MLP 6M-dense baseline. Section V-G reports a **12-day production A/B**:

| Scope | Request routing | Relative GMV gain |
| --- | --- | ---: |
| High-value traffic | Full 100M | +2.64% |
| Low-value traffic | Lite 35M | +0.64% |
| Overall | Also includes untiered guaranteed-delivery contract ads | +1.96% |

Full/lite receive 20%/80% of requests **inside the Moira treatment**, not the A/B allocation ratio. Overall GMV includes untiered GD ads; it is not a 20/80 request-weighted mean of tier GMV gains, and revenue weights differ from request weights. Table III reports full/lite QPS changes of -54.18%/+17.50%, about +11.7% total resources, and P99 within production SLA without publishing its numeric threshold. Authors report full deployment. P-values, confidence intervals, A/B sample sizes and randomization units are not reported; no significance is invented.

## Local implementation

### Data contract and mapping

`scenario_tokens` implements Eqs.2–4 gates and per-token bias-free matrix projection. `fixed_indices` samples once without replacement. `sparse_prefix_mixing` executes supplied Eq.5–6 indices/prefix concatenation. `request_value` divides supplied past aggregates. `serving_resource_ratio` recalculates relative-QPS capacity only.

Embeddings, projection matrices and fixed indices are external inputs. Dedicated e_g/e_p tables, genuinely past aggregation windows, daily label updates, tier thresholds and experiment splits remain caller obligations; arithmetic does not establish production contracts.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.moira_components import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Checks and limits

`diagnostic` checks zero gate logits, per-token projections, fixed index reuse, D_p+D_m width and the paper-QPS arithmetic. These are small-tensor L1 checks, not ranking performance.

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind frozen source `0520159e2af04a547fd293ee403cb61e87bcb5a7`; checks pass for seeds 42/43/44. The [raw batch record](../../research-audits/dec04-latest/raw-cpu.json) covers 7 components × 3 seeds in about 1.602 seconds. This is **whole-batch CPU diagnostic time**, not per-method latency, training throughput, production QPS/GMV or GPU evidence. Multiple seeds do not upgrade L1 evidence.

CPU only, `REQUIRES_GPU_VALIDATION=False`. No PFFN/tower training, dual-branch model, optimizer, embedding-sharing updates, production tier service or full MoMixer. No CUDA path, A100/A30 measurement, deployment or Evolve integration.

### Same-topic comparison

[RankMixer](../../reproductions/2507.15551-rankmixer/README-en.md) uses parameter-free head/token rearrangement and independent PFFNs; its sparse version adds ReLU expert routing and dense-training/sparse-inference. MoMixer instead uses initialization-fixed element sampling plus scenario gates/per-layer prefixes. Moira additionally allocates serving by historical value. Fixed sparse sampling, expert activation and value routing are different mechanisms. Existing local RankMixer training scores cannot be compared against Moira arithmetic checks or establish Moira AUC/GMV gains.

### Full-campaign cost

**High cost: not reproduced; review DONE.** The paper uses TensorFlow distributed-GPU industrial training, 100M-dense full/35M-lite branches, full T=48/D=384/two blocks, private hundreds-of-millions-daily logs and over 1,000 features. Complete training, three-task/multi-backbone/scaling ablations, shared-embedding branches and 12-day production A/B exceed the bounded single-A100/A30-or-Mac scope; private logs/serving are unavailable. Total GPU-hours, GPU count and total data bytes are not reported. No budget is fabricated, and 100M parameters alone do not imply single-device infeasibility.

Retain sources and the cost decision, delivering only the selected CPU component without large downloads, probes or automatic retries. Complete reproduction remains not done; the L1 operators are implemented.

### Source review

Read fixed-v1 byline/date, Sections IV-A/B, Eqs.2–6/8, Sections V-A through V-G, Tables I–IV and conclusion. Original Fig.3/caption visually reviewed. Both RankMixer language versions were read; evidence tiers remain distinct. Integration group ownership does not imply Meta authorship.
