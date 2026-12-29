# LiveOPD: Advantage Freshness Governs Stability in Asynchronous On-Policy Distillation

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.42984v1) · [PDF v1](https://arxiv.org/pdf/2612.42984v1) |
| 公司或作者机构 | Hejian Sang · RadixArk / Princeton University / Cornell University |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-26 18:55:42 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `live-opd` · CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/live_opd.py` · `tests/test_dec29_energy_live.py` |

## 原始论文总结

### 背景与主要改动

异步蒸馏时，采样模型和更新中的学生可能已不同。LiveOPD 只记录被采样 token 的旧概率和教师分数，用训练时的当前概率重算优势。

~~~mermaid
flowchart LR
    A["记录采样概率"] --> B["读取教师分数"] --> C["重算学生概率"] --> D["停止梯度并加权"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.42984v1#page=2)第 2 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 1–3 令 A = log t − log p + (1−α)(log p − log q)。t、p、q 分别为教师、当前学生和采样概率。权重默认取 min(p/q, 2)，与优势一起停止梯度。精确重要性比下，额外的 KL 排斥项系数为 1−α。

### 论文离线与线上效果

表 3 在 64K Terminal-Bench 2.1、同步间隔 16 且不中心化时，α 为 0 和 1 的 Valid 分数为 5.5% 和 25.0%。作者未报告线上 A/B。

## 本地复现

CPU 对有效 token 求平均损失，用小词表枚举检验梯度分解。截断比只检查教师与学生一致时的零梯度。未实现异步服务或测量吞吐。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.live_opd import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `stale_norm` | 0.0940961 | 0.234138 | 0.218015 |
| `live_norm` | 0 | 0 | 0 |
| `proximal_norm` | 0.023524 | 0.0585345 | 0.0545038 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

LiveOPD 需要同一个已采样 token 的三个概率，解决基线滞后。CS-OPD 补充候选集合的概率质量，用于解释负反馈应该流向哪里。单个教师标量不足以重建集合。

## 高成本完整实验

附录 B 的长上下文实验使用 8 张 H200，分配给训练、采样和教师。单组 125 步，每步 32 项，最大上下文 64K。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
