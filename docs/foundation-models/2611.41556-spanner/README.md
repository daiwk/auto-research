# SPANNER：跨架构与分词器的权重谱系距离

[English](README-en.md)

> CPU L1：在调用者提供的小矩阵上实际构造五种不变量与层空间投影。无权重下载、tokenizer 导入或模型能力实验；不是谱系审计结论。完整模型 campaign 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Spanner: a Weights-Only Lineage Distance for LLMs Across Architectures and Tokenizers](https://arxiv.org/abs/2611.41556v1)；[固定 v1](https://arxiv.org/html/2611.41556v1) |
| 公司/作者机构 | Matthew Ritch；v1 首页只给姓名和邮箱，未声明机构，不推断雇主 |
| 原始首次公开日期 | **2026-11-30 16:28:26 UTC**，arXiv v1；12 月 1 日公告，12 月 2 日收录 |
| 原作者开源代码 | [matthew-ritch/spanner](https://github.com/matthew-ritch/spanner)，MIT；模型权重另有各自许可证，未下载 |
| 本地 Adapter / 方法键 | `adapter: null`；`spanner`；无 Evolve 集成 |
| 本地复现代码目录 | `src/auto_research/foundation_models/spanner.py`；`tests/test_dec02_spanner.py` |

## 原始论文总结

### 背景与主要改动

相近输出既可能来自权重继承，也可能只是蒸馏；直接逐元素比较又受 residual 旋转、head/neuron 置换与不同层数影响。Spanner 从 attention 和 MLP 构造五种不变量，在固定共享 token 坐标投影，再比较层 fingerprint 张成空间。它是去除部分对称性后的伪度量：距离零不意味着两模型相同，更不证明相同能力或法律上的来源关系。

```mermaid
flowchart LR
 W[已折叠架构线性映射的小权重矩阵] --> F[Q O Gin Gout M]
 T[固定共享token的中心化E U] --> P[无迹不变量投影到token坐标]
 F --> P
 P --> N[逐不变量归一化并拼接]
 N --> S[attention与MLP层span投影]
 S --> D[投影直和的角距离]
```

<!-- paper-figure:start -->
### 原论文关键图

[![SPANNER 原始 Figure 1：训练时钟与跨运行分歧](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.41556v1#page=7)

图片来自[原论文](https://arxiv.org/abs/2611.41556v1)，版权归原作者所有；第 7 页 Figure 1 全部五面板和图注直接渲染，已目视核验。[来源与 SHA256](assets/provenance.json)。非本地训练曲线。
<!-- paper-figure:end -->

### 核心公式

采用行向量 residual 约定，先将实际架构 normalization 的固定线性部分折入相邻权重；例如 RMSNorm 的 $\mathrm{diag}(\gamma)$ 或 LayerNorm 的 $C\mathrm{diag}(\gamma)$，$C=I-\mathbf1\mathbf1^T/d$。共享 token 的 embedding $E$ 和有效 unembedding $U$ 分别按 token 去均值，final norm scale 折入 U。每个 head 的 QK 先单独归一化：

$$
Q=\sum_h\frac{W_Q^{(h)}W_K^{(h)T}}{\|W_Q^{(h)}W_K^{(h)T}\|_F},\quad O=\sum_hW_V^{(h)}W_O^{(h)},\quad
G_{in}=\sum_j(\hat u_j\hat u_j^T+\hat g_j\hat g_j^T),\quad G_{out}=\sum_j\hat o_j\hat o_j^T,\quad M=\sum_ju_jo_j^T.
$$

无 gate 的 MLP 不加 gate 项；MoE 可把所有 expert 列池化但忽略 router。每个 F 先无迹化 $F-\mathrm{tr}(F)I/d$；Q/Gin 用 $EFE^T$，O/M 用 $EFU^T$，Gout 用 $UFU^T$。每个投影展平后独立 L2 归一化，attention 拼两项、MLP 拼三项。原文用 TensorSketch 减少大词表成本；本地小词表直接精确展开，不声称实现 sketch 的近似误差或大模型效率。

$$
P=\Phi(\Phi^T\Phi)^+\Phi^T,\qquad
D=\arccos\frac{\langle P_A^{att},P_B^{att}\rangle_F+\langle P_A^{mlp},P_B^{mlp}\rangle_F}{\sqrt{(r_A^{att}+r_A^{mlp})(r_B^{att}+r_B^{mlp})}}.
$$

Phi 的列为层 fingerprint，Gram 特征值低于最大值 $10^{-10}$ 的丢弃。固定同一 shared-token 集合和次序是伪度量比较的前提；不能为每一对任意换坐标后声称三角不等式。零方向、零投影归一化或总 rank 为零无定义时拒绝，不造出 0 距离。

### 论文离线与线上效果

作者报告 Pythia 累积学习率的 $D^2$ 拟合 $R^2=.98$，AWM AUROC .991、LLM Biometrics .889。是给定谱系基准结果，不是本地能力或所有谱系的充分证明。未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

`fold_linear` 只执行调用者给定的真实架构线性折叠，不自动识别任意 checkpoint；`shared_token_coordinates` 中心化；`attention_fingerprint`/`mlp_fingerprint` 实际构造全部五项；`distance` 比较两个层 span 直和。GQA 的 K/V 扩展和 common-token 对齐须由调用者正确提供。没有模型加载、真实谱系标签、TensorSketch、稀疏优化或法律归因模块。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.spanner import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec02_spanner.py -q
```

### 结果、负控与边界

单测检查 head/neuron 置换、正交 residual 坐标变换、重复层、对称性与三角关系、线性折叠、未对齐 token 行与零 rank 拒绝，并新增 residual 宽度 3 和 5 的端到端 fingerprint 比较。未单独隔离双项分母负控，不把公式支持写成该测试已执行。三个新核共 49 项测试通过；正式三 seed 机制记录由冻结批执行器生成。只对小矩阵数值机制有效，不把随机矩阵距离当权重抄袭、自然模型谱系或能力证据。CPU-only，拒 CUDA/MPS；无 Evolve。

### 同主题比较与边界

[SeeSE3](../2607.14228-seese3/README.md)冻结视觉 encoder，用特征与相机运动的邻域/线性读出评估可解码结构；SPANNER 不跑输入和 encoder，只比较权重不变量的层 span。两者都涉及表征几何，但 lineage 伪距离不是视觉运动可读性，更不是共同能力分。SeeSE3 的纸码坐标冲突不能用 SPANNER 的对称性结论来消除。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。固定 v1 Table 18 给单个 8B fingerprint 约 58 秒、48 MB，每对约 3.9 ms；1,000 个 8B 模型的矩阵约 16.7 小时 L40S，且明确不含权重下载。文中约 30 美元是作者当时平台估算，不是当前报价或本地预算。全语料包含多架构模型与大量 checkpoint，单 A100/A30 或 Mac 下不下载、不探跑、不自动排队；精确小矩阵核可独立验证。

### 原文审读范围

固定 v1 §2 不变量/共同坐标/Gram 公式、§3.2 训练时钟、基准与成本表、作者 README 和首页；非全部模型审计逐条复验。全文与原图 SHA 见本批审计；未推进全量审查水位。

### 结构化本地指标

[三 seed CPU 机制指标](metrics/component-cpu-seeds42-44.json)绑定统一冻结源码 `10f3c04cd829b4a66bb3ad41b814a99a21822757` 与原始执行。仅 L1 诊断，不是模型能力、GPU 评测或 Evolve 晋级证据；不将整批耗时误写为单组件计时。
