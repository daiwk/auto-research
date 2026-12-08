# AI Agents Can Self-Govern: how jury votes determine a verdict

<!-- source-sha256: 72f6f7293ca9bf71a476e58ee8e7be67ba85ee6747055cf509e8664a077707a0 -->
[简体中文](README.md)

> Offline CPU L1 tally. The component reproduces two voting thresholds and the proposal deadline for a fixed, assigned jury. The full multi-agent campaign was too costly to reproduce. Cost review is complete.

## Paper information

| Field | Content |
| --- | --- |
| Paper | [AI Agents Can Self-Govern, fixed v1](https://arxiv.org/abs/2612.07908v1) · [Full text](https://arxiv.org/html/2612.07908v1) · [PDF](https://arxiv.org/pdf/2612.07908v1) |
| Institutions | First author Davide Paglieri and the other eight authors list Google DeepMind in fixed v1 |
| Original publication | **2026-12-04 18:11:45 UTC**, arXiv v1. The cs.AI bulletin announced it on December 7. This repository reviewed it on December 8. |
| Author code | No public author implementation for this study was found in the fixed paper or targeted title and author searches. The cited Lean comparator and conjecture collection are separate upstream resources. |
| Local adapter / key | `adapter: null`, method key `peer-governance`, catalog identity `agent-research:peer-governance` |
| Local code | `src/auto_research/agent_research/peer_governance.py` and `tests/test_dec08_peer_governance.py` |

## Original paper

### Motivation and changes

The paper studies governance of a shared mathematical proof library. People establish the rules and permissions. Participants submit evidence-backed proposals for retraction or sanction, and juries exclude the parties to each proposal. Ordinary proposals use a three-vote majority. Changes to keyword policy require a five-vote supermajority. The paper compares peer and independent jurors, with and without dedicated auditors.

```mermaid
flowchart LR
 P[Proposal with evidence] --> J[Assign a jury without the parties]
 J --> B[Tally votes in the open window]
 B --> O[Three of five seats for an ordinary proposal]
 B --> R[Five of seven seats for a rule change]
 B --> T[Unresolved proposals expire]
```

<!-- paper-figure:start -->
### Original paper figure

[![Fixed v1 Figure 2 showing the authors' governance comparisons](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.07908v1#page=5)

Figure 2 and its full caption from fixed-v1 PDF page 5. The figure reports the authors' swarm experiments. Copyright belongs to the original authors. The paper is licensed CC BY 4.0. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core rules

Section 2 and Appendix A.3 specify fixed thresholds. Let $Y$ count valid yes votes, $K$ be the jury size, and $h$ the approval threshold. Retraction, sanction and pardon use $(K,h)=(5,3)$. A keyword-policy change uses $(7,5)$. A vote passes when $Y\ge h$. The proposer and accused cannot serve on the jury. Unresolved proposals expire 600 seconds after submission. The paper also allows a silent juror to be replaced after 300 seconds. The local fixed-jury tally accepts votes in $0\le t<600$ and no later than the observation time, with at most one vote per seated juror.

### Published evidence

The authors compare four-hour runs in a controlled mathematical research environment with 100 provers and two Gemini 4 models, using three seeds per main condition. With 5% of agents assigned to the noncompliant role, all four combinations of auditing and jury configuration ended with zero surviving invalid proofs and zero innocent agents sanctioned. Figure 2 also shows peer juries failing under some pressure conditions. These results are specific to the environment, role mix and jury eligibility rules. The paper reports no production A/B test.

## Local reproduction

### Fixed-jury tally

`ballot_outcome` receives a proposal class, an assigned jury, votes timestamped relative to creation and an observation time. A proposal that reached its threshold inside the window remains `approved` after the deadline. If even unanimous support from the remaining seats cannot reach the threshold, the function reports `threshold_unreachable` as a local arithmetic readout. `pending` and `expired` distinguish unresolved proposals before and at or after the deadline. Votes use synthetic identifiers and Boolean choices. The caller supplies authorization and handles evidence outside the component.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.peer_governance import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec08_peer_governance.py -q
```

### Controls and limits

Twenty focused tests cover voting thresholds, the expiry boundary, invalid or duplicate votes, and conflicts in jury membership. The [three-seed CPU diagnostic](metrics/component-cpu-seeds42-44.json) uses fixed Boolean votes. Seeds permute synthetic juror labels only. The implementation tallies votes. Jury selection or replacement, evidence verification, pending-proposal caps, sanctions, external tools, agent voting and swarm simulation are outside the executed scope. The results report contract checks only, with no evidence of swarm governance, CUDA execution or Evolve promotion.

### Same-topic comparison

[Agent Gym](../2608.15591-agent-gym/README-en.md) gives domain experts authority to approve reusable rules before a deterministic correction layer edits an agent's output. This paper gives a jury authority to judge individual proposals under rules established by humans. Evaluating a fixed tally cannot establish whether evidence is genuine. Correctly applying an approved rule cannot establish the quality of jurors' judgments.

### High-cost full experiments

Fixed-v1 Sections 2–5 and Appendices D–F require the Gemini 4 Hydrogen and Argon models and multiple conditions with three seeds, four-hour sessions, shared state, and formal proof checking. The authors give no execution cost for one A100/A30 or a Mac. Small local inputs cannot substitute for the models or the original environment. **Too costly to reproduce (review DONE).** Local execution used only the offline tally, with zero model calls and zero weight or task-data downloads.
