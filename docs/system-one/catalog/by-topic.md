# 结构化决策：按主题

## 生成式推荐

- [Jev-GR](../2611.41084-jev-gr/README.md)：只在catalog分叉位置计loss，先对全部合法子节点归一化再去掉seen分支；本地仅外部logits上的CPU机制，不加载2B模型或声称工业上线。

## 决策模型与LLM协作

- [LoopRoute](../2611.25363-looproute/README.md)：默认决策模型与循环触发LLM接管分离，严格只按真实环境执行更新计数；本地为CPU控制核，不运行Jev/LLM或完整Agent评测。

## 视觉生成与编辑

- [Jeveration](../2611.24738-jeveration/README.md)：把联合图像生成转换为共享随机状态下的一次前向code决策；完整分布匹配/纠正训练成本过高，不复现，不提供伪生成器。

## 多模态检索

- [EgoJev](../2611.24616-egojev/README.md)：读出时间片决策概率、组合粗细窗口并按逆CDF分位数选帧；仅实现显式概率后处理，不将CPU夹具当成视频证据检索能力。

## 检索判定与重排评测

- [System One多模态重排](../../multimodal-models/2610.28435-system-one-rerank/README.md)：联合图文候选的首答案位置choice logits，单次真实VLM前向后稳定排序；仅小模型接口诊断，完整27B实验不复现。
- [Jev 葡语 IR](../../foundation-models/2610.23346-jev-portuguese-ir/README.md)：Choice 保留原始有序 qrels，Noul 独立概率收齐所有批次后排序；提供线性 nDCG/MRR、κ 和 τ-b，fixture 不冒充模型能力。

## 类型化决策协议

- [Typed Inbox](../2610.32955-typed-inbox-protocol/README.md)：冻结脱敏输入、整线程隔离与validation行动成本阈值；仅L0协议，不实现邮箱模型或原文类别分层CV。
- [TypeSafe Jev](../implementations.md#official-jev)：Choice、Score、Noul 三类问题共享状态输入，返回机器可直接消费的概率化结果。

## 动态候选分类

- [Prism-1](../../foundation-models/2610.22066-prism-1/README.md)：隔离选项 block 并共享位置，验证重排与新增无关项后的分数不变性；仅独立机制组件，不是 Jev checkpoint 复现。
- [GLiClass](../../foundation-models/2508.07662-gliclass/README.md)：候选标签在运行时提供，文本与候选发生显式交互后统一归一化。
- [Bespoke Nimble](https://github.com/bespokelabsai/nimble)：在 Qwen3.5-9B 上训练 typed-schema logits，公开 checkpoint、数据与配方。
- [NanoJev](https://github.com/TianyuCodings/NanoJev)：在 Qwen3-0.6B 上训练 Choice、Boolean、Score 决策头。
- [Laya](https://github.com/NandhaKishorM/laya)：训练类型化决策模型，并公开温度校准路径。

## 并行约束解码与服务

- [SemIf](https://github.com/TheoLeeCJ/SemIf)：一次 shared-state prefill 后读取候选 logits，是工程路线而非训练式 Jev 复现。
- [openjev-sglang](https://github.com/ekzhang/openjev-sglang)：以 SGLang 验证并行约束解码的 GPU serving。
- 其余轻量 wrapper 见[社区实现全量快照](../implementation-tracker.md#decode-routes)。

## 扩散语言模型决策

- [DiffusionGemma / vLLM 等路线](../implementation-tracker.md#diffusion-routes)：探索非自回归并行决策，必须与训练 decision-head 路线分别评测。

## 概率校准与置信度

- [When Multiple Choices Are Correct](../2610.29217-jev-multicorrect/README.md)：分离候选份额与独立正确概率，用集合恢复、五拷贝差距及ECE审计；验证集拟合阈值、test不重选，未调用商业模型。
- [RLCR](../../post-training/2507.16806-rlcr/README.md)：将 proper scoring rule 纳入训练奖励，抑制无差别过度自信。
- [Calibration-Aware RL](../../post-training/2601.13284-calibration-aware-rl/README.md)：直接优化决策概率校准，并隔离 validation 与 test。

## 选择性预测与拒答

- 当前统一协议已经报告 coverage 与 selective accuracy，但尚缺公开、多难度、可比较的 abstention benchmark；列为 [P1 缺口](../lineage.md#selective-prediction)。
- [jev-ood-calibration](https://github.com/scienthoon/jev-ood-calibration) 是后续 OOD 与 coverage-risk 对照候选。

## 结构化评分、路由与风控

- Score 与 Noul 已进入 typed contract 和本地 provider；下一步需要增加有序评分、布尔风险决策和成本敏感路由的公共数据协议。
