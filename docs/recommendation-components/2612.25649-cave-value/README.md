# Walmart CaVE：异构转化的可比较价值排序

[English](README-en.md)

> CPU L1：按类型标签归一化、候选条件专家混合以及两种推理分数。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.25649v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.25649v1) · [HTML 正文](https://arxiv.org/html/2612.25649v1) |
| 公司 / 作者机构 | 一作 Keerthi Gopalakrishnan 署 Walmart Global Tech；机构：Walmart Global Tech |
| 首次公开日期 | **2026-12-15 23:56:16 UTC**，arXiv v1，2026-12-17 公告 |
| 原作者代码 | 截至 2026-12-18 固定论文及有界作者仓库检索未找到公开专用源码。 |
| 本地 adapter / key | `adapter: null`, `cave-value`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/cave_value.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

在同一展示位排序不同转化，例如计数、二值和连续消费时，标签取值丰富度会改变监督差值的分散程度。同平台的目标也有不同未来增量收入价值。CaVE 对齐共同事件是否发生，引入逐类型凹变换标签及类型条件专家门控；两种模型把价值放进训练或推理。

~~~mermaid
flowchart LR
    A["异构转化候选"] --> B["逐类型标签凹变换"]
    B["逐类型标签凹变换"] --> C["候选类型条件专家"]
    C["候选类型条件专家"] --> D["校准概率或效用头"]
    D["校准概率或效用头"] --> E["CaVE-M pV 或 CaVE-V u"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.25649v1#page=4)，版权归原作者所有。Figure 1，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\tilde y_t=\frac{\log(1+y_t)}{\log(1+M_t)},\qquad
g_t=\operatorname{softmax}(W_g[x;e_t]),\quad h_t=\sum_k g_{t,k}E_k(x),
$$

$$
s_M=\hat p_t V_t(x),\qquad s_V=u_t.
$$

§3.2–3.5 的 per-type ceiling M_t 正值，log1p 归一化压缩富标签尾部；标量乘权改变振幅但保留差值 CV。Item-conditioned gate 把类型嵌入和用户特征一起用于混合共享专家。CaVE-M 把校准头与外部给定条件增量价值相乘，适合固定模型变更价值目标；CaVE-V 用价值加权的 listwise gain 训练效用头，服务时直接读 u_t。原文同时训练 focal calibration，校准质量需实测。

### 论文离线与线上效果

§6 Table 3 使用转化优化的生产排序为控制，在数周测试中上线 CaVE-V（非 50/50 分流，具体比例未公开）。增量 30 日 CLTR +0.48%、人均点击 +16%、多类型转化者 +0.30%。高价值 Conversion 1/2 +2.70%/+1.20%，低价值二元 Conversion 3 -0.60%，以上显著；Conversion 4 +0.40% 不显著。CaVE-M 的离线 vNDCG 0.762、EV ratio 0.870 属于另一推理方案。

## 本地复现与边界

### 数据协议与代码映射

`normalize_labels` 计算显式标签与各自上界的凹变换；`item_conditioned_mixture` 对给定候选×专家 logits 取 softmax 并混合专家输出；`scoring_modes` 接收外部概率、CLTR 条件增量估计和已学效用，分别输出 pV 与 u。它不拟合排序/焦点损失、校准头、专家网络或因果价值估计。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cave_value import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

在标签 0、1、4、9 与上界 9 上核对 log1p 边界，给同一共享专家不同候选门 logits 检查混合；保持概率和效用不变，只改 V 会改变 CaVE-M top-1 而 CaVE-V 计分仍由给定效用头决定。整个测试使用合成输入。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

§3–6 的完整实验依赖 Walmart 私有异构转化数据、曝光、外部匹配并 doubly-robust 的 30 日条件增量价值评估、校准与线上多周对照。绝对测试集大小与全部开销未披露，完整生产复运行需要原服务和数据。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

长期视频排序框架在会话内归因长期价值并结合跨日创作者价值，CaVE 为异构转化定义共同事件和条件收入，以两种方式结合概率与价值。两者的价值估计对象、曝光候选和评估期限须分别核对。 [同主题参照](../../reproductions/2602.17058-ltv-video-ranking/README.md).
