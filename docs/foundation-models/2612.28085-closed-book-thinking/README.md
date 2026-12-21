# Closed-Book Thinking: Cutting the Decoding Cost of Long-Context Reasoning with Notes

[English](README-en.md)

> Review-only entry. 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.28085v1) · [PDF v1](https://arxiv.org/pdf/2612.28085v1) |
| 公司或作者机构 | Pengyu Li，Author affiliations in fixed PDF |
| 原始发布日期 | **2026-12-17** |
| 原作者代码 | 固定来源审查未将外部通用仓库当作方法专用代码。 |
| 本地 adapter / key | `adapter: null`, `closed-book-thinking`, review-only |
| 本地复现代码 | 未实现。 |

## 原始论文总结

### 背景与主要改动

阅读协议先记录笔记，再在后续推理中隐藏文档 KV 块，以降低长上下文解码成本。

<!-- paper-figure:start -->
### 原论文关键图

[![原论文首页来源快照](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.28085v1)

图片来自[原论文](https://arxiv.org/pdf/2612.28085v1)第 1 页，版权归原作者所有。来源和 SHA256 见 [provenance](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

本批以固定来源和成本证据为准，没有在本地替代论文算法。

### 本地复现

未实现本地运行路径。

## 成本与处置

The paper trains Qwen3.6-27B and Gemma-4-31B with SFT/RL and evaluates KV-read kernels. This is review-only under the local budget.

本条审查已结案，不进入自动实现或重试队列。

## 证据边界

本地没有训练、模型调用、数据下载、付费 API、线上实验或能力晋级。
