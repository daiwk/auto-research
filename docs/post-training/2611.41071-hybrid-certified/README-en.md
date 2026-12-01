<!-- source-sha256: 0d5aad1f4937a98375092f1bbf027832925d823df92bda74dfd81508c737f4dd -->
# HybridCertified: conservative update certification after winner selection

[简体中文](README.md)

> `component_only`, L1 CPU exact statistics plus deterministic replay of released correctness arrays. No new training or model sampling; replay is not independent multi-seed capability evidence. The full model campaign is **not reproduced for cost; review DONE**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [When the Winner's Curse Protects](https://arxiv.org/abs/2611.41071v1); [fixed v1](https://arxiv.org/html/2611.41071v1) |
| Authors / institution | Qianyi Chen and Bo Li; School of Economics and Management, Tsinghua University |
| Original publication | **2026-11-30 12:42:24 UTC**, arXiv v1; collected 2026-12-01 |
| Author code | [Public repository](https://github.com/Cqyiiii/when-winner-curse-protects); README says no research-code license selected. Independent formula implementation, no copied source or committed author arrays |
| Local adapter / key | `adapter: null`; `hybrid-certified`; `auto_research.post_training.hybrid_certified.diagnostic` |
| Local code | `src/auto_research/post_training/hybrid_certified.py`; `tests/test_dec01_hybrid_certified.py` |

## Original paper summary

### Background and changes

The selected parent's optimistic score enters child-minus-parent gain negatively. The proof is stronger than a mean-bias argument: under preassigned children, iid evaluation rows, maximum binary-score parent selection and fixed lowest-index ties, the exact one-sided McNemar audit remains valid after panel reuse. Candidate dependence within a row may be arbitrary; cross-row iid remains essential.

A reused parent outcome needs one new child evaluation; a fresh pair needs two. Completion certificates stop only when every unread completion produces the same endpoint action, without repeatedly testing a fixed significance threshold.

```mermaid
flowchart LR
 S[Select parent using only S] --> C[Preassigned child]
 S --> H[Reuse: one child call per row]
 C --> H
 F[Independent fresh pairs: two calls] --> H
 H --> B[Exact binomial tail]
 B --> E[Stop only if every completion agrees]
 E --> D[Deploy child or retain parent]
```

<!-- paper-figure:start -->
### Original paper figure

[![HybridCertified Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41071v1#page=2)

Image from the [original paper](https://arxiv.org/pdf/2611.41071v1#page=2); copyright remains with its authors. Complete Figure 1 and caption, page 2, visually checked; [provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

With repairs $b=\#(P=0,C=1)$ and regressions $c=\#(P=1,C=0)$:

$$
p(b,c)=2^{-(b+c)}\sum_{r=b}^{b+c}\binom{b+c}{r},\quad p(0,0)=1,\quad A=\mathbf1[p\le1/20].
$$

For unread reused parent-zero/one counts $u_0,u_1$ and unread fresh pairs $f$, attainable extrema are $p_{min}=p(b+u_0+f,c)$ and $p_{max}=p(b,c+u_1+f)$. Accept early only if $p_{max}\le\alpha$; reject only if $p_{min}>\alpha$. Fresh pairs are indivisible two-call units.

Selecting the child on the reused panel is outside the guarantee. Appendix A.8 gives a 19-item counterexample with exact false-upgrade probability $20531654/387420489>0.05$. Local tests preserve this failure rather than claiming arbitrary adaptive validity.

### Paper results

At prospective primary budgets, Hybrid gains **5.37pp** on Banking77 and **4.51pp** on SIGMORPHON over NoUpdate. Prospective comparisons establish neither accuracy superiority nor equivalence to calibrated Fresh. Mean savings of 96.1 and 45.5 endpoint calls are frozen-order virtual replay, not GPU training or wall-clock savings. No production A/B test is reported.

## Local reproduction and boundaries

### Data protocol and code mapping

`exact_tail` uses integers and `Fraction`, not normal approximations or mid-p. Lazy callbacks expose only queried outcomes in fixed S→F order with fixed horizons/cutoffs. Completion equivalence is distribution-free and pathwise; selected-winner statistical validity separately requires the paper assumptions, which the API cannot authenticate.

### Deterministic author-outcome replay

Two npz files at author commit `8c2600e1326d7c21b6d30bcae66e1f932deb4020` total 103106 bytes and remain cache-only. Banking77 SHA256: `f034d719a618dabfddb50569487afbf42adb6c04bb14522581b8e0f81eb73ffe`; SIGMORPHON: `8d13a1523a2e5683061fac7bcf43fe36cfb24f4cc4494c37ea746fdd127ac907`. No research-code/data license is declared. No explicit prohibition of this factual replay was found; redistribution rights are not assumed.

Independent formulas reproduced 304 Hybrid and 304 corresponding FreshExact decisions, all matching released actions; every completion matches its endpoint. The [formal source-bound replay](../../research-audits/dec01-latest/hybrid-public-outcomes.json) at frozen source `1c2b8e99` took 4.984147 seconds. Initial 5.2142-second cache evidence remains preserved and does not replace the formal receipt. Primary-budget acceptance is 22/48 for Banking77 and 27/64 for SIGMORPHON, with mean savings 96.1458333 and 45.453125 calls. Parent selection reads only S; T is read after all deployment decisions, yielding 5.37109375pp and 4.512786865pp gains. Budget sweeps are descriptive, not test-selected. FreshUnconditional calibration is not implemented.

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.hybrid_certified import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_hybrid_certified.py -q
```

### Checks and limitations

Finite enumeration checks completion extrema, lazy non-access, atomic costs, zero-discordance rejection and conditional null size. The adaptive-child counterexample is retained. Frozen outcomes are statistical reanalysis, not new generalization evidence: there are zero independent training seeds. The three components passed 57 targeted tests; unified frozen-source records come from the batch runner. No Evolve or CUDA path.

### Same-topic comparison

The reviewed peer [Certified Selective Automation](../../agent-research/2609.34320-certified-selective-eval/README.md) uses task-cluster bootstrap for automation-error bounds. Hybrid tests an iid binary parent-child upgrade null exactly. Their sampling units, objectives and dependence assumptions differ; iid McNemar validity does not transfer to correlated task clusters.

### Full-campaign cost decision

Appendix B.4 reports 336 parent and 112 child training runs, 44288 optimizer steps and 630784 physical endpoint evaluations across the two main studies, plus historical and 35B-A3B mechanism studies. The release is not a complete retraining pipeline and omits raw text/responses and models. New model acquisition is **not reproduced for cost; review DONE**, without checkpoint downloads, GPU probes or automatic retries. The separate 103KB CPU evidence replay is complete.

### Source review

Reviewed fixed-v1 §§2–3, A.8, B.4, author README/tree and the original figure. HTML fingerprints are in `post-primary-review.json`; this is not an exhaustive review-watermark claim.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
