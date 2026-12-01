# FADE：分开调度问题难度与正负梯度质量

[English](README-en.md)

> `review_only`；完整实验成本过高，不复现（审查 DONE）。本轮不实施 EMA、优势函数或 LLM 训练，不创建指标和 Evolve 算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Don't Let Gains FADE: Breaking Down Policy Gradient Weights in RL](https://arxiv.org/abs/2607.01490v2)；[固定 v2 全文](https://arxiv.org/html/2607.01490v2) |
| 公司 / 作者机构 | 一作 Juliette Decugis：FAIR at Meta / Inria, ENS；Sean O'Brien 工作在 Meta 完成、现 UCSD；Gabriel Synnaeve、Taco Cohen：FAIR，Francis Bach：Inria/ENS |
| 原始首次公开日期 | 2026-07-01 21:39:19 UTC；v2 更新 2026-11-27 21:53:56 UTC。PDF 自署日期为 12 月 1 日，HTML 为 11 月 27 日；不以排版日期改写 submission history |
| 原作者开源代码 | 固定 v2 仅说明 code 实验使用内部 RL codebase、SWE 使用公开 prime-rl；未找到独立作者 FADE 方法仓库，框架链接不等于方法源码发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`fade`；无 operator |
| 本地复现代码目录 | 未建立；仅本目录文献审查 |

## 原始论文总结

### 背景与主要改动

优势函数往往同时改变学习哪些问题、成功与失败的梯度平衡以及总幅度，因而不能只比较最终分数。本文把二值奖励下的成功/失败梯度质量写为 $m_S=w_Sp$、$m_F=w_F(1-p)$；难度权重控制 pass@k 形状，baseline/sign bias 影响熵和稳定性。FADE 用两个独立在线信号调度这两个轴，而不是预设一个随时间变化的课程。

```mermaid
flowchart LR
 R[逐组二值奖励] --> P[batch成功率EMA]
 E[采样token surprisal] --> H[熵EMA]
 P --> A[难度指数alpha]
 H --> D[失败权重delta]
 A --> W[逐组中心化优势]
 D --> W
```

<!-- paper-figure:start -->
### 原论文关键图

[![FADE Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2607.01490v2#page=2)

固定 v2 第 2 页 Figure 1 原图及完整图注，已目视核对；版权归作者，[来源](assets/provenance.json)。曲线是作者实测，不是本地训练。
图片来自[原论文](https://arxiv.org/abs/2607.01490v2)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

§4 Eq.10、Appendix G Algorithm 2：

$$
\alpha=(1-\hat p)/\hat p,\quad \delta=\operatorname{clip}(1+\hat H-H^*,0.3,1),\quad
A_i=(1-\bar r)^{\alpha-1}\frac{r_i-\bar r}{1\;\text{if }r_i\ge\bar r\text{ else }\delta}.
$$

$\hat p,\hat H$ 是 batch 信号的 EMA，系数 0.02；$\bar r$ 则必须保持为每个 prompt 的 rollout 均值。初始化 $\hat p=0.5$、熵为初始策略值，$H^*$ 约为初始熵的一半。静态 Power 算法中的额外幅度常数不能无声明地填进动态 FADE。全成功组与接近端点的数值处理需要明确实现合同，本轮没有用夹具替原作者作选择。

### 论文离线与线上效果

Figure 1 比较 7B/32B 的 pass@1/10/100；Appendix G 报告 7B 达到峰值 pass@1 的步数从静态 Power 的 50k 提前至 FADE 30k，32B 从 17.5k 到 15k。熵目标升高并非无代价，作者 SVD 分析中更高目标可产生 rank-1 集中。只读取当前 v2 结果，不声称已重建 v1→v2 全部差分或这些机制均始于本次修订。未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

没有训练/采样/EMA 组件、公开能力数据运行或本地分数。固定稿 method review 与完整 reproduction 是不同状态。

### 同主题比较与边界

已实读 [GRPO](../2402.03300-grpo/README.md)。GRPO 用组内标准化控制相对优势；FADE 独立控制问题难度与失败梯度质量，不能把“更重视失败”简化成同一个固定安全 penalty。TAP 依据同组连续奖励的低尾重加权，FADE 则用二值成功率与熵调度，目标和信号不同。

### 完整实验与成本决定

Appendix B/Table 2：Qwen2.5-7B code 用 64 GPU，CWM32B 用 256 GPU，Qwen3.5-35B-A3B SWE 用 32 GB300；另有 CPU 单测集群、25k code 题、4522 SWE 任务、最长 131k context/128 turns 和多优势消融。单 A100/A30 或 Mac 明显不承担，`not_reproduced_high_cost`，审查 DONE、不下载、不探跑、不自动重试；GPU-hours/费用未披露则不编造。

### 来源核对

固定 v2 PDF SHA256：`bb1398344e333c8a8676c90ef934353d68a3c55c8459ea49f7169a18fbf7b455`。精读 §2–4、Appendix B/G、Algorithms 1–2；机构与原始/修订日期分别核对首页和 submission history。
