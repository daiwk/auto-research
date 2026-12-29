<!-- source-sha256: 9cb7cb0e54b07157602210cbff2a9dafad2f50168411322f7fc994a784abad2a -->
# Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.44087v1) · [PDF v1](https://arxiv.org/pdf/2612.44087v1) |
| Institution | Yufan Liu · Meta |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 01:26:21 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `burst-push` · CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/burst_push.py` · `tests/test_dec29_burst_push.py` |

## Paper summary

Closely spaced notifications compete for clicks. Meta uses random withholding after scoring to measure how many clicks later pushes recover. The decision rule can see only the preceding candidate’s gap and type.

~~~mermaid
flowchart LR
    A["Random withholding"] --> B["Net effects"] --> C["Fit cell order"] --> D["Evaluate adjacent pairs"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 1 of the paper](https://arxiv.org/pdf/2612.44087v1#page=1). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equation 2 divides the later click gain within one hour by the current click loss. In loss units Equation 1 scales singles by (1−p) and adjacent interactions by (1−p)². The interaction sums clicks under each single withholding and subtracts clicks under both extreme arms. Section 4 orders cells by loss per net delivery removed and thins the final cell fractionally.

### Offline and online results

In the live randomized holdout (Figure 1 and Section 3), recovery below a minute was 60%, replicated at 63% on five later days, versus 6% overall. At a 10% net delivery cut in the offline replay (Figure 3b), score bins lost 72.65% of random loss and adding gap and type lost 40.55%. The 44% reduction in loss has no live policy comparison.

## Local reproduction and limits

Synthetic pre-binned net effects and adjacent contrasts feed the local operator. The training half fixes order and fractional cuts before evaluation. Independent thinning omits nonadjacent and higher-order corrections. No user logs or production lift estimates are involved.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.burst_push import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `single_loss` | 1.93004 | 1.77272 | 2.63444 |
| `pair_corrected_loss` | 2.25004 | 2.09272 | 2.95444 |
| `extra_joint_loss` | 2 | 2 | 2 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

CEOS decomposes orders by click path to use additional observed labels. Random withholding supplies a counterfactual control under fixed arrivals. Even accurate single effects need interaction corrections when adjacent candidates share clicks.

## Full experiment

Section 2 and the ethics statement restrict the billions of scored candidates over 12 days and a five-day replication to a company warehouse. Absolute click rates and the holdout probability are undisclosed. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
