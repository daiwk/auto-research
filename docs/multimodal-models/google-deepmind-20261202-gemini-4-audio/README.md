# Gemini 4 Audio：实时语音与翻译的正式评测边界

[English](README-en.md)

> 正式模型卡及两份评测报告的 review-only 收录。无本地模型、API、通用 scorer 或能力实现；完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 正式材料链接 | [Gemini 4 Audio (Live, Live Translate) 模型卡](https://deepmind.google/models/model-cards/gemini-4-audio/)；[Live 评测报告](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf)；[Translate 评测报告](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf) |
| 公司 / 作者机构 | Google DeepMind（模型卡企业署名）；[公告](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)署 Bo Li、Evan Crew / Gemini Audio Team，不把公告 byline 当作报告作者列表 |
| 原始首次公开日期 | 模型卡明确 **2026-12-02**，日精度；公告同日。未披露精确首发 UTC，报告标 December 2026；存储 last-modified 不是首发时间 |
| 原作者开源代码 | 未找到本模型训练/评测完整执行源码或开放权重；API 分发、引用开源 benchmark 和产品演示不是源码发布 |
| 本地 Adapter / 方法键 | `adapter: null`；`multimodal-models:gemini-4-audio`；无 Evolve |
| 本地复现代码目录 | 无，review-only；不创建虚构 benchmark scorer |

## 原始论文总结

### 背景与主要改动

材料描述 Gemini 4 Live 的实时多模态对话、思考档位与主动视频，以及 Live Translate 的流式语音翻译。模型卡声明主要基于 Gemini 3 Pro 并扩展 Gemini 4 Hydrogen 能力，训练数据/硬件细节引用既有卡片，不能据这些材料重构新训练算法。它是新正式评测材料，而不是本地可复现的通用注意力或优化器方法。

### 核心评测合同

Live 评测报告第 2 页：production checkpoints、默认采样、single-attempt pass@1。OmniInteract 按论文协议和官方计分评估 production API，对手成绩引用原论文；ProactiveVideoQA 只取 WEB/EGO，占完整集 82.7% turns，其他子集因合规省略，文本提示合成音频后送入流式 API。不能把这个子集成绩称为完整全数据集比较。

Translate 报告第 2–3 页：5 系统，每系统 1,500 speech segments，FLORAS、ACL 60/60、MCIF，共 12 language pairs。内部实现公开 benchmark，分别量化 AutoMQM 翻译质量、UTMOSv2 自然度、WavLM speaker similarity/相邻 chunk consistency，以及 VAD start offset 和需词对齐的 S2S ASR-StreamYAAL。指标被报告不等于源码、原始输出和所有实现细节已发布。

<!-- paper-figure:start -->
### 原报告关键表

[![Translate 报告第 3 页：质量、声音和延迟](assets/paper-figure-3.png)](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=3)

正式报告整页直接渲染，表头、单位和完整说明已目视检查。[来源与 SHA256](assets/provenance.json)。版权归 Google；不是本地测量。
<!-- paper-figure:end -->

### 论文离线与线上效果

Translate 表中 Gemini 4 与 3.5 的 AutoMQM 为 .64/.54，start offset 为 1.83/3.20 秒，但持续 S2S YAAL 为 4.81/4.00 秒：开始更快不意味着逐词延迟也更低。Live 报告 OmniInteract Global IA-QTF1 为 .620，对手数字来自其原论文，不是统一重跑。产品部署与 partner prototype 有披露，未报告有对照生产流量的量化线上 A/B；不把 rollout 公告当 A/B。

## 本地复现

### 审查边界与代码映射

无实现、无付费 API、无音频/视频或权重下载。公开材料未完整指定 AutoMQM 内部实现、音频切块/对齐与全部原始输出，故不按名字拼装一个通用 scorer 并称复现。也不以无语音模型的时间戳减法代替实时语音能力。

### 同主题比较与边界

实读同属 `world-state-actions` 的 [RSLiveBench-UAV 中英正文](../2611.14953-rslivebench-uav-protocol/README.md)。RSLiveBench 的 live 指新采 UAV 场景、滚动窗与答案禁运；Audio 的 live 指连续输入与及时输出。数据新鲜度不等于系统响应时延；前者部分协议 scorer 也不能代替后者 production API、音质和语义翻译评测。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。Translate 至少需 5×1,500=7,500 段系统输出，另有 learned speech scorers、语音识别/词对齐和内部实现；Live 还有三套评测及流式视频、受控 listener/arena 评估。闭源模型不能在单 A100/A30 或 Mac 上本地复训，完整 API/人工矩阵费用和总时长未披露，不编造美元预算。既不下载大资源，也不探跑以证明昂贵；无自动重试/实现队列。

### 原文审读与版本

实读完整模型卡、Live 报告第 2–6 页、Translate 第 2–5 页并目视核表。Live PDF SHA256 `77f892ee97ffe09e9a317b06753841e48d8255f62569752e44250179ddc04e0c`；Translate `2d9289acc91ffcbbb1ab7a617147d3c2fa0b77f5b0288359c84fc9bffec01d75`。模型卡可更新，当前 HTML 指纹保留在本批审计，不虚构编号版本。
