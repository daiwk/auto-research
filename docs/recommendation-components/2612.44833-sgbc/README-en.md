<!-- source-sha256: af44ce09cc8c85a33af1aac18092d860fc20e66319dcf2a4993d824a349b2858 -->
# SGBC: A Stackelberg Game for Bidding and Charge Correction

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.44833v1) · [PDF v1](https://arxiv.org/pdf/2612.44833v1) |
| Institution | Luzhan Yuan · JD.com |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-28 13:22:37 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `sgbc` · CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/sgbc.py` · `tests/test_dec29_sgbc.py` |

## Paper summary

The bidder moves before allocation. The settlement policy sees the auction result and base charge before adjusting the payment. Adjustments change later budgets, so the two policies are evaluated over the full trajectory.

~~~mermaid
flowchart LR
    A["Bid and observe allocation"] --> B["Measure residual after settlement"] --> C["Find best responses per bidder"] --> D["Maximize capped welfare"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 4 of the paper](https://arxiv.org/pdf/2612.44833v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equation 1 caps cumulative expected value separately for each advertiser. Equation 16 multiplies the base price by the action to obtain the adjustment. Equations 17–21 minimize residual mismatch and adjustment costs for each bidder, break response ties by leader welfare and compare bidders.

### Offline and online results

Page 6, RQ1 reports seven days of randomized campaign-ID buckets, with 30% on BR-SGBC and remaining eligible traffic on JD-BP. Platform revenue rose 1.52% and social welfare 1.02%, both with p = 0.01. Constraint satisfaction rose 0.52 percentage points. The authors report full rollout afterward.

## Local reproduction and limits

The finite-policy diagnostic scores synthetic trajectories with a diagonal correction map and Euclidean norm, then enumerates optimistic responses exactly. It does not train the BR-SGBC Transformers or PPO, test the dynamic welfare bound or validate online effects.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.sgbc import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `leader` | 2 | 2 | 2 |
| `follower` | 3 | 3 | 3 |
| `mean_welfare` | 4.58939 | 4.48033 | 4.50814 |
| `mean_correction_loss` | 0.13167 | 0.130492 | 0.141122 |
| `zero_correction_loss_same_leader` | 1.23284 | 1.24368 | 1.3496 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

SWAG injects a seven-day plan into the current bid. SGBC also conditions a settlement policy on the realized auction. It can change charges and future state while the current allocation stays fixed.

## Full experiment

Appendix D.2 uses private trajectories covering over a billion impression opportunities. The two causal Transformers total about 20 million parameters. One run takes about 12 hours on an H100 and the production experiment requires real campaign traffic. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
