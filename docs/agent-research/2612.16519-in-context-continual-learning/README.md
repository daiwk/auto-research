# 上下文持续学习：拆解环境变化后的遗憾

[English](README-en.md)

> CPU L1 离线诊断组件。实现被动环境配对轨迹的伪遗憾分解，以及外生石头剪刀布的分段贝叶斯收益。完整多模型实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Dissecting In-Context Continual Learning Under Passive and Active Non-Stationarity，固定 v1](https://arxiv.org/abs/2612.16519v1) · [全文](https://arxiv.org/html/2612.16519v1) · [PDF](https://arxiv.org/pdf/2612.16519v1) |
| 公司 / 机构 | 一作 Jiuqi Wang 署名 Google DeepMind 和 University of Virginia，工作完成于 Google DeepMind 实习期间。其余五位作者均署名 Google DeepMind。 |
| 首次公开日期 | **2026-12-10 10:43:08 UTC**，arXiv v1；封面与 arXiv 公告日期为 12 月 11 日 |
| 原作者代码 | 在固定 v1、论文题名与作者的定向检索中未找到公开作者实现 |
| 本地 adapter / key | `adapter: null`，方法键 `in-context-continual-learning`，完整标识 `agent-research:in-context-continual-learning` |
| 本地复现代码目录 | `src/auto_research/agent_research/in_context_continual_learning.py` 和 `tests/test_dec11_in_context_continual_learning.py` |

## 原始论文总结

### 背景与主要改动

环境变化后，模型可能错过切换、继续依赖旧段信息，或在新段内学得太慢。论文在外生 bandit 和外生石头剪刀布中，用同局配对条件拆分这三种误差来源。自报条件 $S$ 回放模型自己的变化报告。提示条件 $O$ 保留完整历史，只更正回放中的变化字段，真实切换最早影响下一轮。清空条件 $F$ 保留同样的系统提示，只用 $O$ 的切换轮回合开启新段。分段贝叶斯参考 $B^*$ 在 $F$ 的信息边界下行动。论文另测对手会因出拳而改变的内生环境。

```mermaid
flowchart LR
  S[自报 S] -->|更正回放提示| O[提示 O]
  O -->|移除切换前历史| F[清空 F]
  F -->|换用分段贝叶斯决策| B[参考 B*]
  M[同一外生收益表] --> R[比较四条动作轨迹]
  S --> R
  O --> R
  F --> R
  B --> R
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 2，配对反事实条件与伪遗憾分解](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.16519v1#page=4)

图片来自[原论文](https://arxiv.org/pdf/2612.16519v1#page=4)第 4 页的 Figure 2，含完整图注，版权归原作者所有。论文为 CC BY 4.0。[提取记录](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

§3.1 式 (3) 用每轮的真实期望收益表消除已采样奖励的直接噪声。协议 $q$ 在第 $t$ 轮选择 $a_t^q$ 时，累积伪遗憾为 $R_q=\sum_t[\max_a\mu_t(a)-\mu_t(a_t^q)]$。相邻协议相减得到：

$$
R_S-R_{B^*}=(R_S-R_O)+(R_O-R_F)+(R_F-R_{B^*}).
$$

三项依次对应变化检测与反应、旧历史的影响、以及分段学习差距。保留各项符号。在合成轨迹中，$R_O-R_F<0$ 表示该轨迹上保留历史的协议遗憾更小。式中逐轮最大收益以真实分布为准，$B^*$ 则按已有观测及迟一轮的真实提示行动。

附录 B 式 (4) 将对手概率设为以 0.1 递增、和为 1 的三元组，最大与次大出拳期望收益之差至少为 0.2，得到 27 个等权先验配置。对当前段已观测的石头、布、剪刀计数 $n$，后验权重正比于 $\exp(\sum_k n_k\log y_k)$。将后验平均对手概率乘以石头剪刀布收益矩阵，得到三个动作的期望收益。完全反馈让下一条对手观测独立于本方出拳，因此该参考可按一步期望收益决策。 [固定 v1 §3 与附录 B、D](https://arxiv.org/html/2612.16519v1#S3)

### 论文离线与线上效果

固定 v1 §3.2 的 bandit 报告中，最强无提示经典基线 BOCPD–Gittins 的 Bayes 遗憾差为 13.6，GPT‑6 Astra 为 15.3，两者统计上相当。作者在所测前沿模型中报告旧历史干扰，且观察到被动任务的优势未稳定延续到内生任务。实验为受控模拟环境中的模型评测，未报告线上生产 A/B。 [固定 v1 §3–§4](https://arxiv.org/html/2612.16519v1#S3)

## 本地复现

### 数据协议与代码映射

`counterfactual_regret` 接收同一局的逐轮期望收益矩阵和 $S/O/F/B^*$ 四条已对齐的动作索引，只计算式 (3)。`exogenous_rps_profiles` 枚举精确先验，以整数十分位筛选边界配置。`exogenous_rps_bayes_scores` 接收已观测的当前段石头、布、剪刀计数，使用减最大值的对数归一化计算收益。调用方负责切换提示的时间边界，只传入决策前可见的观测。诊断用合成输入，执行过程无模型、对局生成、提示注入或外部调用。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.in_context_continual_learning import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec11_in_context_continual_learning.py -q
```

### 结果、负控与边界

20 项专项测试覆盖先验支持、0.2 精确边界、直接似然对照、大计数下的下溢控制、负项保留和接口校验。[三种子 CPU 机制指标](metrics/component-cpu-seeds42-44.json)使用合成配对记录，种子仅改变记录排列。诊断得到零分解误差，并保留合成的负旧历史项。组件的验证结论限于算术与输入协议，未测模型能力、参数选择、CUDA 性能或 Evolve。

### 同主题比较与边界

[HarnessBandit](../2609.13739-harness-bandit/README.md)在训练阶段依据代理可学性、可迁移性和探索信号选择 harness 预算。本论文固定对局条件，通过提示与历史干预解释模型的适应误差。选择下一笔训练预算所需的信号与诊断当前遗憾所需的配对轨迹属于不同数据协议。

### 完整实验与成本决定

固定 v1 使用 Vertex AI 与各提供商 API，评估 20 个模型。被动环境使用 100 局 bandit 和 50 局外生石头剪刀布，每局 15 段，平均分别为 505、516 轮，并有三种模型历史条件。内生环境的批次消融以 10 局、每局 500 轮为单位，同样需要多个模型端点。论文未提供可以由单张 A100/A30 或 Mac 替代的同版本闭源模型，也未披露完整调用成本。**成本过高，不复现（审查 DONE）**。本地没有下载权重或游戏数据，也没有调用 API。 [固定 v1 §2 与附录 A、F](https://arxiv.org/html/2612.16519v1#A1)
