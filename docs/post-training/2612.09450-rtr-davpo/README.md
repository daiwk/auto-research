# Recover, Then Reinforce 与 DAVPO 双视野信用

> 本地 CPU L1 计算给定奖励下的双视野信用。完整视频模型的恢复、强化训练与评测成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Recover, Then Reinforce，固定 v1](https://arxiv.org/abs/2612.09450v1) · [全文](https://arxiv.org/html/2612.09450v1) |
| 公司 / 作者机构 | 一作 Chuyang Ke 署名 Decart.ai。固定 v1 合作者另署 Massachusetts Institute of Technology、Ben-Gurion University of the Negev 的 INSIGHT Lab 及 Google DeepMind |
| 首次公开日期 | **2026-12-06 06:39:36 UTC**，arXiv v1。cs.CV 公告是 12 月 8 日 |
| 原作者代码 | 在固定论文和[作者项目页](https://chuyangke.github.io/recover-then-reinforce/)未找到公开的 RTR/DAVPO 实现。项目页提供展示材料 |
| 本地 adapter / key | `adapter: null`，方法键 `rtr-davpo`，CPU L1 |
| 本地复现代码目录 | `src/auto_research/post_training/davpo_credit.py` · `tests/test_davpo_credit.py` |

## 原始论文总结

### 背景与主要改动

RTR 先在未蒸馏的教师上全参微调，将教师更新量作为任务向量迁移到少步学生。第二阶段使用 DAVPO。在同一前缀之后采样一组视频延续，训练窗口内每条延续用独立噪声，窗口后各条延续使用匹配噪声，但历史状态仍可不同。评分读到延续终点，每条训练块同时获得整段表现和从当前块起折扣的两种信用。论文再把信用映射到流匹配训练目标。

```mermaid
flowchart LR
  T[未蒸馏教师微调] --> D[任务向量迁移到学生]
  D --> R[采样组内延续]
  R --> U[逐块奖励与可靠度]
  U --> L[整个延续的长视野回报]
  U --> S[以窗口内当前块为起点的短视野回报]
  L --> A[分别按分量做门控组归一化]
  S --> A
  A --> F[混合后裁剪窗口内优势]
  F --> M[原论文后续流匹配优化]
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 4：训练窗口与两种信用视野](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.09450v1#page=7)

图片来自[原论文](https://arxiv.org/pdf/2612.09450v1#page=7)第 7 页，裁切保留 Figure 4 和完整图注。版权归原作者所有。[来源指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

对 rollout $j$、奖励分量 $k$，从训练窗口起点 $i_0$ 到延续终点 $N$ 计算可靠度加权均值。短视野从窗口内当前块 $i$ 起，对相同延续的后缀按 $\gamma$ 折扣。式（6）与式（7）分别为

$$
R_j^{(k)}=\frac{\sum_{t=i_0}^{N} w_t^{(k)}r_{jt}^{(k)}}{\sum_{t=i_0}^{N} w_t^{(k)}},\qquad
U_{ji}^{(k)}=\frac{\sum_{t=i}^{N}\gamma^{t-i}w_t^{(k)}r_{jt}^{(k)}}{\sum_{t=i}^{N}\gamma^{t-i}w_t^{(k)}}.
$$

式（8）在 rollout 组上用总体标准差 $s(u)$，分别对每个分量、每种视野做噪声门控归一化。式（9）与式（10）最后混合并裁剪：

$$
z_j^{(k)}(u)=\frac{s(u)}{s(u)+\delta_k}\frac{u_j-\mu(u)}{s(u)+\eta},\qquad
A_{ji}=\operatorname{clip}\left(\sum_k \lambda_k [z_j^{(k)}(R)+\omega z_j^{(k)}(U_i)],-A_{\max},A_{\max}\right).
$$

### 论文离线与线上效果

Table 1 的球交互离线实验以 50 个留出视频、每个 10 个种子评估完整生成。基线轨迹误差 0.421，单恢复 0.146，完整 RTR 0.111。Table 2 把共享噪声与独立噪声分列，长视野加短视野的组合并非每次只改变一个训练因子。§5.4 和附录 F 是实时会话的定性演示，未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

`dual_horizon_advantages` 接收调用方已算出的 rollout×块×分量奖励，以及跨 rollout 共享的块×分量可靠度。第一个块就是窗口起点，输入包含窗后到延续终点的数据。返回的优势仅覆盖窗口。实现按式（6）–（10）计算，不依赖模型或奖励抽取器。返回分母为零时显式拒绝该输入，并列回报的门控优势置零。对数权重避免短视野极端折扣下先把所有可靠度舍为零。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.davpo_credit import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

[三种子指标](metrics/component-cpu-seeds42-44.json)使用合成奖励，与直接求和参考对照。覆盖窗后折扣、总体标准差与裁剪、并列和零可靠度边界。没有执行权重迁移、同噪声视频生成、奖励检测器、流匹配损失、LoRA 训练或 Evolve。作者附录 A.2 报告全参恢复及 rank-256 LoRA 强化，球交互配置为 600 步、每组 16 条延续、每窗 8 块，并使用 SAM 3 评估。按单 A100/A30 或 Mac 预算，完整多臂矩阵成本过高，不复现（审查 DONE）。

### 同主题比较与边界

[T2SPO](../2610.00388-t2spo/README.md) 使用离成功终止的预测距离变化构造步骤信用，另有终止和截断规则。DAVPO 使用同组视频延续的显式奖励后缀，分别比较全段回报与折扣回报。两者都为轨迹内位置补充局部信息，但输入信号和跨样本归一化不同。
