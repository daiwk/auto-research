<!-- source-sha256: 97119ac41bb00b6e10e46e3aeb173676f824edcbf84c55aa282e37b09e5d2774 -->
# Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.33820v1) · [PDF v1](https://arxiv.org/pdf/2612.33820v1) |
| Institution | Shuli Wang · Meituan |
| Original publication date · first announcement · revision if applicable | 2026-12-21 01:38:10 UTC (arXiv v1) · 2026-12-22 |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `ceos` · CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/ceos.py` · `tests/test_dec26_ceos.py` |

## Paper summary

A user can order elsewhere without clicking an impression. CEOS shares conversion features between clicked and unclicked order heads so cross-entry orders inform training while serving keeps the click path.

~~~mermaid
flowchart LR
    A["Impressions and orders"] --> B["Click and order heads"] --> C["Mixture loss"] --> D["Click-path score"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 2 of the paper](https://arxiv.org/pdf/2612.33820v1#page=2). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

In Eqs. 2–4, c is click probability and w₁ and w₀ are order probabilities conditional on click status. The full order mixture is c·w₁ + (1−c)·w₀. Serving uses c·w₁ alone. Loss weights are 1, 1, 0.5 and 0.3 for click, both conditional heads and mixture consistency.

### Offline and online results

The auxiliary head has an offline AUC of 0.7436 on unclicked exposures. Table 4 compares 5% user arms against deployed ESMM for seven days after one warm-up day. Relative revenue lifts are 2.3%/4.1%/3.9% across A/B/C and attributed GMV lifts are 6.6%/3.8%/5.2%. Attribution alone does not establish incremental GMV.

## Local reproduction and limits

ceos_loss isolates gradient paths on eight synthetic exposures. Permute only unclicked orders with the mixture loss off, then disable the auxiliary loss as a negative control. A separate full-loss SGD step checks serving_score without the auxiliary head.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.ceos import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `shared_gradient_delta_l2` | 0.347597 | 0.166225 | 0.276353 |
| `loss_before` | 1.88157 | 1.92264 | 1.9627 |
| `loss_after` | 1.87171 | 1.91714 | 1.94315 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

ESMM predicts the joint event of clicking and converting over all impressions. CEOS retains that serving product and lets unclicked orders alter shared features used by the clicked head. Disable the mixture term to isolate this route.

## Full experiment

Section 4 uses 30 days of private logs at about 30M, 400K and 170K impressions per day. Repeating three backbones across seeds and measuring live attribution exceeds the local budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
