# Video models are zero-shot learners and reasoners：用视频生成完成视觉任务

[English](README-en.md)

> 历史论文正式资料补录，`review_only`。成本过高，不复现（审查 DONE）；无本地模型、任务模拟器、CPU能力指标或Evolve算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328v1)；[固定v1全文](https://arxiv.org/html/2509.20328v1) |
| 公司/作者机构 | Thaddäus Wiedemer、Yuxuan Li、Paul Vicol、Shixiang Shane Gu、Nick Matarese、Kevin Swersky、Been Kim、Priyank Jaini、Robert Geirhos；九位均Google DeepMind，按v1首页 |
| 原始首次公开日期 | **2025-09-24 17:17:27 UTC**，arXiv v1；PDF页眉2025-09-25不是首发。abs另列2025-09-29 v2，本次方法审读固定v1；2026-12-02是历史补录日 |
| 原作者开源代码 | [作者项目](https://video-zero-shot.github.io/)提供示例；已读固定论文/项目未找到执行代码仓库，不断言全球未发布；Veo模型与API非本地可得权重 |
| 本地 Adapter / 方法键 | `adapter: null`；`video-zero-shot`；`local_operator: null`，无Evolve集成 |
| 本地复现代码目录 | 无：review-only资料页，不创建模型或算子目录 |

## 原始论文总结

### 背景与主要改动

论文问的是“文本到视频生成器是否已经能通过prompt做视觉任务”，不是给模型新增感知head。把任务图作为首帧，配合文本要求，调用未针对该任务微调的Veo 2/3；任务结果以生成视频中的像素呈现，再按任务提取与评分。作者将例子分为perception、modeling、manipulation、reasoning；62个定性任务不是62个严格同协议benchmark。

```mermaid
flowchart LR
 X[任务图作首帧] --> G[闭源Veo2或Veo3]
 P[任务文字说明] --> G
 G --> V[多次生成8秒视频]
 V --> E[按任务取帧或人工评估]
 E --> S[单次成功与oracle多次覆盖]
```

<!-- paper-figure:start -->
### 原论文关键图

[![Veo3零样本任务概览：原始Figure1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2509.20328v1#page=2)

图片来自[原论文](https://arxiv.org/abs/2509.20328v1)，版权归原作者所有。固定v1第2页完整Figure1和图注直接渲染并目视核验；[来源、裁剪与SHA256](assets/provenance.json)。图为作者定性评估，不是本地成功率。
<!-- paper-figure:end -->

### 核心机制与评估边界

模型不更新权重，不需要输入输出示例；输入任务图也不等于few-shot demonstration。原文§2调用Vertex AI，视频为720p、24FPS、8秒；API含LLM prompt rewriter，作者将整个系统视为黑箱，并对部分任务检查独立LLM无法仅从输入图解题，不能据此声称完全排除了所有系统混杂。

每次生成的成功须由任务判据判断；pass@10表示十个尝试中至少一个成功的oracle覆盖，不是一个真实部署verifier已能找到最好结果。边缘、分割、提取和编辑有不同的取帧、阈值与评分；不可统一成像素MSE冒充完整评估。编辑任务还有人工rating，不是所有任务都按十次样本同一规则处理。

### 论文离线与线上效果

原文§4在边缘检测、分割、对象提取、编辑、迷宫、视觉对称和视觉类比七类任务定量比较Veo 2/3；§3另示62类定性任务。Veo 3呈现广泛但不均匀的零样本能力，很多任务仍低于专用模型；pass@10高于pass@1不等于可部署选择器实现收益。闭源训练数据无法排除基准污染，prompt和视频后处理影响结果。未报告生产线上A/B，也没有本地模型结果。

## 本地复现

### 数据协议与代码映射

只完成原文、机构、日期、来源和成本审读。不调用Veo、不下载任务集、不生成视频；无代码、训练、runner或metrics。不能用画线/颜色替换等确定性变换伪装Veo的感知或推理。

### 同主题比较与边界

[GenCeption](../2607.09024-genception/README.md)用监督数据后训练视频DiT，在干净latent、t=0处单次前向读出任务结果；本篇用闭源模型生成过程做零样本任务求解。[Video models are in-context learners](https://arxiv.org/abs/2611.40122v1)进一步把输入输出示例放进context、权重不变。本篇零样本prompt、GenCeption权重适配、后续纯context ICL是不同机制，不能因都输出像素就混成同一能力证据；VIPE的图像编辑工具循环又是另一个轴。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。Appendix B/Table1列17,640个定量生成视频（跨Veo2/3及任务分支），另744个定性视频（62任务×12），共18,384个；闭源模型/API调用及任务评分均需额外资源。原文未给完整美元/运行时，不套用后来Veo3.1价格，不捏造GPU小时。相对单A100/A30或Mac，完整采样矩阵不在预算内；无付费API、模型/数据下载或探跑，不自动重试或进入实现队列。

### 来源与审读范围

选读固定v1 §2–5、Appendix B/Table1及任务评分/采样段，核验首页和Figure1，非45页全部图例逐项重评。abs时间与PDF排版日期分开；本次是历史补录，不是2026新论文或全文池穷尽。完整来源SHA与关联候选审计在 `docs/research-audits/video-icl-backfill/`。
