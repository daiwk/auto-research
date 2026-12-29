<!-- source-sha256: 554c3ecb520d3fda3f13cb2df42295054ae64a1a3ac3fde4d7d947c5c472a652 -->
# Real-Time Computer Use Agents with Asymmetric Self-Play

[简体中文](README.md)

## Paper information

| Field | Value |
| --- | --- |
| Paper | [arXiv v1](https://arxiv.org/abs/2612.41976v1) · [PDF v1](https://arxiv.org/pdf/2612.41976v1) |
| Institution | Rongjie Huang · Massachusetts Institute of Technology |
| Original publication date · first announcement (— if unobserved) · revision if applicable | 2026-12-25 09:11:00 UTC (arXiv v1) · — |
| Author source code | No verified author implementation found in the paper or the public repository search as of 2026-12-29. |
| Local adapter / key | `adapter: null` · `speedcua` · CPU L1 |
| Local reproduction code | `src/auto_research/agent_research/speedcua.py` · `tests/test_dec29_speedcua.py` |

## Paper summary

A changing interface can move on before an agent finishes reasoning. SpeedCUA lets a 4B executor act while a 27B supervisor plans and monitors in the background. The supervisor can review completion or take over. The two policies adapt to each other in alternating phases.

~~~mermaid
flowchart LR
    A["Sample joint trajectories"] --> B["Update supervisor"] --> C["Freeze new supervisor and resample"] --> D["Update executor"]
~~~

<!-- paper-figure:start -->
### Original paper figure

![Figure 2](assets/paper-figure-01.png)

Figure 2 from [page 3 of the paper](https://arxiv.org/pdf/2612.41976v1#page=3). Copyright belongs to the authors. [Provenance](assets/provenance.json)
<!-- paper-figure:end -->

### Core equations

Algorithm 1 freezes the executor while training the supervisor, then freezes the updated supervisor and collects fresh joint rollouts to train the executor. Equations 3–6 multiply task score by 1+λ(1−N/H) for N actions under budget H, then subtract the valid task-group mean. Every selected token of the active role inherits its trajectory advantage. A fixed behavior snapshot defines the ratio for clipping.

### Offline and online results

Under cua-speedrun in Table 2, SpeedCUA scores 65.6% in 146.2 seconds on OSWorld-Verified, versus 62.6% in 313.0 seconds for the 27B operator alone. On OSWorld 2.0 the pair scores 26.5%, below the 27B operator’s 28.6%. These are benchmark results. No production A/B test is reported.

## Local reproduction and limits

Local checks isolate Algorithm 1 and Equations 3–6. Two trainable categorical policies sample 128 joint synthetic trajectories per seed. Tests check gradients by finite differences, phase order and skipped updates when targets are empty. There is no model pretraining, desktop operation or real-time performance measurement.

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.speedcua import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `joint_rollouts` | 128 | 128 | 128 |
| `active_tokens` | 128 | 128 | 128 |
| `executor_logit_delta` | 0.826098 | 0.846006 | 0.745135 |
| `supervisor_logit_delta` | 0.184369 | 0.121589 | 0.102498 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## Comparison

GiGPO adds comparisons among actions that reach a common anchor state across trajectories. SpeedCUA updates one role per phase and gives all selected tokens of a trajectory the same centered advantage. Role freezing determines which policy learns but cannot identify a decisive action within the trajectory.

## Full experiment

Section 4.1 and Appendix B use 4B and 27B models with two epochs of supervised fine-tuning. Two self-play rounds, two phases per round and 50 updates per phase at 32 tasks with eight joint rollouts each imply 51,200 planned training rollouts. Evaluation uses four H20 GPUs per active task. Full training and evaluation exceed the CPU budget. The cost review is closed without a full run. No production test, CUDA run, automatic retry or Evolve promotion.
