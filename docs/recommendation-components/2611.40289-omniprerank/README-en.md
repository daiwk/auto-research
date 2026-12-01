<!-- source: recommendation-components/2611.40289-omniprerank/README.md -->
<!-- source-sha256: 9720cf185ed69bef3d59cd827e3878702d613430d3aab8c2539a0a2584e31fa7 -->
<!-- translation-status: reviewed -->

# OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking

[简体中文](README.md)

> L1 CPU mechanism component, not a full-model capability reproduction or Evolve promotion.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2611.40289v1](https://arxiv.org/abs/2611.40289v1) |
| First-author institution/company/university | Zhi Kou, Alibaba / Taobao & Tmall Group; other affiliations are on the first page |
| Original publication | 2026-11-30T02:32:44Z (arXiv v1); announcement not verified in this capture |
| Author code | No verified method-specific repository found in fixed v1/arXiv and this bounded author-code search; this does not establish that none was ever released. |
| Adapter | No full adapter; CPU component `omniprerank` |
| Local code | [`src/auto_research/reproductions/omniprerank_continuation.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/reproductions/omniprerank_continuation.py) |

## Original paper summary

### Motivation and changes

Separate pre-ranking and ranking pipelines often encode and process retained candidates twice. OmniPreRank makes the shallow scorer a prefix of the deeper model: shared input embeddings and early blocks produce coarse scores plus full token states; later blocks process only retained candidates. EST, LCA and bid-conditioned readout belong to the complete network and advertising logic, not to a cache class.

### Core equations

For shallow S, suffix D and retained subset R of candidates C, reuse requires

$$
h_i=S(x_i),\qquad s_i=D(h_i),\quad i\in R.
$$

Transfer candidate×token×width states, not a shallow score or mean embedding. The simplified Eq15 work accounting is

$$
W_{reuse}=|C|(c_{input}+c_S+c_{bid})+|R|(c_D+c_{bid}).
$$

This is arithmetic, not measured throughput or latency. The local ticket checks request/revision/TTL. Any missing or expired state triggers whole-package fallback to supplied shallow scores, never a mixture of shallow and deep scores.

This fallback is within one local request package. The production system in Section5.3 still merges Deep/Shallow ECPM across packages without extra cross-depth calibration. Do not interpret the local whole-package contract as a global prohibition on mixed-depth production scores.

### Paper results and production evidence

The seven-day Section5.4 online experiment assigns10% traffic per arm: RPM +2.14%, ROI +1.09% and CTR +1.34% over the concurrent production baseline. Full deep scoring gives RPM +2.35%; 2.14/2.35≈91.1% is the retained lift, not absolute accuracy. The36.7% prediction-fleet reduction is versus combined LTR and GMV services, not LTR alone. Table2 reports1950 packages/s/GPU and45ms P99 on Pro5000; full deep scoring is800/56ms and recomputation1200/63ms. These are author measurements, not local benchmarks.

## Local reproduction

### Data protocol and code mapping

`save_states` stores immutable full states. `resume_states` checks identity, revision, TTL and candidate order. `continue_or_fallback` invokes the external suffix only on whole-package hits. Explicit nonlinear teaching blocks compare continuation elementwise with full recomputation. They do not learn EST/LCA, embeddings or bidding, and provide neither RPC nor a GPU-resident cache.

### Results and negative controls

Three CPU seeds check state equivalence, immutability, candidate reordering, expired whole-package fallback and accounting. Wrong requests/revisions or missing candidates must not call the suffix. Equivalence requires the same external block context. Cross-candidate attention or different random state needs separate caller-defined equivalence checks; this is not a universal distributed proof.

<!-- paper-figure:start -->
### Original paper figure

[![Original omniprerank Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40289v1)

The complete figure, legend and caption were visually checked. [Extraction coordinates, license and SHA](assets/provenance.json). Copyright remains with the authors.
Image from the [original paper](https://arxiv.org/abs/2611.40289v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

## Execution, cost and reproduction limits

Section5.1 and Appendix A.1/Table4 use128 H20s (96GB), more than a billion private log examples and batch20k per GPU for one epoch, plus production serving and online tests. The complete campaign is high-cost on one A100/A30 or a Mac: not reproduced, review DONE.

The [frozen execution preflight](../../research-audits/dec01-latest/preflight.json) downloads no models, trains no full network and calls no API. CPU seeds42/43/44 check only mechanisms. [Structured three-seed metrics](metrics/component-cpu-seeds42-44.json) bind frozen source and raw evidence; they are not a capability leaderboard.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.omniprerank_continuation import diagnostic; print(diagnostic(42, device="cpu"))'
```
