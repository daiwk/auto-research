# ReActOPSD: route training hints with an action-reconsideration marker

<!-- source-sha256: 68395a735bbc32786f369feb3a370c05d75811b6cdfa436c020be5a03c757238 -->

[简体中文](README.md)

> CPU L1 implementation for post-rollout teacher hint routing and the confidence-gated loss on supplied aligned token scores. The complete model training matrix is too costly to reproduce. Review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [When Teachers Follow Student Errors: Restoring Action-Level Self-Distillation, fixed v1](https://arxiv.org/abs/2612.07712v1) · [Full text](https://arxiv.org/html/2612.07712v1) |
| Institutions | First author Lei Ye lists Beijing University of Posts and Telecommunications and shares first authorship with Hao Chen of Tsinghua University. The fixed-v1 byline lists those two institutions. |
| Original publication | **2026-12-04 15:57:00 UTC**, arXiv v1 submission. The cs.AI announcement was December 7, and this review was December 8. |
| Author code | No public training-method code was found as of 2026-12-08. The abstract points to the [author project page](https://leiye302.github.io/ReActOPSD-Project-Page/), whose GitHub button is disabled and has no source link. |
| Local adapter / key | `adapter: null`, method key `react-opsd`, domain-qualified identity `post-training:react-opsd`. |
| Local code | `src/auto_research/post_training/react_opsd.py` and `tests/test_react_opsd.py`. |

## Original paper

### Background and main changes

A student generates reasoning before acting. Incorrect reasoning can bias both the student's action and its evaluation by a teacher that sees the same generated prefix. ReActOPSD retains that reasoning and first uses supervised action suffixes to teach the model when to generate `<RETHINK>` and how to act afterwards. In the second stage the student completes interactions independently. Only responses that already contain the marker and have a local hindsight hint that passes format and command-legality checks receive that hint in the teacher context. Static skills remain available to the teacher. Student sampling and testing use the original interaction context.

~~~mermaid
flowchart LR
  I[Supervise action suffix and reconsideration marker] --> P[Student completes interaction independently]
  P --> H[Teacher receives static skills and eligible hints]
  P --> S[Student rescores the same response under original context]
  H --> T[Pre-update teacher scores the same response]
  T --> D[Compute confidence-gated loss on valid response tokens]
  S --> D
~~~

<!-- paper-figure:start -->
### Original paper figure

[![Fixed-v1 Figure 3: two-stage training and hint routing](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.07712v1#page=4)

Figure 3 on page 4 of the [original paper](https://arxiv.org/pdf/2612.07712v1#page=4), with the complete caption and visually verified. Copyright remains with the authors. [Provenance and SHA256](assets/provenance.json).
<!-- paper-figure:end -->

### Equations and data isolation

Section 4.1, Eqs. (3)–(4) retain the sampled action for reliable reasoning and place a reconsideration marker before a legal reference action for unreliable reasoning. Training combines length-normalized action-suffix negative log-likelihood with binary cross-entropy on the marker probability from the full vocabulary. Section 4.2, Eq. (5) uses the marker in the already sampled response and hint validity to determine whether the teacher receives a local hint. Equation (6) scores the same response tokens and generated prefixes under the pre-update teacher's augmented context and the student's original context.

Let $t$ and $s$ be aligned teacher and student token log probabilities and $m$ mark valid response positions. Section 4.3, Eq. (7) uses

$$
w_{ij}=\operatorname{sg}\!\left[\sigma\!\left(\beta(t_{ij}-\operatorname{sg}[s_{ij}])\right)\right],
\qquad
\mathcal L_{\mathrm{SD}}=\left\langle w_{ij}(t_{ij}-s_{ij})\right\rangle_m.
$$

Both teacher scores and gate weights are detached. The partial derivative with respect to one valid student log probability is $-w_{ij}/\sum m$. Loss values can be negative. The hint gate controls teacher context while the confidence gate reweights tokens. Untriggered decisions still receive teacher supervision based on static skills. Equation (9) and Appendix B Table 5 also include GRPO, reference-policy regularization and entropy.

### Published evidence

For Qwen2.5-1.5B, Table 1 reports 90.71% success on ALFWorld, 20.71 percentage points above GRPO+OPSD, 71.43% full-reward success on WebShop and 35.89% macro-averaged exact match over seven Search-QA datasets. Image generation retains the native GenEvolve GRPO+SDL objective and adds reconsideration training and teacher hints. It does not directly use the Eq. (7) kernel here. These are controlled benchmarks. The paper reports no production A/B.

## Local reproduction

### Data and code contract

`route_local_hints` reads already sampled response token IDs and hints prevalidated by the caller. `None` represents an absent or invalid hint. The output only tells the caller which local hints to include in teacher context. The caller retains the original actions and student contexts. `sampled_token_distillation` reads equal-shaped teacher and student scores and a boolean mask, and returns the signed Eq. (7) loss, gate weights and explicit derivative with respect to the student log probabilities. The caller aligns tokens, prepares static skills and contexts, checks hints and freezes the pre-update teacher scores. The component does not include models, trajectories, hint generators, environments, SFT, GRPO or parameter optimization.

~~~bash
PYTHONPATH=src python -c 'from auto_research.post_training.react_opsd import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_react_opsd.py
~~~

### Results, controls and limits

Twenty targeted tests cover the joint marker and valid-hint requirement, negative and zero gaps, unequal numbers of valid tokens per decision, empty mask rejection, ignored padding values, a frozen-gate finite-difference calculation and extreme finite log probabilities. [Three-seed CPU diagnostics](metrics/component-cpu-seeds42-44.json) use synthetic tokens and scores without reference actions, real trajectories or gold answers. They do not measure agent action recovery or gains from training.

### Same-topic comparison

[CARE-OPD](../2611.34756-care-opd/README-en.md) is also in `teacher-and-context`. Its teacher uses hindsight to select which historical turns to replay, after which the current student generates one response from the retained original prefix. ReActOPSD completes student trajectories first and uses markers generated during sampling to augment teacher scoring for those already sampled decisions. Those past actions remain as executed. The choices concern replay turns and teacher contexts, respectively.

### High-cost full experiments

**Too costly to reproduce (review DONE).** Section 5.1 and Appendix B Tables 4–5 cover Qwen2.5-1.5B/3B for text, with 6,400 to 16,000 supervised decisions, schedules of 900 to 4,000 updates, and 150 online updates of 128 or 1,024 trajectories depending on the task. Appendix D adds a visual navigation model, an image generator and external hint and grading models. The complete matrix exceeds a single A100/A30 or local Mac. This batch made no checkpoint or task-data downloads, model API calls, GPU runs or Evolve promotion.
