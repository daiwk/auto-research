# Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs

[English](README-en.md)

> CPU L1，Tracking Evolving Subspaces: Online Low-Rank Recurrent State Compression for Hybrid LLMs 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.27979v1) · [PDF v1](https://arxiv.org/pdf/2612.27979v1) |
| 公司或作者机构 | Byeongho Yu，POSTECH |
| 原始发布日期 | **2026-12-17** (arXiv v1) |
| 原作者代码 | 按固定原文和有界来源检索记录，参见本批审计；不存在可验证专用代码时已明确记录。 |
| 本地 adapter / key | `adapter: null`, `rebasis-compression`, CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/rebasis_compression.py` · `tests/test_dec21_components.py` |

## 原始论文总结

### 背景与主要改动

ReBasis 在读状态前先加入一个秩一写入方向，读取扩展后的因子，再截断小型 Gram 矩阵，恢复目标秩的循环状态。

<!-- paper-figure:start -->
### 原论文关键图

![原论文图或结果表](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.27979v1)，版权归原作者所有。图像和固定来源 SHA256 见 [provenance](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

本地实现保留论文的关键状态或统计关系，不把合成输入的结果解释为模型能力。

## 论文离线与线上效果

原文实验结果、生产证据和本地诊断分开记录在本批审计登记。

## 本地复现

The local diagnostic uses small CPU factors. It does not run a hybrid LLM, fused kernel, benchmark, or GPU decode.

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.rebasis_compression import diagnostic; print(diagnostic(42))'
```

42、43、44 三种子执行，所有控制项通过。指标见 [metrics](metrics/component-cpu-seeds42-44.json)。

## 高成本完整实验

成本过高，不复现（审查 DONE）。本地没有模型调用、数据下载、付费 API 或 CUDA 路径。

## 同主题比较与边界

本地结果只支持固定机制的 L1 诊断。完整训练、真实 Agent 行为、线上收益和 Evolve 晋级没有由本轮产生的证据。
