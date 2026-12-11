# Cox-OPD trajectory survival weighting

<!-- source-sha256: 0e4a763d49448aaa81c1ef412859b7d59b71cda0b7e1926d2199ce517ca81e0d -->

[简体中文](README.md)

> The local CPU L1 evaluates survival weights and a clipped objective for fixed rollouts. The full training and evaluation matrix exceeds the local budget and cost review is closed.

## Paper information

| Field | Details |
| --- | --- |
| Paper | [Match While Alive, fixed v2](https://arxiv.org/abs/2612.12553v2) · [Full text](https://arxiv.org/html/2612.12553v2) |
| Company / institution | First author Xinyang Liu lists The University of Texas at Austin and Microsoft. The coauthors also list Georgia Institute of Technology. |
| First public date | **2026-12-08 06:29:59 UTC**, arXiv v1, announced December 9. The v2 revision was submitted December 9 at 19:15:14 UTC and announced December 11. |
| Author code | [TrajMatchingAlive, pinned revision](https://github.com/xinyangATK/TrajMatchingAlive/tree/7a9bdf89aeb6a7b81918e4c96617a1082184dea4), MIT code license |
| Local adapter / key | `adapter: null`, method key `cox-opd`, CPU L1 |
| Local reproduction code | `src/auto_research/post_training/cox_opd.py` · `tests/test_cox_opd.py` |

## Original paper

### Background and main change

Standard on-policy distillation scores every token on a student-sampled trajectory with the teacher. The paper models a latent matching lifetime and allocates credit using the risk accumulated before each token. The realized rollout length determines the baseline risk after generation. The authors separately sample teacher continuations to test the relation between weights and recoverability. The training weights themselves use cached scores.

```mermaid
flowchart LR
  A[Completed rollout and cached log probabilities] --> B[One-sided soft rejection]
  A --> C[Realized length gives the depth prior]
  B --> D[Proportional hazards]
  C --> D
  D --> E[Accumulate hazard before the current token]
  E --> F[Scale advantages by fixed survival weights]
  F --> G[Clipped policy objective]
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed v2 Figure 2, survival weights and teacher recoverability](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.12553v2#page=5)

Figure 2 and its full caption are cropped from page 5 of the [original paper](https://arxiv.org/pdf/2612.12553v2#page=5). Copyright belongs to the authors. The paper is distributed under CC BY 4.0. [Source fingerprint](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Let $\ell_t$ be the rollout student minus teacher log probability on the sampled token and $L$ the realized length. Equations (8), (10), (11) and (6) give

$$
\delta_t=[1-e^{-\ell_t}]_+,
\qquad S_0(k)=1-(k/L)^p,
\qquad \lambda_0(k)=-\log S_0(k)+\log S_0(k-1),
$$

$$
w_t=\exp\left(-\sum_{k<t}\lambda_0(k)e^{\beta\delta_k}\right),
\qquad \widehat A_t=-w_t\ell_t.
$$

The prefix sum excludes the current position, so the first token has weight one. The final token avoids the endpoint $S_0(L)=0$. Setting $\beta=0$ removes deviation scaling while retaining the depth prior. The unit weights of vanilla OPD require zero hazard.

### Evaluation in the paper

In fixed v2 Table 1, a Qwen3-4B student distilled from a 30B-A3B teacher averages 59.08 over six offline benchmarks, compared with 57.26 for vanilla OPD. Section 5.1 and Appendix B use mean@32 for math and estimate code pass@1 from four responses. The report presents offline comparisons.

## Local reproduction

### Input contract and code mapping

`survival_credit` takes finite log probability ratios for one completed rollout, with prompt tokens and padding excluded. It combines hazard rates in log space to preserve small baseline terms before rescaling. Following Appendix B.4, `clipped_rollout_loss` uses supplied new-to-old policy ratios and fixed advantages to compute the negative per-rollout clipped sum in Equation (3). The caller can average over rollouts under its batch protocol.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.cox_opd import diagnostic; print(diagnostic(42, device="cpu"))'
```

### Results, controls and cost

[Three-seed metrics](metrics/component-cpu-seeds42-44.json) compare short synthetic vectors with direct prefix sums and both clipping branches. Controls cover the first and last tokens, a change to the final score and zero sensitivity. There was no generation, teacher continuation, training, benchmark evaluation or Evolve. Section 5.1 uses 0.6B, 1.7B and 4B students with teachers up to 30B-A3B, 57K math and 25K code problems, 1,024 rollouts per update and a 16,384-token response cap. The author rollout launcher defaults to four-way tensor parallelism. The full matrix exceeds one A100 or A30 or a local Mac. Cost review is closed and the full matrix is not reproduced.

### Comparison in this topic

[ReActOPSD](../2612.07712-react-opsd/README-en.md) locally conditions the teacher on a validated self-generated marker and uses the score change from that hint to set its contribution. Cox-OPD uses past risk to weight later positions on the same completed rollout. These methods intervene at teacher context selection and credit assignment respectively.
