# GRAM-RR：用多意图向量连接广告检索与排序

[English](README-en.md)

> **CPU L1 核心机制诊断。** 本地核验固定 v1 的负例构造、逐商品对比对齐和相对偏好损失。完整训练和生产实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [GRAM-RR: Generative Rationale Alignment for Multi-Intent Retrieval and Ranking in E-commerce Search，固定 v1](https://arxiv.org/abs/2612.12974v1) · [全文](https://arxiv.org/html/2612.12974v1) |
| 公司 / 作者机构 | 第一作者 Chunyuan Yuan 与其余六位作者均署名 JD.COM。 |
| 原始首次公开日期 | **2026-12-08 11:29:55 UTC**，arXiv v1 提交。cs.IR 公告和初步生产证据核验为 12 月 9 日，本轮继续审查。 |
| 原作者开源代码 | 截至 2026-12-11，固定 v1 摘要、正文及按标题和第一作者的目标搜索中未找到可验证的原作者源码仓库。 |
| 本地 Adapter / 方法键 | `adapter: null`，稳定方法键 `gram-rr`，域限定身份 `recommendation:gram-rr`。 |
| 本地复现代码目录 | `src/auto_research/reproductions/gram_rr.py` 与 `tests/test_gram_rr.py`。 |

## 原始论文总结

### 背景与主要改动

电商短查询可能同时涉及多个商品意图，单向量容易把不同意图混在一起。GRAM-RR 在离线阶段让冻结教师归纳行为证据，学生只从请求当时可见的历史与查询蒸馏该推理。联合训练把保留点击商品的叶子类目作为检索分支锚点，并随机遮去推理文本。线上从空推理块一次预测多个类别 token，独立编码各分支的连续向量。每条分支搜索同一全商品索引，重合候选保留最强分数且不回填。排序用真正召回该候选的最高相似度分支做上下文；训练日志无当前索引的分支来源，所以训练排序时比较全部预测分支。

~~~mermaid
flowchart LR
  T[冻结教师归纳离线行为] --> S[学生用请求历史蒸馏]
  S --> E[联合训练学习类别锚点和连续状态]
  E --> L[保留点击逐商品对齐与偏好损失]
  E --> F[空推理块并行预测意图向量]
  F --> A[共享索引检索并保留最高相似度来源]
  A --> M[候选级意图条件排序]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 2：推理蒸馏、联合训练和线上检索](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.12974v1#page=4)

图片来自[原论文](https://arxiv.org/pdf/2612.12974v1#page=4)第 4 页 Figure 2，版权归原作者所有。原图与完整图注经目视核对。[文件指纹与裁切](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式与负例合同

§3.4 为当前请求合并两类负例。第一类来自曝光未点击。第二类来自批内其他请求**保留**的点击目标。取并集后去除当前请求的**全部**点击商品，即使该商品超出保留上限，也不能变成负例。不采样随机目录项。每个保留商品使用对应类别分支 $z_c$，与商品向量的余弦记为 $s_i$，同一分支下的负例得分记为 $s_j$。单个保留目标的两项损失为

$$
\ell_{\mathrm{align}}(i)=\log\left(1+\sum_{j\in\mathcal B^-}\exp\bigl((s_j-s_i)/\tau\bigr)\right),\qquad
\ell_{\mathrm{rpa}}(i)=\frac1{|\mathcal B^-|}\sum_{j\in\mathcal B^-}\log\left(1+\exp(s_j-s_i)\right).
$$

两项分别按保留商品数平均，再相加为 Eq. (5)。因此同类两个正例各自计算分母，不在彼此的分母里竞争。RPA 的成对项不用对比温度。Eq. (7) 对所有请求等权平均生成、检索、排序三项；无点击请求只贡献排序，不贡献生成或检索损失。

### 论文离线与线上效果

Table 2 的 $N=4$ 配置相对回放生产级联，R@50 为 0.6373 对 0.5918，R@100 为 0.7457 对 0.7246，CTR GAUC 为 0.6456 对 0.6238。Table 3 移除 RPA 的 R@100 为 0.7275、GAUC 为 0.6368，属于作者离线消融。最终一日测试集不参与选配置，分支数由独立验证集选择。[§4.1–4.5](https://arxiv.org/html/2612.12974v1#S4)

§4.6 Table 6 为九天真实 JD.COM 搜索广告 A/B，总计使用 5% 线上搜索流量，按请求随机分配。对照是多个关键词召回通道、稠密召回与优化 DIN 的现有级联。整套召回及排序替换带来曝光 +0.32%、CTR +0.30%、CPC +0.51%、广告收入 +1.15%。单列 w/o ICR 组相对同一对照为曝光 +0.56%、CTR −0.17%、CPC +0.21%、广告收入 +0.61%。作者对每指标的九对逐日观测做配对 $t$ 检验并报告 $p<0.05$。正文没有各臂分配比例、精确 p 值、置信区间或全量发布证据。w/o ICR 同时更换排序架构，不能从该表归因单个输入特征，更不能归因本地 Eq. (5)。[§4.6 与 Table 6](https://arxiv.org/html/2612.12974v1#S4.SS6)

## 本地复现

### 数据协议与代码映射

`context_negatives` 读取当前曝光、全部点击以及其他请求保留的点击 ID，执行并集去重与点击排除。`context_retrieval_loss` 接收保留商品至类别分支的映射以及双方已编码向量，计算稳定的余弦、逐目标对比损失和成对 RPA。点击请求如果没有任何负例，原式的 RPA 均值无定义，入口会拒绝。无点击请求的检索损失为零，也不读取向量。候选保留策略、教师推理、训练、索引、MoE 与线上数据均在组件范围之外。

~~~bash
PYTHONPATH=src python -c 'from auto_research.reproductions.gram_rr import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_gram_rr.py
~~~

### 结果、负控与边界

23 项专项测试覆盖未保留点击排除、负例去重、同类别多目标、按商品平均、RPA 温度独立、极端有限向量归一化、小温度数值稳定和纯曝光零检索损失。[CPU 种子 42/43/44 结构化结果](metrics/component-cpu-seeds42-44.json)用合成 ID 和小向量验证公式。没有学习向量、测广告 CTR、估计延迟或复跑线上试验。

### 同主题比较与边界

同属 `generative-retrieval-reasoning` 的 [EGR](../../reproductions/2607.23038-egr/README.md) 也直接召回连续对象向量。EGR 用共享编码骨干联合学习商品表征与下一商品预测，GRAM-RR 用类别锚定的多个状态和当前请求逐点击相对偏好，排序再读取候选级分支状态。两者是不同业务场景与训练监督，生产试验不能直接横比。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。§4.1/4.4 分别用 1,000 万推理互动记录和 1.19 亿搜索曝光，由冻结 Qwen3-32B 教师、独立的三个 Qwen3-0.6B 网络和每日更新的 IVF 商品索引组成。数据和生产流量未公开，原文未给训练 GPU 小时。完整矩阵超出单 A100/A30 或本地 Mac 的预算。本轮无模型或任务数据下载、GPU 运行、模型 API 或 Evolve 晋级。
