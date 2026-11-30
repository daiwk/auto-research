# Fisher压缩分配：把压缩预算分到哪些层

[English](README-en.md)

> **复现级别：CPU L1 数值机制诊断。** 实现FI统计和分配，不加载或压缩LLM，不提供PPL/速度改善证据。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Closed-Form Fisher-Guided Compression-Rate Allocation for Large Language Models](https://arxiv.org/abs/2611.35589v1) |
| 公司/作者机构 | 一作Hai-Long Nguyen：University of Twente；合作机构Rosenxt、Nagoya University、Huawei Technologies Finland |
| 原始首次公开日期 | 2026-11-26 05:50:41 UTC（v1）；11月30日新捕获，不是当日首发 |
| 原作者开源代码 | 截至2026-11-30，固定v1/arXiv及有界标题检索未找到可核实作者方法仓库；不等于确认从未发布 |
| 本地 Adapter / 方法键 | `fisher-allocation`；无注册Adapter、无Evolve集成 |
| 本地复现代码目录 | [`src/auto_research/foundation_models/`](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models/)，模块 `fisher_allocation.py` |

## 原始论文总结

### 背景与主要改动

同一个低秩、稀疏或量化压缩器可以给不同层不同预算。本文用校准损失的逐样本梯度平方估计经验Fisher；DIFW_Fair按FI份额闭式分配，DTFMW根据Fisher加权谱的保留收益分配rank。压缩primitive和分配器必须区分。二阶损失解释依赖局部极小、Fisher/Hessian、块对角与输入侧近似，不是任意激进压缩保证。

```mermaid
flowchart LR
    G[校准逐样本梯度] --> F[经验Fisher]
    F --> S[各层FI份额]
    S --> A[DIFW Fair或Total]
    F --> W[Fisher加权矩阵SVD]
    W --> K[DTFMW rank增量heap]
    A --> B[原压缩primitive]
    K --> B --> E[独立质量评测]
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文 Figure 1：失真同质性检验](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35589v1#page=4)

> 固定v1 Figure 1，BERT与LLaMA失真曲线并不同质；不是本地结果。[原图来源](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$I_j=\frac1N\sum_i g_{ij}^2$，不是$(\frac1N\sum_i g_{ij})^2$。$p_W=I_W/\sum I$，Fair为$c_W=\alpha(1-p_W)$、$\alpha=c/(1-1/L)$，匹配**平均compression ratio**。Total采用$\alpha=(c/S)\sum_W s_W/(1-p_W)$，匹配$\sum s_W/c_W=S/c$。原文未定义$c_W<1$时的裁剪，模块严格拒绝而不偷偷改公式。

DTFMW对$W\operatorname{diag}(\sqrt{F})$做SVD，每新增rank收益$\sigma_i^2$、参数成本$m+n$，从floor开始按收益/成本heap推进。**分数松弛**最优不代表异成本整数heap全局最优；本地明确保存这个反例边界。小矩阵SVD保留输入侧方向，不能拿未加权谱替代。

### 论文离线与线上效果

原文Table 3的LLaMA-3三bit实验：uniform PPL约402，基于实测量化失真的HAWQ-style bound分配约19.3，七任务均值高10.8个百分点。这是bound-driven实例，不应全部归给简单Fair。DTFMW在部分激进低秩设置会崩溃，论文提出rank floor与block粒度缓解；并非处处胜过uniform。未报告线上A/B。

## 本地复现

### 数据协议与代码映射

`observed_fisher`读取显式逐样本梯度；`difw_ratios`分Fair/Total；`weighted_spectrum`执行输入侧加权SVD；`dtfmw`实现附录A Algorithm 1。只接给定数值，不包含校准语料、LLM反传、SVD-LLM/Wanda/GPTQ或block-level自适应曲线。外部FI若来自test调参会污染评测，本地fixture不提供这样做的许可。

### 结果、负控与边界

[正式三seed指标](metrics/component-cpu-seeds42-44.json)来自源码commit `3f4482ef714cfd713362e4269367603c731c70b3` 的[统一CPU执行](../../research-audits/nov30-latest/raw-cpu.json)：seed42/43/44全部机制检查通过，教学分配均用12参数预算保留19的输入谱FI值。9个CPU组件×3seed合计0.187439秒，**不是本篇单独耗时，更不是LLM压缩或推理速度**。测试独立枚举等成本整数最优、构造异成本反例、核对Fisher能量与预算、拒绝非法floor/谱/非有限输入。seed只改变小梯度fixture；无模型PPL、七任务能力或GPU吞吐。CPU-only且拒CUDA/MPS，无Evolve晋级。

### 同主题比较与边界

[AWQ](../../reproductions/2306.00978-awq/README.md)在层内用激活感知等价缩放保护量化重建；本文分配的是层间预算。两者可处于不同接口，不代表将Fair接上AWQ便能自动复现论文结果。AWQ本地W4输出MSE与这里的分配算术都不是TinyChat速度或压缩LLM能力。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。原文§4有LLaMA-2-7B/3-8B、三类compressor、多压缩率、五seed及七任务；Fisher为128条2048token校准序列。作者报告单48GB GPU的Fisher pass为分钟级，但Bolaco50轮约4.5GPU小时、FLRC约1.5GPU小时，另有BERT/GLUE训练和消融。因此不能将“分配器数秒”说成完整矩阵低成本；单A100/A30或Mac只做上述CPU核，无下载、探跑、自动重试。
