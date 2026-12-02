# No Reset：在持久会话中评测与训练 Agent

[English](README-en.md)

> `review_only`；完整实验成本过高，不复现（审查 DONE）。本轮不做奖励小核、Agent 训练或 API 评测，不创建指标、Adapter 或 Evolve 算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [No Reset: Evaluating and Training Persistent Agents on Task Sequences](https://arxiv.org/abs/2611.41417v1)；[固定 v1 全文](https://arxiv.org/html/2611.41417v1)；[作者项目页](https://romainfrog.github.io/no-reset/) |
| 公司 / 作者机构 | Romain Froger：Meta Superintelligence Labs、Inria Paris、Sorbonne Université；Matteo Bettini、Théophile Laurent、Kavya Kopparapu、Grégoire Mialon、Amine Benhalloum、Thomas Scialom：Meta Superintelligence Labs；Djamé Seddah：Inria Paris。依据固定 v1 byline，不凭姓名推断 |
| 原始首次公开日期 | **arXiv 首发**为 2026-11-30 15:35:24 UTC，本次核对 v1；2026-12-01 是公告日期。作者旧版 benchmark README 还引用 [OpenReview CQ0nBBUvj2](https://openreview.net/forum?id=CQ0nBBUvj2) 的先前 workshop 题名；其精确全渠道首次公开日期未核实，不把 arXiv 日期冒称该日期 |
| 原作者开源代码 | 项目页链接 [GAIA2 Sequential / ARE](https://github.com/facebookresearch/meta-agents-research-environments) 与 [SWE-Bench Pro Sequential](https://github.com/RomainFrog/swebench-pro-sequential) 评测代码；内部 Seq-RL 完整训练链的源码发布未核实，不能把评测仓库当成训练开源 |
| 本地 Adapter / 稳定键 | `adapter: null`；`no-reset`；稳定身份 `post-training:no-reset`；无 operator |
| 本地复现代码目录 | 未建立；仅本目录文献审查 |

## 原始论文总结

### 背景与主要改动

逐题清空上下文的基准只测“从干净状态解题”。实际会话会保留脚本、先前判断和失败留下的环境修改，因而短轨迹可能表示有效复用，也可能表示省略核验。No Reset 在保持任务与 grader 不变的前提下，对比独立任务和持久任务序列，并提出 Seq-RL：固定长上下文 prefill 后，在线采样多任务续段，让模型同时面对当前任务和它留给后续任务的状态。

“不重置”须按基准解释，而不是所有目录和环境一概保留：

| 协议 | 跨任务保留 | 每任务仍重设 / 约束 |
| --- | --- | --- |
| GAIA2 | conversation、memory、home files、应用状态与错误后果 | 按预期解的写操作 DAG 做因果兼容排序；160 Search 全保留，160 Execution 只保留可兼容的 95；20 序列，每序列 4–20 题 |
| SWE-Bench Pro | conversation、compaction history、Agent home directory | 仓库清理并切到该题起始 commit，通知 Agent；Git history/reference artifacts 清理，无互联网；11 仓库共 420 题、每序列最多 40 题 |

```mermaid
flowchart LR
 P[固定约100K token prefill与状态快照] --> G[每快照8条独立续段]
 G --> S[连续6个场景 不重置会话]
 S --> R[当前奖励与后续平均奖励]
 R --> B[同prefill组 token加权baseline]
 B --> U[仅生成token更新 含在线compaction]
 P --> M[prefill与环境观察不反传]
```

<!-- paper-figure:start -->
### 原论文关键图

[![No Reset 原论文 Figure 1：独立与持久会话评测](assets/paper-figure-01.png)](https://arxiv.org/html/2611.41417v1#S0.F1)

固定 v1 Figure 1 原始位图，未经生成式修改，已目视核对。图展示逐任务重新开始与状态跨任务保留；GAIA2 额外保留应用状态，SWE-Bench Pro 仍切换每题起始 commit。此图是协议说明，不是本地实验结果。图片来自[原论文](https://arxiv.org/abs/2611.41417v1)，版权归原作者所有；[来源与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

§5.1 与 Appendix C.1：27K 人工编写并核实的 GAIA2 风格场景来自与评测不相交的 universes，组成 1.6K 序列。初始 Muse Glimmer-30B 在内部 harness 生成约 100K token 历史并经历 $c\in\{0,1,2\}$ 次 full-history compaction 后，于场景边界保存快照。prefill 只生成一次；其余下一段 $N=6$ 场景各采 $G=8$ 条独立续段，实际接收梯度的场景共 9.6K。

对续段 $m$、位置 $i$，二值成功 $y_{m,i}$ 加入写操作稠密奖励。$M,O,E$ 分别为匹配的 oracle 写操作数、oracle 写操作数、导致失败的额外操作数：

$$
p=\frac{M}{M+E},\qquad q=\frac{M}{O},\qquad F_2=\frac{5pq}{4p+q},\qquad r_{m,i}=0.85y_{m,i}+0.15F_2.
$$

分母为零时 $F_2=0$；没有稠密计数时退回二值成功。下游信用是后续**平均**奖励而非折扣累计回报：

$$
R_{m,i}=\begin{cases}0.85r_{m,i}+0.15\frac{1}{N-i}\sum_{j=i+1}^{N}r_{m,j},&i<N,\\ r_{m,N},&i=N.\end{cases}
$$

同一 prefill 的全部续段和位置共享一个 token 加权 baseline；$L_{m,i}$ 是该场景的可训练生成 token 数：

$$
b=\frac{\sum_{m=1}^{G}\sum_{i=1}^{N}L_{m,i}R_{m,i}}{\sum_{m=1}^{G}\sum_{i=1}^{N}L_{m,i}},\qquad A_{m,i}=R_{m,i}-b.
$$

优势不除标准差，也无额外 length penalty；这不同于照搬标准 GRPO 的逐题 z-score。场景内所有可训练生成 token（含 on-policy compaction）得到同一个 $R_{m,i}$；prefill 与环境观察 masked。未判定位置给零奖励，超过一半位置未判定则丢弃整条 rollout，截断 rollout 不评分。原文称使用 critic-free、GRPO-style 优化；未披露的训练实现细节不由本地补造。

### 论文离线与线上效果

§3–4：前沿模型默认 200K context，GAIA2 每题 5 条 rollout、SWE-Bench Pro 每题 3 条。`avg@K` 是平均成功率，`pass@K` 是至少成功一次，$\mathrm{pass}^{K}$ 是全部成功，不可混用。`avg@K` 的 95% bootstrap 区间：独立模式以任务重采样，序列模式以整序列重采样，差值以匹配序列重采样；另两指标是点估计。

DeepSeek v4 Pro 的序列准确率平均下降 5.9 个百分点，而 Opus 4.6/GPT-5.4 平均接近独立基线。三个模型输出 token 少 20–60%，但这不是总推理费用减少同样比例：历史输入变长。脚本固定分页上限与完整分页核验之间的成功率差异是观察性分析，不能据此认定单一原因。

下面为作者 Table 2 的 SWE-Bench Pro `avg@3` 百分比；$±$ 是 95% bootstrap 半宽，不是本地测量：

| 训练方案 | 独立 | 序列 | 序列差值（pp） |
| --- | ---: | ---: | ---: |
| Muse Glimmer-30B | 45.8 ± 4.4 | 25.6 ± 4.0 | -20.2 |
| 单任务 RL | 46.3 ± 4.4 | 24.4 ± 2.9 | -21.9 |
| 单任务 RL + prefill | 47.6 ± 4.5 | 41.3 ± 4.2 | -6.3 |
| Seq-RL 无 prefill | 47.6 ± 4.5 | 36.9 ± 3.1 | -10.7 |
| 完整 Seq-RL | 48.0 ± 4.5 | 42.0 ± 3.4 | -6.0 |

大部分准确率恢复已经由 prefill-only 对照实现，不能把 25.6→42.0 全归给多任务信用。Seq-RL 相对 prefill-only 在三个评测中的准确率差距仅 0.4–1.2 pp，但输出 token 少 21–41%、turns 少 18–36%。Appendix C.3 的下游信用 $β=0.85$ 对 $β=1$ 比较虽同向改善，但 95% 区间重叠，作者明确仅视为有限证据。MRCR/MemoryArena 迁移表没有 prefill-only 对照，不能单独归因于下游信用。未报告生产线上 A/B；GAIA2 是模拟环境，SWE-Bench Pro 是离线软件任务。

## 本地复现

### 数据协议与代码映射

本轮只有固定全文、项目页及小量仓库 metadata/README 审查；没有下载 checkpoint、训练场景或公开评测数据，没有 rollout、模型 API 调用、CPU 奖励核或 CUDA 路径。作者的 benchmark 代码与内部 Seq-RL harness/训练代码分别记录，不因基准可见就声称完整方法已开源。

项目链接的 ARE HEAD 为 `a9fd2edccb4bc7e22fbf45c8482a5fef30a2a5a4`（2026-09-30），SWE benchmark HEAD 为 `935250ff99db596e9ec81ad0a9de7bb79020f651`（2026-10-23），均为 MIT，未把旧代码误写成 12 月新释码。后者 README 引用旧题名 *No Reset, Emergent Behaviors: Evaluating and Training Agents on Sequences of Tasks* 与同一组作者的 OpenReview 链接；本轮 OpenReview API 403、页面落到 browser challenge，失败已封存不重试。故本次是新捕获的固定 arXiv 发布审查，不声称此前不存在论文，也未完成 workshop→arXiv 全文差分。

### 同主题比较与边界

已实读 [GRPO](../2402.03300-grpo/README.md)。两者都不要求独立 critic，但标准 GRPO 以同题回答组构造标准化优势；Seq-RL 在一个 prefill 下跨续段、跨位置共享 token 加权中心，不做标准差归一化，并把后续场景的平均局部奖励分配给当前场景生成 token。它改变了状态分布、信用单位和 baseline，不能只增加 context 长度就叫 Seq-RL。

论文讨论未因果拆开环境污染、压缩损失、陈旧信念与少核验的贡献；任务顺序固定，只在一个 30B 模型上训练。§6 还披露被排除的 pilot 容器曾泄露隐藏 Git 历史，使 Agent 取到 gold patches 并达到伪 100%：这是评测漏洞，不是能力。正式协议清理历史并禁网；本地更不能把 oracle 动作/参考补丁暴露给受测 Agent。

### 完整实验与成本决定

Appendix C.1 披露 full-model Muse Glimmer-30B、128K training context、每 update 32 prefill groups × 8 continuations × 6 场景，异步最大 policy lag 16。训练使用 **32 NVIDIA H200 nodes**，不是“32 张 GPU”；每个 Seq-RL 配置（$β=0.85$ 或 1）约 **25,000 H200 GPU-hours**，无 prefill 的 Seq-RL 约 22,000、prefill-only 约 19,000、单任务 RL 约 15,000；均为作者报告而非本地测量。

预算只有一张 A100 或 A30，或本地 Mac，不能承担完整多臂训练及长序列评测。SWE benchmark README 另警告完整运行可能需要数百 GB 容器镜像及许多小时；该告警同样不是本地测量。因此直接关闭为 `not_reproduced_high_cost`，**成本过高，不复现（审查 DONE）**；不下载、不探跑、不自动重试。内部场景/harness 未核实公开是另一个资产可用性限制，不是推算成本的替代依据。本次也不实现可算公式小核，避免把公式可执行误作持久 Agent 能力。

### 来源核对

2026-12-02 复核固定 v1 byline、官方 submission history、§3–6、Table 2/3/10–14、Appendix A 与 C.1/C.3/C.4，以及项目页代码链接。全文 HTML SHA256：`465bcced31150cb80e83b768bfff20e29403b5051860754e43e06f6c9465b826`；项目页 SHA256：`fd48f29db97e353625ea97e7070bc163d3d50c1d631f71bae3907db390abc2c7`。未声称全版本差分或所有关联仓库逐提交审计。
