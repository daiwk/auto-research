# Bounding Token Divergence to Unlock Stable Reinforcement Learning for Large Language Models

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.42394v1) · [PDF v1](https://arxiv.org/pdf/2612.42394v1) |
| 公司或作者机构 | Yan Sun · Ant Group / National University of Singapore |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-25 21:30:34 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `kpop-combined` · CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/kpop_combined.py` · `tests/test_dec29_kpop_dga.py` |

## 原始论文总结

### 背景与主要改动

相同权重下，采样与训练引擎给出的概率也可能不同。KPop 在采样 token 和其余词表构成的二元事件上衡量差异，减少固定比值窗口对稀有 token 的误删。

~~~mermaid
flowchart LR
    A["双引擎旧概率"] --> B["双向二元散度"] --> C["固定掩码"] --> D["裁剪组合概率比"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.42394v1#page=1)第 1 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

算法 1 对旧训练概率 p 和采样概率 q 分别计算两个方向的伯努利 KL，两者均不超过 δ 才保留。更新时用当前训练概率 u 除以 q，在未裁剪和裁剪的优势乘积之间取小值。损失取其负均值。

### 论文离线与线上效果

表 1 的 Ring-flash-2.0 最佳检查点中，IcePop 与对称 KPop（δ 为 0.75）在 AIME25 得分分别为 87.97 和 88.75，在 ARC-AGI-2 为 5.69 和 9.88。未报告线上实验。

## 本地复现

CPU 检验双向掩码、组合比裁剪与反向梯度。分母包括被屏蔽 token，使用外部对数概率，没有运行双引擎或训练模型。 本条是 Yan Sun 等人的 2612.42394v1。保留 2606.15079 的旧 kpop 适配器，新增组件分别输入两份旧概率和当前概率。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.kpop_combined import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `kept` | 3 | 3 | 3 |
| `rare_probability` | 0.00188227 | 0.00145397 | 0.00171959 |
| `loss` | -0.375 | -0.375 | -0.375 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

固定比值窗口对两者给出相同决定。KPop 还看未采样事件的剩余概率，因而可能保留低概率位置而屏蔽高概率位置。二元判据无法约束剩余词表内部的重新分配。

## 高成本完整实验

第 6 节使用 32 张 H200、每提示 8 条回答，并对多个稠密和混合专家模型进行训练。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
