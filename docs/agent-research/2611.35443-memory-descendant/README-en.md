<!-- source-sha256: 8f1616c1385935417cee01486c9263bf8cfa52b387fc4b04efec904dcdff262d -->
# Memory Descendant: repairing stale state need not cover all historical lineage

[简体中文](README.md)

> `component_only`, L1 CPU Boolean-DAG state kernel relative to trusted inputs. No LLM attribution, factual auditing, semantic retrieval or agent capability. Certificates concern supplied rules/values, not real-world truth. Full experiment: **not reproduced for cost; review DONE**.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [When Does a Memory Descendant Need Repair?](https://arxiv.org/abs/2611.35443v1); [fixed v1 full text](https://arxiv.org/html/2611.35443v1) |
| Institutions | First author Joongwon Chae, Tsinghua University; also Shanghai Innovation Institute, ByteDance Inc. and Chinese Medicine Guangdong Laboratory |
| Original publication | **2026-11-26 02:52:14 UTC**, arXiv v1; reviewed 2026-11-30 |
| Author code | No independent author repository link found in the inspected abstract, paper or appendices; not asserted definitely unreleased |
| Local adapter / key | `adapter: null`; `memory-descendant`; `auto_research.agent_research.memory_descendant.diagnostic` |
| Local reproduction code | `src/auto_research/agent_research/memory_descendant.py`; `tests/test_nov30_memory_descendant.py` |

## Original paper summary

### Background and changes

A corrected source may leave some structural descendants unchanged. Conversely, a locally incorrect stored answer may be stale even when the true answer does not change. The paper separates structural lineage, update sensitivity and stored-state error, then studies which provenance edges make fixed reachability repair adequate.

Dropping arbitrary edges is unsafe. A recorded parent-value subset must force the stored output under every assignment of omitted parents. Fixed DAG/rules, locally correct writes, certificate-containing provenance and full-parent re-derivation jointly support consistency across sequential and simultaneous updates. Empirical LLM attribution and this symbolic sufficient condition are distinct evidence.

```mermaid
flowchart LR
 R[Trusted roots and fixed rules] --> W[Locally correct write]
 W --> C[Retain sufficient certificate edges]
 A[External root corrections] --> G[Reachability on old edges]
 C --> G
 G --> T[Topological recompute from all structural parents]
 T --> N[Refresh values and certificates]
 N --> C
```

<!-- paper-figure:start -->
### Original paper figure

[![Memory Descendant Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35443v1#page=3)

图片来自[原论文](https://arxiv.org/pdf/2611.35443v1#page=3)，版权归原作者所有。Complete A/B/C panels and caption, page 3, visually checked; [provenance](assets/provenance.json). These model results are not local results.
<!-- paper-figure:end -->

### Core equations

Section 3 distinguishes $A_{struct}=\{v:u\leadsto v\}$, $A_{sens}=\{v\in A_{struct}:F_v(X^-)\ne F_v(X^+)\}$ and $A_{stale}=\{v\in A_{struct}:y_v^-\ne F_v(X^+)\}$. Sensitivity and stored staleness need not be nested. A certificate satisfies

$$
\forall z_{Pa(v)\setminus S},\quad f_v(x_S,z)=f_v(x).
$$

For unate Boolean rules, signed parent values agreeing with the output form a certificate. Proposition 2 still requires all structural parents during recomputation, not just recorded support. When both OR parents are true, either alone certifies true, while single-variable but-for tests retain no edge and fail under subsequent corrections.

### Paper results

Across 50 paired episodes and depths 1–5, LLM provenance covers about 50–51% of structural descendants yet 95–100% of stale state. Matched-random graphs repair only about 66–68%. Appendix H reports roughly 14 attribution calls, 88k–89k output tokens and 315–321 seconds per episode for a thinking attributor, not local timing. On nonredundant public lookup chains, structural and stale coverage converge; work savings are not universal. No production A/B test.

## Local implementation and limits

### Data and code contract

`Rule` contains a fixed Boolean truth table. `is_certificate` exhaustively checks omitted-parent assignments; `minimal_certificate` searches a small exact domain. `value_agreement` verifies input polarities and rejects non-unate rules. The ten-parent limit is a local affordability boundary, not a general complexity result.

`CertificateMemory` validates local correctness/certificates. `audit` finds reachability on old support, recomputes topologically from all structural parents and refreshes support in a new snapshot. Invalid roots/values, cycles, missing parents, insufficient edges and incorrect initial writes reject. Root corrections are externally trusted; symbolic rules are not an LLM substitute.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.memory_descendant import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_nov30_memory_descendant.py -q
```

### Results, negative controls and boundaries

Tests enumerate all two-input Boolean functions/assignments and all start/end states of a three-root, two-layer DAG. Sequential and simultaneous repairs match full rebuilding. XOR/XNOR reject value agreement; overdetermined OR rejects empty but-for support. Omitted structural parents can regain support during recomputation. Negative polarity, constant rules, immutable snapshots and no-op corrections are covered. Frozen source `3f4482ef714cfd713362e4269367603c731c70b3` passed all checks at seeds 42/43/44: [component results](metrics/component-cpu-seeds42-44.json), [raw unified run](../../research-audits/nov30-latest/raw-cpu.json). The teaching DAG recomputes one node after its first correction and two after a subsequent joint correction, matching full rebuilding, not an attribution score. The measured 0.18743933364748955 seconds covers nine CPU components at three seeds each, not this paper alone. Seeds do not turn deterministic state controls into LLM attribution trials. No actor, CUDA path or Evolve promotion.

### Same-topic comparison

Reviewed peer [MemGPT](../2310.08560-memgpt/README.md) manages storage tiers and paging. This paper concerns which already-written conclusions need recomputation after trusted corrections. Retrievability does not imply validity; certificate sufficiency does not imply correct retrieval. Existing deterministic-key MemGPT diagnostics are not an LLM attribution baseline.

### Full experiment and cost decision

Section 4 / Appendices E/H use 50 episodes×5 depths per reader, multiple provenance policies, replay/closed-loop, two readers/attributors and public lookup experiments. Per-episode attribution uses 13.9–15.5 calls; the thinking configuration reports 88k–89k output tokens and 315–321 seconds, plus repair/public work. Reuse/caching prevents a simple exact total multiplication. The multi-arm API campaign presents an hours-scale cost risk beyond the bounded single A100/A30-or-Mac scope. `not_reproduced_high_cost`, `full_experiment_review_done=true`; no model/data downloads, APIs, probes or retries. No GPU receipt is required for the CPU-only kernel.

### Source verification

Fixed v1 PDF SHA256: `e27ac415c2e77081e9d1d44c223ed4c9953f93aebf9636f46a7ce521b3972b83`. Abstract/HTML/PDF directly readable, original dates agree with API metadata. Reviewed Sections 3–4 and Appendix H; results cross-checked against the abstract, introduction and Figure 1. No claim that all 313 new metadata entries received full-text review.
