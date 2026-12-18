# RoLGaL: temporal guardrails for corrected CVR labels

<!-- source-sha256: ff62b17921b73b509111e9f20c3e8afaad3809ad1bdbb0dc32f862208d7b4824 -->

[简体中文](README.md)

> CPU L1 mechanism diagnostics. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

## Paper information

| Field | Details |
| --- | --- |
| Paper link | [arXiv v1](https://arxiv.org/abs/2612.15876v1) · [PDF v1](https://arxiv.org/pdf/2612.15876v1) |
| Company or author institution | Xiaoli Gao, Meta. Institutions: Meta |
| Original publication date | **2026-12-09 22:47:24 UTC** (arXiv v1), fixed reviewed v1 2026-12-09 22:47:24 UTC |
| Author source code | No verified method-specific author source was located in the fixed manuscript and bounded public repository search as of 2026-12-18. |
| Local adapter / key | `adapter: null`, `rolgal-cvr`, CPU L1 |
| Local reproduction code | `src/auto_research/reproductions/rolgal_labels.py` · `tests/test_dec18_review_components.py` |

## Original paper

### Background and main change

Accidental conversions and delayed feedback can corrupt continual ads training. A one-step Gaussian observation model recovers soft labels, then compares them with a slower reference.

~~~mermaid
flowchart LR
    A["Noisy observation"] --> B["Bayesian posterior"]
    B["Bayesian posterior"] --> C["Log-odds risk gate"]
    C["Log-odds risk gate"] --> D["Auxiliary target"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from the [original paper](https://arxiv.org/pdf/2612.15876v1#page=2), PDF page 2, reproduced as a crop. Copyright remains with the original authors. [Source and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
y^*=\sigma(\operatorname{logit}(p)+(2y_{obs}-1)/(2\sigma^2)),\quad r=\mathbf1[|\operatorname{logit}(y^*)-\operatorname{logit}(g)|>\tau],\quad y^a=(1-r)y^*+r(cg+(1-c)y^*).
$$

Risky samples mix with the guardrail by c; c=1 uses the reference directly. Corrected labels supervise the auxiliary head, leaving the primary calibrated task intact.

### Evaluation in the paper

Section 5.5 reports a 12-day global A/B with +0.23% ±0.18% on an unnamed revenue-related metric, p<0.05 and no additional inference latency.

## Local reproduction

### Input contract and code mapping

The local routine consumes supplied observations, priors, guardrails and variance/threshold settings. It does not learn those inputs or train an ad ranker.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.rolgal_labels import diagnostic; print(diagnostic(42, device="cpu"))'
```


### Results and controls

All diagnostic controls passed for seeds 42, 43 and 44.

| Seed 42 metric | Value |
| --- | --- |
| `soft_posterior` | 0.518866712 |
| `risky_adjusted` | 0.1 |

bayes_posterior, risk_gate, guardrail_only_risky, soft_trust.

[Three-seed CPU metrics](metrics/component-cpu-seeds42-44.json).

### High-cost full experiments

Continual private ads CVR training with production guardrail predictions and global 12-day A/B testing; public offline noise controls do not reproduce the production campaign. Full experiment exceeds the available cost budget. Review DONE / not reproduced.

### Comparison in this topic

COTTI separates regular/promotion preference training from frozen-logit adjustments in serving; RoLGaL corrects an auxiliary training target. [Related paper](../2611.22597-cotti/README-en.md).
