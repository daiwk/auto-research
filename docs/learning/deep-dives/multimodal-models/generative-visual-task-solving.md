---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 视频生成器怎样成为视觉任务求解器

[多模态](../index.md) · 更新 2026-12-02 · 4 篇主题资料 / 4 篇重点对照

零样本、视觉提示、上下文示例和任务训练改变不同变量；先核对参数更新与信息边界，再比较能力与成本。本地评价算术不能代替生成模型的成功。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/multimodal-models/generative-visual-task-solving.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：干预：任务文字、视觉表示、输入输出示例或参数更新 · 信息：query、示例和仅评价器可见的目标 · 证据：视频输出、任务误差、oracle上界或教学数组 · 成本：推理次数、提示搜索与骨干适配训练

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Video models are in-context learners](../../../multimodal-models/2611.40122-video-icl/README.md) · [原始来源](https://arxiv.org/abs/2611.40122v1)<br>章节：背景与主要改动、核心公式与统计合同、同主题比较与边界 | 不更新视频模型权重，以输入输出示例检验上下文适配；本地CPU L1仅定义变换、query区域和评分统计，无生成模型或selector。 | 比零样本多出context示例但增加分辨率/跨例干扰；oracle上界不含部署选择能力，完整商业矩阵高成本不复现。 |
| [Video models are zero-shot learners and reasoners](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [原始来源](https://arxiv.org/abs/2509.20328v1)<br>章节：背景与主要改动、同主题比较与边界、完整实验与成本决定 | 不更新Veo权重，经任务图首帧与文字prompt生成视频，再做任务特定评分；七类定量任务与62类定性任务分开，oracle pass@10非已部署selector。 | 不是。这里固定Veo权重，通过生成与prompt解任务；GenCeption监督后训练WAN2.1，并在cleanlatent的t=0取负velocity实现单步感知。权重学习、可得模型与评价协议不同，不可直接排能力名次。 |
| [Video Generation Models are General-Purpose Vision Learners](../../../multimodal-models/2607.09024-genception/README.md) · [原始来源](https://arxiv.org/abs/2607.09024v1)<br>章节：背景与主要改动、同主题比较与边界、完整实验与成本决定 | 监督多任务后训练WAN2.1，以cleanlatent、t=0、负velocity单步感知；dense任务共享RGB/latentL2，sparse learnabletokens+MLP/outputL2；不是纯context ICL。 | 不能。GenCeption换来效率的同时使用监督权重适配、统一编码与稀疏扩展；Veo零样本研究不做这些训练，但需多步生成与任务评分。没有共同模型、数据、训练与测试协议，不能据表格排名通用性。 |
| [Visual prompt engineering for video models](../../../multimodal-models/2607.25537-visual-prompt-engineering/README.md) · [原始来源](https://arxiv.org/abs/2607.25537v1)<br>章节：背景与主要改动、核心公式与搜索协议、论文离线与线上效果、同主题比较与边界、完整实验与成本决定 | 保持逻辑的视觉输入编辑工具链；freeform开环或ACE反馈探索，视频模型权重可保持不变。 | 零样本视频解题直接使用任务图/文本，VIPE额外依赖编辑器与保真filter；两者都无权重更新不等于纯示例ICL，oracle最好样本也不是部署选择器。 |

</div>

## 取舍分析 {#analysis}

### 适配轴与oracle统计单位要分开

Video zero-shot把任务图作首帧、配文字要求，不给输入输出示例；Video ICL在固定权重下新增上下文示例，不能把示例推断与任务后训练混同。前者pass@10是至少一次成功覆盖，后者Appendix F是先按query自身no-op归一、对所有大小n子集取最小MSE期望，再跨query取均值，不是全篇IQM的自动延用。两者都要用GT识别成功/最好样本，因此上界不能冒充不看GT的部署selector。共同的像素输出也不让迷宫pass率与色彩MSE成为可排名单位。本地仅CPU定义核，oracle隔离为统计函数，不向被评估模型提供GT。

对照来源：[video-icl](../../../multimodal-models/2611.40122-video-icl/README.md) · [video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md)

### 固定生成器prompt与后训练感知分别改变什么

零样本Veo研究通过prompt与生成过程求解视觉任务，API与任务后处理属于系统边界，oracle多采样不等于已部署selector。GenCeption则把监督信号写进共享DiT权重，dense表示与sparsetoken决定训练合同，单次前向不等于无训练。后续纯context ICL把示例放入输入而非梯度；VIPE编辑工具循环又改变任务表述。四者可比较信息与计算位置，不用不匹配结果排名。两篇本地均review-only，高成本终态，不造小核。

对照来源：[video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [genception](../../../multimodal-models/2607.09024-genception/README.md)

### 单步推理不能抹掉监督适配与表示合同

零样本Veo研究通过prompt与生成过程求解视觉任务，API与任务后处理属于系统边界，oracle多采样不等于已部署selector。GenCeption则把监督信号写进共享DiT权重，dense表示与sparsetoken决定训练合同，单次前向不等于无训练。后续纯context ICL把示例放入输入而非梯度；VIPE编辑工具循环又改变任务表述。四者可比较信息与计算位置，不用不匹配结果排名。两篇本地均review-only，高成本终态，不造小核。

对照来源：[video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [genception](../../../multimodal-models/2607.09024-genception/README.md)

### 固定权重不代表相同的输入干预或证据口径

Video zero-shot把原任务图与文字直接交给闭源视频系统，以任务专用取帧/判据评分；VIPE先由独立ideator/editor/filter改写输入外观，ACE还用autorater反馈。保留任务逻辑的图像编辑与增加输入输出示例的ICL是不同轴，filter保真也不同于读取测试正确答案的oracle选择。VIPE Figure3应区分整体最佳变体和逐样本oracle上界，VPCT桶投票不能直接推广到Maze/RushHour轨迹。双方均review-only；后者既有高成本终态不重开，历史API价不当现价，不用规则夹具代替生成器。

对照来源：[visual-prompt-engineering](../../../multimodal-models/2607.25537-visual-prompt-engineering/README.md) · [video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### 上下文示例带来的ICL收益与oracle多次采样收益为何不能都记作可部署能力？ {#cross-cross-video-icl-backfill-context-vs-oracle}

??? note "展开答案与例子"

    **答案：** ICL比较相同任务在不同context下的模型误差；oracle还额外使用GT在候选中识别最好输出，描述可得上界而非部署选择。zero-shot的pass@10与ICL的归一MSE也不同单位，必须分开协议、selector权限和真实调用成本。

    **教学例子：** 教学例：增加示例让好视频更常出现，与十次生成后由GT挑中其中一段，是两种改善来源；一个无GT用户未必能实现第二种。

    对照来源：[video-icl](../../../multimodal-models/2611.40122-video-icl/README.md) · [video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md)

### 本篇与GenCeption都输出视觉结果，区别只是调用次数吗？ {#cross-cross-video-icl-video-zero-shot}

??? note "展开答案与例子"

    **答案：** 不是。这里固定Veo权重，通过生成与prompt解任务；GenCeption监督后训练WAN2.1，并在cleanlatent的t=0取负velocity实现单步感知。权重学习、可得模型与评价协议不同，不可直接排能力名次。

    **教学例子：** 教学例：GenCeption用带深度标注数据更新DiT，即使推理只一次，也不是Veo的零样本prompt实验。

    对照来源：[video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [genception](../../../multimodal-models/2607.09024-genception/README.md)

### 单步感知是否证明比固定视频生成器的零样本方式更通用？ {#cross-cross-video-icl-genception}

??? note "展开答案与例子"

    **答案：** 不能。GenCeption换来效率的同时使用监督权重适配、统一编码与稀疏扩展；Veo零样本研究不做这些训练，但需多步生成与任务评分。没有共同模型、数据、训练与测试协议，不能据表格排名通用性。

    **教学例子：** 教学例：有深度监督的单步模型误差更低，不证明它在从未训练过的新输出约定上比context示例更强。

    对照来源：[video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [genception](../../../multimodal-models/2607.09024-genception/README.md)

### 零样本视频解题与VIPE都不更新视频模型权重，为什么仍不是同一种方法？ {#cross-cross-video-icl-backfill-vipe}

??? note "展开答案与例子"

    **答案：** 零样本直接从任务图和文字生成答案视频；VIPE先调用图像编辑工具改变输入表示并检查保真，ACE还使用任务反馈探索。固定权重只描述参数轴，不能抹掉外部工具、输入干预和选择信号的差别。

    **教学例子：** 教学例：原线稿直接生成20次视频属于重复采样；先把同位置斜坡改成木板再生成，额外引入保真编辑；给定多个输入输出示例学习新映射又是另一轴。

    对照来源：[visual-prompt-engineering](../../../multimodal-models/2607.25537-visual-prompt-engineering/README.md) · [video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-02** · 历史正式资料补录：区分直接零样本生成、任务保真输入编辑与纯context示例学习；显式保留oracle/多数投票边界。两篇均review-only，无本地能力结果；VIPE继承既有高成本DONE不复现，不重开实验。

涉及：[visual-prompt-engineering](../../../multimodal-models/2607.25537-visual-prompt-engineering/README.md) · [video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md)

**2026-12-02** · 单步推理不能抹掉监督适配与表示合同。历史补录与高成本审查完成，不作新能力证据。

涉及：[video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [genception](../../../multimodal-models/2607.09024-genception/README.md)

**2026-12-02** · 固定生成器prompt与后训练感知分别改变什么。历史补录与高成本审查完成，不作新能力证据。

涉及：[video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [genception](../../../multimodal-models/2607.09024-genception/README.md)

**2026-12-02** · 补录生成式视觉任务求解的历史正式资料，区分零样本、上下文适配与GT oracle上界；CPU定义核不升级为视频模型能力，完整campaign高成本审查结案。

涉及：[video-icl](../../../multimodal-models/2611.40122-video-icl/README.md) · [video-zero-shot](../../../multimodal-models/2509.20328-video-zero-shot/README.md)

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 4 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [Video models are in-context learners](../../../multimodal-models/2611.40122-video-icl/README.md)
- [Video models are zero-shot learners and reasoners](../../../multimodal-models/2509.20328-video-zero-shot/README.md)
- [Video Generation Models are General-Purpose Vision Learners](../../../multimodal-models/2607.09024-genception/README.md)
- [Visual prompt engineering for video models](../../../multimodal-models/2607.25537-visual-prompt-engineering/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/multimodal-models/generative-visual-task-solving.md) · [返回全部精读卡片](../index.md)
