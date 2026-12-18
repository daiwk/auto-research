# StageGate-RSI：配对评测的六道晋级门

[English](README-en.md)

> CPU L1，StageGate-RSI：配对评测的六道晋级门 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.06134v1) · [PDF v1](https://arxiv.org/pdf/2612.06134v1) |
| 公司或作者机构 | Jingyang Lu, Google；相关机构：Google |
| 原始发布日期 | **2026-12-03 17:36:07 UTC** (arXiv v1)，审查固定 v1 2026-12-03 17:36:07 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `stagegate-rsi`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/stagegate_rsi.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

前后修订的 recall 与 specificity 会被阈值移动混淆；随机轨迹也会让候选在筛选时看起来进步。StageGate 预注册双向约束和确认重复。

~~~mermaid
flowchart LR
    A["重复父策略"] --> B["独立挖掘/评分"]
    B["独立挖掘/评分"] --> C["G1–G5"]
    C["G1–G5"] --> D["G6 独立确认"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.06134v1#page=10)，版权归原作者所有。Figure 3，PDF 第 10 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
MDE=\frac{1.645+.842}{1.96}W,\quad\Delta_{min}=\max(W/1.96,MDE/2),\quad (b-c)_{crit}=\lceil1.96\sqrt{2N(1-\mu_{Agr})}\rceil.
$$

Algorithm 1 门控失败率、解析率、token 预算、recall 与 specificity 双 floor、效应 floor，然后独立重复的确认均值再过双 floor 和效应。

### 论文离线与线上效果

原文约 65+ 条 campaign / 3.5 亿 tokens，阶段归因报告 specificity +32.36pp 来自固定假设条件。L1 探索改进 specificity 时 recall 与成本恶化，被门拦截。

## 本地复现与边界

### 数据协议与代码映射

CPU 只读外部评估的统计量和预注册阈值，用不同假设样本验证预算、Pareto floor 与确认。没有漏洞识别 Agent、代码执行或金标泄漏。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.stagegate_rsi import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `effect_floor` | 0.0126887755 |
| `critical_net_wins` | 13 |

symmetric_floor、token_gate、confirmation_required、confirmed.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

65+ 次真实评测约 3.5 亿 token，2,888 个内部 issue 派生配对代码快照、修订隔离的 agent 及独立重复。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

ProofEvolve 用证据验证的 DAG 计算搜索前沿增益；StageGate 用重复、有界效应和两类指标监管候选晋级。 [同主题参照](../2608.26334-proofevolve/README.md)。
