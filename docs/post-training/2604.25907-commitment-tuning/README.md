# Commitment tuning：用逐样本梯度放大连接强化学习和最大似然

[English](README-en.md)

> CPU L1 机制诊断。实现固定 v3 的损失及 GARL 单样本梯度估计。完整训练矩阵成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [How Fast Should a Model Commit to Supervision? Training Reasoning Models on the JQ Loss Continuum（固定 v3）](https://arxiv.org/html/2604.25907v3) · [arXiv 版本记录](https://arxiv.org/abs/2604.25907) · [固定 PDF](https://arxiv.org/pdf/2604.25907v3) |
| 公司 / 作者机构 | Chu-Cheng Lin、Eugene Ie，固定 v3 署名均为 Google |
| 首次公开日期 | **2026-04-28 17:52:38 UTC**，arXiv v1。v3 提交于 2026-10-30 03:56:49 UTC，PDF 封面写作 11 月 2 日。[Google Research 12 月 4 日介绍](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/)带出本次历史补录。 |
| 原作者代码 | 在固定论文、官方介绍和针对题名与作者的仓库检索中未找到公开的作者实现仓库。论文附录 E.4 提供算法伪代码。 |
| 本地 adapter / key | `adapter: null`，方法键 `commitment-tuning`，完整标识 `post-training:commitment-tuning` |
| 本地复现代码目录 | `src/auto_research/post_training/commitment_tuning.py` 和 `tests/test_dec07_commitment_tuning.py` |

## 原始论文总结

### 背景与主要改动

模型先采样潜在推理轨迹，再生成答案。当正确答案的边缘概率很小时，以精确匹配为奖励的强化学习容易冷启动停滞。论文用参数 $q$ 改变每个训练样本上的梯度大小。$q$ 越大，模型当前越难答对的样本越能推动更新，错误训练标签也会更快被拟合。GARL 从当前模型采样推理轨迹，固定轨迹后计算规范答案的 teacher-forced 概率。PAFT 则在这些轨迹上进行后验重要性重采样，使用衰减后的联合对数概率梯度。

~~~mermaid
flowchart LR
  A[输入问题与标准答案] --> B[从当前模型采样推理轨迹]
  B --> C[对每条轨迹计算标准答案的条件概率]
  C --> D[应用逐样本缩放与去一基线]
  D --> E[合并轨迹与答案的梯度项]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v3 Figure 1，正确答案概率与逐样本梯度放大倍数](assets/paper-figure-01.png)](https://arxiv.org/pdf/2604.25907v3#page=2)

图片来自[原论文](https://arxiv.org/pdf/2604.25907v3#page=2)，直接渲染固定 v3 PDF 第 2 页，完整保留 Figure 1 和原图注，未做科学内容改动，版权归原作者所有。论文为 CC BY 4.0。[来源指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

令 $P_\theta$ 为给定题目时，对潜在推理轨迹边缘化后的规范答案概率。式 (1) 写为

$$
\ell_q(P_\theta)=\begin{cases}
\dfrac{1-P_\theta^{1-q}}{1-q} & 0\le q < 1,\\
-\log P_\theta & q=1.
\end{cases}
$$

$q=0$ 对应最小化 $1-P_\theta$，$q=1$ 对应最小化负边缘对数似然。相对 $q=0$，同一训练样本的精确梯度乘以 $P_\theta^{-q}$。这会改变不同样本之间的梯度权重。以有标注轨迹做 SFT 时优化的是该边缘似然的证据下界。

在 GARL Algorithm 1 中，$w_m$ 是第 $m$ 条采样轨迹下的规范答案条件概率。$\bar w$ 与 $\bar w_{\neg m}$ 分别为全样本均值与去掉第 $m$ 条后的均值。记 $s_m$ 为轨迹 log-prob 的 score，$a_m$ 为固定轨迹后答案 log-prob 的 score，则式 (19) 加上算法的 $M^{-q}$ 归一化得到

$$
\hat g=-\frac{1}{M^{q+1}}\sum_{m=1}^{M}
\left[\left(\frac{w_m}{\bar w^q}-\bar w_{\neg m}^{1-q}\right)s_m
+\frac{w_m}{\bar w^q}a_m\right].
$$

去一基线只作用于轨迹 score。$q=0$ 时退化为论文所述的 Rao–Blackwellized RLOO，答案条件概率依然可微。有限样本下以 $\bar w$ 代替 $P_\theta$ 会引入偏差，论文区分了这种误差和基线减少的方差。

### 论文离线与线上效果

固定 v3 §5 的冷启动实验覆盖 FinQA、HotPotQA、MuSiQue 与 Qwen 3 0.6B、8B、Gemma 4 E4B。作者在所测试的参数网格上观察到 Qwen 3 0.6B 的三个数据集要到 $q=0.75$ 才脱离停滞，8B 要到 $q=0.85$，Gemma 4 E4B 的阈值随任务变化。Table 2 在 Qwen 3 0.6B 的 FinQA 训练标签中置换 20% 后，$q=1$ 的 p@1 下降 6.3 个百分点，$q=0.75$ 下降 0.9 个百分点。除 $q=0.75$ 的干净对照为三种子均值，其余噪声对照为单种子。论文按 validation m@16 选择 checkpoint 并报告 test；这些是受控离线结果，正文无生产 A/B。

## 本地复现

### 数据协议与代码映射

`commitment_loss` 接收已经边缘化的有限非正 `log_success`，用 `expm1` 计算损失。`garl_gradient` 接收同一题目下至少两条采样轨迹的规范答案 log-likelihood，以及对齐的两组真实 score 数组。路径项采用 log 空间权重，去一基线由前缀和后缀 log-sum-exp 合成，避免从总和减去主导权重时丢失稀有轨迹。组件不生成推理轨迹或答案，不执行 PAFT 或优化器更新。诊断的 score 来自三路 categorical 策略与条件 Bernoulli 答案模型的解析导数，使用合成训练监督。没有模型、外部数据、模型 API 或评测答案访问。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.commitment_tuning import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec07_commitment_tuning.py -q
```

### 结果、负控与边界

18 项专项测试覆盖两端损失、$q$ 趋近 1、原式对照、错删任一 score 项的负控、等权时仅轨迹项抵消、线性概率下溢、单个主导权重下保留去一基线，以及无效输入和 CPU 合同。[三种子 CPU 机制指标](metrics/component-cpu-seeds42-44.json)绑定本地诊断源。种子只改变小型策略的抽样，不用来选 $q$ 或比较训练能力。组件无 CUDA 路径或 Evolve 晋级。

### 同主题比较与边界

[同卡 RLOO](../2402.14740-rloo/README.md)对完整回答采样，从当前回答的 KL 整形奖励中减去其他回答的均值，所得优势乘以回答的 score。GARL 对推理轨迹定义去一基线，并从规范答案的条件概率得到额外的可微项。GARL 的 $q=0$ 退到有答案条件概率项的 RB-RLOO；把经典 RLOO 的标量奖励改名，无法得到这个分解。

### 完整实验与成本决定

固定 v3 §5.1 和附录 F 的作者配置为每次训练 8 张 NVIDIA A100 80GB。三种模型每步（不含验证）分别约 2–4.5、3–5、5–8 分钟。三套训练子集约为 6.1K、9.1K、10.0K 题，batch 64，训练两轮，每题 16 或 32 条 rollout，推理最长 2048–4096 tokens，另留 128 tokens 生成答案，实验还覆盖多个 $q$、提示设置和噪声对照。以上是论文报告，单张 A100/A30 或本机 Mac 的完整用时未知。**成本过高，不复现（审查 DONE）**。未下载权重/数据、未探跑完整训练或产生自动重试任务。
