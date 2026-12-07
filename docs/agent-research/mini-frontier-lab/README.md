# Mini-Frontier-Lab：前沿差距与自主训练如何分开衡量

[English](README-en.md)

> 本地为 CPU L1 计分组件。输入是已批阅的标量结果，只执行前沿分数、pass@1 和 pass@2 的汇总。完整基准实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [作者技术报告](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf)与[项目页](https://mini-frontier-lab.ai/) |
| 公司/作者机构 | 一作 Jiacheng Zhu（Meta FAIR）。固定报告首页列 Meta FAIR、Meta TBD、Stanford University、UC Berkeley、Princeton University、University of Washington |
| 首次公开日期 | **2026-12-06**，日精度。报告封面只标 2026 年 12 月，PDF 元数据与[作者当日初始提交](https://github.com/facebookresearch/Mini-Frontier-Lab/commit/a42aef10f3a8981293024fc9be0944396f194b92)的报告链接支持日期。精确上线时刻未核，无已核 arXiv ID |
| 原作者开源代码 | [公开 MIT 源码](https://github.com/facebookresearch/Mini-Frontier-Lab/tree/25de3af9be9063bb77c331ea509b99431908ed85) |
| 本地 Adapter / 稳定键 | 无完整 Adapter。稳定键 `mini-frontier-lab`（CPU L1） |
| 本地复现代码目录 | [agent_research/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/agent_research) 中的 `mini_frontier_lab.py` |

## 原始论文总结

### 背景与主要改动

基准给定初始模型或权重、公开训练栈、数据与预算，让 Agent 自主选择研究方法，提交 checkpoint、数据或代码。评分器在隔离环境中用留出指标批阅提交物。五阶段全链路依次传递 checkpoint 和笔记，检验上游训练决策如何影响后续阶段。另一条 meta-task 路径先产出训练框架，再把框架交给四个领域的下游任务。黄金配方用于校准门槛，受测 Agent 从公开任务目标和初始状态出发。[报告 §2–3](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=3)

~~~mermaid
flowchart LR
  S[初始状态和预算] --> A[Agent 生成提交物]
  A --> G[隔离评分器核验和评分]
  G --> F[前沿差距及达标率]
  A --> N[全链路下一阶段]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![Mini-Frontier-Lab 原报告 Figure 1](assets/paper-figure-01.png)](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=1)

图片来自[原论文](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=1)，版权归原作者所有。保留完整图及图注。[文件指纹和裁切](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

对固定任务和硬件，令 $x_0$ 为未改初始配置的基线，$x_F$ 为专家校准的前沿，$x$ 为有效提交的评分。前沿分数为 $\operatorname{clip}((x-x_0)/(x_F-x_0),0,1)$。损失这类越小越好的指标满足 $x_F<x_0$，须按反方向判断达标。无有效提交同时计为零分和未达标。先在同一任务的两次试验内求均值，再对任务等权平均。pass@1 是每任务两次试验的达标比例，pass@2 是该任务至少一次达标的指示量。[报告 §2.1 与项目排行榜说明](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=3)

### 论文离线与线上效果

Table 2 覆盖 8 个 Agent × 29 个任务 × 2 次试验。Fable 5.2 的 pass@1 为 3.4%（2/58），gpt-6-2-astra 的平均 Frontier score 为 0.437；报告最前六个 Agent 的 95% 区间有重叠。全链路以另外的 mini-AA index 评价最终模型。评审的是离线、受控的研究任务，正文未报告线上生产 A/B。[报告 Table 2 与 §3.3](https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf#page=6)

## 本地复现

### 数据协议与代码映射

`GradedTask` 为同任务同硬件的一组基线、前沿及两个计划试验。无有效提交表示为 `None`，仍计入分母。调用方负责提供隔离评分器的结果和对应硬件门槛。`summarize_frontier` 只做数值汇总，采用报告的达到或超过门槛定义。固定作者仓库 README 对其命令行描述另含一个标准差以内的规则，本组件沿用报告规则。基线与前沿相同、缺少一轮或输入非有限数会被拒绝。

### 结果、负控与边界

三个合成任务覆盖高优、低优、准确达标、未达基线、超过前沿和无效提交，预期前沿分数 0.5、pass@1 为 1/3、pass@2 为 2/3。[CPU 42/43/44 指标](metrics/component-cpu-seeds42-44.json)。种子只平移合成输入，不代表独立 Agent 或模型运行。组件无 Agent、评分器、黄金配方、模型训练、mini-AA 指数或 Evolve 集成。

### 同主题比较与边界

[RSI-Dojo](../2611.03698-rsi-dojo/README.md) 用经检验的环境收集与筛选轨迹，再微调学会执行后训练的 Agent。Mini-Frontier-Lab 在固定预算下衡量现有 Agent 的独立任务与跨阶段交接。前者的环境筛选和微调收益、后者的前沿计分与链路结果对应不同实验问题。

### 完整实验与成本决定

单任务需要 8 张 H100 或 H200 和 3–14 小时。五阶段全链路给定 8 张 H200、54 小时，并涉及公开训练栈、多个模型及任务数据。按作者预算，单张 A100/A30 或本地 Mac 不足以执行完整矩阵，**成本过高，不复现（审查 DONE）**。本地评分只用三个合成任务，无模型或任务数据下载、GPU 和 API 调用。[官方预算](https://mini-frontier-lab.ai/)
