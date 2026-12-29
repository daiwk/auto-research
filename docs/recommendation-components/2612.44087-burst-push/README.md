# Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.44087v1) · [PDF v1](https://arxiv.org/pdf/2612.44087v1) |
| 公司或作者机构 | Yufan Liu · Meta |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 01:26:21 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `burst-push` · CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/burst_push.py` · `tests/test_dec29_burst_push.py` |

## 原始论文总结

### 背景与主要改动

连续推送会争夺同一次点击。Meta 利用实际过滤器在打分后独立随机扣留推送的日志，估计少发一条时，后续候选能接回多少点击。做决策时只看上一条候选的间隔和类型。

~~~mermaid
flowchart LR
    A["随机留出"] --> B["估计净损失"] --> C["训练半样本排序"] --> D["留出半样本计入相邻对"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.44087v1#page=1)第 1 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 2 用后一小时内候选的点击增量除以当前推送的点击损失。式 1 转成损失方向后，每个单点项乘以 (1−p)，每个相邻交互项乘以 (1−p)²。交互项为仅扣第一条与仅扣第二条的点击和，减去都保留与都扣留的点击和。第 4 节按每净减一次投递的损失排序，最后一格只取所需比例。

### 论文离线与线上效果

图 1 和第 3 节的生产随机留出显示，下一条在一分钟内到达时，60% 的损失点击转移到后续推送，后五天复验为 63%，全体候选为 6%。图 3b 的净减投递 10% 是离线估算，五档打分和加入间隔、类型后的损失分别是随机删减的 72.65% 和 40.55%。少损失约 44% 尚未通过线上策略对照验证。

## 本地复现

本地输入是预先分组的合成净效应及相邻对对比量。用训练半样本确定排序和部分删减比例，评测半样本只计算损失。假设部分删减独立抽样，忽略不相邻对和三阶以上项。未访问用户日志，未估算生产收益。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.burst_push import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `single_loss` | 1.93004 | 1.77272 | 2.63444 |
| `pair_corrected_loss` | 2.25004 | 2.09272 | 2.95444 |
| `extra_joint_loss` | 2 | 2 | 2 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

CEOS 在点击与未点击路径间分解下单概率，目标是利用更多观测标签。推送实验通过随机扣留获得反事实对照，仍需候选到达不受扣留影响的假设。相邻候选共享点击时，即使单条估计准确，也不能直接相加。

## 高成本完整实验

第 2 节及伦理说明只披露了聚合比例。12 天数十亿候选和后续 5 天的随机留出记录仅限公司仓库访问，绝对点击率和留出率未公布。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
