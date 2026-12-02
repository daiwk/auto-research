# 生成式视觉任务求解

[English](../en/multimodal-models/visual-task-solving.md)

视频模型不只可以生成好看的内容，也可以把感知、变换和推理的答案输出为像素。
这个方向放在“多模态大模型”下，与世界建模相关但不等同：生成一个任务答案，不必然涉及动作条件或闭环控制。

## 四条路线，不是一张能力排行榜

| 路线 | 代表论文 | 改变什么 | 本库证据 |
| --- | --- | --- | --- |
| 上下文示例 | [Video ICL，2026-11-29](2611.40122-video-icl/README.md) | 给冻结模型输入—输出示例，不更新权重 | CPU色彩变换、query区域和统计评价组件；未生成视频 |
| 视觉提示工程 | [VIPE，2026-07-28](2607.25537-visual-prompt-engineering/README.md) | 通过外部编辑/筛选改变输入的视觉表示，ACE可用任务反馈 | 正式文献与成本审查，未实现工具循环 |
| 任务训练适配 | [GenCeption，2026-07-10](2607.09024-genception/README.md) | 监督后训练视频生成骨干，改成单步感知 | 正式文献与成本审查，未训练骨干 |
| 零样本求解 | [Video Zero-Shot，2025-09-24](2509.20328-video-zero-shot/README.md) | 任务图和文字提示直接调用冻结视频生成器 | 正式文献与成本审查，未调用Veo |

四篇完整实验均为 **成本过高，不复现（审查 DONE）**，不自动重试。
一个CPU evaluator不代表商业模型的ICL能力已复现；oracle best-of-N读取目标得到的是评价上界，不是部署时可用的选择器。
不同模型、任务、评分器与采样预算下的原文数字不直接排名。

## 更早的相关工作

本轮有界核查8条历史关联线索，不表示穷尽全部历史。上表中3篇是历史正式补录；其余区分如下：

| 工作 | 为什么相关 | 收录状态 |
| --- | --- | --- |
| [Frozen Forecasting，2025-07-18](2507.13942-frozen-forecasting/README.md) | 冻结特征上的未来轨迹与分布评价，不是视频示例学习 | 已有正式条目，本轮仅建立关联 |
| [From Generation to Generalization，2025-06-08](https://arxiv.org/abs/2506.07280v1) | 视频扩散的少样本LoRA适配，需要参数更新 | 仅外部参考，未新增正式实现或复现结论 |
| [Video Diffusion Transformers are In-Context Learners，2024-12-14](https://arxiv.org/abs/2412.10783v1) | 示例条件与任务适配，不能只看标题就当无更新ICL | 仅外部参考 |
| [Video In-context Learning，2024-07-10](https://arxiv.org/abs/2407.07356v1) | 自回归示例续写与scaling的早期路线 | 仅外部参考 |
| [Video Prediction Models as Rewards for Reinforcement Learning，2023-05-23](https://arxiv.org/abs/2305.14343v1) | 潜空间视频似然可作RL reward；是另一用途，不是ICL | 仅外部边界参考 |

逐条固定版本、首发时间、机构与来源指纹见[关联核查记录](../research-audits/video-icl-backfill/related-paper-review.json)。
“仅外部参考”不等于本库已实现，不据此产生待交付队列。

## 如何阅读与复用

- [主题学习卡](../learning/paths/multimodal-models/generative-visual-task-solving.md)：从参数更新、输入信息与评分边界入手。
- [同主题深读](../learning/deep-dives/multimodal-models/generative-visual-task-solving.md)：对比四篇的干预、证据和成本。
- [Video ICL本地组件](2611.40122-video-icl/README.md)：只处理调用方显式提供的RGB数组与误差，不负责调用视频模型，也不进入Evolve能力排名。

## 这次为何补录

Video ICL的元数据此前已被抓取，但没有正式目录条目或实质审查终态，不能因“旧v1/已抓取”跳过。
现已把来源去重、正式收录、方法审查、组件执行与完整实验状态分开，并增加手工排除记录的核对门。
另有2条Google历史优先线索和1条领域适用性线索仍明确待核；它们不是本主题已完成的论文，
也不以此推进全库水位。[有界审计](../research-audits/video-icl-backfill/capture-vs-catalog-audit.json)和
[待核清单](../research-audits/video-icl-backfill/open-followups.json)保留具体理由。
