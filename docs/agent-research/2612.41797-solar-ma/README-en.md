<!-- source-sha256: 4195e0d6ae1282989974506dad32dd05df6b2fee72053d3145f80289e3eb08a6 -->
# SOLAR-MA: Automated ReAct with Planning-Time Determinism and Bounded Repair

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.41797v1) · [PDF v1](https://arxiv.org/pdf/2612.41797v1) |
| Institution | Mo Zhang · The Hong Kong University of Science and Technology (Guangzhou), DCAI |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-25 05:45:21 UTC (arXiv v1) · — |
| Author source code | [solar-ma-automated-react](https://github.com/fishysalt/solar-ma-automated-react) · [`71a6049f01e74eea56e026f9b388f7e6cf376cb5`](https://github.com/fishysalt/solar-ma-automated-react/commit/71a6049f01e74eea56e026f9b388f7e6cf376cb5) |
| Local adapter / key | `adapter: null` · `solar-ma` · CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/solar_ma.py` · `tests/test_dec29_solar.py` |

## Paper summary

Once an agent has read a file, extracting known fields and joining text may require no further judgment. SOLAR-MA emits a short dependency graph at each semantic decision and returns the resulting observation to the model.

~~~mermaid
flowchart LR
    A["Emit a local plan"] --> B["Validate dependencies"] --> C["Execute and repair a branch"] --> D["Return merged observations"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 6 of the paper](https://arxiv.org/pdf/2612.41797v1#page=6). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Sections 4.3–4.6 represent a chunk as a DAG with a final node. Tools can reference upstream outputs. Merges wait for terminal results from every dependency. Repair follows single-parent descendants from the failed node and stops at joins, nodes reachable from other branches and the final node. A valid patch increments the version and preserves unrelated results.

### Offline and online results

In Table 2 the plan graph solves 84/84 synthetic tasks and the legacy state machine 82/84. Tables 3–4 compare 29 versus 24 successes on 43 paired GAIA tasks for automated ReAct and ReAct, with two-sided McNemar p=0.0625. Mean token counts were 24,621 and 682,053. Nine baseline runs hit the call cap. The authors report no online A/B test.

## Local reproduction and limits

The local serial scheduler uses text-valued tools, rules and merges. Injected faults test timeout retries, atomic replacement on fixed edges, rejection of edits outside the failed branch and preservation of other results. Tests supply patches. Model planning, Engineer generation, parallel resource scheduling and GAIA are outside the run.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.solar_ma import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `injected_timeouts` | 3 | 1 | 2 |
| `first_branch_attempts` | 4 | 2 | 3 |
| `failed_tool_attempts` | 2 | 2 | 2 |
| `accepted_repairs` | 1 | 1 | 1 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

ReAct typically asks after each tool result, which suits workflows where every observation may change the next decision. SOLAR-MA can delegate known dependencies to its runtime and retain completed siblings. If reading the file determines which field to select, the chunk should end after the read.

## Full experiment

Section 5 reports 336 synthetic runs with DeepSeek-chat and evaluates deepseek-flash with multimodal tools and external search on GAIA Level-1. The baseline exhausted search quota after 43 of 53 tasks. Model calls and external services exceed the CPU diagnostic budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
