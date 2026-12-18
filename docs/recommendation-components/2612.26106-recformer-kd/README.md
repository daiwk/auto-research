# RecFormer：缓存教师的多通道蒸馏

[English](README-en.md)

> CPU L1，RecFormer：缓存教师的多通道蒸馏 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.26106v1) · [PDF v1](https://arxiv.org/pdf/2612.26106v1) |
| 公司或作者机构 | Tingyu Jiang, Tencent Inc.；相关机构：Tencent Inc. |
| 原始发布日期 | **2026-12-16 08:03:42 UTC** (arXiv v1)，审查固定 v1 2026-12-16 08:03:42 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `recformer-kd`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/recformer_distillation.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

广告序列大模型上线预算有限，RecFormer 用统一交互骨干，并把大教师的软预测及平均 hidden state 预计算给学生。

~~~mermaid
flowchart LR
    A["缓存 teacher"] --> B["有效任务 KL"]
    B["有效任务 KL"] --> C["两路 query 投影"]
    C["两路 query 投影"] --> D["联合学习"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.26106v1#page=7)，版权归原作者所有。Figure 3，PDF 第 7 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
L_{KD}=\sum_{bk}m_{bk}\mathrm{KL}_{Bern}(p^T_{bk},p^S_{bk}),\quad L_h=.3\ell(h_1,t)+\ell(h_2,t),\quad\ell=\mathrm{SmoothL1Mean}+ .5(1-\cos).
$$

Appendix A 实际用未裁剪 teacher 作 KL 权重、裁剪概率作对数。第二路 hidden 对齐权重大；两路蒸馏模块上线时全部移除。

### 论文离线与线上效果

§5.6 两次真实升级 GMV +2.16% 与 +3.12%；后者同时增加学生规模和多通道蒸馏，无法孤立归因。作者分别于 9 月、11 月全流量部署。

## 本地复现与边界

### 数据协议与代码映射

CPU 输入任务 mask、缓存概率、已经投影的两路 hidden 和 teacher 向量，按论文 loss 运算；不模拟 Transformer、query decoder 训练或 GPU 服务。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.recformer_distillation import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `masked_logit_loss` | 0.334795287 |
| `second_branch_loss` | 3.5 |

mask_omits_invalid、same_probabilities_zero、alignment_zero、second_channel_higher_weight.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

11.5B 教师，1.1B/3.5BA1.9B 学生，12K 用户序列，私有微信广告及真实线上 GPU/FP8 上线。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

CC-RankMixer 在训练阶段共享 FFN 中心并在服务折叠；RecFormer 蒸馏通过训练专用 hidden 支路向主骨干传信号。 [同主题参照](../2611.40710-cc-rankmixer/README.md)。
