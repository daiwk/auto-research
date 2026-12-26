# How Much Is Inferred? Measuring Lexically-Grounded Inferential Distance in Datasets and Models

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.33079v1) · [PDF v1](https://arxiv.org/pdf/2612.33079v1) |
| 公司或作者机构 | Ohad Rozen (Bar-Ilan University) · Arie Cattan (Google) |
| 原始发布日期 · 首次公告 · 修订（如有） | 2026-12-20 09:57:28 UTC (arXiv v1) · 2026-12-22 |
| 原作者代码 | [inferential-distance](https://github.com/ohadrozen/inferential-distance) · [`c3c0b19be3fb7099147aac72123c0b7d99d61a84`](https://github.com/ohadrozen/inferential-distance/commit/c3c0b19be3fb7099147aac72123c0b7d99d61a84) |
| 本地 adapter / key | `adapter: null` · `inferential-distance` · CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/inferential_distance.py` · `tests/test_dec26_inferential_distance.py` |

## 原始论文总结

### 背景与主要改动

已有蕴含关系的句对仍可能需要不同数量的推断。作者把假设中新出现的内容词定位到有前提支持的最小信息单元，区分改写、常识与专业知识。

~~~mermaid
flowchart LR
    A["蕴含对"] --> B["新词位置"] --> C["检查原子覆盖"] --> D["分层召回"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.33079v1#page=6)第 6 页图 1，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

§3 对蕴含对定义 D 为含新词的原子数，不除以句长。每个新词位置恰好覆盖一次，同一前提跨度可复用。§4 在各 D 桶内用判为蕴含的正例数除以正例总数。

### 论文离线与线上效果

表 3 的 LFQA、AggreFact-XSum、SciFact 平均距离分别为 1.03、1.78、2.56，GPT-4o 召回率分别为 97.0%、90.8%、72.8%。跨数据集差异不能单独证明因果。线上 A/B 未报告。

## 本地复现

inferential_distance 接收给定新词位置与原子标注，检查覆盖后计数。recall_by_distance 将非蕴含排除，在合成例上区分零距离与未定义。语义支持、最小性和类型由外部提供。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.inferential_distance import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `multiword_distance` | 2 | 2 | 2 |
| `copy_distance` | 0 | 0 | 0 |
| `fixture_recall_d2` | 0.5 | 0.5 | 0.5 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

ProEval 借助历史答题相关性分配评测预算。推断距离按已标注语义结构分层，要求每层保留漏判的正例。若只分析模型判对的句对，会直接删去召回率所要衡量的错误。

## 高成本完整实验

§3.3 和作者仓库要求对含新词句对调用 o3-mini，再逐原子调用 GPT-5 做分类。表 3 已有 2,156 个蕴含对，原标注服务不可等价取得，整套多模型复评超出预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
