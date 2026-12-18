# DRIC-Agent：固定评测条件下的数据修复

[English](README-en.md)

> CPU L1，DRIC-Agent：固定评测条件下的数据修复 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2610.08106v1) · [PDF v3](https://arxiv.org/pdf/2610.08106v3) |
| 公司或作者机构 | Langxi Huang, City University of Hong Kong；相关机构：City University of Hong Kong, Tongji University, Hong Kong University of Science and Technology |
| 原始发布日期 | **2026-10-06 10:31:28 UTC** (arXiv v1)，审查固定 v3 2026-12-03 09:10:05 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `dric-control`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/dric_repair_control.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

自动构造视觉 benchmark 时，反复修复数据/图表/问题可能悄悄改变原始评测要求。DRIC 把 assessment version 和 adopted artifact 分开。

~~~mermaid
flowchart LR
    A["当前 version 与失败集"] --> B["同条件完整重测"]
    B["同条件完整重测"] --> C["严格子集判定"]
    C["严格子集判定"] --> D["采纳或保留"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2610.08106v3#page=3)，版权归原作者所有。Figure 1，PDF 第 3 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
F_\nu(D)=\{r:V_r^\nu(D)=0\},\quad D_{t+1}=D'_t\ \text{iff }F_\nu(D'_t)\subsetneq F_\nu(D_t).
$$

§3.2 Eq.4 在数据结构合法、评价完整、旧失败重测条件下，要求至少修复一项且无新增失败。授权改变评测条件后必须重新建立基线。

### 论文离线与线上效果

§4 生成 290 项诊断样本，按错误分类报告多个模态模型表现和人工诊断复核；修复控制不能单独证明诊断真实性。

## 本地复现与边界

### 数据协议与代码映射

本地只执行外部已评估的同版本失败集合的采纳合同及版本变化判定；不生成数据、检查 gold QA 或替代语义评审。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.dric_repair_control import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `initial_failures` | 2 |
| `accepted_failures` | 1 |

strict_improvement、no_new_failure、complete_recheck、version_not_progress.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

290 个生成诊断样本，10 个闭源与 5 个开源模型评估、多轮视觉/数据合成及人工诊断复核。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Scientific Dataset Curation 保存来源字段 provenance 与 schema；DRIC 额外约束反复修复时 assessment version 和失败集的变更。 [同主题参照](../google-deepmind-20261201-scientific-dataset-curation/README.md)。
