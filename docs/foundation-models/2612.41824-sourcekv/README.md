# SourceKV: Efficient KV Retrieval for Long-Context LLM Inference via Head-Level Index Sharing

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.41824v1) · [PDF v1](https://arxiv.org/pdf/2612.41824v1) |
| 公司或作者机构 | Chengwu Long · Xiamen University / Huawei Technologies Ltd. / LingQiong AI Lab, Shanghai Smart Logic Technology |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-25 06:17:58 UTC (arXiv v1) · — |
| 原作者代码 | 截至 2026-12-29，固定原文及公开作者仓库检索未找到可核验的专用源码。 |
| 本地 adapter / key | `adapter: null` · `sourcekv` · CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/sourcekv.py` · `tests/test_dec29_sourcekv.py` |

## 原始论文总结

### 背景与主要改动

长上下文解码时，许多 KV 头会选中相似的位置。SourceKV 让少数源头检索完整历史，其余头复用位置，仍从各自的缓存读取键和值。

~~~mermaid
flowchart LR
    A["汇总可见位置概率"] --> B["计算目标头输出误差"] --> C["分段搜索源头与路由"] --> D["复用位置并补取各头缓存"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.41824v1#page=4)第 4 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

式 2、9–10 先对同组查询头的注意力概率求均值，再对每个位置可见的窗口查询求均值。式 5 比较目标头用候选位置与自选位置得到的输出，算法 1 在源头总数 K 和每层上限 U 下用分段动态规划最小化最差均方误差。

### 论文离线与线上效果

表 7 中作者报告，128K 输入、512 输出时，FreeKV 和 SourceKV 在 A800 上的解码耗时分别为 45.26 和 37.26 毫秒每 token。表 9 的 RULER 分数为 87.70，随机选源为 59.45。论文未报告线上 A/B。

## 本地复现

本地 NumPy 实现算法 1–2 的因果校准、路由回溯及逐步保留和补取 KV。小张量实验核验增量读取与完整重取的一致性，未运行原模型、GPU 内核或长上下文基准。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.sourcekv import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `source_heads` | 3 | 3 | 3 |
| `calibration_worst_mse` | 0.428883 | 0.452456 | 0.392444 |
| `retained_pairs` | 16 | 18 | 3 |
| `fetched_pairs` | 44 | 42 | 57 |
| `max_cold_gather_error` | 0 | 0 | 0 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

GQA 让多个查询头读取同一组键和值。SourceKV 在不同 KV 头之间共享检索位置，每个目标头仍有自己的历史。两者可以叠加，检索头数量无法直接推导持久缓存容量。

## 高成本完整实验

第 5 页为每个模型和预算用 100 个 32K RULER 样本校准，在 A800 80GB 上运行 FlashInfer 和定制 CUDA 内核。六模型、四基准及 128K 延迟评测超出本地 CPU 预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
