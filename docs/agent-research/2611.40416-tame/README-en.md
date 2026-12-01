<!-- source-sha256: 20de18f2ce2849de9096aa4011ef0ddd8ec3d09dd43adab7a33df4424a9e02f0 -->
# TAME: average improvement and category floors are separate acceptance gates

[简体中文](README.md)

> `component_only`, L1 CPU acceptance and statistical-bound mathematics. No LLM editor, inference or capability evaluation. The full LLM campaign is **not reproduced for cost; review DONE**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [TAME](https://arxiv.org/abs/2611.40416v1); [fixed v1 full text](https://arxiv.org/html/2611.40416v1) |
| Authors / institution | Jihun Hamm and Yunbei Zhang; Tulane University |
| Original publication | **2026-11-30 04:32:21 UTC**, arXiv v1; collected 2026-12-01, not first published that day |
| Author code | No author repository found in the inspected paper and appendices; not asserted definitely unreleased |
| Local adapter / key | `adapter: null`; `tame`; `auto_research.agent_research.tame.diagnostic` |
| Local code | `src/auto_research/agent_research/tame.py`; `tests/test_dec01_tame.py` |

## Original paper summary

### Background and changes

An improving average does not protect every category. Checking only against the incumbent can accumulate small category losses. TAME separates tolerance, anchor, average margin and evaluation data. The start anchor is fixed; category records only increase after acceptance. An incumbent anchor may fall with the current state.

Guarantees concern every deployed state, not just the final prompt. Fresh certification items must be sampled after fixing the candidates. Reused certification exposes only acceptance bits, not questions, outputs or scores. Computing the rule without these conditions does not retain its statistical guarantees.

```mermaid
flowchart LR
 P[External proposal] --> E[Paired certification scores]
 E --> M[Mean gain reaches margin]
 E --> A[Every category reaches anchor minus tolerance]
 M --> G[Deploy only when both pass]
 A --> G
 G --> R[Raise category records after acceptance]
```

<!-- paper-figure:start -->
### Original paper figure

[![TAME Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40416v1#page=2)

Image from the [original paper](https://arxiv.org/pdf/2611.40416v1#page=2); copyright remains with its authors. Complete Figure 1 and original caption, page 2, visually checked; [provenance](assets/provenance.json).
<!-- paper-figure:end -->

### Core equations

$$
\frac1K\sum_c(\hat s_c(h')-\hat s_c(h_t))\ge\tau_t,
\qquad \hat s_c(h')\ge a_{c,t}-\eta\quad\forall c.
$$

At zero margin, improvement must be strictly positive. Start uses the initial estimate; records update only on acceptance via $b_{c,t+1}=\max(b_{c,t},\hat s_c(h'))$. Lemma 1 gives $\epsilon=\sqrt{\log(2Km/\delta)/(2n)}$ and $\nu=\sqrt{2\log(2/\delta)/(Kn)}$, the latter additionally requiring independent category samples. A margin above $\nu$ implies true gain at least $\tau-\nu$. Start/record loss bounds include $\eta+2\bar\epsilon$, not zero degradation.

Proposition 2 adds $k_{max}\log(T+1)$ for reused certification, with at most $T$ decisions, refresh after at most $k_{max}$ acceptances and acceptance-bit-only disclosure. Local functions compute these bounds but cannot authenticate secrecy or iid sampling.

### Paper results

In the Reasoning Gym anchor comparison, 13 of 30 independent unanchored runs lose a category at some deployed state; each corresponding 30-run start/record group has no such run. Thirty counts runs, not iterations within a run. This is a within-run event, not final-state accuracy. Practical appendix experiments also use standard-error-adjusted anchors, distinct from the main theoretical setting. No production A/B test is reported.

## Local reproduction and boundaries

### Data protocol and code mapping

`step` accepts external category scores and immutable `AnchorState`; rejection preserves records. `fresh_bounds` and `reuse_bounds` implement the equations. No model, question, gold answer, search or certification data is accessed. Pairing, iid rows, category independence and bit isolation remain caller obligations. Categories are uniformly weighted; no permissive comparison epsilon is introduced.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.tame import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_tame.py -q
```

### Checks and limitations

Tests distinguish incumbent loss accumulation, start floors and protected record gains; check strict ties, positive-margin equality, immutable rejection and theoretical bounds. The three selected components passed 57 targeted tests. Unified frozen-source execution and formal metrics are produced by the batch runner. Seeds are mechanism inputs, not independent LLM capability comparisons. No Evolve or CUDA path is accepted.

### Same-topic comparison

The reviewed peer [Safety Must Survive Self-Improvement](../2610.01073-safe-self-improvement/README.md) revalidates under current conditions and falls back to the founder when no safe candidate passes. TAME constrains scalar average and category scores using start/record floors. An anchor does not execute a safety verifier or supply a fallback; the two controls can complement but not replace one another.

### Full-campaign cost decision

Appendix G.1 uses Qwen3-4B as task model and editor on two RTX 6000 Ada GPUs, scoring 600–1,200 answers per decision and testing every deployed prompt. Authors report **5–8 hours per anchor/margin run** and **2–3 hours per evaluation run**, with 15, 10 or 20 runs per arm. The campaign exceeds one A100/A30-or-Mac scope. It is terminally **not reproduced for cost; review DONE**, without model/task downloads, paid calls, GPU probes or automatic retries. The independent CPU kernel remains deliverable.

### Source review

Reviewed fixed-v1 §§2–3, A.4, G.1 and Figure 1, not every page or every new metadata entry. Original UTC is bound to the official API and v1 identity; source hashes are in the batch `post-primary-review.json`. No exhaustive review watermark is advanced.

### Structured local metrics

[Three-seed CPU mechanism metrics](metrics/component-cpu-seeds42-44.json) bind this batch's final frozen source and raw execution. L1 diagnostics only: not model capability, GPU evaluation or Evolve promotion.
