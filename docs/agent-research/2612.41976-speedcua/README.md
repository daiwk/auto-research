# Real-Time Computer Use Agents with Asymmetric Self-Play

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.41976v1) · [PDF v1](https://arxiv.org/pdf/2612.41976v1) |
| 公司或作者机构 | Rongjie Huang · Massachusetts Institute of Technology |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-25 09:11:00 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `speedcua` · CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/speedcua.py` · `tests/test_dec29_speedcua.py` |

## 原始论文总结

### 背景与主要改动

在持续变化的界面上，智能体完成推理时可能已错过操作机会。SpeedCUA 让 4B 执行者操作界面，27B 监督者在后台给出计划、检查进展，必要时复核完成声明或接管操作。训练时两者轮流适应对方。

~~~mermaid
flowchart LR
    A["联合采样轨迹"] --> B["更新监督者"] --> C["冻结新监督者并重新采样"] --> D["更新执行者"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.41976v1#page=3)第 3 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

算法 1 每轮先冻结执行者更新监督者，再冻结刚更新的监督者，重新采样并训练执行者。式 3 至 6 把任务分数乘以 1+λ(1−N/H)，其中 N 为环境步数，H 为上限。同任务有效轨迹的奖励减去组均值后，当前角色的每个目标 token 继承所在轨迹的优势，按固定行为策略快照计算概率比和裁剪目标。

### 论文离线与线上效果

表 2 按 cua-speedrun 协议报告 OSWorld-Verified 分数和耗时，双模型为 65.6% 和 146.2 秒，27B 单模型为 62.6% 和 313.0 秒。在 OSWorld 2.0 上，双模型得分 26.5%，低于 27B 单模型的 28.6%。这些结果来自基准测试，未报告生产线上 A/B。

## 本地复现

本地只验证算法 1 和式 3 至 6 的交替策略更新。两个可训练的分类策略在合成任务中联合采样，每种子 128 条轨迹。单测用有限差分核验梯度，检查冻结顺序和无有效目标时跳过更新。没有模型预训练、桌面操作或实时性能测量。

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

## 同主题比较与边界

GiGPO 在轨迹组之外，还比较不同轨迹中到达相同锚点状态的动作。SpeedCUA 在当前阶段只更新一个角色，该角色的目标 token 共用所在轨迹的组内优势。按角色冻结能分开更新对象，仍无法指出轨迹中哪一步决定了成败。

## 高成本完整实验

第 4.1 节与附录 B 使用 4B 执行模型和 27B 监督模型，先做两轮监督微调，再进行 2 轮自博弈。每轮两阶段各 50 次更新，每次 32 个任务、每任务 8 次联合采样，合计计划 51,200 条轨迹。评测每个活动任务使用 4 张 H20。完整训练和评测超出 CPU 预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
