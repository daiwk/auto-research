<!-- source-sha256: 92229d8e328261d28332d1157b0d24276fc22c5eabee7f754bad60829b0b29e6 -->
# CS-OPD: On-Policy Distillation with Calibrated Set Supervision

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.36722v1) · [PDF v1](https://arxiv.org/pdf/2612.36722v1) |
| Institution | Bingxiao Wu · National University of Defense Technology |
| Original publication date · first announcement · revision if applicable | 2026-12-21 09:06:42 UTC (arXiv v1) · 2026-12-23 |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-26. |
| Local adapter / key | `adapter: null` · `cs-opd` · CPU L1 |
| Local reproduction code | `src/auto_research/post_training/cs_opd.py` · `tests/test_dec26_cs_opd.py` |

## Paper summary

Negative feedback identifies a token to suppress. CS-OPD routes on the raw teacher versus rollout log probability difference, then asks the current student to restore mass across under-supported candidates. Positive feedback retains the clipped ratio loss.

~~~mermaid
flowchart LR
    A["Negative feedback"] --> B["Calibrate head"] --> C["Deficit event"] --> D["Match mass"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 2 of the paper](https://arxiv.org/pdf/2612.36722v1#page=2). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Equations 1–5 calibrate the teacher on the union of its top K and the sampled token using the student-to-teacher log-score spread ratio clipped to [0.25,4]. Preserve union mass. Only head tokens with a strict deficit enter D. Freeze its target P and minimize Bernoulli KL with current mass Q normalized over the full vocabulary.

### Offline and online results

Table 1 gives equally weighted average accuracy over four math benchmarks. Vanilla OPD and CS-OPD score 20.31% and 25.13% for 1.7B, then 4.23% and 18.34% for 0.6B. These are Avg values. No live A/B test was reported.

## Local reproduction and limits

token_loss evaluates event and complement log masses separately in double precision. Synthetic 32-way logits check descent and a gradient L1 norm of twice the absolute mass error. response_mean retains valid zero-loss positions. There are no model rollouts.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.cs_opd import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `alpha` | 1.4943 | 1.47362 | 0.841097 |
| `deficit_size` | 8 | 9 | 12 |
| `mass_gap` | 0.431169 | 0.642304 | 0.436714 |
| `kl_before` | 0.554291 | 1.03725 | 0.405816 |
| `kl_after` | 0.549378 | 1.02658 | 0.401341 |
| `gradient_identity_error` | 1.11022e-16 | 0 | 1.11022e-16 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

MOPD mixes distributions from domain teachers at student prefixes. CS-OPD holds the teacher fixed and constrains one event while leaving within-set proportions free. Isolate each effect by holding teachers and prefixes constant.

## Full experiment

Section 4 and Appendix A.4 use four 80 GB A100s for Qwen3 distillation on 17,917 DAPO prompts. Caps of 8,192 training and 31,744 evaluation tokens make the full comparison costly. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
