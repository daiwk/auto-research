# KV²：稀疏重构查询与局部 eviction 分数

[English](README-en.md)

> CPU L1，KV²：稀疏重构查询与局部 eviction 分数 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2610.03198v1) · [PDF v3](https://arxiv.org/pdf/2610.03198v3) |
| 公司或作者机构 | Johannes Wesch, Karlsruhe Institute of Technology；相关机构：Karlsruhe Institute of Technology |
| 原始发布日期 | **2026-10-02 12:11:35 UTC** (arXiv v1)，审查固定 v3 2026-12-03 17:05:18 UTC |
| 原作者代码 | [作者公开代码](https://github.com/JohannesWesch/KVsquared/tree/1d7d5bd724ec7b3babebcbbe4019001e8fdd5935)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `kv2-cache`, CPU L1 |
| 本地复现代码 | `src/auto_research/foundation_models/kv2_reconstruction.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

长缓存压缩中，全部 token 作为重构查询代价很高。KV² 先用 KeyDiff 选出每 chunk 少量 probe，再从完整 cache 的因果前向取分数。

~~~mermaid
flowchart LR
    A["KeyDiff 头/层均值"] --> B["chunk top query"]
    B["chunk top query"] --> C["局部 max 注意力"]
    C["局部 max 注意力"] --> D["全局 head mask"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2610.03198v3#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
p_i=(LH)^{-1}\sum_{l,h}d_{i,l,h},\quad n_q=\max(\lfloor\rho|C_r|\rfloor,1),\quad s_{ilh}=\max_j a_{ji}^{lh}.
$$

§3 真实 probe append 到 prefilled cache 后，局部评分在 chunk 重归一化，grouped heads 取最大；全片段拼接后每层/head 保留规定预算并 pin sink。

### 论文离线与线上效果

原文 RULER 4K、2% budget，Llama/Qwen 的 KV² 53.36/49.05，对比 KeyDiff 23.22/10.37，说明 proxy 只负责选查询。

## 本地复现与边界

### 数据协议与代码映射

本地接受 KeyDiff 和已测局部重构注意力，检查 chunk 选择、max、全局 head mask。真实 causal reconstruction 与 KV 内存测量不在 CPU 诊断中。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.kv2_reconstruction import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `selected_queries` | 2 |
| `kept` | 2 |

ordered_query_selection、max_not_average、sink_and_global_best.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

Llama-3.1-8B、Qwen3-8B 与 Qwen2.5-7B-1M，长上下文完整缓存因果前向及 RULER/NIAH/LongBench 多组设置。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

LoopCache 控制草稿过时 token 与 loop KV 路径；KV² 决定哪些 prefill cache 位置保留。两者作用于不同阶段。 [同主题参照](../2611.24301-loopcache-interface/README.md)。
