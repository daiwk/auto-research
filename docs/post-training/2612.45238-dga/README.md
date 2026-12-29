# Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.45238v1) · [PDF v1](https://arxiv.org/pdf/2612.45238v1) |
| 公司或作者机构 | Yijia Fan · Sun Yat-sen University / Snap Inc. |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 17:47:34 UTC (arXiv v1) · — |
| 原作者代码 | [DGA](https://github.com/waltstephen/DGA) · [`02306eefe9d07c92d85ec6c70c15b762a46f00a2`](https://github.com/waltstephen/DGA/commit/02306eefe9d07c92d85ec6c70c15b762a46f00a2) |
| 本地 adapter / key | `adapter: null` · `dga` · CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/dga.py` · `tests/test_dec29_kpop_dga.py` |

## 原始论文总结

### 背景与主要改动

扩散语言模型的序列似然需要考虑多种解码顺序。DGA 先学习奖励偏好的能量排序，再用能量和验证器信号为去噪目标分配权重。

~~~mermaid
flowchart LR
    A["同提示候选"] --> B["能量排序"] --> C["验证器限制方向"] --> D["加权去噪损失"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.45238v1#page=4)第 4 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 9 鼓励高奖励样本的能量更低。式 11–12 将按组中心化、按全局标准差缩放并截断到正负 2.5 的能量从奖励与格式分数中扣除。权重为组大小乘温度 softmax 减一，实际默认用其线性近似。式 17 阻止相对平均奖励的方向反转。

### 论文离线与线上效果

表 3 在相同采样量下，DGA 和 Diffu-GRPO 分别训练 7.4 和 9 小时，每卡吞吐为 148 和 121 token 每秒。作者未报告线上 A/B。

## 本地复现

本地实现排序损失、两种权重和式 15–16 聚合。负权重混合调用方提供的负 ELBO 和负 EUBO。未估计似然界、生成掩码或训练扩散模型。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.dga import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `pair_loss` | 0.7482 | 0.693709 | 1.44475 |
| `mean_ess` | 2.69839 | 1.7418 | 1.56538 |
| `bound_reduction` | -1.83949 | -1.95117 | 1.8363 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

只有相同标量奖励时，GRPO 减去组均值后信号为零。DGA 的排序阶段也没有严格偏好对，但已学习的能量差仍能产生权重。验证器在平局时不裁掉这些差异，能量失准也会传入更新。

## 高成本完整实验

表 3 的 LLaDA-8B 在 GSM8K 上采样 61,440 条，DGA 使用 4 张 B200 运行 7.4 小时，每卡峰值为 73.5 GB。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
