# Frames: versioned shared-prefix accounting for agents

<!-- source-sha256: ccedf0148efe8a3274b3d49172179259625c2b6af0c72476b57d1624ba77393a -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.25352v1) · [PDF v1](https://arxiv.org/pdf/2612.25352v1) |
| Company or author institution | Bing Dai, Google. Institutions: Google |
| Original publication date | **2026-12-15 19:05:13 UTC** (arXiv v1), fixed reviewed v1 2026-12-15 19:05:13 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `frame-cache-replay`, CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/frame_cache_replay.py` · `tests/test_dec18_review_supplement.py` |

## Original paper

### Background and main change

Provider prefix reuse depends on bytes, tools and cache-key parameters. Frames compile stable blocks into a named prefix, move volatile state to the tail and price TTL choices from call ledgers.

~~~mermaid
flowchart LR
    A["Fixed tools and prefix"] --> B["Content affinity and scope"]
    B["Content affinity and scope"] --> C["TTL hit or write"]
    C["TTL hit or write"] --> D["Priced replay"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Section 7.3 original results table](assets/paper-figure-01.png)

Section 7.3 original results table from the [original paper](https://arxiv.org/pdf/2612.25352v1#page=17), PDF page 17, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
C=N_u+p_rN_r+1.25N_{w,5m}+2N_{w,1h},\qquad p_r\in\{0.05,0.10\}.
$$

Section 3.2 hashes tools, frame bytes and model for affinity while pinning other request parameters. Auto chooses a long TTL after a recent call within an hour; reading a warm short entry with a long marker retains its short lifetime.

### Evaluation in the paper

In 206,753 calls from one workspace, writes account for 54–68.4% of input spend. Section 7.2 alternates 12 threads and reports first-call reads rising from 16.3% to 72.9%, a 61% cost reduction at read price .05. In Section 7.3 auto breaks even at the third spaced thread.

## Local reproduction

### Input contract and code mapping

CPU inputs are synthetic prefix bytes, tools, non-text keys, timestamps and token counts. The replay handles one shared prefix per call; no user sessions, model/provider calls, eviction, lookback or quality gate are exercised.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.frame_cache_replay import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `fixed_short_cost` | 500 |
| `auto_cost` | 345 |

auto_cold_then_upgrade, third_call_break_even, warm_read_retains_short_ttl, nontext_parameter_miss, byte_mutation_miss, priced_token_ledger.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

206,753 calls in 14,022 sessions from one private developer workspace; commercial provider, 182,108-call replay, three live experiments across 34 threads. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

Cache Engineering (AKV) changes active KV via drop and repos and tracks operation history. Frames govern client-side prefix stability and TTL, without touching model K/V tensors. [Related paper](../2610.28577-cache-engineering/README-en.md).
