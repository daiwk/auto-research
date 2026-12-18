# Shared Memory：有效 world 与协作外部评分

[English](README-en.md)

> CPU L1，Shared Memory：有效 world 与协作外部评分 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.12412v1) · [PDF v2](https://arxiv.org/pdf/2611.12412v2) |
| 公司或作者机构 | Pekka Abrahamsson, Tampere University；相关机构：Tampere University |
| 原始发布日期 | **2026-11-09 13:43:52 UTC** (arXiv v1)，审查固定 v2 2026-11-16 08:28:31 UTC |
| 原作者代码 | [作者公开代码](https://github.com/GPT-Laboratory/emergent-echoes/tree/410cd32d337c453eaf3375f2998f0074fd23abf6)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `shared-memory-world`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/shared_memory_world_metrics.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

四 Agent 共享 store 的实验区分读到其他 Agent 当前写入值的 cross-access 与两名互依 Agent 最终都答对的 joint success。

~~~mermaid
flowchart LR
    A["外部有效性 verdict"] --> B["cross-read 标记"]
    B["cross-read 标记"] --> C["joint 正确"]
    C["joint 正确"] --> D["Wilson 与 attrition 界"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.12412v2#page=4)，版权归原作者所有。Figure 2，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\hat p=\#\{valid\land cross\}/n_{valid},\quad [\#cross_{valid}/n_{launched},(\#cross_{valid}+n_{excluded})/n_{launched}].
$$

原文以有效互依 Agent 为 world 分母，自包含 Agent 无效不必排除；所有 launched 的 cross-access 另报。Wilson interval 与排除上下界可独立计算。

### 论文离线与线上效果

两套实现均报告私有 store 消除 joint success；某模型删去复查 workspace 的一句话时协调由 50/50 到 1/50，不能把 cross-read 直接等同意图。

## 本地复现与边界

### 数据协议与代码映射

本地 external evaluator 只输入两名关键 Agent 的布尔有效性、正确性和既有 cross-read 标记，算有效样本分母/区间；被测 Agent 不接触答案。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.shared_memory_world_metrics import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `valid_worlds` | 2 |
| `joint_success` | 1 |

valid_world_denominator、joint_not_read、all_launched_read_distinct、attrition_bounds.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

三家供应商九模型、两套独立实现；协议报告 6,910 次 Phase A 调用及 3,301 次修订调用，还有锁定重跑。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

MemFolder 研究记忆检索和折叠的证据保真；共享 store 实验研究不同 Agent 可见性改变时的交互结果。二者不能用同一准确率解释。 [同主题参照](../2611.26427-memfolder/README.md)。
