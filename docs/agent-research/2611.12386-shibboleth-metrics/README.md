# Shibboleth：外部遥测的被动区分性评估

[English](README-en.md)

> CPU L1，Shibboleth：外部遥测的被动区分性评估 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.12386v1) · [PDF v2](https://arxiv.org/pdf/2611.12386v2) |
| 公司或作者机构 | Dario Pasquini, Cracken Reworr / MATS；相关机构：Cracken Reworr, MATS, George Mason University, IEEE, ZDC Observatory |
| 原始发布日期 | **2026-11-09 13:27:13 UTC** (arXiv v1)，审查固定 v2 2026-11-18 19:35:33 UTC |
| 原作者代码 | 固定论文链接[作者仓库](https://github.com/SayShibboleth/Shibboleth)；当前公开源码未能核取。 |
| 本地 adapter / key | `adapter: null`, `shibboleth-metrics`, CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/shibboleth_passive_metrics.py` · `tests/test_dec18_review_components.py` |

## 原始论文总结

### 背景与主要改动

模型和运行 harness 会影响外部已观测行动。论文用不同配置的观测分布差异刻画 gate 的区分性，并独立评估分类准确率。

~~~mermaid
flowchart LR
    A["既有分组观测"] --> B["经验分布 TV"]
    B["经验分布 TV"] --> C["冻结分类列表"]
    C["冻结分类列表"] --> D["top-k 评分"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 9](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.12386v2#page=13)，版权归原作者所有。Figure 9，PDF 第 13 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\delta(g)=\mathbb E_{c\ne c'}\big[\tfrac12\sum_x|P_c(x)-P_{c'}(x)|\big],\quad A_k=n^{-1}\sum_i\mathbf1[y_i\in\hat Y_i^{(k)}].
$$

§IV 用配置对的 total variation 作为理论区分性；§VII-B 训练与测试分离，缺文本观测按失败计。实际外部标签仅在 evaluator 使用。

### 论文离线与线上效果

Table IV 说明 same-distribution、留一 task 与留一 harness 是不同设置，报告 top-1/top-3；作者另检查声明名称的可靠性。

## 本地复现与边界

### 数据协议与代码映射

本地只计算匿名分组类别分布 TV 与外部固定预测榜单准确率；不生成 gate、诱骗配置、攻击流程或模型识别采集器。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.shibboleth_passive_metrics import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `separation` | 0.5 |
| `top2_accuracy` | 0.666666667 |

identical_zero、disjoint_one、empirical_tv、missing_is_error、top_one.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

完整实验含多模型/harness/task 的受控实时环境与多轮 Agent/API 调用；本地范围是既有观测的被动评分。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

CrossIRT 用已有 benchmark 分列结果研究模型结果信号的可迁移性；Shibboleth 的被动评分对象是外部匿名配置观测。 [同主题参照](../2612.04148-crossirt/README.md)。
