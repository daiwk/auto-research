# Google / Micron：制造根因分析的 Prover–Verifier

[English](README-en.md)

> 资料收录：固定论文中的角色协议、合成实验及成本审查。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.19555v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.19555v1) |
| 公司 / 作者机构 | 一作 Koushik Ghosh 署 Google；机构：Google、Micron Technology |
| 首次公开日期 | **2026-12-12 02:04:45 UTC**，arXiv v1，2026-12-15 公告 |
| 原作者代码 | 截至 2026-12-18 固定论文及有界作者仓库检索未找到公开专用源码。 |
| 本地 adapter / key | `adapter: null`, `fab-prover-verifier`, 仅资料，成本审查 DONE |
| 本地复现代码 | 不适用（仅资料审查；[审计目录](../../research-audits/dec18-latest/README.md)） |

## 原始论文总结

### 背景与主要改动

芯片工艺故障需要把下游测量异常定位到设备和传感器。Prover 先读结构化遥测并生成候选根因，再写代码检查该假设；Verifier 独立读取原始遥测，使用 ANOVA、控制图、相关性和卡方等统计工具处理证据。接受、拒绝和挑战均进入审计轨迹，挑战可回到 Prover 修订。

~~~mermaid
flowchart LR
    A["结构化遥测与上下文"] --> B["Prover 假设及代码检查"]
    B["Prover 假设及代码检查"] --> C["Verifier 独立统计检查"]
    C["Verifier 独立统计检查"] --> D["接受或拒绝并记录"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.19555v1#page=5)，版权归原作者所有。Figure 1，PDF 第 5 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
{\rm TA@1}=\frac{1}{N}\sum_{i=1}^{N}\mathbf1[\hat t_i=t_i],\qquad
{\rm LA@1}=\frac{1}{N}\sum_{i=1}^{N}\mathbf1[\hat s_i=s_i].
$$

§4 用同一冻结 LLM 分别充当角色，Verifier 不是 Lean 等形式证明核。§5.3 将正常 lot 的 None 与故障 lot 的单个或复合工具/传感器标签精确对比；合成生成器提供真值，两个 Agent 完成之后才评分。

### 论文离线与线上效果

固定 PDF §5–6 Table 1：1000 个合成 lot（25,000 wafers，55 个传感器，七道工序），818 个正常、182 个注入故障。Gemini 3.1 Pro 双角色全体工具/传感器准确率 99.2%/98.9%，故障子集 95.6%/94.0%，对应单次推理 94.5%/87.9%。正常子集未误报。证据来自合成工艺数据，未报告真实工厂生产 A/B。

## 本地复现与边界

### 数据协议与代码映射

正式交付原文方法、统计单元、评测分母和来源记录。独立统计工具的存在不足以替代生成假设的 LLM、代码执行和挑战迭代。原作者未给可核验的完整生成器与专用运行源码，保留资料键。

### 结果、负控与边界

本地状态为论文审查 DONE，暂无运行产物。图和表记录原作者合成评估，正常样本的高比例也提示同时阅读故障子集。

### 高成本完整实验

§5.3 同一组千例覆盖 Gemini 3.1 Pro、Gemini 3.5 Flash 和 Gemma 4，含多阶段调用、代码执行、独立复核及单次基线。完整生成器、专有模型的访问与所有调用成本未核实。按单卡或 Mac 预算结案。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

CRITIC 通过外部工具反馈发现生成回答的问题并重写；制造 Prover–Verifier 先建立工具/传感器根因假设，然后用原始遥测独立检查接受条件。前者的改写以答案为单位，后者保留挑战或拒绝的审计证据。 [同主题参照](../2305.11738-critic/README.md).
