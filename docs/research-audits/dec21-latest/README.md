# 2026-12-21 最新论文选题与低成本机制交付

本批从上轮水位的 12 月 17 日 overlap 继续扫描到 12 月 21 日。三次真实定时发现工作流均成功，arXiv API 查询矩阵取尽，公告页解析到 12 月 18 日。最新数据中 12 月 17 日有 620 个去重候选身份，候选数不等于已发表新论文数，也不等于已审方法数。

全局审查水位仍为 **2026-12-18**。本批是最新论文 intake，保留了扫描、选题、原文、成本和实现证据，未把有限增量误写成全来源闭环。下一次完整闭环需要从 12 月 17 日继续重叠。

## 处置结果

| 处置 | 数量 |
| --- | ---: |
| CPU L1 低成本机制 | **6** |
| 高成本 review-only | **3** |
| CPU 诊断 | **18 次**，每项 seeds 42、43、44 |
| 模型、训练数据、付费 API、CUDA | 0 |

6 个实现覆盖推荐/广告、后训练、基础模型和 Agent。Meta 的 `Curse of Corpus` 优先审查了 verifier 指标的 corpus/position shortcut。Google 的化学 Agent、长上下文 Closed-Book Thinking 和移动 KV 运行时按原文配置直接成本结案。

## 来源覆盖

- [三次定时发现运行与覆盖回执](source-coverage.json)
- [候选元数据和去重队列](metadata-index.json)
- [固定 PDF SHA256 回执](primary-source-receipts.json)
- [实现范围](task-scope.json) · [review-only 处置](review-only-decisions.json)
- [验证记录](verification.json)

arXiv 公告页在本次真实捕获中解析到 12 月 18 日，12 月 19–21 日没有返回更晚公告。官方 Google/Meta 目录保留为召回信号，身份、机构和方法结论只写入固定原文证据支持的项目。

## 低成本实现

| 论文 | 本地机制 |
| --- | --- |
| [AgreRank](../../recommendation-components/2612.27849-agre-rank/README.md) | sparse–dense consensus、weighted centroid、geometric gating |
| [APEX](../../post-training/2612.28864-apex-projection/README.md) | verifier density-ratio projection and KL coordinate |
| [ReBasis](../../foundation-models/2612.27979-rebasis-compression/README.md) | factorized recurrent state expand–read–compress |
| [VAM](../../agent-research/2612.29081-vam-memory-selection/README.md) | trajectory-grounded presence–absence memory value |
| [Self-Induced Livelock](../../agent-research/2612.29384-livelock-governor/README.md) | bounded no-progress governor |
| [Curse of Corpus](../../post-training/2612.29403-curse-corpus/README.md) | stratified first-error hazard metric |

每项均为 CPU L1 机制诊断。合成输入、三种子和控制项证明代码路径，不能替代原论文完整模型、公开 benchmark、线上实验或 Agent 能力评测。

## 成本结案

[Google NMR agent](../../agent-research/2612.28288-google-nmr/README.md)、[Closed-Book Thinking](../../foundation-models/2612.28085-closed-book-thinking/README.md) 和 [Contention-Aware KV](../../foundation-models/2612.27983-contention-aware-kv/README.md) 均审查 DONE。它们需要 Gemini/化学仿真、27B/31B SFT+RL 与 KV kernel，或移动设备运行时和 GPU IPC。没有下载大模型、调用 API 或伪造 CUDA 回执。

## 接续

全局 watermark 仍以 `docs/paper-discovery-watermark.json` 为准。新版本、真实优先机构证据和生产证据出现时按新证据重开，不自动重试已结案项目。
