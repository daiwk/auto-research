---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 少看、晚看还是再看：把视觉预算放到正确阶段

[多模态](../index.md) · 更新 2026-11-30 · 20 篇主题资料 / 10 篇重点对照

视觉预算不只有token数。StackTok选择已编码证据，PACE提前分配输入分辨率，ViMoD保留可恢复细节，Frames-on-Demand按需取帧，AdaLoop多算已有视觉状态，OmniKVQuant减少每份cache的位宽。必须同时追踪信息是否还在、哪段成本已支付。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/multimodal-models/visual-evidence-budget.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：介入阶段：输入编码前、编码后、生成中、cache存储 · 信息去向：丢弃、聚合、外存保留、重新读取 · 适应条件：问题相关性、覆盖、已生成文本、稳定停止 · 预算对象：token数、峰值存储、视觉循环、低位表示

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [StackTok: Accelerating VLMs Inference with Budget-Adaptive Visual Token Selection](../../../multimodal-models/2609.16841-stacktok/README.md) · [原始来源](https://arxiv.org/abs/2609.16841)<br>章节：背景与主要改动、核心公式与实现对应、复现边界 | 以query relevance为目标，按预算调节coverage约束，在选择准则之间切换。 | 相关性与覆盖不能只留一项；本地是单crop reference selector，未加载论文五个VLM，不能进入能力排名。 |
| [PACE: A Unified Condense-and-Extract Paradigm for Fast VLM Inference](../../../reproductions/2608.27206-pace-vlm/README.md) · [原始来源](https://arxiv.org/abs/2608.27206)<br>章节：背景与主要改动、核心公式、复现边界 | PACE的APC用浅层preview自适应缩放图像，DDAE再按置信融合语言与视觉注意力做抽取。 | 编码前缩放与编码后选token节省不同环节；真实checkpoint smoke主要跑APC，DDAE仍为独立公式/单测证据。 |
| [Look Back, Think Ahead: Visual Memory on Demand for Efficient Multimodal Reasoning](../../../multimodal-models/2610.12060-vimod/README.md) · [原始来源](https://arxiv.org/abs/2610.12060)<br>章节：背景与主要改动、核心公式、数据协议与结果、代码映射与边界 | DART保留Coarse KV与原始Fine KV，TRACE按因果文本状态HOLD或替换细节工作集。 | 可恢复不等于Fine KV不占内存；已有真实checkpoint及CUDA梯度诊断，但适配模型范围需按README限定。 |
| [Caption-once, Frames-on-Demand: Visual-Need Routing for Budget-Aware Agentic Long Video Understanding](../../../foundation-models/2609.11899-frames-on-demand/README.md) · [原始来源](https://arxiv.org/abs/2609.11899)<br>章节：背景与主要改动、复现边界 | 先建立一次caption memory，仅在文字证据不足时用固定预算回看相关视频帧。 | 文字索引可能遗漏细节，门控错误会漏看；本地确定性caption/query gate未运行长视频VLM或学得路由器。 |
| [AdaLoop: Thinking with the Vision Encoder](../../../foundation-models/2610.21323-adaloop-vision/README.md) · [原始来源](https://arxiv.org/abs/2610.21323)<br>章节：背景与主要改动、核心公式、结果与独立对照 | 以问题向量调制共享冻结视觉块，循环更新视觉状态，将额外计算投入视觉侧。 | 循环增加处理机会而非新增原始证据；完整多臂训练成本过高未复现，当前随机token梯度诊断。 |
| [OmniKVQuant: KV Cache Quantization for Omni-LLMs](../../../foundation-models/2609.11582-omnikvquant/README.md) · [原始来源](https://arxiv.org/abs/2609.11582)<br>章节：背景与主要改动、复现边界 | key按短时间窗设量化范围，value按模态独立旋转，降低KV表示位宽。 | 压缩cache数值与减少cache条目不同；本地2-bit NumPy reference无真实GPU kernel加速证据。 |
| [Rethinking in Spikes: Mitigating Hallucinations in MDLMs with Step-Aware Decoding](../../../multimodal-models/2611.12901-steprefine/README.md) · [原始来源](https://arxiv.org/abs/2611.12901v1)<br>章节：核心公式、数据协议与代码映射、结果与复现边界 | 相对已完成历史变化窗口检测mask平均熵尖峰，在mask位置用概率加权embedding额外refine，以新到旧KL稳定度停止，并把k次额外前向计入t-1-k索引。 | 改变的是扩散token语义计算而非多取新图像或重跑视觉encoder；不同于视觉AdaLoop的循环状态。CPU公式不含MDLM、图像或remasking闭环，不证明幻觉benchmark改善。 |
| [C²-Routing: Complementary Cropping and Compression for Efficient Vision-Language Inference](../../../multimodal-models/2611.14469-c2-routing/README.md) · [原始来源](https://arxiv.org/abs/2611.14469)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 在裁剪/整图压缩之间先提议动作，再用原/缩输入联合正确性H−B与validation固定FLOPs比决定是否回退。 | PACE依据图像语义密度/局部细节分配budget并融合注意力选token；C²额外建模信息减少相对原图造成的正确率损益。本地没有学习风险头，不能以代数门控宣称超越PACE checkpoint结果。 |
| [Memryoshka: Adaptive-Fidelity Video Memory for Streaming VLMs](../../../foundation-models/2611.35456-memryoshka/README.md) · [原始来源](https://arxiv.org/abs/2611.35456v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、同主题比较与边界 | 问题未知时把视觉token写成嵌套码，共享价格分配帧/token/精度；存储和读出预算分离。 | ViMoD保留原Fine KV供生成中回取，Memryoshka截去的旧bit永久消失；前缀期望重建误差最优不保证QA最优。本地只数值codec/price核，无视觉encoder或reader。 |
| [Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs](../../../foundation-models/2611.35551-four-token-waldo/README.md) · [原始来源](https://arxiv.org/abs/2611.35551v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 四个连续prefix通过SFT引导冻结VLM，一轮提出全部crop，下一轮并行检查，再聚合。 | ViMoD生成中按需恢复Fine KV；Waldo一次承诺crop后真实重新编码，固定的是三轮拓扑而非crop。小prefix参数并不免去8×A100训练配方；仅审查不实现替代crop能力。 |

</div>

## 取舍分析 {#analysis}

### token变少时，先问原始细节还在哪里

PACE在编码前缩放可能已改变可见细节，StackTok从编码结果中按问题和覆盖选取；ViMoD则明确保留Fine KV，并在生成中恢复所需工作集。Frames-on-Demand保留的是可回看的视频与文字索引。它们的“少看”并不等价：能否恢复，取决于是否还保存原证据以及有没有可执行的回读路径。

对照来源：[pace-vlm](../../../reproductions/2608.27206-pace-vlm/README.md) · [stacktok](../../../multimodal-models/2609.16841-stacktok/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md) · [frames-on-demand](../../../foundation-models/2609.11899-frames-on-demand/README.md)

### 活动工作集、峰值内存与额外计算应分开记账

ViMoD较小的活动细节集不自动意味着原始Fine KV已从存储中消失；OmniKVQuant处理的是每份KV的数值位宽与误差。AdaLoop再从另一轴增加视觉循环，以计算换更有问题针对性的表示。若只报token减少率，会同时漏掉存储、回读和循环开销，无法判断实际设备预算是否满足。

对照来源：[vimod](../../../multimodal-models/2610.12060-vimod/README.md) · [omnikvquant](../../../foundation-models/2609.11582-omnikvquant/README.md) · [adaloop-vision](../../../foundation-models/2610.21323-adaloop-vision/README.md)

### 同样是多算一次，token软化与视觉循环不能按次数等同

StepRefine在多模态扩散的mask token输入上保留概率加权语义，以新||旧KL决定停止并从总NFE扣预算。视觉AdaLoop则按问题调制冻结视觉块、循环更新视觉状态，额外计算主要在视觉侧。两者都不因多次计算就获得新的原始图像证据；比较前先追踪计算阶段、状态、停止信号和完整生成成本，不能把公式误差当幻觉减少。

对照来源：[steprefine](../../../multimodal-models/2611.12901-steprefine/README.md) · [adaloop-vision](../../../foundation-models/2610.21323-adaloop-vision/README.md)

### 信息保留策略与是否值得回退，是两层不同判断

PACE的APC/DDAE问如何分配视觉预算和保留证据，C²-Routing问当前缩减相对原图是否产生可补救伤害以及节省是否值得。高缩减错误率可能来自两边共同失败，也可能被缩减收益抵消；因此不能用错误率代替H−B。实际收益还依赖外部风险预测校准与validation固定策略，公式正确并不表示已训练可靠路由。

对照来源：[c2-routing](../../../multimodal-models/2611.14469-c2-routing/README.md) · [pace-vlm](../../../reproductions/2608.27206-pace-vlm/README.md)

### 变粗与可恢复细节，是两种不同承诺

实读ViMoD：DART形成持久Coarse KV但原Fine KV保留，TRACE按已生成文本的因果状态HOLD或替换活动细节集；少激活不代表少存。Memryoshka在未来问题未知时把token编码成Gaussian区间均值重建的PCA前缀，涨价只允许截断或删除，已经删去的bit不可由读出恢复。它以长期存储换时间覆盖，ViMoD以Fine KV保留换按需精读。两者预算不可直接相乘：Memryoshka的e(r)只度量Gaussian/PCA surrogate，固定价最优也只是utility减字节价，不是问答最优。真实精度还需编码器、检索与冻结reader。此次只有CPU小数值codec和price/header检查，完整7B长视频矩阵高成本不复现，不借ViMoD已有CUDA证据。

对照来源：[memryoshka](../../../foundation-models/2611.35456-memryoshka/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

### 固定轮数，不等于固定证据或低训练成本

Waldo将候选区域的决策集中在第一次生成，Inspect各分支共享Turn1 KV却不互相顺序读出，Aggregate再看所有局部发现；训练的四个连续prefix引导这个VLM策略。ViMoD则保留原Fine KV，让TRACE在生成途中根据因果隐状态更新工作集。两者的证据访问和学习方式不同：一个提前承诺后并行重新编码，一个按后续需求恢复已保留细节。四个prefix只有20.5–28.7KB不代表只需四token计算，冻结backbone仍参与prefix训练；原配方8×A100、1400三轮轨迹和平均9.2crop。此次明确高成本review-only，不用gold框、固定网格或genericDAG替代搜索，不借其他论文GPU凭据，不把终态决定重新挂TODO。

对照来源：[four-token-waldo](../../../foundation-models/2611.35551-four-token-waldo/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### ViMoD只激活少量Fine KV，就一定比KV量化更省峰值内存吗？ {#cross-active-versus-resident-cache}

??? note "展开答案与例子"

    **答案：** 不能这样推出。ViMoD仍保留原Fine KV以便恢复，活动工作集小与全部驻留状态小不同；OmniKVQuant降低每份cache的位宽，又有旋转、量化和解包代价。比较要测同输入下的存储位置、峰值内存及端到端延迟，不能将工作集比例与bit数直接相乘当结果。

    **教学例子：** 教学例子：桌面只摆一本书不代表仓库其余书已消失；把每本书压缩存储则是另一种节省，取书也有成本。

    对照来源：[vimod](../../../multimodal-models/2610.12060-vimod/README.md) · [omnikvquant](../../../foundation-models/2609.11582-omnikvquant/README.md)

### PACE把图像先缩小，与StackTok选择token、ViMoD按需回读细节，信息损失发生在同一位置吗？ {#cross-shrink-before-encode-versus-recover}

??? note "展开答案与例子"

    **答案：** 不同。PACE的APC可在完整编码前改变图像预算，StackTok面对已编码token，ViMoD明确保留原Fine KV供后续读取。已在低分辨率输入中消失的信息，不能只靠末端选择规则恢复。不同阶段的压缩既影响质量，也决定哪些编码成本已经支付。

    **教学例子：** 教学例子：小字在缩图后不可辨，与高分辨率已编码但暂未激活，是两种状态；后者才可能沿已有细节cache回读。

    对照来源：[pace-vlm](../../../reproductions/2608.27206-pace-vlm/README.md) · [stacktok](../../../multimodal-models/2609.16841-stacktok/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

### AdaLoop多循环一次，是否就等于Frames-on-Demand多读取一帧？ {#cross-more-processing-versus-more-evidence}

??? note "展开答案与例子"

    **答案：** 不是。AdaLoop用共享视觉块继续处理已有状态，问题调制可改变表示；Frames-on-Demand在需要时取得额外帧证据。多计算不必带来新观测，多观测也不保证被正确利用。不能把循环次数、帧数和答案稳定性混成同一种“看得更多”，更不能用gold决定部署停止。

    **教学例子：** 教学例子：反复分析一张模糊截图，与取回视频中另一张更清晰的帧，增加的信息条件并不相同。

    对照来源：[adaloop-vision](../../../foundation-models/2610.21323-adaloop-vision/README.md) · [frames-on-demand](../../../foundation-models/2609.11899-frames-on-demand/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

### StepRefine和视觉AdaLoop都多算几次，为什么不能只比循环次数？ {#cross-soft-token-versus-visual-loop}

??? note "展开答案与例子"

    **答案：** 计算对象、每次成本和预算记账不同。StepRefine重算软token语义并扣减固定去噪预算；AdaLoop循环视觉状态并通过问题条件调制。应核对真实backbone与端到端预算，而不是把两次循环视为等算力。

    **教学例子：** 教学例：StepRefine在t=16额外2次应下移到13；AdaLoop的2次视觉块循环不对应这个去噪索引，也不会自动获得新图像。

    对照来源：[steprefine](../../../multimodal-models/2611.12901-steprefine/README.md) · [adaloop-vision](../../../foundation-models/2610.21323-adaloop-vision/README.md)

### 一个缩减输入的错误率很高，为什么不能仅据此否定PACE式预算或强制C²回退？ {#cross-cross-visual-budget-versus-fallback-risk}

??? note "展开答案与例子"

    **答案：** 还需比较同题原图是否也错，以及缩减是否曾改善。预算是输入证据选择，回退风险是原/缩正确性差；共同失败不会被原图修复。两类机制的真实checkpoint范围与本地L1证据也不能混排。

    **教学例子：** 教学例：缩减在90%题上错，但原图也在同90%错，H=B=0；回退只增加计算，不改善期望正确率。

    对照来源：[c2-routing](../../../multimodal-models/2611.14469-c2-routing/README.md) · [pace-vlm](../../../reproductions/2608.27206-pace-vlm/README.md)

### 保留可截断嵌套码，是否等于仍可恢复所有Fine KV？ {#cross-cross-nov30-memryoshka}

??? note "展开答案与例子"

    **答案：** 不等于。嵌套码保证当前保存前缀能逐级解码，涨价时只截断无需旧帧；已经删去的bit不能复活。ViMoD保留完整Fine KV，付出存储成本换取后续细节恢复。

    **教学例子：** 教学例：保存128bit前缀后不能回答原4096bit码才能区分的细节；ViMoD若原Fine KV仍驻留，则可能再读取相应区域，但仍需可靠路由。

    对照来源：[memryoshka](../../../foundation-models/2611.35456-memryoshka/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

### Waldo固定三轮与ViMoD动态回取，是否都只是同一种裁图工具？ {#cross-cross-nov30-four-token-waldo}

??? note "展开答案与例子"

    **答案：** 不是。Waldo定义了prefix学习、一次提出全部crop、并行Inspect和联合Aggregate；ViMoD定义了保留Fine KV与生成中因果路由。工具能裁出像素不证明这些策略、学习与读取合同已实现。

    **教学例子：** 教学例：先给出正确框再调用crop工具，既跳过Waldo的候选提出，也没有ViMoD的因果工作集更新。

    对照来源：[four-token-waldo](../../../foundation-models/2611.35551-four-token-waldo/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-11-30** · 收录Google/JHU 11月26日首发Waldo，明确四prefix学习与固定三轮访问机制。8×A100原配方成本过高，不复现（审查 DONE）；无本地crop/训练模块或指标，不推定公告日。

涉及：[four-token-waldo](../../../foundation-models/2611.35551-four-token-waldo/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

**2026-11-30** · 新增11月26日首发、11月30日API捕获的Memryoshka，区分不可逆前缀截断与ViMoD保留Fine KV。仅CPU数值机制，真实视频问答完整矩阵成本过高，不复现（审查 DONE）；不推定公告日。

涉及：[memryoshka](../../../foundation-models/2611.35456-memryoshka/README.md) · [vimod](../../../multimodal-models/2610.12060-vimod/README.md)

**2026-11-12** · 增加联合正确性风险与validation成本效用轴，区别如何保留视觉证据和是否值得回退；CPU仅执行策略核，未训练视觉路由，完整18数据集矩阵不复现。

涉及：[c2-routing](../../../multimodal-models/2611.14469-c2-routing/README.md)

**2026-11-11** · 加入StepRefine，将熵尖峰软token refinement与视觉AdaLoop循环区分；保留新||旧KL、历史窗口隔离及t-1-k预算。L1 CPU公式检查不替代真实MDLM/幻觉评测，完整多模型矩阵不复现。

涉及：[steprefine](../../../multimodal-models/2611.12901-steprefine/README.md) · [adaloop-vision](../../../foundation-models/2610.21323-adaloop-vision/README.md)

**2026-10-27** · 首版：比较StackTok选择、PACE输入预算、ViMoD可恢复KV、按需帧读取、视觉循环与KV量化；已阅16篇摘要，精读6篇。

覆盖 16 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 20 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [AdaLoop: Thinking with the Vision Encoder](../../../foundation-models/2610.21323-adaloop-vision/README.md)
- [Caption-once, Frames-on-Demand: Visual-Need Routing for Budget-Aware Agentic Long Video Understanding](../../../foundation-models/2609.11899-frames-on-demand/README.md)
- [HAWK: Rethinking Multimodal Drafting for Speculative Decoding](../../../foundation-models/2610.00623-hawk/README.md)
- [Muse Glimmer 30B: An On-Device Agentic Model](../../../foundation-models/2610.24628-muse-glimmer-30b/README.md)
- [MWOP: Modality-aware Width-wise Operation Pruning for Efficient MLLMs](../../../foundation-models/2610.01434-mwop/README.md)
- [OmniKVQuant: KV Cache Quantization for Omni-LLMs](../../../foundation-models/2609.11582-omnikvquant/README.md)
- [PACE: A Unified Condense-and-Extract Paradigm for Fast VLM Inference](../../../reproductions/2608.27206-pace-vlm/README.md)
- [Retrofitting Recurrent Vision-Language Models from Pretrained Backbones](../../../foundation-models/2610.22075-rr-vlm/README.md)
- [Sink-Sparse Hybrid Attention for Efficient Inference in T2I/T2V Diffusion Transformers](../../../foundation-models/2610.22975-sink-sparse/README.md)
- [SoftCache: Adaptive Step Size Caching for Diffusion Transformers](../../../foundation-models/2610.22369-softcache/README.md)
- [StackTok: Accelerating VLMs Inference with Budget-Adaptive Visual Token Selection](../../../multimodal-models/2609.16841-stacktok/README.md)
- [V-CoLA: Vision Token Compression with Linear Attention](../../../multimodal-models/2610.11251-vcola/README.md)
- [VETO: Video Efficient Token Optimization for Vision Language Models](../../../foundation-models/2610.01785-veto/README.md)
- [Video Encoders Built on Image Representations](../../../foundation-models/2610.06616-video-encoder-selection/README.md)
- [VideoMM: Adaptive Macro-Micro Inference for Efficient Video MLLMs](../../../multimodal-models/2609.16722-videomm/README.md)
- [Look Back, Think Ahead: Visual Memory on Demand for Efficient Multimodal Reasoning](../../../multimodal-models/2610.12060-vimod/README.md)
- [Rethinking in Spikes: Mitigating Hallucinations in MDLMs with Step-Aware Decoding](../../../multimodal-models/2611.12901-steprefine/README.md)
- [C²-Routing: Complementary Cropping and Compression for Efficient Vision-Language Inference](../../../multimodal-models/2611.14469-c2-routing/README.md)
- [Memryoshka: Adaptive-Fidelity Video Memory for Streaming VLMs](../../../foundation-models/2611.35456-memryoshka/README.md)
- [Four Tokens to Find Waldo: Steering Deterministic Visual Search in Frozen VLMs](../../../foundation-models/2611.35551-four-token-waldo/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/multimodal-models/visual-evidence-budget.md) · [返回全部精读卡片](../index.md)
