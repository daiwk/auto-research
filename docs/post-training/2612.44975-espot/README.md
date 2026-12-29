# Aligning LLMs with Human Response Distributions via Energy Score Post-Training

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.44975v1) · [PDF v1](https://arxiv.org/pdf/2612.44975v1) |
| 公司或作者机构 | Yu-Shiou Willy Lin · Columbia University / New York University |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 15:02:17 UTC (arXiv v1) · — |
| 原作者代码 | [espot](https://github.com/yushiouwillylin/espot) · [`0cd76d0bf49ae9221c37d7c2885836ecc3cab65e`](https://github.com/yushiouwillylin/espot/commit/0cd76d0bf49ae9221c37d7c2885836ecc3cab65e) |
| 本地 adapter / key | `adapter: null` · `espot` · CPU L1 |
| 本地复现代码 | `src/auto_research/post_training/espot.py` · `tests/test_dec29_energy_live.py` |

## 原始论文总结

### 背景与主要改动

ESPOT 让同一提示的多次生成接近人类回答的分布。书评实验区分只有评分的记录和同时有正文的记录，让两类记录都能提供监督。

~~~mermaid
flowchart LR
    A["同书多条生成"] --> B["评分与文本分组"] --> C["留一能量优势"] --> D["组内标准化"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.44975v1#page=2)第 2 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 3.4 用与其余生成样本的平均距离减去与人类样本的平均距离。附录 B.2 的评分项为人类频率减同档其他生成数除以 G−1。文本仅比较同档单位向量的欧氏距离。两项在各自有效集合内标准化，按 0.2 和 0.8 加权。无效回答罚 −10，再做全组标准化。

### 论文离线与线上效果

表 2 在每本训练书 64 条完整评论时，SFT 后继续 ESPOT 将 Qwen 能量距离从 0.0368 降到 0.0327，BGE-M3 从 0.0288 降到 0.0264。人类文本困惑度从 14.672 变到 14.700。未报告线上 A/B。

## 本地复现

CPU 接收已解析评分、归一化向量和分档人类样本。用总体标准差，常量组贡献为零。未采样书评、调用编码器或训练 GRPO。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.espot import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `first_text` | 1.30734 | 1.42013 | 1.42203 |
| `rating_gap` | 0.133333 | 0.133333 | 0.133333 |
| `invalid_advantage` | -2.21647 | -2.21647 | -2.21647 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

GRPO 将给定奖励相对组内均值归一化。ESPOT 在此之前用其余生成和人类参考构造奖励，因此同一答案的优势随同组样本变化。在单一向量表示上匹配分布并不保证写作质量。

## 高成本完整实验

附录 B.2 在 48 GB 级 A6000 或 L40S 上每次训练约 9–20 卡时，训练总计约 1,240 卡时，另需 150 卡时评测。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
