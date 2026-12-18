# CFA：内容无关锚点上的分布保持

[English](README-en.md)

> CPU L1，CFA：内容无关锚点上的分布保持 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.39202v1) · [PDF v2](https://arxiv.org/pdf/2611.39202v2) |
| 公司或作者机构 | Ramnath Kumar, University of California, Los Angeles；相关机构：University of California, Los Angeles, Google, Google DeepMind, University of Texas at Austin, Arena |
| 原始发布日期 | **2026-11-29 01:11:12 UTC** (arXiv v1)，审查固定 v2 2026-12-01 04:30:16 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `cfa-anchors`, CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/content_free_anchors.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

单域 RL 可能破坏其他能力；作者用均匀随机 token 序列作为锚点，并缓存参考模型期望 embedding 及 varentropy 权重。

~~~mermaid
flowchart LR
    A["固定随机锚点"] --> B["参考特征均值"]
    B["参考特征均值"] --> C["varentropy 归一化"]
    C["varentropy 归一化"] --> D["加权 MMD"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.39202v2#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\mu^*=E^\top\pi^*/\sqrt d,\quad w_t=\mathrm{Var}_{v\sim\pi^*}\log\pi^*(v),\quad \tilde w_t=w_t/(\sum_s w_s+\epsilon),\quad L=\lambda\,\mathrm{mean}_{it}\tilde w_{it}\|E^\top\pi_{it}/\sqrt d-\mu^*_{it}\|^2.
$$

§3.4 缓存低维特征期望和标量权重，无需缓存整个词表概率。均匀或完全确定分布的 varentropy 为零，中间分叉被重点约束。

### 论文离线与线上效果

作者在 Qwen3-VL 2B/4B/8B 多域 RL 上观察 worst-k 遗忘与保留能力，报告约 11% 每步额外时间。

## 本地复现与边界

### 数据协议与代码映射

CPU 给定固定词嵌入与小型概率张量，算缓存与目标损失；不再造数据、执行 teacher-forced 模型或训练视觉策略。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.content_free_anchors import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `weighted_anchor_loss` | 0.119999996 |
| `fork_weight` | 0.999999967 |

uniform_and_deterministic_zero、decision_fork_weight、identity_zero、feature_mmd.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

Qwen3-VL 2B/4B/8B 多域 RL 训练与独立能力评估，Compute 报告 8 H100 及 8 B40。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Commitment tuning 重塑低成功率推理样本的训练梯度；CFA 通过另一组固定锚点约束 RL 对未训练能力的漂移。 [同主题参照](../2604.25907-commitment-tuning/README.md)。
