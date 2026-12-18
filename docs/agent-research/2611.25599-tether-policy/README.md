# Tether：状态敏感的抽象策略语义

[English](README-en.md)

> CPU L1，Tether：状态敏感的抽象策略语义 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.25599v1) · [PDF v1](https://arxiv.org/pdf/2611.25599v1) |
| 公司或作者机构 | Meghana Aparna Sistla, Google DeepMind；相关机构：Google DeepMind, Google, University of Pennsylvania, University of Wisconsin-Madison |
| 原始发布日期 | **2026-11-19 06:46:27 UTC** (arXiv v1)，审查固定 v1 2026-11-19 06:46:27 UTC |
| 原作者代码 | 截至 2026-12-18 的固定文稿及有界公开仓库检索未找到可验证的原作者专用实现。 |
| 本地 adapter / key | `adapter: null`, `tether-policy`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/tether_abstract_policy.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

Agent 跨文件和网络操作有累积信息流，单次允许/拒绝不足以跟踪历史。论文定义格上的 taint、资源标签和策略组合。

~~~mermaid
flowchart LR
    A["抽象动作"] --> B["局部规则与要求"]
    B["局部规则与要求"] --> C["格上转移"]
    C["格上转移"] --> D["新标签状态"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.25599v1#page=6)，版权归原作者所有。Figure 1，PDF 第 6 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\delta_{read}(\mathcal T,\sigma)=(\mathcal T\sqcup\sigma(r),\sigma),\quad\delta_{write}:\sigma'(r)=\sigma(r)\sqcup\mathcal T,\quad \hat\delta_\Pi(S,a)=S\ \text{if denied}.
$$

§3.4 匹配规则 deny 优先；grant 仅放宽没有匹配的默认值，require 对全部结果做与。被拒绝动作保持状态恒等。

### 论文离线与线上效果

§6 在两套 Agent control 基准评估真实轨迹，其中一套 88 Linux 容器，另一套 340+ 任务，并机械验证组合性质。

## 本地复现与边界

### 数据协议与代码映射

CPU 选择一个有限乘积格实现 abstract content 的 read/write/delete/copy 与已有布尔决定组合；不运行 OS action、完整 DSL 或作为部署安全工具。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.tether_abstract_policy import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `output_label_sum` | 3 |

taint_join、attribute_join、deny_preserves_state、local_deny_overrides_grant、requires_nonbypassable、grant_only_fallback.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

完整 Lean 验证 DSL、事务沙箱与语义推断，两个 Agent 基准覆盖 88 个容器及十种环境中 340+ 任务，与模型监控器对比。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Compaction authorization 保护原请求与可信入口计数；Tether 累积标签并在同一状态评价抽象动作。两者处理不同授权信息。 [同主题参照](../2611.32194-compaction-authorization/README.md)。
