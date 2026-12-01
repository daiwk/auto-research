# IDS: co-evolving code and proof without mistaking partial type-checking for a proof

<!-- source-sha256: 0edf42852725db76fa867bc9d67d2b63241f982e524046081367d81d399bcf1c -->

[简体中文](README.md)

> Review only, `deferred_high_cost`. **High cost: not reproduced; review DONE.** No local actor, prover, mock semantic audit or experiment metrics.

## Paper information

| Field | Value |
| --- | --- |
| Paper | [Inductive Deductive Synthesis: Co-Evolving Code-and-Proof Generation](https://arxiv.org/abs/2605.23109v2), [fixed v2](https://arxiv.org/html/2605.23109v2) |
| Institutions | First author Shubham Agarwal: UC Berkeley; Google authors Rui Meng, Tomas Pfister and Chun-Liang Li; UC Santa Cruz collaborator, verified on fixed v2 |
| Original release | v1:2026-05-22 00:05:36 UTC; reviewed v2 revision:2026-11-29 06:43:40 UTC. December1 is new capture, not first publication |
| Author code | Paper links [skydiscover-ai/skydiscover](https://github.com/skydiscover-ai/skydiscover); not cloned or executed locally |
| Local key | Literature key `ids`; no Adapter, local_operator or Evolve integration |
| Local code directory | None: review documentation only; an upstream link is not locally executed code |

## Original paper

### Motivation and mechanism

Fixed-v2§3–4 jointly builds implementation and proof incrementally. Deductive Synthesis Agents decompose code/proofs under Rocq feedback. An Inductive Synthesis Agent proposes helper lemmas for tactical stalls or reloads a new design after strategic dead ends. Complete implementations may be benchmarked before proof closure; final deterministic audits reject holes, unauthorized assumptions, weak interfaces and vacuity.

~~~mermaid
flowchart LR
 S[Fixed interface and specification] --> D[Deductive synthesis]
 D --> P[Partial implementation and proof]
 P --> R[Rocq checks partial state]
 R -->|Extend| D
 R -->|Stall| I[Inductive proposer or reloader]
 I --> D
 P --> B[Completed implementation benchmark]
 B --> I
 P --> A[Closed-proof nonvacuity audit]
 A --> O[Best verified candidate within budget]
~~~

<!-- paper-figure:start -->
### Key figure from the paper

[![Fixed-v2 Figure 1: inductive/deductive synthesis](assets/paper-figure-01.png)](https://arxiv.org/pdf/2605.23109v2#page=2)

Original Figure1 crop. Its checker is an actual formal tool, not a local mock. [Provenance](assets/provenance.json). Copyright the original authors.
Image from the [original paper](https://arxiv.org/abs/2605.23109v2); copyright remains with its authors. Extraction methods and limits are stated above and in provenance.
<!-- paper-figure:end -->

### Acceptance mechanism

Rocq can accept partial files containing Admitted. Acceptance of a partial state does not prove the requested property. Final acceptance needs no unproved holes/illegal assumptions, preserved interfaces/specification and nonvacuity. V2 reports7genuine proofs,9admit/axiom cases and5vacuous cases without the audit; with it,20genuine closures and1nonclosure over21runs. Regex or hashes cannot replace semantic checking.

Strategic reload and tactical repair serve different purposes. Additional patches to an impossible design are not progress. Distributed OCaml throughput is also not a correctness oracle.

### Published evidence

V2 completes7/7KV consistency specifications, averaging6.9hours / USD 106 per specification. Cross-benchmark results depend on language/toolchain. Up to3×distributed throughput is against particular verified-system references, not a universal coding-agent gain or production A/B. Nothing was independently rerun here.

## Local review

### Sources and version boundaries

Read fixed-v2 affiliations,§3–5,AppendixF audits and cost. Preserve distinct first-publication/revision dates. No full v1/v2 line diff or exhaustive revision claim. No LLM environment, Rocq/OCaml, cloud cluster, trial run, metrics file, GPU receipt or executable Evolve operator.

### Related mechanism

[AlphaProof Code](../alphaproof-code/README.md) preserves an approved specification and transitive dependencies before checking machine-code properties. IDS jointly synthesizes implementation/proof, permitting explicit partial holes during search but auditing closure/nonvacuity at completion. A kernel accepting a weakened proposition does not establish the user's intended claim.

### Full-campaign cost

**High cost: not reproduced; review DONE.** Seven specifications×three runs at the reported averages imply about144.9hours / USD 2,226, an estimate rather than local measurement; a5-VMGoogleCloud benchmark and further multi-language suites add cost. One A100/A30 or a Mac does not eliminate API/toolchain/cluster requirements. No large downloads, trial runs or automatic retries. Review completion is not implementation or experimental completion.
