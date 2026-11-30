# SCALE4D：保留物理尺度的多视角4D几何与相机非对称自训练

[English](README-en.md)

> **仅论文/成本审查，未复现。** `deferred_high_cost`；成本过高，不复现（审查 DONE）。无本地模型、几何fixture、相机接口或GPU试跑。11月26日已审官方报告并高成本结案，本轮只补正式arXiv身份与目录，不重开训练。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Metric 4D Modeling for Embodied Perception](https://arxiv.org/abs/2611.35119v1)，方法名SCALE4D；[固定v1全文](https://arxiv.org/html/2611.35119v1) |
| 公司 / 作者机构 | 第一作者 Di Liu，Reality Labs Research, Meta；团队另含University of Virginia，按固定v1 byline，不把Meta其他组归入本篇 |
| 首次公开日期 | **arXiv v1登记2026-11-25 19:00:47 UTC**。既有[11月26日报告审查](../../research-audits/nov26-latest/scale4d-primary-report.json)已知官网报告署日Nov25但当时无正式ID，精确更早公开UTC未核。本轮PDF首屏署日Nov30、同v1 HTML署日Nov25；不把署日或PDF元数据当首发，不声称本轮首次发现方法 |
| 原作者开源代码 | [作者仓库](https://github.com/facebookresearch/rlr_scale4d)固定 `1b15ab896e68a787d3629b3f2a55537f76fdedb8`，README仍明确code/weights在final legal review；仓库可读和checkpoint链接不等于已公开可运行实现。仓库声明主体CC-BY-NC-4.0，论文自身CC-BY-NC-ND-4.0，分开记录 |
| 本地 Adapter / 稳定键 | `adapter: null`；key `scale4d`；`local_operator: null`，`local_command: null` |
| 本地复现代码目录 | 未创建（review-only）；只有本论文资料目录，无模型或算子实现 |

## 原始论文总结

### 背景与主要改动

模型共享编码器交替执行单视角时空attention与同时刻跨视角attention，point–time query复用场景特征，输出米制3D位置、轨迹及辅助量。相机可有可无，同一权重支持1–3训练视角，并在测试扩到10视角；这不是动作策略或JEPA latent预测。

Metric Camera Positional Encoding（MCPE）平行于RGB attention。相机平移过大会使几何attention logit不稳，直接归一化又会丢物理尺度，因此先调节相机跨度、再显式编码原尺度。每个video token跨两帧，用共享投影构造两套ray-frame KV，query用第一帧ray；**token与frame轴联合softmax**，不是各帧独立归一后平均。

```mermaid
flowchart LR
 V[同步多视角RGB] --> E[单视角时空和同时刻跨视角编码]
 C[可选标定相机] --> M[跨度调节加log尺度MCPE]
 M --> E
 E --> F[共享场景特征]
 Q[点和目标时刻query] --> D[复用特征的decoder]
 F --> D
 D --> G[米制3D轨迹和几何]
 G --> T[相机on EMA教师目标]
 T --> S[同RGB相机off学生加监督重放]
```

<!-- paper-figure:start -->
### 原论文关键图

[![SCALE4D Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35119v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.35119v1#page=2)第2页Figure 1，版权归原作者所有（论文CC-BY-NC-ND-4.0）。保留完整原图、物理距离及图注，无科学内容编辑，已目视核对；[来源指纹与裁切](assets/provenance.json)。不是本地可视化结果。
<!-- paper-figure:end -->

### 核心机制与公式

Eq.4用所有视角/时间的相机center跨度$\Delta$：

$$
\Delta=\max_{j,k}\|c_j-c_k\|_2,\quad s=\max(1,\Delta/20m),\quad \bar c_j=(c_j-c_{ref})/s,\quad h=LN_{cam}(z)+\Phi(\log s).
$$

$\Phi$无bias。20m内$s=1$不改物理平移；更大跨度归一到20m，但另保留$\log s$以免尺度丢失。旋转和内参不变。几何保持augmentation在camera-on且至少5cm位移时，联合缩放camera translations与3D targets，$\alpha\sim U(0.8,1.2)$，RGB不变；不能只改标签或只改相机。

相机非对称self-training用同RGB、camera-on EMA teacher监督camera-off student；teacher target detach，不做GT scale/rigid alignment。无标签distillation与带标注supervised replay按0.1/0.9抽样，$\theta_T\leftarrow\tau\theta_T+(1-\tau)\theta_S$。标定相机是teacher额外观测，不是给student未来真值。

### 论文离线与线上效果

Table 1三视角、已知相机、无GT scale alignment：ADT/HOT3D/DexYCB/DROID的AJ分别54.45/52.18/73.77/65.17。Table 3另做每clip拟合GT median scale的诊断，不能混成原生米制成绩。§4.6 camera-off student在30k步后平均AJ相对初始化+2.52，对称自训练+0.65；这是作者模型结果，不是本地训练。没有生产线上A/B或真实机器人闭环控制成功率。

## 审查与复现边界

### 同主题比较与边界

已实读同属world-state-actions的[MV-JEPA](../2611.25172-mv-jepa/README.md)。MV-JEPA让多个context视图预测被hold-out视图的teacher latent，目标是视频表征的跨视角对应，held-out视觉内容不进student/predictor。SCALE4D输出显式米制位置/轨迹，用标定相机在训练/推理中提供可选尺度证据；非对称训练时student相机off。latent一致不等于米制几何，也不等于动作控制；两者不能用相同“多视图loss”替换。

### 完整实验与成本决定

固定v1 §4.2 / PDF第7页：**16 H100 GPU nodes、500k steps、每GPU batch4、每视角48帧224×224、1–3训练视角**。原文未给每node卡数，不推成128卡或虚构GPU小时。§4.6与Experimental Details（PDF第21页）另有2 H100 GPU nodes、global batch64、30k-step自训练比较。§4.1含内部stereo clips，经FoundationStereo/AllTracker与跨anchor一致性标注；公开Table 5明确不含内部clips。

相对单A100/A30或Mac，多节点长训练及不可得数据明显超预算。**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`，继承11月26日终态；无模型/数据下载、无相机fixture、无GPU探跑或自动重试，不写metrics、不接Evolve，也不要求实现才能关闭审查。

### 来源与身份核对

正式v1 PDF SHA256：`291c3fad162b2eee7ee6e9546da173c0bad7500500f92684774088423e77539c`，HTML：`8e900af1b6dc1d8cb6a506a168bfedce08de4b8421bfa3b36c40d823f4a85bd9`。旧官网报告SHA256 `38f4fda96a23cc6a47218d10bf10594366acd720992c7f4ce2aa62fcd87ba33c`保留为不同来源，不声称byte-identical。正式身份byline、方法与成本重新核对；选读§3–4.3、§4.6与Experimental Details，视检首页和Figure 1，不冒称全部附录重审。PDF首次读取25秒超时，随后一次有界原文补取成功，失败记录保留；不是实验探跑。
