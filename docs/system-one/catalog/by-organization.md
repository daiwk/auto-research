# 结构化决策：按机构/公司/学校

论文按第一作者所属机构聚合；产品和社区项目单独标明，避免把开源作者误写成论文机构。

## Tianjin University

- [Jev-GR](../2611.41084-jev-gr/README.md)（2026-11-30，一作Jingyu Li）：catalog分叉loss与合法子节点归一化后seen过滤；高校决策模型应用、无生产A/B，本地仅CPU核，完整实验不复现。

## Sichuan University

- [LoopRoute](../2611.25363-looproute/README.md)（2026-11-19，一作Zeming Yu）：公共state-action重复对触发两步LLM接管，拦截提案不算已执行；CPU控制核不运行模型，不宣传节省磁盘或Agent能力提升。

## Harvard University

- [EgoJev](../2611.24616-egojev/README.md)（2026-11-18，一作Chunggi Lee）：决策概率读出、粗细窗口几何融合与分位数选帧；本地仅CPU后处理，不运行VLM，完整视频实验不复现。

## National University of Singapore

- [Jeveration](../2611.24738-jeveration/README.md)（2026-11-18，一作Yuhe Liu/Qi Li）：共享随机状态协调单次前向图像code生成与两阶段分布匹配；完整四卡多日训练不复现，不冒充TypeSafe官方模型。

## Independent Researcher

- [Typed Inbox](../2610.32955-typed-inbox-protocol/README.md)（2026-10-23，一作Federico Lucca）：脱敏冻结输入、整线程隔离与行动成本阈值；L0协议，未使用私有邮箱或运行模型。
- [When Multiple Choices Are Correct](../2610.29217-jev-multicorrect/README.md)（2026-10-21，一作Rushab Munot）：审计多个正确项的概率不对称及阈值集合恢复；仅CPU评分/校准协议，不复现商业API完整实验。

## Aalto University

- [System One多模态重排](../../multimodal-models/2610.28435-system-one-rerank/README.md)（2026-10-20）：联合查询与图文候选单次前向，读取字母logits完成choice排序；A100小VLM组件诊断，不宣称复现27B完整结果。

## Câmara dos Deputados

- [Jev 葡语 IR](../../foundation-models/2610.23346-jev-portuguese-ir/README.md)（2026-10-16）：独立概率重排与有序相关性判定，明确完整候选覆盖和线性检索指标；本地为 CPU 协议接口，未运行商业模型。

## TypeSafe AI

- [Jev](../implementations.md#official-jev)：官方托管 System One 模型，公开 Choice、Score、Noul 类型化决策协议；内部架构、训练集和权重尚未公开。

## Knowledgator

- [GLiClass](../../foundation-models/2508.07662-gliclass/README.md)（2025-08-11）：把输入文本和动态候选标签共同编码，以一次前向计算输出完整候选分布。

## Nanyang Technological University

- [Prism-1](../../foundation-models/2610.22066-prism-1/README.md)（2026-10-15）：通过隔离 option block 与共享位置保证独立选项分数；本地只有微型模型机制验证，完整模型实验不复现。

## Massachusetts Institute of Technology

- [RLCR](../../post-training/2507.16806-rlcr/README.md)（2025-07-22）：用 proper scoring rule 联合优化正确性和置信度，提供结构化决策的校准训练轴。

## University of Southern California / AWS AI Labs

- [Calibration-Aware RL](../../post-training/2601.13284-calibration-aware-rl/README.md)（2026-01-19）：直接校准决策概率，并要求校准参数只在 validation 上选择。

## 社区独立实现

- [Bespoke Labs — Nimble](https://github.com/bespokelabsai/nimble)：公开 Qwen3.5-9B LoRA、训练数据和配方的 typed-schema logits 模型。
- [TianyuCodings — NanoJev](https://github.com/TianyuCodings/NanoJev)：Qwen3-0.6B + Choice、Boolean、Score 决策头。
- [ConvAI Innovations — Laya](https://github.com/NandhaKishorM/laya)：公开 checkpoint、demo、微调与温度校准路径。
- [TheoLeeCJ — SemIf](https://github.com/TheoLeeCJ/SemIf)：shared-state prefill 与直接 option logits 的工程基线。

这里只列优先集成主干；其他社区作者和项目见[48 项全量快照](../implementation-tracker.md)。社区署名来自公开仓库，不等同于论文第一作者机构。
