# Rank-1 Fails First: Lower-Tail Margins in Dimension-Reduced Dense Retrieval

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.41879v1) · [PDF v1](https://arxiv.org/pdf/2612.41879v1) |
| 公司或作者机构 | Noriyuki Yamamoto · GIG Intelligence, Japan |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-25 07:30:47 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `rank1-first` · CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/rank1_first.py` · `tests/test_dec29_rank1.py` |

## 原始论文总结

### 背景与主要改动

检索系统压缩向量后，相关文档可能仍在候选集里，却失去首位。作者按查询跟踪这种损失，区分最终首条命中与后续重排可利用的候选覆盖。

~~~mermaid
flowchart LR
    A["全宽余弦排序"] --> B["固定正间隔与分组"] --> C["降维后重新归一化"] --> D["比较首位和候选覆盖"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.41879v1#page=6)第 6 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 1–2 用最高相关分减去最高非相关分。第 5.2 节先按全宽结果固定严格正间隔的查询和五个等频组，再检查降维后的首位失误。比较对象是全宽第一名和第二名的分差。

### 论文离线与线上效果

表 1 中三个编码器在 SciFact 和 NFCorpus 截至 32 维后，首位成功率相对下降 50%–66%，前百成功率下降 13%–27%。表 2 中 NFCorpus 的相关性间隔比前两名分差高 0.12–0.16 AUROC。论文未报告线上实验。

## 本地复现

本地以合成向量检验前缀截断、只拟合文档的居中 PCA 和高斯投影。按文档原序处理并列，计算分组翻转率和 AUROC，并实现附录 B 的无放回精确概率。未调用编码器、运行 BEIR 或评估生成答案。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.rank1_first import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `full_success_at_1` | 0.875 | 0.9125 | 0.925 |
| `strict_queries` | 70 | 73 | 74 |
| `prefix_flips` | 44 | 46 | 47 |
| `prefix_margin_auc` | 0.689685 | 0.680354 | 0.70922 |
| `prefix_success_at_10` | 0.8 | 0.7875 | 0.7875 |
| `prefix_success_at_1` | 0.35 | 0.3375 | 0.3375 |
| `pca_success_at_1` | 0.6125 | 0.5375 | 0.6125 |
| `gaussian_success_at_1` | 0.3125 | 0.275 | 0.35 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

Inferential Distance 观察从前提支持新内容词需要哪些推断。这里的间隔来自查询、候选和相关性标注。语义简单的查询也可能对应多个近似候选，因此两种分层回答不同问题。

## 高成本完整实验

第 3–4 页要求在两套 BEIR 语料上运行三个编码器，含付费嵌入 API、多宽度投影与随机重复。附录 C 未提供嵌入缓存、逐查询结果、评测脚本及合成三元组生成器。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
