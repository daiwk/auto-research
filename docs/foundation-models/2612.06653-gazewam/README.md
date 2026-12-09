# GazeWAM：用自然注视预测动作意图

[English](README-en.md)

> CPU L1 仅实现附录 A、B.1 的离线腕部到物体框与决策计分。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv:2612.06653v1](https://arxiv.org/abs/2612.06653v1) · [固定全文](https://arxiv.org/html/2612.06653v1) |
| 公司 / 作者机构 | 一作 Dongze Wu，Meta、Georgia Institute of Technology，工作完成于 Meta 实习期间 |
| 首次公开日期 | **2026-12-04 00:10:03 UTC**，arXiv v1。cs.CV 公告为 **2026-12-07** |
| 原作者开源代码 | [作者 CC BY-NC 4.0 源码](https://github.com/facebookresearch/GazeWAM/tree/29f7b1455e6598997f88da54c4662e08c18f4dd3)，12 月 4 日初始代码。12 月 8 日补冻结索引和指标用运动编码器，固定 README 将生成器权重列为 coming soon |
| 本地 Adapter / 稳定键 | 无完整 Adapter，稳定键 `gazewam`（CPU L1） |
| 本地复现代码目录 | [foundation_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models) 中的 `gazewam_decision.py` |

## 原始论文总结

### 背景与主要改动

过去 0.75 秒的第一视角视频和头、腕运动可能无法区分多个后续交互。GazeWAM 把 13 张注视中心裁剪帧和意图问题交给冻结的视觉语言推理器，只将其 K/V 送到生成器的共享注意力。另一条路径把过去眼动的位置、速度和有效性编码成注视 token，使用被注视视频 patch 的三维 RoPE 位置。Cosmos3-Nano 生成端联合预测未来 2 秒的视频与运动。未来动作描述只出现在 TextWAM 对照中，受测 GazeWAM 接收的是过去观测。[§3、图 2](https://arxiv.org/html/2612.06653v1#S3)

~~~mermaid
flowchart LR
  G[过去注视与图像] --> C[注视中心裁剪]
  C --> R[冻结视觉推理器]
  G --> T[空间注视 token]
  R --> A[共享注意力与生成器]
  T --> A
  V[过去视频与头腕运动] --> A
  A --> O[预测视频与腕部轨迹]
  O --> E[离线物体框计分]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![GazeWAM 原论文 Figure 2](assets/paper-figure-01.png)](https://arxiv.org/html/2612.06653v1#S2.F2)

图片来自[原论文](https://arxiv.org/html/2612.06653v1#S2.F2)，版权归原作者所有。图 2 的两条注视路径分别提供视觉语义和视频中的位置。[原 PNG 与指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

设已对齐到统一世界坐标的腕关节为 $w_{stj}$，其中 $s$ 是预测样本、$t$ 为时间帧、$j$ 为左右腕。对框 $b$，中心为 $c_b$、局部轴组成旋转矩阵 $R_b$、半边长为 $e_b$。附录 A 的逐样本框距离可写成

$$
d_{sb}=\min_{t\in[0.5,2],j}
\left\|\max\left(\left|R_b^\top(w_{stj}-c_b)\right|-e_b,0\right)\right\|_2 .
$$

框内距离为零。R&C@25 要求目标框在 0.25 米内且是最近候选，对并列目标平分 credit。look-only 的 false reach 只检查被注视框是否进入阈值，即使另一个框更近也计误触。两者先按样本再按 clip 平均。固定作者计分代码以未来 32 帧的 0 基索引 7–31（0.5–2 秒）评分，阈值包含 0.25 米，距离在最小值之上 1e-9 米内视为并列。[附录 A/B.1](https://arxiv.org/html/2612.06653v1#A1) · [固定作者计分函数](https://github.com/facebookresearch/GazeWAM/blob/29f7b1455e6598997f88da54c4662e08c18f4dd3/src/gazewam_eval/decision.py)

### 论文离线与线上效果

作者用 79 条未见地点测试序列，含 1,245 个正例与 516 个 look-only 样本片段。表 1 的 BaseWAM → GazeWAM R&C@25 为 66.1% → 70.5%，三件以上候选在起始位置更接近手的子集为 53.9% → 61.9%，false reach 为 14.7% → 11.1%。表 1 直接给出了 8.1 个百分点的差异，显示值分别四舍五入。TextWAM 读未来描述，附录 E 的整体配对差 −0.7 pp，95% 区间为 [−2.9, +1.3]。不据此宣称等效或线上收益。论文未报告生产线上 A/B。[表 1、表 2、附录 E](https://arxiv.org/html/2612.06653v1#S4)

## 本地复现

### 数据协议与代码映射

`minimum_wrist_box_distances` 接收 32 帧、双腕、逐样本的世界坐标，以及固定候选旋转框。它逐框求最近点，并对时间窗口及双腕取最小值。`score_clip` 接收各样本的框距离和外部标注目标索引，返回该片段的平均判分。正例和 look-only 需分别汇总。候选生成、腕带筛选、坐标配准和模型生成在此接口之外；标签仅由离线评分器读取。

### 结果、负控与边界

合成对照用 3 个预测样本检查 0.5 秒前触碰被忽略、刚好达到阈值、最近框并列与更近干扰物。合成组输出正例 R&C@25 为 0.5，若按 look-only 同距离对照则 false reach 为 1.0。这是计分核的可知答案，不是模型性能或真人测量。[CPU 42/43/44 指标](metrics/component-cpu-seeds42-44.json)。本地未执行生成、真实人或物体的轨迹预测和控制、数据下载、API、GPU 或 Evolve。

### 同主题比较与边界

[EgoJEPA](../2610.20904-egojepa/README.md) 将第一视角人手视频转成视觉和潜动作联合学习，并为目标具身适配输入输出。GazeWAM 用注视预测未来，再用目标框检验离线动作意图。几何 reach/choose 评分、带动作接口适配的闭环执行和真实操控成功率对应不同证据。

### 完整实验与成本决定

作者报告训练使用 16 张 H100 约 5.6 天、10,000 步、1,024 clip batch。固定上游列出评估所需约 2.3 TB NymeriaPlus、约 150 GB 模型与恢复文件空间、80 GB GPU 和训练好的生成器，完整训练约 14 TB 原始数据。训练生成器权重在固定 README 仍为待发布。单张 A100/A30 或本地 Mac 的预算不支持这套矩阵，**成本过高，不复现（审查 DONE）**。本地只运行小数组离线几何计分。[附录 D](https://arxiv.org/html/2612.06653v1#A4) · [固定资源要求](https://github.com/facebookresearch/GazeWAM/blob/29f7b1455e6598997f88da54c4662e08c18f4dd3/README.md)
