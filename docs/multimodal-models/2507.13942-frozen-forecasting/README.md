# Frozen Forecasting：在原任务输出空间评估多种可能未来

[English](README-en.md)

> CPU L1统计评估核；只处理外部轨迹和已算task metrics，不加载encoder、diffusion或readout。完整campaign成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2507.13942v2](https://arxiv.org/abs/2507.13942v2)，[固定v2全文](https://arxiv.org/html/2507.13942v2) |
| 公司/作者机构 | 一作Jacob C. Walker，Google DeepMind；v2合作者含Toyota Technological Institute at Chicago，按固定v2首页署名 |
| 原始首次公开与版本 | v1：2025-07-18 14:14:19 UTC；v2：2026-04-15 13:59:47 UTC。Dec1是新作者源码事件，不是新论文或Dec1修订 |
| 原作者开源代码 | [representations4d固定commit](https://github.com/google-deepmind/representations4d/commit/dd76385422bf93746a2af2cf515dbb1e10d73af1)，2026-12-01 13:27:26 UTC新增forecasting backbone/readout、video_vit与demo；未克隆、安装或运行上游代码 |
| 本地 Adapter / 稳定键 | 无完整Adapter；统计核key `frozen-forecasting` |
| 本地复现代码目录 | [multimodal_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/multimodal_models)，模块`frozen_forecasting.py` |

## 原始论文总结

### 背景与主要改动

方法分别在冻结视觉表征上训练任务readout与latent diffusion，推理时用固定readout解码预测表征中的多种未来。§4.3说明两者可以同时训练，不要求固定串行顺序；冻结backbone不等于无需训练，readout与forecasting diffusion仍要训练。论文在4帧context后预测12帧，比较像素、深度、点轨迹和框轨迹。

~~~mermaid
flowchart LR
 P[4帧已观测context] --> E[冻结视觉encoder]
 E --> D[训练得到的latent diffusion]
 D --> S[10个未来轨迹样本]
 S --> R[固定任务readout]
 R --> T[原任务输出轨迹]
 T --> M[逐例指标与分布FD平方]
~~~

### 核心统计与公式

§3.3每例生成10个样本，先逐例计算task metric的mean/min/max，不能只把最好样本当无条件成绩。Appendix0.A.1用样本均值与**无偏**协方差：

$$
\mu_g=\frac1n\sum_i g_i,\qquad \Sigma_g=\frac1{n-1}\sum_i(g_i-\mu_g)(g_i-\mu_g)^\top.
$$

预测侧同理采用$m-1$。原文称下式为$FD^2$，即Gaussian squared Wasserstein-2，不再对标量开方：

$$
FD^2=\|\mu_g-\mu_p\|_2^2+\operatorname{Tr}(\Sigma_g+\Sigma_p-2(\Sigma_g\Sigma_p)^{1/2}).
$$

本地用等价的对称PSD sandwich求square-root trace以兼容奇异协方差，不给协方差偷偷加ridge。评估在**原任务输出空间**，没有Inception：12帧点轨迹24维、框48维，已降为14×14的dense输出2352维。未完整可见的轨迹整条排除，不插值补齐。temporal variance先沿时间轴求方差，再平均其他所有轴；不是跨样本或空间方差。描述性sample/time variance使用总体分母，区别于FD规定的无偏协方差。

### 论文离线与线上效果

作者比较多种冻结图像/视频backbone、任务readout与diffusion，报告短时距forecasting与perception能力的相关性，也展示随时间相关性变化；不能把该趋势说成任意长时距保证。多样本分布FD、逐例最好/均值task metric及perception成绩不是同一指标。没有生产A/B、机器人闭环收益或本地预训练模型结果。

<!-- paper-figure:start -->
### 原论文关键图

[![Frozen Forecasting固定v2 Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2507.13942v2#page=3)

图片来自[原论文](https://arxiv.org/pdf/2507.13942v2#page=3)，版权归原作者所有。原图与完整图注已目视核对，非重绘；[来源、裁切与SHA](assets/provenance.json)。图中的模型不属于本地统计核实现。
<!-- paper-figure:end -->

## 本地复现

### 数据协议与代码映射

`gaussian_frechet_squared`接收外部任务向量，按n−1/m−1拟合Gaussian；`ten_sample_statistics`要求每例恰10项且显式metric方向；`temporal_variance`要求显式time axis；`complete_trajectory_vectors`仅保留12帧均有效的外部轨迹。dense输入必须已按任务协议形成，本地不猜RGB通道、resize、visibility或模型输出。

### 结果与负控

47项联合单测包括非对易2D协方差闭式oracle、奇异FD、平移不变性、错样本数与缺帧负控。冻结commit `10f3c04cd829b4a66bb3ad41b814a99a21822757`的CPU42/43/44中，教学平移$[1,2,-1]$的$FD^2$约6；12点线性时间序列方差$143/12$。这些是合成数值恒等式，不是视频forecasting成绩。[三seed结构化L1指标](metrics/component-cpu-seeds42-44.json)保留冻结绑定；不写独立组件计时，不进能力排行或Evolve。

### 同主题比较与边界

实读同属world-state-actions的[SCALE4D](../../foundation-models/2611.35119-scale4d/README.md)：它输出有物理尺度的多视角位置/轨迹，评估AJ及原生米制几何；Frozen Forecasting比较未来轨迹分布与样本指标。当前感知准确、米制尺度正确与多未来分布匹配互不推出；两篇不同数据和协议的数字不排名。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。§4.3记录40k步/batch32（内存更重SigLIP采用160k步/batch4），完整实验合计约144 TPU-v5/v6 chip-days。新源码README还列767M、3.0GB Forecasting checkpoint，demo需ScanNet视频；其他backbone/readout与多任务矩阵另计。单A100/A30或Mac不承担完整矩阵，不下载模型/数据、不探跑或自动重试。统计核不替代encoder、训练或diffusion采样。
