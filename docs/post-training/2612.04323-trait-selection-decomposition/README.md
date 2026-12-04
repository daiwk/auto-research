# TSD：奖励差距不能独自解释行为频率变化

[English](README-en.md)

> component_only / l1_mechanism，CPU 数学诊断，不是模型能力复现。完整 RL 矩阵**成本过高，不复现（审查 DONE）**；不接 Evolve、不自动重试。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文 | [arXiv 2612.04323v1](https://arxiv.org/abs/2612.04323v1)；[固定 v1 正文](https://arxiv.org/html/2612.04323v1) |
| 公司 / 作者机构 | 一作 Teun van der Weij；Apollo Research；共同作者机构包括 OpenAI、Anthropic、Redwood Research |
| 首次公开日期 | **2026-12-02 18:48:01 UTC**，arXiv v1；不是页眉 November 或次日公告 |
| 原作者代码 | [ApolloResearch/rl-dynamics](https://github.com/ApolloResearch/rl-dynamics/tree/52f5aaf2b2b4080501f7f15cc1ea65ecb3613dae)，固定 commit 52f5aaf2b2b4080501f7f15cc1ea65ecb3613dae；MIT，第三方部分另有许可 |
| 本地 adapter / key | adapter: null；`trait-selection-decomposition` |
| 本地复现代码目录 | src/auto_research/post_training/trait_selection_decomposition.py；tests/test_dec04_trait_selection_decomposition.py |

## 原始论文总结

### 背景与主要改动

行为的平均奖励更高，不足以预测它在下一步训练后是否更常见。TSD 将独立 readout 分布上的一阶概率变化，分为类间奖励差距乘训练到 readout 的梯度迁移，以及同标签类内部奖励差异带来的剩余项。共享参数和条件混杂都可能进入后者；selection 不是已证明的行为因果效应。

~~~mermaid
flowchart LR
 T[训练完成项及真实 score 梯度] --> C[逐 prompt 分解]
 R[独立 readout 完成项及真实 score 梯度] --> C
 C --> S[类间奖励差距乘梯度迁移 S]
 C --> W[类内奖励中心化 W]
 S --> P[一阶投影 S+W]
 W --> P
~~~

<!-- paper-figure:start -->
### 原论文关键图

![TSD 原论文 Figure 6](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/html/2612.04323v1#S3.F6)的固定 v1 Figure 6，原始 PNG 未重绘，版权归原作者所有，论文 CC BY 4.0。[来源指纹](assets/provenance.json)；完整原图注见 [caption.txt](assets/caption.txt)。图中的示意不是本地测量。
<!-- paper-figure:end -->

### 核心公式

对单训练 prompt、SGD 和固定 reward，令 $\psi_i=\nabla_\theta\log\pi_\theta(y_i)$、$z_i\in\{0,1\}$：

$$
\widehat g_{ro}=\frac{\sum_j(z^{ro}_j-\bar z^{ro})\psi^{ro}_j}{N_{ro}-1},\quad
\widehat g_{tr}=\frac1{N_{tr}}\sum_i(z^{tr}_i-\bar z^{tr})\psi^{tr}_i.
$$
$$
\widehat S=\eta(\bar R_1-\bar R_0)\widehat g_{ro}^{\top}\widehat g_{tr},\quad
\widehat W=\eta\widehat g_{ro}^{\top}\frac1{N_{tr}}\sum_i(R_i-\bar R_{z_i})\psi_i.
$$

Algorithm 1 的 readout 分母是 Nro−1，不是 Nro。训练与 readout 必须独立。有限样本下 S、W 各自可有偏；其和严格等于样本中心化 SGD update 在 readout 梯度估计上的投影，不保证等于有限步真实概率差。空训练标签类按原分支设 S=0，W 使用全训练奖励中心化。多 prompt 必须先各自计算 gap×transfer，再按固定概率求和。

### 论文离线与线上效果

作者研究开源 Olmo-3.1-32B RL、内部约 50B 模型及 Qwen3.5-4B 受控实验。单看 reinforcement gap 可能误判变化方向；S+W 在研究设置中能更好描述变化。公司实验支持环境多样性有利于可迁移策略增长的预测，尚不是通用 scaling law。未报告生产线上 A/B；本地不复算这些模型结果。

## 本地复现

### 数据协议与代码映射

decompose 接收真实 per-completion log-policy 梯度、标签、奖励和独立 readout 梯度；不生成、猜测或用奖励替代梯度。拒绝训练/readout 数组共享存储，但采样独立性仍由调用方保证。仅实现简化 SGD，不冒充 AdamW、GRPO clipping、KL 或异步采样合同。categorical_scores 为极小 categorical policy 计算解析真导数 e_y−p，仅用于机制检查，不是 LLM 梯度导入器。无 checkpoint、trait judge、rollout、gold 访问或模型更新。

~~~bash
PYTHONPATH=src python -c 'from auto_research.post_training.trait_selection_decomposition import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec04_trait_selection_decomposition.py -q
~~~

### 结果、负控与边界

单测验证 categorical score 有限差分、readout 估计枚举无偏性、不同 batch、空类、常数奖励、奖励平移与逐 prompt 乘积；零 gap 仍可有非零 W。[正式三 seed CPU 指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码 0520159e2af04a547fd293ee403cb61e87bcb5a7，检查通过。seed 只改变极小策略独立抽样，不构成完整训练或模型能力比较。CPU-only，无 Evolve 晋级。

### 同主题比较与边界

实读同卡 [Regularized Score Centering](../2611.21791-regularized-score-centering/README.md)。RSC 修正 behavior 下 learner score 均值并约束 reverse KL，是训练梯度估计器；TSD 使用已有 score 梯度解释行为变化压力。奖励减均值既不是 RSC score center，也不能替代 TSD 分解。有限梯度单测不证明推理任务提升。

### 完整实验与成本决定

固定 v1 §§4–6：32B LoRA RL 150 步，每步 4题×16 rollout，增加独立 readout 与 per-sample 梯度；另有 4B、10公司、多 run/环境多样性实验及不可得内部约 50B 模型。生成、反传、梯度存储/重算和多研究臂对单 A100/A30 或 Mac 明显昂贵。此为配置估计，不是本地用时。**成本过高，不复现（审查 DONE）**：不下权重/任务集、不付费、不探跑、不进自动实现/重试队列。

### 来源核对

已读固定 v1 §3、Algorithm 1、§4/§6 配置及作者 README。HTML SHA256：278a60a6a109235947340587ce47c67f37a3eee67d04be97da8b962ead9ba994。大 PDF 单次检索超时，partial 不作完整来源；原图取完整 HTML Figure 6。未声称读完全部 100 页或穷尽发现。
