# SuffiCE：用延迟后缀兼容性给上下文压缩稠密奖励

[English](README-en.md)

> `review_only`。已完成方法和成本审读；成本过高，不复现（审查 DONE）。没有本地 loss proxy、模型实验、CPU capability 指标或 Evolve operator。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [SuffiCE](https://arxiv.org/abs/2611.41420v1)；[固定 v1 全文](https://arxiv.org/html/2611.41420v1) |
| 公司/作者机构 | Xiangyuan Xue、Shengji Tang、Zidong Wang、Wanli Ouyang：香港中文大学；Yifan Zhou：University of Georgia；Zeyu Lu：上海交通大学；Zhenfei Yin：University of Oxford，按 v1 首页编号 |
| 原始首次公开日期 | **2026-11-30 15:37:05 UTC**，arXiv v1；PDF 首页另印 2026-12-01，不用排版日期替代 arXiv 首发 |
| 原作者开源代码 | 论文声明 [xxyQwQ/SuffiCE](https://github.com/xxyQwQ/SuffiCE)；本轮该 repo/readme/tree 查询均不可用，未核实可访问发布与许可证，不写成已验证开源 |
| 本地 Adapter / 方法键 | `adapter: null`；`suffice`；review-only，无 Evolve 集成 |
| 本地复现代码目录 | 无：本轮不实现训练核或模型替身，仅本页与来源审计 |

## 原始论文总结

### 背景与主要改动

长轨迹终点失败不能区分 summary 丢信息还是后续行动错误。SuffiCE 先生成 summary z，却暂不应用，继续用原始历史 H 采集 L=3 步参考后缀；随后在压缩历史 H' 中只对同样动作做 scoring replay，用相对 token log-likelihood 作为 summary 局部奖励。真实行为仍来自原历史，避免 summary 冷启动时自己生成劣质后缀再自评。它不是额外 judge，也不把后缀作为环境中第二条执行轨迹。

```mermaid
flowchart LR
 H[原始历史H] --> Z[生成summary但延迟应用]
 Z --> S[在H采集三步参考动作]
 S --> A[原历史归一化logprob]
 S --> B[压缩历史Hprime评分同样动作]
 A --> R[兼容性差值与长度奖励]
 B --> R
 R --> G[summary局部优势加outcome优势]
```

<!-- paper-figure:start -->
### 原论文关键图

[![SuffiCE 原始 Figure 1：摘要与行动的不同监督](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41420v1#page=2)

图片来自[原论文](https://arxiv.org/abs/2611.41420v1)，版权归原作者所有；第 2 页完整 Figure 1 和图注原样渲染，已目视核验。[来源与 SHA256](assets/provenance.json)。不表示本地模型已运行。
<!-- paper-figure:end -->

### 核心公式

先在每个动作内按 token 平均，再跨 L 个动作平均，而非把所有动作 token 一起池化：

$$
\ell(\sigma\mid H)=\frac1L\sum_{j=1}^L\frac1{|a_j|}\sum_{u=1}^{|a_j|}\log\pi(a_{j,u}\mid H,a_{<j},a_{j,<u}),\qquad
R_{suffice}=\ell(\sigma\mid H')-\ell(\sigma\mid H).
$$

参考后缀按原策略采样时，期望可与负 KL 联系，但个别 score 可以为正；“正兼容性”不证明 summary 正确，也不证明保留一切信息。若动作长度不同，mean-of-means 与 token pooled mean 可能给不同排序。

$$
R_{budget}=-\mathrm{clip}\!\left(\frac{|z|-512}{1024-512},0,1\right),\qquad
A^{summary}=A^{outcome}+\mathrm{clip}(A^{suffice},-3,3)+A^{budget},\quad A^{action}=A^{outcome}.
$$

兼容性和长度项在同任务组跨轨迹的所有 summaries 上分别归一化，不能每条轨迹各算一套；只有兼容性优势 clip，budget 优势不跟着 clip。未核到作者可执行源的 zero-std 处理，不虚构默认 epsilon。普通动作不得混入 summary 的局部奖励。

### 论文离线与线上效果

固定 v1 比较 Qwen3-4B、Qwen2.5-7B 在多个交互基准的压缩/非压缩与奖励消融，支持研究局部压缩奖励的冷启动价值。本文未把作者结果移作本地收益，也不把 likelihood 兼容性等同任务成功。未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

仅 review-only 文档及 QA/deep，无模型、tokenizer、轨迹、reward scorer 或伪 loss 模块。无法用手工 logprob 数组完成论文 agentic RL 机制，故不提交替代核心的 fixture。没有本地运行命令或正式指标可报告。

### 结果、负控与边界

未运行训练、推理、rollout 或模型探针，未下载模型与数据；无 CUDA 交付、GPU receipt 或 Evolve 晋级。教学数字只解释 mean-of-means、符号与分组，不是实验。

### 同主题比较与边界

[AutoCompact](../../agent-research/2610.02163-autocompact/README.md)用 judge 在原位改 decision、summary 和 next action，再用 SFT/outcome RL 学习。SuffiCE 则延迟应用 summary，自策略后缀的 scoring-only 差值给 summary 局部奖励，不需要该 judge 修正。前者输出修正与后者自策略分布兼容性不是同一种可靠性证据；二者都不能由字符串替换 fixture 证明编码 agent 收益。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。固定 v1 训练设置每实验八张 H100，150 steps、每 step 16 tasks × 8 rollouts，Qwen3-4B/Qwen2.5-7B，另有多基准和消融。是作者配置，不是本地实测小时数；完整训练和长轨迹重评分明显超出单 A100/A30 或 Mac。本轮不试跑证明昂贵、不下载模型数据、不自动重试或进入实现队列。该 review 已终态完成，不是待跑 TODO。

### 原文审读范围

固定 v1 首页机构、延迟应用/后缀兼容性公式、分组优势与 clipping、实验配置、Figure 1；作者 repo 不可用的查询失败保留。正文 HTML 与 PDF SHA、确切 arXiv 首发日期见本批审计，不声称全新增池穷尽。
