<!-- source: recommendation-components/2611.40710-cc-rankmixer/README.md -->
<!-- source-sha256: 0ed94a650f74cbacbfc9ca23b1372dad5e78cc5de1fa5a8200414336a25fd971 -->
<!-- translation-status: reviewed -->

# CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking

[简体中文](README.md)

> L1 CPU mechanism component, not a full-model capability reproduction or Evolve promotion.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv 2611.40710v1](https://arxiv.org/abs/2611.40710v1) |
| First-author institution/company/university | Chao Ma, China Mobile / Migu Music; other affiliations are on the first page |
| Original publication | 2026-11-30T08:58:06Z (arXiv v1); announcement not verified in this capture |
| Author code | No verified method-specific repository found in fixed v1/arXiv and this bounded author-code search; this does not establish that none was ever released. |
| Adapter | No full adapter; CPU component `cc-rankmixer` |
| Local code | [`src/auto_research/reproductions/cc_rankmixer_components.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/reproductions/cc_rankmixer_components.py) |

## Original paper summary

### Motivation and changes

RankMixer uses separate FFNs for heterogeneous feature views, but isolates rare-view updates. CC-RankMixer changes training parameterization: a shared center couples views and relative offsets preserve specialization. Serving does not need shared FFNs. Figure1 specifies GELU, which is retained locally rather than replaced by ReLU.

### Core equations

For view v,

$$
W_v=C\odot(1+\Delta_v),\qquad b_v=b_c+\delta_v.
$$

For effective-weight gradients G_v, ordinary SGD gives

$$
A=\sum_uG_u\odot(1+\Delta_u),\qquad C'=C-\eta_cA,\quad \Delta_v'=\Delta_v-\eta_dC\odot G_v.
$$

The exact finite-step effective change includes a second-order term:

$$
W'_v-W_v=-\eta_cA\odot(1+\Delta_v)-\eta_dC^2\odot G_v+\eta_c\eta_dA\odot C\odot G_v.
$$

This SGD identity is not an Adagrad update equation. Folding is optimizer-independent: copy final W_v and b_v into independent buffers, preserving GELU forward values elementwise.

### Paper results and production evidence

The five-day user-cohort music A/B uses T=16,D=768 and RankMixer control. Duration/play rises166.49→172.88 (+3.83%,p=.1169); duration/user1437.69→1544.17 (+7.41%,p=.1575). The business decision threshold is p<.20; neither meets conventional p<.05. Stopping follows that business condition, with no disclosed sequential correction. This is not statistically significant full-traffic deployment evidence. Taobao-UB also regresses offline, so not every benchmark improves.

## Local reproduction

### Data protocol and code mapping

`ViewCenteredFFN` executes a two-layer GELU FFN in torch float64 on CPU. `sgd_effective_change` retains the finite-step cross-term; `fold` copies independent detached weights and biases. A teaching diagnostic actually takes one Adagrad step and compares folded outputs; a separate SGD control checks the identity. Token mixing is fixed reshaping, not attention. The explicit teaching loss is not the incompletely specified production ranking objective.

### Results and negative controls

Tests cover nonzero offsets, bias, GELU, independent buffers, actual backward and the finite-step identity. Initialization-only comparisons miss trained offsets; dropping the cross-term is merely a small-learning-rate approximation. No public recommendation training, CKA study, private online experiment or serving benchmark is rerun. Coupling is not proof that rare-view capability necessarily improves.

<!-- paper-figure:start -->
### Original paper figure

[![Original cc-rankmixer Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40710v1)

The complete figure, legend and caption were visually checked. [Extraction coordinates, license and SHA](assets/provenance.json). Copyright remains with the authors.
Image from the [original paper](https://arxiv.org/abs/2611.40710v1); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

## Execution, cost and reproduction limits

Section4 uses a1.19B-parameter model (about1.03B embeddings and160M dense), private music logs, four datasets, baselines, ablations and tuning. Total GPU hours/card count are undisclosed; do not infer that it cannot fit one card. The complete campaign remains high-cost and not reproduced, review DONE.

The [frozen execution preflight](../../research-audits/dec01-latest/preflight.json) downloads no models, trains no full network and calls no API. CPU seeds42/43/44 check only mechanisms. [Structured three-seed metrics](metrics/component-cpu-seeds42-44.json) bind frozen source and raw evidence; they are not a capability leaderboard.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cc_rankmixer_components import diagnostic; print(diagnostic(42, device="cpu"))'
```
