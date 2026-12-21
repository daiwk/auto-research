# Consensus-Anchored Expansion for Noise-Resilient Re-ranking

[English](README-en.md)

> CPU L1，Consensus-Anchored Expansion for Noise-Resilient Re-ranking 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.27849v1) · [PDF v1](https://arxiv.org/pdf/2612.27849v1) |
| 公司或作者机构 | Nischal Subedi，University of Delaware; Microsoft |
| 原始发布日期 | **2026-12-17** (arXiv v1) |
| 原作者代码 | 按固定原文和有界来源检索记录，参见本批审计；不存在可验证专用代码时已明确记录。 |
| 本地 adapter / key | `adapter: null`, `agre-rank`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/agre_rank.py` · `tests/test_dec21_components.py` |

## 原始论文总结

### 背景与主要改动

论文先用稀疏与稠密检索结果的一致性选出锚点，再按加权质心扩展查询，最后用原查询方向的几何门控过滤候选。

<!-- paper-figure:start -->
### 原论文关键图

![原论文图或结果表](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.27849v1)，版权归原作者所有。图像和固定来源 SHA256 见 [provenance](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

本地实现保留论文的关键状态或统计关系，不把合成输入的结果解释为模型能力。

## 论文离线与线上效果

原文实验结果、生产证据和本地诊断分开记录在本批审计登记。

## 本地复现

The paper reports TREC DL 2021/2022 gains with a 33M cross-encoder. The local diagnostic receives fixed retriever scores and vectors only.

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.agre_rank import diagnostic; print(diagnostic(42))'
```

42、43、44 三种子执行，所有控制项通过。指标见 [metrics](metrics/component-cpu-seeds42-44.json)。

## 高成本完整实验

成本过高，不复现（审查 DONE）。本地没有模型调用、数据下载、付费 API 或 CUDA 路径。

## 同主题比较与边界

本地结果只支持固定机制的 L1 诊断。完整训练、真实 Agent 行为、线上收益和 Evolve 晋级没有由本轮产生的证据。
