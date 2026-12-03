# RankCert: leaderboard certificates with weak-oracle and contamination budgets

<!-- source-sha256: dffca0a1e1ab906b8a5c0a11050673ff4d1e1c7fc5d57723ff5afe539cea7665 -->

[简体中文](README.md)

> CPU `component_only`, `l1_mechanism` statistical kernel. No Agent, semantic judge or real leaderboard evaluation. Full campaigns are not reproduced for cost; review DONE.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [RankCert](https://arxiv.org/abs/2612.04061v1); [fixed v1](https://arxiv.org/html/2612.04061v1) |
| Institutions | University of Southern California, Peking University, University of Macau, University of Manchester, Stevens Institute of Technology, Westlake University; not Google/Meta |
| Original publication | **2026-12-02 15:59:49 UTC**, arXiv v1; the December 3 code commit and this collection are not the paper's first-publication date |
| Author code | [hobezhang816/Rankcert](https://github.com/hobezhang816/Rankcert), MIT; reviewed commit `c80a6d0848b6beb114800120bce8b34042c25e89`; independently implemented formulas, no upstream source copied |
| Local adapter / key | `adapter: null`; `rankcert`; no Evolve integration |
| Local code | `src/auto_research/agent_research/rankcert.py`; `tests/test_rankcert.py` |

## Original paper summary

### Motivation and changes

An automatic pass need not mean semantic correctness, and public tasks may be contaminated. Ordinary score error bars address sampling noise, not either bias channel. RankCert audits passing cells for false-positive bounds, debits floors for contamination, deflates ceilings with detected-FP lower bounds, and certifies only separated intervals. Unresolved comparisons remain abstentions.

```mermaid
flowchart LR
 Y[Frozen outcomes and audit] --> U[FP bounds and contamination budget]
 U --> F[Per-cell floor and ceiling]
 F --> I[Simultaneous intervals and partial order]
 F --> E[Predictable betting e-values]
 E --> B[e-BH admit or no-go]
 I --> A[Unresolved comparisons abstain]
```

<!-- paper-figure:start -->
### Original paper figure

[![Original RankCert Figure 2: audit-to-certificate pipeline](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.04061v1)

Image from the [original paper](https://arxiv.org/pdf/2612.04061v1); copyright belongs to the original authors. The stored bytes come from the original PNG in the author's [pinned commit](https://github.com/hobezhang816/Rankcert/blob/c80a6d0848b6beb114800120bce8b34042c25e89/code/figures/pipeline.png), unchanged and not cropped from the PDF. All four stages, arrows and admit/no-go qualifications were visually checked. [Provenance, SHA256 and retrieval exceptions](assets/provenance.json). It is not a local capability result.

Complete caption paraphrase: the input is a binary outcome matrix for M agents and n tasks. Stage 1 audits passing cells by stratum, giving FP lower bounds u- and upper bounds u+ valid under A1 or a complete audit. Stage 2 converts stale/fresh pass-rate gaps into contamination debit c. Stage 3 constructs floors f=Y(1-u+)-c and ceilings g=Y(1-u-)+v(1-Y), where v credits possibly correct failures. Finite-sample radii and Bonferroni/maxT simultaneity widen these into clean intervals [L,U]. Stage 4 certifies partial orders, rank sets and top-k membership from nonoverlap with family-wise error control; betting e-values feed e-BH admission from floors (needs A1 and independent instances) and reflected A1-free no-go from ceilings. Lower FP bounds deflate ceilings and, with sufficient audit/sample power, may certify conclusions contradicting raw scores. This preserves all caption mechanisms/conditions in paraphrase, not a verbatim quotation or a claim that the local kernel implements every displayed interval method.
<!-- paper-figure:end -->

### Core equations

For k detected false positives among N audited passes in one pre-specified stratum, Eq.2 uses two-sided Clopper–Pearson bounds:

$$
u^- = B^{-1}(\delta/2;k,N-k+1),\quad
u^+ = B^{-1}(1-\delta/2;k+1,N-k).
$$

The lower endpoint is zero at k=0 and the upper endpoint one at k=N; this implementation requires N≥1. Joint audit coverage needs a preallocated delta across strata. A detect-only audit's upper bound concerns detected false positives and does not establish A1.

For official binary outcomes Y, contamination debit c and failure-correctness credit v:

$$
f=Y(1-u^+)-c,\qquad g=Y(1-u^-)+v(1-Y).
$$

Keep negative floor contributions until averaging; clipping first inflates the floor. A1 requires u⁺ to cover true FP. A2 requires the average debit to cover public-to-clean inflation. A3 is pass-is-necessary (v=0), or a valid bound on correctness conditional on an observed failure. A contamination budget or sensitivity parameter is not a measured contamination rate inferred from Y.

The local source-permitted variant uses Hoeffding and Bonferroni, with delta=alpha_rank/(2M), n independent or conditionally valid units, floor range [a,b] fixed before outcomes, and ceiling range [0,1]:

$$
L_m=\max\{0,\bar f_m-(b_m-a_m)\sqrt{\log(1/\delta)/(2n)}\},\quad
U_m=\min\{1,\bar g_m+\sqrt{\log(1/\delta)/(2n)}\}.
$$

Certify m≻j only for strict L_m>U_j. Touching/overlapping intervals abstain. Rank sets are [1+#{j:L_j>U_m}, M−#{j:U_j<L_m}], supporting top-k in/out certificates. Audit and contamination miscoverage are additional to alpha_rank.

Eq.8 uses capital ∏ᵢ[1+lambdaᵢ(fᵢ−tau)] for admission and ∏ᵢ[1+lambdaᵢ(tau−gᵢ)] for reflected no-go. This kernel chooses **fixed predictable bets** allowed by the theorem: lambda=gamma/(tau−a) and gamma/(b−tau), respectively, with 0<gamma<1. Log capital prevents overflow. It does **not** implement experimental truncated-Kelly, empirical-Bernstein, WSR or maxT bootstrap. e-BH takes the largest k satisfying E_(k)≥M/(alpha_gate k).

No-go is A1-free, not assumption-free: it needs a valid ceiling/A3 and A4's pre-specified, score-independent ordering and conditional mean bound. Arbitrary dependence across agents' e-values does not allow arbitrary dependence within one agent's tasks. Pre-specified cluster means allow within-cluster dependence but still need the corresponding between-unit conditions. Equal cluster weighting with unequal sizes does not automatically preserve the instance-weighted target.

### Published evidence

| Author setting | Reported result | Interpretation boundary |
| --- | --- | --- |
| Verified, 172 agents/500 tasks, maxT without bias debit | 57.2% pairwise relations certified; 0% adjacent relations; #1 unresolved | Not a local Hoeffding-kernel measurement |
| Expert-audited top 29 agents | 0 of 406 pairwise relations certified | Unresolved, not equal ability |
| Full 172-agent no-go, clean bars 50/60/70% | 39/72/127 no-go certificates | A1-free, not assumption-free; repo-cluster gives 6/13/49 |
| Joint human-audit bounds on 20 agents | Only 3 joint admissions at 50% | The 17 per-model 95% admissions are not a joint guarantee |
| Known-target semi-simulation | Naive clean-FDR 0.39–0.77; RankCert 0 with 10/29 admissions | T3 estimator validation, not measured latent real ability |

No production online A/B is reported. Deployment gates here are offline leaderboard analyses, not production traffic experiments.

## Local implementation

### Data contract and mapping

`clopper_pearson` maps to Eq.2; `clean_envelopes` to Eqs.3–4; `simultaneous_intervals` to the Hoeffding variant of Eq.6; `certified_order` to Eq.7; `betting_log_evalue`/`e_bh` to Eq.8 and its gate theorem; `cluster_means` to the appendix's pre-specified cluster units.

`certify` assumption flags are **caller assertions, not assumption validation**. Defaults fail closed: without A1, use zero floors and disable admission; without a valid ceiling, use U=1 and disable no-go; without the conditional-mean declaration, return [0,1] and no gate decisions. Setting a flag True does not measure semantic correctness. Diagnostics contain only small synthetic outcome matrices and fixed illustrative audit budgets, not an actor reading gold answers.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.rankcert import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_rankcert.py -q
```

### Checks and limits

All 26 targeted tests pass, including CP boundary counts/invalid inputs, negative floors, declared ranges, strict partial orders, largest-k e-BH, log overflow protection, enumerated Bernoulli null capital, absent-A1 admission suppression, default abstention, cluster-unit counts and unequal-cluster weighting. Ruff passes.

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind frozen source `0520159e2af04a547fd293ee403cb61e87bcb5a7`; checks pass for seeds 42/43/44. The [raw batch record](../../research-audits/dec04-latest/raw-cpu.json) covers 7 components × 3 seeds in about 1.602 seconds. This is **whole-batch CPU diagnostic time**, not per-method latency, model/Agent ability, measured real clean-FDR or GPU evidence. Multiple seeds do not upgrade L1 evidence.

CPU only, `REQUIRES_GPU_VALIDATION=False`; CUDA/MPS rejected. No Agent, semantic adjudication, contamination identification, trained judge, complete interval-method matrix, eight-board rerun or Evolve promotion.

### Same-topic comparison

[BranchCert](../2611.41181-branchcert/README-en.md) saves paid reads on a fixed finite score table using uniform without-replacement confidence sequences and a shared parent cache. RankCert bounds an unknown clean population target using audit/contamination envelopes, controlling ranking and selection errors separately. BranchCert's anytime validity does not replace A1/A3/A4; RankCert's between-agent e-value dependence guarantee does not replace BranchCert's sampling contract. Both may abstain, but protect different quantities and charge different units.

### Full-campaign cost

**High cost: not reproduced; review DONE.** The full matrix covers eight boards, 323 systems, cross-judge audits and multiple interval/bias/bar sensitivities. A separate Qwen2.5-Coder-32B-Instruct-AWQ audit judges 720 patches from 18 agents. Upstream states that original cross-board rosters/generations are unavailable; new runs require supplied models/weights and may differ numerically. Fresh generation, judging and human-audit campaigns exceed this task's bounded single-A100/A30-or-Mac budget. No GPU-hours are invented, and no model/data downloads or expensive probes are launched.

Upstream also supports CPU synthetic studies and statistical reanalysis of pinned SWE outcomes; those are not universally GPU-required. This task delivers only an independent formula kernel and does not run those public-data reanalyses. Missing original assets and uncertain full-campaign cost are not resolved with expensive trials. The full reproduction is terminally not reproduced, with no automatic retry/implementation queue.

### Source review

Read fixed-v1 Eqs.2–8, Algorithm1, betting proof/cluster extension, AppendixB assumptions, Tables1–3, data/cost boundaries and pinned upstream README/commit. Both BranchCert language versions were read for comparison. No exhaustive review of the new metadata pool or method-watermark advance is claimed.
