# X-Harness: conditional design of policy harnesses for robot-use agents

<!-- source-sha256: db611916ccf308d0b5d2dbc97e26812c0d7ae0e28f08f49013fde630bf74d50b -->
[简体中文](README.md)

> Review-only intake of fixed-v1 paper and recent official code leads. A CPU mock is not robot capability. Full experiments are too costly: not reproduced, review DONE.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents, fixed v1](https://arxiv.org/abs/2611.34778v1); [fixed HTML](https://arxiv.org/html/2611.34778v1) |
| Institutions | First author Yuxiang Lai: Google and Emory University. Other institutions include USC, Florida, Chicago, UCSB, Ohio State and UAB. Numbered fixed-PDF byline verified; not inferred from names or repository ownership |
| Original publication | **2026-11-25 17:39:10 UTC**, v1 only; cover 2026-11-26 is a document date. December 2 repository activity is a code-event lead, not new submission/revision |
| Author code | [google-research/x-as-policies](https://github.com/google-research/x-as-policies/tree/29737ac01459f2101ffd262fbf590317013e798e), Apache-2.0; materials CC-BY. Harness/adapters/mock are present, but not weights, external simulators or complete rollout logs |
| Local adapter / key | `adapter: null`; `agent-research:x-harness`; no Evolve |
| Local code directory | None: review-only; no clone, mock execution or robot control |

## Original paper

### Motivation and changes

VLMs understand scenes but struggle to output accurate 3D gripper poses. VLAs/WAMs execute smooth control but fail under memory/reasoning demands and shifts. The paper studies the harness connecting them: context, perception/action tools, policy-code structure, pre-test code evolution and runtime VLM involvement. Its guide is conditional on VLM coding strength and base-policy capability, not one universally superior template.

### Mechanism and selection contract

Closed-loop Offline code reads feedback without test-time VLM calls. Semi-online invokes multi-turn rescue on failure triggers; Full-online calls per sub-goal. Code evolves for 4–8 rounds on training seeds, passes a regression check, freezes, then evaluates on held-out test seeds. Section 3.2 distinguishes training seeds such as 1000+ from typical test seeds 0–19; test diagnostics must not reach the code generator.

Multi-turn rescue differs from a one-shot takeover that may overwrite evolved repairs and break otherwise successful episodes. Symbolic templates help weaker coders but can restrict stronger ones. VLM-wait-adjusted rate is

$$
\mathrm{Hz}_{eff}=S/(S/f+T_{VLM}),
$$

with mean control steps S and native simulator rate f. Zero VLM calls reach the native rate by definition; this metric excludes local GPU load and is not complete wall-clock throughput, which is separately reported.

<!-- paper-figure:start -->
### Original figure

[![Figure 1: scale, cost and seven design studies](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.34778v1#page=1)

The interrupted fixed-v1 PDF was repaired with PyMuPDF **only to inspect page 1**. Its byline, Figure 1 and caption are complete and visually checked. This does not establish a complete PDF; fixed HTML supports the method review. [Provenance](assets/provenance.json). Image from the [original paper](https://arxiv.org/pdf/2611.34778v1#page=1); copyright remains with the original authors. The first page states © 2026 Google; this is not local evidence.
<!-- paper-figure:end -->

### Published evidence

Section 3.2/Appendix E record 489,380 logged rollouts, 4,025 cells, eight benchmarks/267 tasks, six cloud VLMs and fifteen VLA/WAM checkpoints. Key comparisons use two-level paired bootstrap and Holm correction. Section 6 recipes improve base policies by up to +42.8 points; per-benchmark maxima are not one pooled model gain. Bimanual YAM physical validation is not production randomized A/B. No quantified production A/B is reported.

## Local review

### Boundaries and code mapping

Only the paper and official README are reviewed. The CPU mock demonstrates `set_task/get_action/update_step`, ProgramError versus InfrastructureError, test gates and replay pages. It executes no real VLM/VLA, perception model or environment and cannot validate policy generation or robot-use capability. No mock or registry label becomes an executable local Evolve operator; no real robot is controlled.

### Same-topic comparison

The Chinese and English [HarnessLens write-ups](../2608.27311-harnesslens/README-en.md) were read, with membership in `harness-and-self-improvement` verified. HarnessLens selects paired checks for affected behavior and requires attributable evidence. X-Harness places regression checks inside pre-test robot policy evolution, with separate Offline/Semi-online/Full-online timing. Acceptance restrictions do not make their task sampling, runtime control or capability evidence interchangeable. ToolRoute scores are not robot success rates.

### High-cost full experiments

**Too costly; not reproduced (review DONE)**, terminal `not_reproduced_high_cost`. Figure 1/Appendix E disclose **28,000+ H100 GPU-hours, 42B+ VLM tokens, USD 120K+ API costs and 55,000+ task runs**, plus fifteen policy checkpoints, four perception models, simulators and hardware. These are author costs, not local spending or an assumed H100-to-A100 conversion. One A100/A30 or a Mac does not cover the campaign. No weights, costly probe, automatic retry or NumPy-mock bypass of the cost gate.

### Sources

Read fixed-v1 HTML Sections 3–6, Appendix E/F protocols/cost and selection passages, plus the official README. The partial PDF was repaired only for byline/Figure 1/cost on page 1, not full-PDF verification. HTML SHA256 `8dacbfd9e1e9346597d6d860ab06eb3b3e005739a5979c5b31cf02cfd60dc14b`. This is historical intake prompted by recent code activity, not a December first release or reopening of any existing deferred item.
