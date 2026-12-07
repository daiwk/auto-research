# GRID：用有效电阻选择同一步解掩的位置

[English](README-en.md)

> CPU L1 核心机制诊断，执行固定 v1 §4 单步的图去噪、有效电阻耦合与位置选择。完整模型实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs，固定 v1](https://arxiv.org/abs/2612.06029v1) · [PDF](https://arxiv.org/pdf/2612.06029v1) |
| 公司 / 作者机构 | Technion – Israel Institute of Technology、Amazon Web Services, AGI。第一作者 Harel Mendelman 署名 Technion，首页脚注说明工作在 Amazon 实习或任职期间完成。 |
| 原始首次公开日期 | **2026-12-03 16:36:51 UTC**，arXiv v1 提交记录。arXiv cs.AI 公告日期为 12 月 4 日。 |
| 原作者开源代码 | 截至 2026-12-07 未找到 GRID 的原作者公开实现。论文附录引用的 DAWN 等基线仓库不属于 GRID 发布。 |
| 本地 Adapter / 方法键 | `adapter: null`，方法键 `grid-masked-decoding`，域限定身份 `foundation-models:grid-masked-decoding`。 |
| 本地复现代码目录 | `src/auto_research/foundation_models/grid_masked_decoding.py` 与 `tests/test_grid_masked_decoding.py`。 |

## 原始论文总结

### 背景与主要改动

掩码扩散语言模型可以在一轮中提交多个位置。两处即使没有 direct attention 边，也可能通过其他未提交位置彼此依赖。GRID 沿用 DAWN 的末四层与多头注意力汇总、attention sink 过滤和按置信度贪心选位，用去噪图的有效电阻衡量多跳联系。原文图只保留当前掩码位置，提示词和已提交 token 只在模型前向时影响边权。

~~~mermaid
flowchart LR
  A[掩码位置注意力与置信度] --> B[去自环与对称化]
  B --> C[去除度数预期边权]
  C --> D[有效电阻给出多跳耦合]
  A --> E[直接提交高置信位置]
  D --> F[在低置信候选中按耦合贪心选位]
  E --> G[合并本步提交位置]
  F --> G
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 3：Dep-Bench 的依赖结构和单跳、多跳耦合图](assets/paper-figure-03.png)](https://arxiv.org/pdf/2612.06029v1#page=7)

图片来自[原论文](https://arxiv.org/pdf/2612.06029v1#page=7)固定 v1 第 7 页 Figure 3，保留完整图注，从原 PDF 裁切渲染并目视核对。[来源与 SHA256](assets/provenance.json)。版权归原作者所有，原文采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
<!-- paper-figure:end -->

### 核心公式与选位规则

从去除对角线、对称化后的注意力邻接 $A$ 出发。令 $d_i$ 为顶点的加权度，$V$ 为其总和，式 (2) 去除该度数下的预期边权。

$$
\widehat A_{ij}=\max\left(A_{ij}-\frac{d_i d_j}{V},0\right).
$$

根据式 (3)，在每个连通分量内以图拉普拉斯的伪逆计算 $R_{ij}$。式 (4) 用整个去噪图的平均加权度 $\bar d$ 归一化倒数。跨分量的耦合按附录 D 置零。

$$
R_{ij}=L^\dagger_{ii}+L^\dagger_{jj}-2L^\dagger_{ij},\qquad
q_{ij}=\frac{1}{R_{ij}\bar d},\qquad
q_t^\star=q_0+\delta\left(1-\frac{|M|}{B}\right).
$$

算法 1 直接提交达到高置信阈值的位置。对达到较低门槛的其余位置，按置信度下降顺序选取，只有与本阶段已选位置的 $q_{ij}>q_t^\star$ 才跳过。高置信位置不参加本阶段的冲突检查。两阶段均空时提交置信度最高的一处。掩码数减少时，计划阈值升高，冲突条件随之放宽。

### 论文离线与线上效果

Figure 4 的 Dep-Bench 对照在同一置信选择器下比较 GRID 与 DAWN 单跳打分。Banded Chain 在约 9 步的预算下，深度 6 的位置准确率分别为 0.85 和 0.37。Table 1 的 ParallelBench 按达到同类别 Top-1 单位置基准分数的 95% 比较最少步数，Waiting Line、Text Writing、Puzzles 分别得到 1.06、2.02、1.31 倍步数加速。Table 2 的代码与数学吞吐量还计入额外模型前向，两类指标分开解释。论文报告的是离线基准，未给出生产 A/B。

## 本地复现

### 数据协议与代码映射

`grid_coupling` 接收调用者已平均末四层和各头、过滤 sink、限制到掩码位置后的实数方阵。它清除自环、对称化、按式 (2) 去噪。每个连通分量用接地图拉普拉斯的 Cholesky 解算等价的电阻，跨分量和空边图返回零耦合。`select_grid_positions` 接收每处的最大边缘概率，执行式 (4) 与算法 1，输出矩阵行索引。并列置信度按输入行序处理。无法从这个入口获得模型前向、token 或文本。

~~~bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.grid_masked_decoding import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_grid_masked_decoding.py
~~~

### 结果、负控与边界

25 项专项测试检查串联解析解、与式 (3) 伪逆的等价、跨分量零耦合和全图归一化、对称化与整体缩放不变量、两阶段独立选位、阈值等号、放宽与回退。三节点等权链的相邻耦合为 0.75，两跳端点耦合为 0.375。阈值为 0.3 时，两端不会在低置信阶段同时被选中。该构造不含 checkpoint、真实模型 attention、训练数据或 gold 输出。[CPU 三种子结构化结果](metrics/component-cpu-seeds42-44.json)记录合成图上的数值机制与选位，不衡量文本质量或模型推理速度。

### 同主题比较与边界

同属 `generation-paths` 的 [dQwen3.5](../2609.20751-dqwen35/README.md) 改动注意力与递归混合骨干，使其双向传递，再用掩码目标训练。GRID 直接消费一个既有掩码模型的边缘概率与 attention，以多跳耦合决定本轮提交位置。一个确定模型怎样产生预测，另一个确定何时提交预测。两者各自的 L1 证据无法证明组合收益。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**，终态 `not_reproduced_high_cost`。§5 与附录 D–E 包含 LLaDA-8B-Instruct、LLaDA 1.5、LLaDA 2 Mini（16B）和 Dream-v0-Instruct-7B，多基线、四套代码/数学数据、Dep-Bench 与 ParallelBench 17 项任务和阈值扫描。作者以 A10G 24 GB 运行，其中 16B 模型用两卡。单 A100 或 A30、或本地 Mac 的本轮预算只覆盖小数组诊断。没有完整实验计时、实际模型下载、训练数据下载、GPU 执行、模型 API 或 Evolve 接入。
