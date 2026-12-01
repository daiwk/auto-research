# StepJEPA：用逻辑步骤的潜状态转移监督推理

[English](README-en.md)

> **仅论文审查；成本过高，不复现（审查 DONE）**。没有本地算法、模型、loss fixture、operator、GPU运行或能力指标；`adapter: null`，不自动重试。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [StepJEPA: Step-Level Joint-Embedding Prediction as a Paradigm for Latent Reasoning in Language Models](https://arxiv.org/abs/2611.40377v1)；[固定v1全文](https://arxiv.org/html/2611.40377v1) |
| 公司 / 作者机构 | Ahmed Elshabrawy（MBZUAI、NICT Japan）、Masao Utiyama（NICT Japan）、Alham Fikri Aji（MBZUAI） |
| 首次公开日期 | **2026-11-30 03:59:21 UTC**，arXiv v1；本轮2026-12-01收录 |
| 原作者开源代码 | 原文明确计划在internal approval后发布代码和模型；本轮未找到已发布链接，不把计划写成已开源 |
| 本地 Adapter / 稳定键 | `adapter: null`；`step-jepa`；无可执行operator |
| 本地复现代码目录 | 无；仅此双语文档和审查记录，没有建立替代实现 |

## 原始论文总结

### 背景与主要改动

普通CoT逐token写过程；固定预算latent CoT可以省文本，却未必直接监督每一步语义转移。StepJEPA把每个逻辑步骤编码为$K$个潜向量，由同一个严格因果Transformer兼任step encoder、latent predictor、step decoder和answer readout。角色embedding与结构化因果mask区分职责，不是另训练四套backbone。

预测潜状态匹配stop-gradient步骤目标，搭配SIGReg防坍缩、step重建、答案监督、halting监督与多步self-rollout。单一MSE函数不足以构成StepJEPA；gold步骤只在训练teacher target使用，推理时模型自生潜链，不能读取gold计划。

```mermaid
flowchart LR
 G[训练逻辑步骤] --> E[共享Transformer编码与pooling]
 E --> Z[stop-gradient潜目标]
 X[题目与历史潜状态] --> P[共享因果predictor]
 P --> J[JEPA损失加SIGReg]
 Z --> J
 P --> H[学习halting]
 P --> D[共享decoder重建步骤]
 P --> A[共享readout给答案]
```

<!-- paper-figure:start -->
### 原论文关键图

[![StepJEPA原论文Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40377v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.40377v1#page=2)第2页Figure 1，版权归原作者所有。完整三层对比图和图注已目视核对；[来源指纹](assets/provenance.json)。图中的能力与延迟均为作者结果。
<!-- paper-figure:end -->

### 核心公式

步骤池化与无参数LayerNorm给$z_t\in\mathbb R^{K\times d}$，predictor输出同样canonicalized的$\hat z_t$：

$$
L_{JEPA}=\frac1{TKd}\sum_{t=1}^T\|\hat z_t-sg(z_t)\|_2^2.
$$

总目标还有$L_{rec}+L_{pdec}$、$L_{done}$、$L_{ans}$、对encoded/predicted两端的SIGReg与可选文本CoT。SIGReg沿随机单位方向比较经验特征函数与标准高斯，不是仅配均值方差；目标编码关闭dropout。context latent保留梯度，target一侧detach；错误地把所有latent detach也改变训练。

推理从$z_0$开始逐步预测；每个步骤默认两次共享权重draft refinement，$p_t^{done}>0.5$或达到预算才停。顺序NFE为$1+\hat T M+N_{ans}$。Jacobi变体同时更新多步，但不等于默认自适应顺序模式。

### 论文离线与线上效果

Table 1/4的19M随机初始化ProntoQA为99.25%，匹配No-JEPA等baseline在约50%；训练40epochs、严格validation选checkpoint，作者称约epoch28出现突变。124M GSM8k adaptive为44.96%，未超过PCCoT的48.60%短题分数，但深度外推任务比较更强。66.1ms等延迟使用同A100、部分baseline开KV cache而StepJEPA不开；不是本地测量，不能外推生产吞吐。未报告生产线上A/B。

## 本地复现与边界

### 审查结果与数据协议

只完成方法、配置、成本与边界审查。没有下载训练集/checkpoint、创建19M模型或跑loss示意来充数。未产生任何本地准确率、latency或GPU验证回执，也不进入Evolve。StepJEPA的训练gold步骤与推理潜链明确分开；任何读gold计划的fixture只能是诊断，不是本方法的能力实现。

### 同主题比较与边界

实读同卡[Looped Latent Attention](../../reproductions/2607.15456-looped-latent-attention/README.md)。LLA的latent压缩跨loop的K/V并重建专用缓存，目标是冗余与服务成本；StepJEPA的latent表示逻辑步骤，并用语义转移、SIGReg和halting监督推理。共享权重和“latent”词汇不让两者算法等价；LLA既有缩比训练的负结果也不是StepJEPA本地基线。

### 完整实验与成本决定

Table 12提供作者实测：最小19M ProntoQA单A100-40GB **1.10小时/arm**，No-JEPA同为1.10小时，其他baseline各0.63–1.62小时；多arm、多seed已是数小时计划。124M iGSM单H2008.07小时；124M GSM8k四A100顺序65.1小时约260GPU-h，Jacobi84.3小时约337GPU-h。不能把“19M”或单臂1.10小时称为整个campaign可负担。

可用资源为单A100/A30或Mac，不假设多卡。依据已公开测量即可终态判定**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`，无需GPU探跑来证明成本。缺少尚待审批的上游release也不被伪造loss核绕过。不自动排队，不阻塞本批其他低成本工作。

### 来源核对

精读固定v1 §3、Tables 1/4/10–12与相关Appendix E训练配置、代码发布脚注、Figure 1；不是21页逐字全审。原文HTML SHA256 `f1d9ab48ea29e43f611bfe771abf784b453099e25143843a4f9b38388ee5d9d1`；本轮不宣称全域覆盖或推进审查水位。
