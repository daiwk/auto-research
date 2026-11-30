# SERF：用端点奖励梯度监督独立重噪状态

[English](README-en.md)

> `component_only` / L1 CPU解析flow与损失核；这是图像/连续flow后训练主题，不是LLM算法、SD3.5模型或图像质量复现。完整实验**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Simple Endpoint Reward Finetuning](https://arxiv.org/abs/2611.36026v1)；[固定v1全文](https://arxiv.org/html/2611.36026v1) |
| 公司 / 作者机构 | 第一作者 Romeo Passaro，University of Oxford / AITHYRA；团队另含 Imperial College London、KAIST、TU Wien、Mila |
| 首次公开日期 | **2026-11-26 12:46:50 UTC**，arXiv v1；本轮审查2026-11-30 |
| 原作者开源代码 | [作者MIT仓库](https://github.com/francescoshox/simple-endpoint-reward-finetuning)已读README，包含SERF与基线模块；代码发布不表示本轮执行其四卡训练 |
| 本地 Adapter / 稳定键 | `adapter: null`；key `serf`；`auto_research.foundation_models.serf.diagnostic` |
| 本地复现代码目录 | `src/auto_research/foundation_models/serf.py`；`tests/test_nov30_serf.py` |

## 原始论文总结

### 背景与主要改动

奖励在生成干净样本后才可计算，模型却要在中间噪声状态学到更新。SERF不对完整采样轨迹BPTT：先从当前停止梯度的ODE模型生成端点，再计算一次可微奖励梯度，独立按预训练corruption kernel重噪多次。每次将当前velocity回归到“冻结reference velocity＋端点reward gradient”。

这将端点生成与训练状态数量解耦，但**不是无近似的原SOC梯度**：用identity近似梯度transport Jacobian、固定状态微分reference penalty、以reference corruption kernel代理训练中的条件状态分布。论文正对齐命题有高斯条件分布及Jacobian对称部分正定等假设，不能推广成任意奖励/模型都上升。

```mermaid
flowchart LR
 P[当前ODE停止梯度] --> E[干净端点]
 E --> G[一次端点奖励梯度]
 E --> N[独立时间和新噪声]
 N --> X[重噪状态]
 X --> R[冻结reference velocity]
 G --> T[detach训练目标]
 R --> T
 X --> V[可训练velocity]
 V --> L[平方范数回归]
 T --> L
```

<!-- paper-figure:start -->
### 原论文关键图

[![SERF Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36026v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.36026v1#page=2)第2页Figure 1，版权归原作者所有。保留完整采样、重噪、目标示意与图注；已目视核对，[来源指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

Eq.5与Algorithm 1：

$$
x_1\sim p_1^{\operatorname{sg}(\theta)},\quad t\sim p(t)=2t,\quad \epsilon\sim N(0,I),\quad x_t=t x_1+(1-t)\epsilon,
$$
$$
L_{SERF}=\mathbb E\left\|v_t^\theta(x_t)-\operatorname{sg}\left(v_t^{ref}(x_t)+\nabla R(x_1)\right)\right\|_2^2.
$$

采样$t=\sqrt U$而非$U$；同一端点可在inner updates复用，但每次要抽新噪声/时间。目标和端点采样不建学生梯度，只有当前velocity被更新。平方欧氏范数先对特征求和、再跨样本平均，不是任意维度全平均。

### 论文离线与线上效果

SD3.5-M、512×512上用PickScore与HPSv2.1奖励，比较RSM、VGG-Flow、Adjoint Matching和DRaFT-LV。Appendix E.1四GH200实测SERF10-step每update8.865±0.012秒、5-step6.566±0.004秒；不包含验证/保存，不能当单A100计时。论文报告特定奖励水平下训练算力节省，不证明渐近收敛或所有质量/多样性指标同时更优。未报告生产线上A/B。

## 本地复现与边界

### 数据协议与代码映射

`sample_times`执行inverse CDF；`renoise`计算条件高斯样本并detach所有采样输入；`serf_loss`回归detached reference+gradient。独立性、端点确实来自当前模型和reward gradient确实正确，仍由可信调用方负责；数值形状检查不能验证它们。

`diagnostic`用二维常速度ODE$\dot x=\mu+\theta$的解析端点、线性奖励$R(x)=a^Tx$和实际autograd导数，核对$\nabla_\theta L=2(\theta-a)$及一步surrogate下降。它没有学习图像分布，也不验证真实reward提升、原SOC最优点或SD3.5效果。float64为本地数学精度，区别于作者bf16训练。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.serf import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_nov30_serf.py -q
```

### 结果、负控与边界

测试核t=0/1边界、条件均值/方差、独立端点复用、$p(t)=2t$的CDF、有限差分、reference/reward/endpoint零梯度和batch-mean-squared-norm归约；拒绝非有限、错shape、非法时间、非CPU。统计容差仅检验采样实现，不是模型置信区间。

冻结源码 `3f4482ef714cfd713362e4269367603c731c70b3` 在seed42/43/44全部检查通过：[组件结果](metrics/component-cpu-seeds42-44.json)、[原始统一记录](../../research-audits/nov30-latest/raw-cpu.json)。三个常速度控制的surrogate均为0.25→0.16；不是图像奖励或能力比较。9个CPU组件各三seed的合计实测为0.18743933364748955秒，不是SERF单篇耗时；不接Evolve、无CUDA路径。

### 同主题比较与边界

已实读同属generation-paths的[Data-Space Iteration](../2610.12102-data-space-iteration/README.md)。后者固定同一份原始噪声反复精炼数据预测，并以teacher–fake分布差做DMD；SERF对当前生成端点独立加新噪声，以端点奖励梯度加reference构造velocity回归目标。一个改变生成/蒸馏轨迹，另一个改变奖励后训练信号。都不对前缀BPTT，不代表它们的状态、目标或NFE指标可互换；既有A100缩比DMD的正负结果也不是本轮SERF对照。

### 完整实验与成本决定

§4.1：四NVIDIA GH200，LoRA rank32/alpha64，300次AdamW更新，每次64生成轨迹×4targets，10-step训练rollout；两个reward分别扫超参并做3seed。每20步用20-step采样，200任务prompt＋200 DrawBench，各16图，即每次6400图，另有多reward/FID/DreamSim评估模型。作者README同样默认四卡，并需SD3.5及reward/evaluator权重。

单A100/A30或Mac不承接这套多臂多seed图像生成评估。完整实验**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`，无模型/数据下载、无API、无GPU探跑或自动重试。E.1作者训练计时与本地核成本分开，不用其8.865秒外推单卡总时长。

### 来源核对

固定v1 PDF SHA256：`c790c845531040ceffbbfbee36b7ad5fdac72c5514092e0a043077209b516dca`。abs/HTML/PDF均直连读取，首发与API一致；方法精读§2–3，成本§4.1、E.1与作者README；本地未运行作者训练器。
