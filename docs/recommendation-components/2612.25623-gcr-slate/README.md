# GCR：前缀条件化的请求级重排

[English](README-en.md)

> CPU L1，GCR：前缀条件化的请求级重排 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.25623v1) · [PDF v1](https://arxiv.org/pdf/2612.25623v1) |
| 公司或作者机构 | Lawrence Liu, Meta AI；相关机构：Meta AI |
| 原始发布日期 | **2026-12-15 23:31:12 UTC** (arXiv v1)，审查固定 v1 2026-12-15 23:31:12 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `gcr-slate`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/gcr_slate_policy.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

逐项 ranker 固定评分难以表达同列表的内容互补或冗余。GCR 在固定候选池内每选一项重新预测剩余项的多目标收益。

~~~mermaid
flowchart LR
    A["候选固定"] --> B["前缀条件分数"]
    B["前缀条件分数"] --> C["业务与可行性约束"]
    C["业务与可行性约束"] --> D["逐项选择"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.25623v1#page=5)，版权归原作者所有。Figure 2，PDF 第 5 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
PL_s(c)=P(\hat{\mathbf y}_s(c),c,O_{<s}),\quad c_s=\arg\max_{c\in C\setminus O_{<s}}PL_s(c).
$$

§3.3 组装每步的 value model 与业务约束，不可行项为负无穷。作者生产实现把策略放入 GPU 图；本地只验证外部给定的前缀条件分数下的选择规则。

### 论文离线与线上效果

§5.2.2 同候选集对比 generator–evaluator，watch time +0.60%、views +0.23%、reshares +2.84%、follows +4.85%；文章未披露流量比例。

## 本地复现与边界

### 数据协议与代码映射

CPU 函数接收固定候选集与 prefix→分数回调，检查动态顺序、去重、硬约束和无可行项时停止；不声称重现学习式 predictor 或 compiled serving。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.gcr_slate_policy import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `selected_count` | 3 |
| `contextual_second` | 2 |

prefix_reorders、no_repeat、hard_constraint、infeasible_tail_stops.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

学习式上下文预测器、GPU 内政策图、私有列表日志、完整短视频重排 A/B 以及编译吞吐评测。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Shopee ODT 为逐项重排保留 KV 与业务 mask；GCR 明确预测随已选列表改变，并将策略层置于同一个服务图。 [同主题参照](../2612.04447-shopee-odt/README.md)。
