<!-- source-sha256: 28462be1d525e974759fea74c8d1fcc5f36cf1af0ba8196d5ed4f8a306fc696b -->
# RoLT: Robot Learning with Text

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.30082v1) · [PDF v1](https://arxiv.org/pdf/2612.30082v1) |
| Institution | Zhipeng Cai · Meta |
| Original publication date · first announcement · revision if applicable | 2026-12-18 05:34:48 UTC (arXiv v1) · 2026-12-21 |
| Author source code | [RoLT](https://github.com/facebookresearch/RoLT) · [`2b9abdaadc6c97acf938318ba8d22c8f689bf9b4`](https://github.com/facebookresearch/RoLT/commit/2b9abdaadc6c97acf938318ba8d22c8f689bf9b4) |
| Local adapter / key | `adapter: null` · `rolt-action` · CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/rolt_action.py` · `tests/test_dec26_rolt.py` |

## Paper summary

RoLT expresses future end-effector poses as sparse text so a vision-language model can use its text output. The LIBERO codec always retains gripper transitions.

~~~mermaid
flowchart LR
    A["Relative poses"] --> B["Grip switches"] --> C["Timed splits"] --> D["Sparse text"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 4 of the paper](https://arxiv.org/pdf/2612.30082v1#page=4). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Section 3.1 and the authors’ LIBERO implementation split at gripper changes. Interpolate in time, divide translation residuals by 25 mm and rotation-vector residuals by 12.5°. Split at the largest six-dimensional norm above one. Durations are incremental and poses are relative to the chunk origin.

### Offline and online results

Tables 3–4 report plan-while-execute success rates of 99.1% on LIBERO, 89.3% and 88.4% on clean and randomized RoboTwin 2.0, and 61.0% on RoboCasa-GR1. No live A/B test was reported.

## Local reproduction and limits

encode_actions and decode_actions round-trip 12 steps with a turn and a grip switch against an endpoint-only control. Decoding uses linear translation and spherical rotation interpolation. The split criterion applies before rounding and does not bound decoded errors. Vision and control are outside scope.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.rolt_action import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `dense_steps` | 12 | 12 | 12 |
| `sparse_commands` | 3 | 3 | 3 |
| `max_position_error_mm` | 1.31128 | 1.56302 | 1.38559 |
| `endpoint_only_max_position_error_mm` | 84.8528 | 84.8528 | 84.8528 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

ReAct reads an observation after acting. RoLT commits to timed actions that a decoder expands into a dense sequence. A shorter description reduces command count but cannot determine replanning latency after a disturbance.

## Full experiment

Tables 1–2 use 4–8 GB300 accelerators for Qwen3.5-4B. Training for 5,000, 95,000 and 23,516 steps across three environments precedes further tuning and simulation. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
