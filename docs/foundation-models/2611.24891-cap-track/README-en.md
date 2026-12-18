# CAP-AND-TRACK: refusal-driven capacity tracking

<!-- source-sha256: d13a5166da9b9df890958b9569fe9aceb777dfaeb58bf1d0922239b135f72b32 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2611.24891v1) · [PDF v1](https://arxiv.org/pdf/2611.24891v1) |
| Company or author institution | Benjamin Novotny, Meta. Institutions: Meta |
| Original publication date | **2026-11-18 18:34:10 UTC** (arXiv v1), fixed reviewed v1 2026-11-18 18:34:10 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `cap-track`, CPU L1 |
| Local reproduction code | `src/auto_research/foundation_models/cap_track_dispatch.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

A fixed dispatch rate becomes stale when fleet capacity and token mix change. CAP refuses promptly; TRACK updates the capacity-domain rate from labeled 429s and successes.

~~~mermaid
flowchart LR
    A["Success/429 counters"] --> B["Domain controller"]
    B["Domain controller"] --> C["Multiplicative update"]
    C["Multiplicative update"] --> D["Quiet/freeze gate"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2611.24891v1#page=4), PDF page 4, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
f=n_{429}/(n_s+n_{429}),\quad r'=r\times\{1.03,0.99,0.85,0.5\}
$$

Section 4.3 divides capacity refusals by successes plus refusals. At ≤2% the rate rises 3%; cut multipliers are .99 through 50%, .85 through 65%, and .5 above 65%. Section 5 blocks climbing below 75% utilization and freezes the target when requested.

### Evaluation in the paper

The paper reports operation up to about 16,000 requests/s through nine fleet resizes, with static-rate controls, replay and live workloads.

## Local reproduction

### Input contract and code mapping

The CPU operator uses supplied domain counters and an explicit freeze flag. It computes the next rate without gateway, queue leases or load testing.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.cap_track_dispatch import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `rate_after_severe_cut` | 71 |

increase_at_target, quiet_gate, three_cut_tiers, frozen_or_no_signal.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Six production workloads across fleets peaking above 4,000 accelerators plus external provider reservations, live A/B and workload replay. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

LoopCache optimizes draft/KV paths inside a model; CAP-AND-TRACK changes request dispatch rate across a capacity domain. [Related paper](../2611.24301-loopcache-interface/README-en.md).
