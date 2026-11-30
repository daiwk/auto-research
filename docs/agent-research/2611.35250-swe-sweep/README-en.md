<!-- source-sha256: ad653d06cc4de2bc61964cba72bfc7dbbaeb46f2dae016bd0fa4f18f439c4f5a -->
# SWE-sweep: autonomous discovery and repair without issue hints

[简体中文](README.md)

> Review only, not reproduced: `deferred_high_cost`, **not reproduced for cost; review DONE**. No local agent, scorer, fixture, model run or capability metrics; `local_operator: null`. This associates an existing source exception with its formal arXiv identity, not a new November 30 method or a reopened experiment.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [SWE-sweep](https://arxiv.org/abs/2611.35250v1); [fixed v1 HTML](https://arxiv.org/html/2611.35250v1) |
| Institutions | First author Kilian Lieret, Meta FAIR; also Meta TBD, Harvard University, University of Washington and Stanford University, from v1 bylines |
| Original publication | **Verified arXiv v1 registration: 2026-11-25 21:43:50 UTC**. The [October 22 audit](../../research-audits/oct22-priority-backfill/README.md) already recorded an earlier official report header dated October 1, with exact first-public UTC unresolved. November 25 is not claimed as the earliest public appearance. The captured PDF header says November 30 while v1 HTML says November 25; neither replaces submission history, and no cause is inferred |
| Author code | [Public repository](https://github.com/facebookresearch/swe-sweep), pinned main `7310266380f6a109297c14ad0a33760e4a9dee59`, has Harbor wrappers/evaluation materials. Its [LICENSE](https://github.com/facebookresearch/swe-sweep/blob/7310266380f6a109297c14ad0a33760e4a9dee59/LICENSE) remains submission-review-only, not a general open-source reuse grant. Third-party patches retain their source licenses. No code reused |
| Local adapter / key | `adapter: null`; `swe-sweep`; `local_operator: null`, `local_command: null` |
| Local reproduction directory | Not created: review-only paper documentation, no executable reproduction code |

## Original paper summary

### Background and changes

The actor receives only a repository, not a concrete issue. Construction mines real issue–PR pairs, estimates bug lifetimes with SZZ and chooses a base commit maximizing concurrently reproducible bugs. Rebase/testing and discoverability/compatibility filters leave 4068 known bugs across 100 repositories and 22 languages.

Issue reports, gold fixes, hidden tests and localization hints belong to construction or isolated evaluation, not the default actor. Revealing them is an information-ablation condition, not autonomous discovery. Historical repairs undercount genuinely new defects, so scores do not estimate recall over every real bug.

```mermaid
flowchart LR
 P[Historical issues and PRs: construction only] --> C[Concurrent-bug base commit and filtering]
 C --> A[Actor sees repository only]
 A --> F[Discover and submit patch]
 F --> V[Separate verifier restores tests]
 V --> H[Hidden tests and regression gate]
 H --> M[Bug-level micro average]
```

<!-- paper-figure:start -->
### Original paper figure

[![SWE-sweep Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35250v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.35250v1#page=2)，版权归原作者所有。Complete Figure 1 and caption, visually checked; [provenance](assets/provenance.json). The paper's CC-BY-4.0 license does not determine repository code licensing.
<!-- paper-figure:end -->

### Evaluation contract

For known bugs $B_r$, all-hidden-tests success $H_{rb}$ and no-new-regression condition $P_r$:

$$
resolved(r,b)=\mathbf1[H_{rb}]\mathbf1[P_r],\quad score=\frac{\sum_r\sum_{b\in B_r}resolved(r,b)}{\sum_r|B_r|}.
$$

This is a bug-level micro average, not equal repository weighting. New regressions zero the repository score. The author README restores visible tests before applying hidden test patches in a separate verifier. Editing tests is not repairing programs; finite tests are not formal proofs.

### Paper results

Table 4 reports 4.7% for Sol 5.6 xhigh, averaging 233 turns, 105k output tokens and $72.30 per repository; roughly $7k across 100 repositories. Seven models appear in ten configurations. The 75.3% issue-informed ablation uses 20 repositories/684 bugs and a different information set, so it is not a directly comparable full-default score. No production A/B test.

## Review and reproduction boundaries

### Same-topic comparison

Reviewed peer [GAIA](../2311.12983-gaia/README.md) supplies an explicit question and checks a final short answer. SWE-sweep additionally delegates task discovery and combines hidden repair tests with regression checks. Exact matching, test passage and autonomous bug recall are distinct success events; existing gaia-mini scores are not a SWE-sweep baseline.

### Full experiment and cost decision

Section 3 allocates 16 vCPUs/64 GiB per repository container, capped at 1000 steps/12 hours, not measured runtime for every case. The 100-repository, seven-model/ten-configuration campaign also includes construction, hidden testing, ablations and scaling. Author prices are historical measurements, not local spending or current API quotes. The bounded single A100/A30-or-Mac scope does not cover this campaign: `not_reproduced_high_cost`, `full_experiment_review_done=true`. No model/benchmark checkout, Docker run, paid API, probe, retry, metrics file, GPU receipt or Evolve promotion; no cheap discovery fixture.

### Sources and dates

PDF SHA256: `e47d11a8263eaf29d38168ffed35ba8926c31b002bcf2415b08082aca31a190b`; HTML SHA256: `365e8acd6cc32982737d12fc448e7b384317c8e3714e57cd59bc5c967458884b`. Reviewed v1 Sections 2–4.1, Table 4 and the author README/license; visually checked first-page bylines/date and Figure 1. Not all 64 pages were reviewed paragraph by paragraph. Earlier date uncertainty and terminal cost disposition are preserved; only identity/catalog association is added.
