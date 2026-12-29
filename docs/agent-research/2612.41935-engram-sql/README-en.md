<!-- source-sha256: 5b1c6c0f0d001dffaf7921415607d47d2209fe16c255ea7d641536cb1c7277d3 -->
# Engram: Verified Shared Memory and Cost-Accounted Reuse for AI Agents

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.41935v1) · [PDF v1](https://arxiv.org/pdf/2612.41935v1) |
| Institution | Jyoti Leeka · Microsoft |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-25 08:30:04 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `engram-sql` · review-only |
| Local reproduction code | No implementation or local code directory. |

## Paper summary

SQL Server engineering agents can investigate the same defect repeatedly or rely on stale experience. Engram shares candidate causes, plans and test coverage, checks applicability against current evidence, and records decisions that actually changed.

~~~mermaid
flowchart LR
    A["Retrieve shared experience"] --> B["Match possible causes"] --> C["Verify current evidence"] --> D["Account for net savings"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 1](assets/paper-figure-01.png)

Figure 1 from [page 3 of the paper](https://arxiv.org/pdf/2612.41935v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Sections 3–5 match causes using files, symbols and errors. Leave-one-run-out validation governs adoption of a logistic matcher for review. Only changed work earns credit. With measured use U, memory overhead C and estimated avoided work S, estimated use without memory is U−C+S and net share is (S−C)/(U−C+S).

### Offline and online results

In Table 3 the learned matcher flags 41 of 73 duplicates correctly, sends 138 of 377 distinct findings for review and automatically merges none. Table 5 reports estimated net savings of 12,692.6 credits or 2.2% across 33 SQL Server runs with complete accounting. Only nine runs were individually positive. Section 8 describes an observational deployment without randomized online A/B testing.

## Local reproduction and limits

Local work covers the paper and available public material. Internal matching examples, current build evidence and per-run logs are unavailable. Subtracting published totals cannot validate individual reuse decisions or measure human review burden.

## Comparison

MemGPT manages what enters and leaves a limited context. Engram checks whether retrieved evidence supports an action under the current version and scope. A passing test on a previous build covers only what was tested then. A new build needs fresh checks.

## Full experiment

Section 8 states that the deployment depends on proprietary source, restricted telemetry and internal run logs. Tables 2–3 cover 21,150 memories, 467 plan templates and historical labels. Aggregates cannot reconstruct time-ordered candidate pools, the fitted matcher or verification evidence. No public author implementation was found. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
