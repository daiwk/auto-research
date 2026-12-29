<!-- source-sha256: d50712d06ca90107ef33850b87b2bff6ebcda15d1483f01631bff02fe4eee27f -->
# LiveOPD: Advantage Freshness Governs Stability in Asynchronous On-Policy Distillation

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.42984v1) · [PDF v1](https://arxiv.org/pdf/2612.42984v1) |
| Institution | Hejian Sang · RadixArk / Princeton University / Cornell University |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-26 18:55:42 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `live-opd` · CPU L1 |
| Local reproduction code | `src/auto_research/post_training/live_opd.py` · `tests/test_dec29_energy_live.py` |

## Paper summary

An asynchronous sampler can lag behind the training policy. LiveOPD retains the sampled token’s draw probability and teacher score and recomputes its baseline under the current student.

~~~mermaid
flowchart LR
    A["Record draw probability"] --> B["Teacher score"] --> C["Live student score"] --> D["Detached weight"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 2 of the paper](https://arxiv.org/pdf/2612.42984v1#page=2). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 1–3 set A = log t − log p + (1−α)(log p − log q) for teacher t, live student p and sampler q. Detach the advantage and the default weight min(p/q, 2). With exact importance ratios the additional KL repulsion has coefficient 1−α.

### Offline and online results

In Table 3 on 64K Terminal-Bench 2.1 with update interval 16 and no centering, Valid scores are 5.5% and 25.0% for α of 0 and 1. No production test is reported.

## Local reproduction and limits

The CPU loss averages valid tokens. Small vocabulary enumeration checks the exact gradient decomposition. Truncated weights are checked at teacher agreement. No asynchronous server or throughput measurement runs.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.live_opd import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `stale_norm` | 0.0940961 | 0.234138 | 0.218015 |
| `live_norm` | 0 | 0 | 0 |
| `proximal_norm` | 0.023524 | 0.0585345 | 0.0545038 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

LiveOPD uses three probabilities of one sampled token to correct baseline lag. CS-OPD needs the mass of alternative sets to redirect negative feedback. One teacher scalar cannot reconstruct that set.

## Full experiment

Appendix B splits eight H200s across training, sampling and the teacher. Each long-context arm uses 125 steps, batches of 32 and a 64K context. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
