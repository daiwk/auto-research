---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 多模态对齐到底对齐什么：向量、视觉接口还是证据依赖

[多模态](../index.md) · 更新 2026-12-18 · 36 篇主题资料 / 22 篇重点对照

CLIP与EmbeddingGemma 2产出可比较向量，BLIP-2与LLaVA连接视觉到条件生成，CV-OPD训练证据依赖，UMRM给回答评分。它们的输出合同和监督对象不同，不是同一条从小到大的能力排行榜。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/multimodal-models/alignment-interfaces.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：输出对象：检索向量、视觉token、生成回答、reward · 训练部件：双塔、连接器、策略分布、冻结表征上的头 · 证据约束：配对相似、指令监督、视图对照、扰动偏好 · 成本位置：视觉token长度、embedding维度、教师与评分器

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Learning Transferable Visual Models From Natural Language Supervision](../../../reproductions/2103.00020-clip/README.md) · [原始来源](https://arxiv.org/abs/2103.00020)<br>章节：背景与主要改动、核心公式、复现边界 | 独立图文encoder映射到单位球面，用对称批内对比目标学习相似度。 | 类别文本可作零样本原型，但相似度不是开放回答；本地服饰图像双塔不代表四亿图文预训练。 |
| [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](../../../reproductions/2301.12597-blip2/README.md) · [原始来源](https://arxiv.org/abs/2301.12597)<br>章节：背景与主要改动、核心公式、复现边界 | 固定数量learnable query经Q-Former交叉注意力提取视觉信息，接给冻结LLM。 | 可训练瓶颈控制视觉接口长度，也可能遗漏细节；本地四query未复刻两阶段大模型训练。 |
| [Visual Instruction Tuning](../../../reproductions/2304.08485-llava/README.md) · [原始来源](https://arxiv.org/abs/2304.08485)<br>章节：背景与主要改动、核心公式、复现边界 | projector将视觉特征接入语言token空间，再用多模态指令监督学习条件回答。 | 形状对齐不能代替语义与指令训练；本地轻量问答头未执行GPT-4指令数据生成或LLaVA-13B。 |
| [EmbeddingGemma 2: Unified and Efficient Multimodal Representations](../../../multimodal-models/embeddinggemma2/README.md) · [原始来源](https://arxiv.org/abs/2610.37364v1)<br>章节：背景与主要改动、核心公式、结果与边界 | 独立模态塔输出统一768维向量，MRL支持规定前缀截断后再归一化。 | 缩短向量与压缩视觉输入是不同预算；本地使用官方checkpoint仅验证文本、图像，未接全四模态。 |
| [CV-OPD: Contrastive Vision On-policy Distillation](../../../reproductions/2610.13264-cv-opd/README.md) · [原始来源](https://arxiv.org/abs/2610.13264)<br>章节：背景与主要改动、核心公式、本地结果与边界、2026-10-14 A100 实测 | 学生读全图，正负教师只改crop且共享学生前缀，用JSD和CDL约束正确视觉依赖。 | 负crop构造、样本门与token门都影响监督；本地有真实VLM L1更新及A100诊断，非完整视觉能力复现。 |
| [Unsupervised Multimodal Reward Modeling](../../../reproductions/2610.12707-umrm/README.md) · [原始来源](https://arxiv.org/abs/2610.12707)<br>章节：背景与主要改动、核心公式、数据协议与verifier边界、本地结果与验证状态 | 冻结VLM中间层，只池化response并训练无bias奖励头，以caption扰动构造偏好。 | 无人工偏好不等于全流程无标签；development选层和bootstrap verifier仍使用监督，局部奖励准度不保证真实policy选择效用。 |
| [GSLM2: Multi-Stream Speech Representation Learning and Generative Spoken Language Modeling](../../../multimodal-models/2611.01143-gslm2/README.md) · [原始来源](https://arxiv.org/abs/2611.01143)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | SpidR 2.0 从多个编码层取得离散语音流；联合保留变化帧，时序主干读取对齐元组，判别采用等权逐流的转移对数概率。 | 多流比各自去重保留更多时间位置；转移评分不代表生成头、跨模态检索或翻译质量。本地只核验帧对齐及数值聚合，没有编码器、语音、模型或基准运行。 |
| [AVMeme Exam: A Multimodal Multilingual Multicultural Benchmark for LLMs&#x27; Contextual and Cultural Knowledge and Thinking](../../../multimodal-models/2601.17645-avmeme-exam/README.md) · [原始来源](https://arxiv.org/abs/2601.17645)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、复现边界与完整实验 | 用多文化音视频选择题区分声音情境知识与文本、视频捷径；本地只实现过滤、重排、私有答案映射和分组计分。 | 文化多选正确率与MMEB-V3嵌入检索不是同一种能力；无媒体和模型时，协议测试不能给出文化理解结论。 |
| [MMEB-V3: Measuring the Performance Gaps of Omni-Modality Embedding Models](../../../multimodal-models/2604.23321-mmeb-v3/README.md) · [原始来源](https://arxiv.org/abs/2604.23321)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、复现边界与完整实验 | 以190任务评价统一嵌入，并用独立OmniSET的12方向混合池揭示同语义表示的模态偏向。 | 相比MVEB的视频与音频预算控制，MMEB-V3覆盖更广的六类任务。Hit@1/NDCG、完整候选池和任务等权必须分别守住，纯排序核不是完整benchmark。 |
| [Unbundling Multimodal Vision Encoding](../../../foundation-models/2611.17334-unbundling-vision/README.md) · [原始来源](https://arxiv.org/abs/2611.17334v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 把预训练先验、专属视觉容量和pre-fusion位置分离；以零初始化vision-only QKVO/SwiGLU将容量加入早期backbone，仍使用联合图文attention。 | BLIP-2用Q-Former在冻结视觉encoder和LLM之间形成query瓶颈；Unbundling比较同数据/生命周期预算下容量的位置及训练。接口token压缩与专属容量位置不是同一干预，本地小核不能比较两者VQA或TTFT。 |
| [Asymmetric Multimodal Learning with Decomposed JEPAs](../../../foundation-models/2611.16639-d-jepa/README.md) · [原始来源](https://arxiv.org/abs/2611.16639v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 在每模态拆共享core/私有fiber，对四子空间独立SIGReg，预测另一view的停止梯度表示，仅惩罚四组private-shared相关。 | CLIP直接把配对图文映射进同一单位空间并双向对比；D-JEPA专门处理信息不对称下共享与私有信号的分工。定理只约束严格alignment-only解，不是对CLIP完整训练的无条件否定。 |
| [DuoJEPA: Cross-Modal Translation Between Unaligned Self-Supervised Embedding Spaces](../../../foundation-models/2611.15968-duojepa/README.md) · [原始来源](https://arxiv.org/abs/2611.15968v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 各模态保留自己的LeJEPA空间，单层skipless translator在对方own space做InfoNCE；centroid由逐view LN/单位化后聚合，两个目标侧都反传。 | CLIP直接优化共同空间的图文分数；DuoJEPA将匹配压力交给无残差翻译层，但encoder仍联合训练。没有直接own-space项不证明独立训练，也不保证任意空间都能翻译。 |
| [Spectral Ghost in Representation Learning: A Unified View from Component Analysis to Self-Supervised Learning](../../../foundation-models/2601.20154-spectral-ghost/README.md) · [原始来源](https://arxiv.org/abs/2601.20154v4)<br>章节：背景与主要改动、核心机制与公式、论文结果与证据边界 | 以谱表示联系CLIP等SSL方法，区分无偏、固定负例surrogate和有偏plug-in，推导排除同样本项的U-statistic目标；固定v4仅理论收录。 | CLIP提供可执行图文对比模型；Spectral Ghost分析其参数化与目标估计，不能由无偏或一致性推出某任务准确率更高。v1 Google署名历史也不能替代v4机构。 |
| [Towards High-Performance Multimodal Discovery: Evaluating Retrieval Efficacy and Operational Scalability in Digital Libraries](../../../multimodal-models/2611.17726-multimodal-library-protocol/README.md) · [原始来源](https://arxiv.org/abs/2611.17726v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 沿用ColPali页面多向量做query-token到page-token MaxSim，比较Qdrant距离与索引；本地仅向量/排名算术和带scope的计时读出。 | CLIP学习双塔全局归一化表示与对比目标，数字馆论文不新训练对齐模型而研究局部读出/数据库。CLIP真实图像小实验与人工token向量算术的证据等级不同，不能当视觉检索胜负。 |
| [FEND: Far-End Detection in Outbound Voice AI Calls](../../../multimodal-models/2611.18050-fend-protocol/README.md) · [原始来源](https://arxiv.org/abs/2611.18050v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验 | 外部事件在deadline内累计，以VM／IVR／AI优先级仲裁，human默认；独立HFPR和声学human-null接口。 | GSLM2学习多流语音单元、共享时序和生成分布；FEND是外呼风险检测。外部离散单元与检测事件都不是本地训练模型，二者不能共用能力排名。 |
| [VisHead-Spec: Head-Routed Visual Attention for Multimodal Speculative Decoding](../../../foundation-models/2611.21839-vishead-spec/README.md) · [原始来源](https://arxiv.org/abs/2611.21839v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | 块状 drafter 的视觉注意力并非每层每头都同等重要。本文先在隔离校准集选择层，再选择少量 KV heads；仅目标层25/33的图像特征进入图像行，文本取1/9/17/25/33。非选中头仍看文本与块内位置，而不是被整个关闭。选择后固定路由并重新训练，不按测试样本动态选择。 | Unbundling改变视觉专属容量放置；VisHead-Spec改变drafter的直接图像读取位置。二者都不能用“删除视觉模块”概括，且路由attention可见性不同于vision-only投影的token门控。 |
| [CascadeJEPA: Enhancing 3D Geometric Representations via Spatially Coupled Cascaded Prediction](../../../foundation-models/2611.22686-cascadejepa/README.md) · [原始来源](https://arxiv.org/abs/2611.22686v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | I-JEPA的高层语义改善不保证几何对应更好。CascadeJEPA对同图两个crop共享context和EMA target；第一crop把masked patch embedding置零后加位置、保留完整网格，第二crop只编码visible patches，再通过第一阶段full-grid KV引导预测。 | DuoJEPA在对方模态own space做可微target translation；CascadeJEPA同图两crop并使用stop-gradient EMA target。都叫JEPA不代表目标是否detach相同。 |
| [SEARS: Semantic Expert Allocation with Retention-guided Synthesis for Multimodal Continual Instruction Tuning](../../../multimodal-models/2611.36074-sears/README.md) · [原始来源](https://arxiv.org/abs/2611.36074v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、同主题比较与边界、完整实验与成本决定 | 在已有VLM上保留任务原型、共享projector-LoRA root，并用有效权重幅度/变化置信度与SVD控制复用后的LoRA状态；本地只有外部feature/矩阵核。 | LLaVA连接视觉到语言生成并用指令训练接口；SEARS管理持续适配的访问与保留。新projector仍直接保留，因此LoRA位移收缩不能单独证明旧响应保持；混合projector输出也不等于混合参数。 |
| [Unified Text-Image Generation with Weakness-Targeted Post-Training](../../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md) · [原始来源](https://arxiv.org/abs/2601.04339v4)<br>章节：背景与主要改动、核心公式、论文离线与线上效果、审查范围与代码映射、同主题比较与边界、完整实验与成本决定 | 离线RWR以视觉reward重加权BAGEL文本/图像目标，并学习image-start；本地只审固定v4，不执行训练。 | CV-OPD约束同前缀正负crop的分布关系，本篇依赖scalarreward区分自产样本。文本/图像分母不一致带来loss-scale混杂，reward高与证据归因正确不能互证。 |
| [AMELI: Enhancing Multimodal Entity Linking with Fine-Grained Attributes](../../../multimodal-models/2305.14725-ameli/README.md) · [原始来源](https://arxiv.org/abs/2305.14725v3)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定 | 检索后用属性NLI、视觉适配和开发集融合做细粒度实体消歧；只作文献审查。 | CLIP提供图文表示而非属性矛盾裁决；AMELI候选召回是后续消歧上界，Gold Attribute是oracle而非系统输入。 |
| [AnyContrast: Representing Anything with General-Purpose Contrastive Supervision](../../../foundation-models/2612.11604-anycontrast/README.md) · [原始来源](https://arxiv.org/abs/2612.11604v1)<br>章节：核心公式、同主题比较与边界 | AnyContrast 在同一编码器上按任务监督候选排序。Omni-Embed-Mini 用稠密描述确定媒体在冻结文本几何里的目标。 | 教师蒸馏的核查依赖描述覆盖和教师表示。对比损失的核查依赖候选定义、屏蔽规则和比较任务。两种机制都需独立的跨模态评测才能判断迁移。 |
| [DeFormer: Latent-Based Music Source Separation Beyond Four Stems](../../../multimodal-models/2612.27220-deformer/README.md) · [原始来源](https://arxiv.org/abs/2612.27220v1)<br>章节：同主题比较与边界 | DeFormer 将连续音源潜表示拆为音轨槽，按在场状态读出重混和泄漏正则。 | GSLM2 的多流时间去重决定语言建模位置；DeFormer 聚合源槽决定音频重构与残差约束。 |

</div>

## 取舍分析 {#analysis}

### 统一空间与语言输入空间，不能只因维度相同就互换

CLIP和EmbeddingGemma 2要求向量在任务相似度下可比较，后者还允许规定维度的MRL读取。BLIP-2的query输出与LLaVA的视觉投影则是LLM条件输入，需要语言生成训练接纳这些信号。一个检索向量语义相近，不等于它已经是能被任意LLM直接读取的视觉软提示。

对照来源：[clip](../../../reproductions/2103.00020-clip/README.md) · [embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md) · [blip2](../../../reproductions/2301.12597-blip2/README.md) · [llava](../../../reproductions/2304.08485-llava/README.md)

### 回答看起来好，与回答确实利用图像是两个问题

UMRM从caption扰动学习reward，进一步检验policy自产候选的选择效用，避免只在人工负例上自证。CV-OPD则在相同学生前缀上改变教师视觉证据，直接约束正负视图的分布关系。前者是评价器与负样本分布，后者是策略蒸馏关系；它们可以互补，却不能用一个reward benchmark证明完整视觉归因。

对照来源：[umrm](../../../reproductions/2610.12707-umrm/README.md) · [cv-opd](../../../reproductions/2610.13264-cv-opd/README.md) · [llava](../../../reproductions/2304.08485-llava/README.md)

### 10月29日：新方法与来源变化

EmbeddingGemma 2新正式论文对应已有10月6日模型，不再增加重复身份。论文明确512维骨干均值后投影到768；固定官方实现已把线性投影放在last_hidden_state返回前，同权mask均值与投影可交换。本地旧16图GPU结果保持原等级，不能因论文发布升级为音频/视频或七套benchmark验收。

对照来源：[clip](../../../reproductions/2103.00020-clip/README.md) · [embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md)

### 语音向量、语音单元与翻译候选不是同一个输出接口

EmbeddingGemma 2 将不同模态映到可比较的固定维向量，MRL 截短的是向量宽度；GSLM2 从同一语音中提取多个时间对齐的离散流，联合去重改变的是序列长度，单流转移头在共享历史条件下给口语候选打分。NaijaS2ST 的目标则是跨语言语音生成，需要翻译参考与 ASR-COMET 协议。向量近邻、同语种成对判别和跨语言生成不能用一个准确率替代；当前 GSLM2 本地切片只验证给定单元和概率的变换，不宣称真实语音能力。

对照来源：[embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md) · [naijas2st](../../../multimodal-models/2604.16287-naijas2st/README.md)

### 接口对齐不等于文化理解：先辨认被测输出与捷径

AVMeme Exam要求模型把声音置于多语言、多文化情境中选择答案，并以text_cheat/visual_cheat处理非目标捷径。MMEB-V3则从外部嵌入排序评价语义相关性、输出模态及任务覆盖。两者都需要干净的评测边界，但分母、候选空间和输出不同。匿名上传字段与私有答案映射只约束协议；若问题文字、文件权限或模型预训练已泄漏，L0字段测试不能排除污染，也不能证明文化判断可靠。

对照来源：[avmeme-exam](../../../multimodal-models/2601.17645-avmeme-exam/README.md) · [mmeb-v3](../../../multimodal-models/2604.23321-mmeb-v3/README.md)

### 语义对齐与模态遵循是两个验收轴

MMEB-V3的OmniSET把相同语义的T/I/V/A留在共享候选池，连查询本身也作为干扰项，要求语义和目标模态同时命中。若先按目标模态过滤，会删掉本来要暴露的模态坍缩。MVEB则强调视频任务、八方向检索及模型适配的帧/音频预算；协议不同，不能互换总分。两者完整矩阵都高成本，本轮MMEB-V3仅核计分，而MVEB保留资料收录，未把泛化聚合器包装成两套完整接口。

对照来源：[mmeb-v3](../../../multimodal-models/2604.23321-mmeb-v3/README.md) · [mveb](../../../multimodal-models/2606.14958-mveb/README.md)

### 视觉接口的位置与专属容量是不同变量

Unbundling把额外容量移进联合attention/FFN，BLIP-2先用query从视觉token提取信息再接冻结LLM。前者必须核对vision mask而非模态隔离，后者必须核对冻结边界和query瓶颈。初始函数相同是初始化性质，不是训练后能力等价；BLIP-2本地负结果也不能用来代替新论文的大模型对照。

对照来源：[unbundling-vision](../../../foundation-models/2611.17334-unbundling-vision/README.md) · [blip2](../../../reproductions/2301.12597-blip2/README.md)

### 共享对齐与保留私有信息不能用一个目标代替

对齐是约束哪部分信息保留，不是自动保证所有任务所需信息齐全。图像细节与问题选择关系可能分别进入private；去掉private-private惩罚保留协调机会。本地四项loss和梯度测试不能测得真实synergy，CLIP已有Fashion-MNIST结果也不是两论文同数据比较。

对照来源：[d-jepa](../../../foundation-models/2611.16639-d-jepa/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### 同空间匹配和跨空间翻译提供不同几何约束

比较应先问分数两边是否属于同一target space，以及哪一侧参与梯度。Duo把translated source和own target比较，CLIP直接比较own representations。skipless移除identity shortcut并配专门初始化；本地单head层不含完整LeJEPA和全设备负例，因此不能声称复现未对齐的医学检索几何。

对照来源：[duojepa](../../../foundation-models/2611.15968-duojepa/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### 估计器偏差和模态对齐几何是两条讨论轴

InfoNCE中的负例数不仅影响采样方差；在错设条件下可改变surrogate最优点。另一方面，non-contrastive平方协方差若带同样本项也可有偏。应分别审查表示几何、目标定义、独立采样和优化预算，而不是给方法贴contrastive标签后推断成本/能力。本篇原文无实证矩阵，本地也不制造高成本延期实验。

对照来源：[spectral-ghost](../../../foundation-models/2601.20154-spectral-ghost/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### 训练对齐、局部检索与数据库吞吐要分别验证

CLIP的相似度来自对比学习的全局图文表征；页面多向量late interaction保留每个query token的局部最佳证据。向量检索分数不是相关概率，必须由独立封存相关性评价。数字馆原文数据库预编码与端到端并发描述存在冲突，因此本地接口强制scope并用真实wall time算QPS，拒绝把作者Table VII解释为已复现的模型吞吐。

对照来源：[multimodal-library-protocol](../../../multimodal-models/2611.17726-multimodal-library-protocol/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### 语音表示分数与通话决策风险属于不同层次

GSLM2的局部切片按流变化联合去重并计算转移分数，源模型仍在外部。FEND的局部切片从外部带时间事件选类，同样没有音频检测器。最高优先级要等窗口结束，不能抢答；HFPR以真人为分母。原文0.979是human-versus-rest F1，AI类F1仅0.571，不能把二元高分写成四类全解决。

对照来源：[fend-protocol](../../../multimodal-models/2611.18050-fend-protocol/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

### VisHead-Spec：少数 KV heads 读取图像，全部 heads 保留文本

Unbundling改变视觉专属容量放置；VisHead-Spec改变drafter的直接图像读取位置。二者都不能用“删除视觉模块”概括，且路由attention可见性不同于vision-only投影的token门控。 GQA 的一个 KV head 映射到整组 query heads。loss 按草稿偏移 exp(-d/4) 归一化加权；confidence 的监督是分布重叠概率，不是 argmax 一致的硬标签。块内双向可见性和 anchor 前上下文由独立 visibility 输入保留。

对照来源：[vishead-spec](../../../foundation-models/2611.21839-vishead-spec/README.md) · [unbundling-vision](../../../foundation-models/2611.17334-unbundling-vision/README.md)

### CascadeJEPA：用完整空间网格单向耦合两级预测

DuoJEPA在对方模态own space做可微target translation；CascadeJEPA同图两crop并使用stop-gradient EMA target。都叫JEPA不代表目标是否detach相同。 空间耦合单向从第一阶段到第二阶段，两阶段target stop-gradient并由EMA更新。两个crop的位置坐标分别定义。full-grid不是输入未mask图像，也不是先加位置再把masked位置一起清零。

对照来源：[cascadejepa](../../../foundation-models/2611.22686-cascadejepa/README.md) · [duojepa](../../../foundation-models/2611.15968-duojepa/README.md)

### 接上视觉接口，与持续保存任务行为，是不同合同

LLaVA让视觉encoder的输出经projector进入语言模型并接受指令监督；SEARS假设这样的多模态模型已经存在，再解决相似指令如何共享expert以及复用后如何合成有效LoRA。每个任务保留原型、每个root保存可执行状态，先算identity概率再按root求和是执行等式，不是分类准确率。ARS依赖激活相近时的权重幅度代理，按模块lower median与跨模块midpoint median校准，不把大矩阵变成更多票；SVD恢复rank仍有截断残差。projector直接采用新训练状态，其输出与LoRA路由一起影响历史响应，因而矩阵范数界不是不遗忘保证。本地外部feature/因子诊断既不训练LLaVA也不测SEARS持续学习；完整四benchmark多任务7B训练高成本终态不复现。

对照来源：[sears](../../../multimodal-models/2611.36074-sears/README.md) · [llava](../../../reproductions/2304.08485-llava/README.md)

### 奖励偏爱哪张图，与回答依赖哪份证据，需要不同对照

CV-OPD通过同一前缀下正负crop教师的JSD和margin教学生依赖视觉证据；weakness-targetedRWR从单张自产图像获得标量reward，再重加权文本CE与图像flowloss。固定v4明确图像分支不按权重和归一，平均权重73.9也改变loss尺度，不能把模态消融全归因奖励位置。双峰reward分布不证明有效，作者补独立detector/人类pairwise参考；prompt集收益还受奖励可学习性及语义重叠影响。learnedimage-start也未改变切换时点。两类约束可以互补，但crop蒸馏成功不证明图像质量，reward高不证明归因。本篇14B自产图文与多臂训练高成本仅审查，不能用普通加权lossfixture冒充复现。

对照来源：[weakness-targeted-rwr](../../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md) · [cv-opd](../../../reproductions/2610.13264-cv-opd/README.md)

### 表示相似不等于细粒度属性证据正确

CLIP把图文配对映射到共享表示，AMELI先利用这种表示取候选，再用评论与商品属性的NLI、视觉残差适配和检索三路融合区分细型号。候选里没有gold时再强的消歧器也无法恢复。系统抽取属性与人工Gold Attribute对应不同可用信息；不能用测试实体清理属性后把oracle F1宣称部署能力。1A40十小时检索与4A40七小时消歧只是单run，超参/基线矩阵成本终态不复现，不造词项代理。

对照来源：[ameli](../../../multimodal-models/2305.14725-ameli/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### 把教师几何与候选监督作为两项检查

Omni-Embed-Mini 的余弦蒸馏把稠密描述嵌入作为目标，更换描述会移动目标位置。AnyContrast 的前向对比项在向量保持不变时仍随候选集合变化。固定向量改变候选可检验分母，固定候选更换教师描述可检验目标对齐。两种干预回答不同问题，需要各自的离线任务来验证收益。

对照来源：[anycontrast](../../../foundation-models/2612.11604-anycontrast/README.md) · [omni-embed-mini](../../../foundation-models/2610.02148-omni-embed-mini/README.md)

### 多流表示的轴和训练信号

多流并不天然表示同种对象。语音中多流是同时对齐的离散单位，音乐中多轨是可重混的音源。把空轨处罚套在某语音层的重复单元上会改变含义，各自依据任务决定 mask 与分母。

对照来源：[deformer](../../../multimodal-models/2612.27220-deformer/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### CLIP或EmbeddingGemma 2把图片检索对了，为什么不能直接算作LLaVA已经会回答图像问题？ {#cross-embedding-versus-answer}

??? note "展开答案与例子"

    **答案：** 检索要求在候选表示间找到匹配，LLaVA要求根据图像、问题与历史生成回答token。前者没有自动提供生成接口或指令监督；EmbeddingGemma 2的统一空间也不改变这一点。要比较，应先固定同一种输出任务，而不是把相似度命中与回答正确合并成一列。

    **教学例子：** 教学例子：找到“桌上有杯子”的图片，不等于能按用户要求回答杯子数量、说明依据并遵守输出格式。

    对照来源：[clip](../../../reproductions/2103.00020-clip/README.md) · [embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md) · [llava](../../../reproductions/2304.08485-llava/README.md)

### BLIP-2减少query数量，与EmbeddingGemma 2缩短embedding维度，节约的是同一类开销吗？ {#cross-two-compression-axes}

??? note "展开答案与例子"

    **答案：** 不是。Q-Former query数影响送给语言侧的视觉序列长度，MRL维度影响最终检索向量的存储与相似度计算。两者都可能损失信息，但压缩位置不同；MRL还要求使用训练规定前缀并重新归一化，不能用删向量坐标代替视觉token聚合。

    **教学例子：** 教学例子：送给LLM的32个视觉token与每条检索向量256维，是序列长度和向量宽度两个数字，不可直接比较大小。

    对照来源：[blip2](../../../reproductions/2301.12597-blip2/README.md) · [embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md)

### UMRM能分辨caption颜色扰动，就足以证明CV-OPD学生依赖了正确图像区域吗？ {#cross-reward-versus-visual-dependence}

??? note "展开答案与例子"

    **答案：** 不够。UMRM测试奖励头在某类负样本上如何排序，真实policy错误分布可能不同；CV-OPD要比较同前缀下正负crop教师与学生的分布关系。奖励头判对、学生获得该信号、学生实际改为使用证据，是不同环节，需要各自验证。

    **教学例子：** 教学例子：裁判能发现“红”被改成“蓝”，不表示学生训练后已停止只凭常见物体颜色猜答案。

    对照来源：[umrm](../../../reproductions/2610.12707-umrm/README.md) · [cv-opd](../../../reproductions/2610.13264-cv-opd/README.md)

### 正式论文顺序与官方代码顺序不同，何时可以沿用既有结果？ {#cross-oct29-method-boundary}

??? note "展开答案与例子"

    **答案：** 先核实际算子。这里同一个无偏置线性投影与同权mask均值可交换，且运行源码和checkpoint未变；若是非线性、不同权重或重新训练，则不能据此自动等价。当前只更新文献来源。

    **教学例子：** 教学例：mean(W h1,W h2)=W mean(h1,h2)；mean(GELU(h1),GELU(h2))通常不是GELU(mean(h1,h2))。

    对照来源：[clip](../../../reproductions/2103.00020-clip/README.md) · [embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md)

### 如果想判断一段口语续写是否比另一段合理，能否用统一音频向量相似度代替 GSLM2 的转移分数？ {#cross-nov07-speech-stream-versus-embedding}

??? note "展开答案与例子"

    **答案：** 不能视为等价。EmbeddingGemma 2 的固定向量适合比较对象相似性，GSLM2 的分数由顺序条件概率给出，区分本流首项和变化位置并等权聚合。即便两个续写与原段主题相似，它们的语法或音位转移也可能不同。翻译还需要 NaijaS2ST 那样的独立跨语言协议。

    **教学例子：** 教学例：两个结尾都提到杯子，向量可能接近；只有一个的动词搭配符合前文。需要分别比较序列分数与检索相似度，不把后者填作 sBLIMP 正确率。

    对照来源：[embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md) · [naijas2st](../../../multimodal-models/2604.16287-naijas2st/README.md)

### AVMeme的主集过滤和MMEB-V3的混合池都通过检查，能否推出统一模型的多模态能力提高？ {#cross-cross-cultural-answer-versus-retrieval-interface}

??? note "展开答案与例子"

    **答案：** 不能。检查通过只说明样本和候选协议满足声明；还需真实模型、固定合法数据、覆盖完整的任务指标与独立比较。文化多选与嵌入检索应分别报告，不能用协议成功或固定夹具的1作能力提升。

    **教学例子：** 教学例：固定返回A的回调能通过不泄漏字段检查，但并不听音频；手写排序也可命中正确模态，却不是编码器预测。

    对照来源：[avmeme-exam](../../../multimodal-models/2601.17645-avmeme-exam/README.md) · [mmeb-v3](../../../multimodal-models/2604.23321-mmeb-v3/README.md)

### 为什么给OmniSET先筛音频候选，即使提高Hit@1也不是公平优化？ {#cross-cross-omniset-prefilter-hides-failure}

??? note "展开答案与例子"

    **答案：** 它改变了被测问题，提前替模型满足输出模态要求，隐藏模型偏向查询自身或其他模态的失败。12方向必须使用同一混合池；MVEB的输入预算控制也不能代替这个候选协议。

    **教学例子：** 教学例：图像到音频时模型总把原图排第一，预筛音频后看似成功，但原始指令遵循失败已被删掉。

    对照来源：[mmeb-v3](../../../multimodal-models/2604.23321-mmeb-v3/README.md) · [mveb](../../../multimodal-models/2606.14958-mveb/README.md)

### Unbundling和BLIP-2都连接视觉与语言，为什么不能只按视觉token数判断谁更好？ {#cross-nov15-unbundling-vision}

??? note "展开答案与例子"

    **答案：** BLIP-2重点是冻结模型之间的query瓶颈；Unbundling分离专属容量、先验和位置，保留joint attention。token数、参数训练范围、生命周期预算不同，需匹配实验而非按一个数排名。

    **教学例子：** 四个query减少token但可能损失细节；早期vision-only FFN增加容量却不直接减少token，两个收益并不互相替代。

    对照来源：[unbundling-vision](../../../foundation-models/2611.17334-unbundling-vision/README.md) · [blip2](../../../reproductions/2301.12597-blip2/README.md)

### D-JEPA是否说明CLIP对齐思路总是错误？ {#cross-nov15-d-jepa}

??? note "展开答案与例子"

    **答案：** 不是。它讨论信息不对称及严格对齐解，CLIP的目标和任务还包括实例区分与检索。是否损失任务信息需要匹配模型、数据和下游读出，不能由名字或单一界下结论。

    **教学例子：** 同一场景的不同问题不是等信息视图；但图片与描述检索有不同监督结构，需单独比较。

    对照来源：[d-jepa](../../../foundation-models/2611.16639-d-jepa/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### DuoJEPA也用双向InfoNCE，为什么不能直接替换成CLIP loss？ {#cross-nov15-duojepa}

??? note "展开答案与例子"

    **答案：** CLIP比较两own vectors；Duo的每项在一个目标空间内比较translated source与own centroid。替换会直接改变空间约束、centroid构造和encoder梯度路径。

    **教学例子：** 图像own向量在图像空间，翻译后的图像向量在文本空间；与文本own匹配的是后者。

    对照来源：[duojepa](../../../foundation-models/2611.15968-duojepa/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### Spectral Ghost的无偏分析能否直接证明CLIP batch越小越好？ {#cross-nov15-spectral-ghost}

??? note "展开答案与例子"

    **答案：** 不能。无偏性与方差、统计效率和模型错设不同；ranking NCE固定负例数的surrogate还有自己的最优点。理论目标性质不是下游性能排序。

    **教学例子：** 移除同样本偏差仍可能增加有限batch方差，准确率和收敛速度须单独实验；本文没有给出该实证。

    对照来源：[spectral-ghost](../../../foundation-models/2601.20154-spectral-ghost/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### MaxSim小例子优于干扰向量，能否据此说它比CLIP更适合真实数字馆？ {#cross-nov18-multimodal-library-protocol}

??? note "展开答案与例子"

    **答案：** 不能。它只验证读出算术。真实比较还需相同页面与查询、标签审计、编码/重排配置和预算，并分离模型质量、索引召回与服务性能；CLIP小任务结果也不代表长文页面能力。

    **教学例子：** 两token可分别命中页面两patch且分数为2，但这不说明相关页是否被完整索引，也不说明含ColPali推理的端到端QPS。

    对照来源：[multimodal-library-protocol](../../../multimodal-models/2611.17726-multimodal-library-protocol/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### FEND的human-versus-rest F1为0.979，可以证明多流语音模型也擅长AI语音识别吗？ {#cross-cross-nov18-fend-protocol}

??? note "展开答案与例子"

    **答案：** 不能。该二元指标不代表AI类F1或表征质量；FEND还依赖商业ASR、工具和时序模型。GSLM2的表示／语言判别任务不同，需各自冻结协议和真实模型输出。

    **教学例子：** 教学例：human误拒低，但AI被误判为voicemail，二元分数仍可很高，四类分辨却不理想。

    对照来源：[fend-protocol](../../../multimodal-models/2611.18050-fend-protocol/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

### 这与Unbundling的vision-only mask有什么区别？ {#cross-nov18-vishead-spec}

??? note "展开答案与例子"

    **答案：** VisHead-Spec限制特定头读取图像行；Unbundling门控额外QKVO/FFN容量，仍是联合attention。二者作用对象不同。

    **教学例子：** 一个文本query没有额外视觉投影，仍可能读取图像KV；这不是图像行被屏蔽。

    对照来源：[vishead-spec](../../../foundation-models/2611.21839-vishead-spec/README.md) · [unbundling-vision](../../../foundation-models/2611.17334-unbundling-vision/README.md)

### 能沿用DuoJEPA的target双侧梯度吗？ {#cross-nov18-cascadejepa}

??? note "展开答案与例子"

    **答案：** 不能。CascadeJEPA target是stop-gradient EMA；DuoJEPA的目标centroid在主方法里反传，照搬会改写训练机制。

    **教学例子：** target参数应无grad，但每次EMA能跟随context更新。

    对照来源：[cascadejepa](../../../foundation-models/2611.22686-cascadejepa/README.md) · [duojepa](../../../foundation-models/2611.15968-duojepa/README.md)

### LLaVA的projector训练能否替代SEARS的历史保留机制？ {#cross-cross-nov30-sears}

??? note "展开答案与例子"

    **答案：** 不能。视觉条件接口、expert访问与旧任务保留是不同合同；SEARS直接保留新projector，LoRA矩阵位移受控仍可能改变历史回答。

    **教学例子：** 教学例：两个相似caption任务共享root可消除一类身份误路由，但新projector改变视觉embedding后，旧图像的回答仍需生成评测验证。

    对照来源：[sears](../../../multimodal-models/2611.36074-sears/README.md) · [llava](../../../reproductions/2304.08485-llava/README.md)

### 本篇RWR与CV-OPD都强调视觉正确，约束为何不能互换？ {#cross-cross-nov30-weakness-targeted-rwr}

??? note "展开答案与例子"

    **答案：** RWR以单张自产图像的标量奖励选择训练重点；CV-OPD在同一学生前缀改变正负crop教师，约束证据依赖的分布差异。奖励偏好和视觉归因是不同对象。

    **教学例子：** 教学例：文字很漂亮的图像可能被reward偏爱，却不满足指定物体位置；正负crop对照能检测另一类证据捷径，但不能直接生成更高质量图片。

    对照来源：[weakness-targeted-rwr](../../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md) · [cv-opd](../../../reproductions/2610.13264-cv-opd/README.md)

### AMELI等于把CLIP检索的图片数增加吗？ {#cross-cross-dec01-ameli}

??? note "展开答案与例子"

    **答案：** 不等于。CLIP提供表示，AMELI另有属性抽取、DeBERTa配对NLI、残差视觉适配和分数融合；增加图片无法替代结构化属性矛盾证据。

    **教学例子：** 教学例：黑色和银色机型都与电脑评论图相似，但文本明确说银色时，属性NLI承担另一种判断。

    对照来源：[ameli](../../../multimodal-models/2305.14725-ameli/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

### 分类损失变小，是否说明媒体更贴近文本教师？ {#cross-cross-dec11-anycontrast-candidate-versus-teacher}

??? note "展开答案与例子"

    **答案：** 分类损失还受候选数量影响。检查保留索引并在固定分母下比较相似度。教师对齐单独测媒体到描述教师的距离。

    **教学例子：** 教学例：保留一个而非两个“犬”类候选就可能降低分类损失；所有媒体和描述向量仍可完全相同。

    对照来源：[anycontrast](../../../foundation-models/2612.11604-anycontrast/README.md) · [omni-embed-mini](../../../foundation-models/2610.02148-omni-embed-mini/README.md)

### 音乐中某轨暂时静音与该曲目不含该轨是同一状态吗？ {#cross-cross-dec18-deformer}

??? note "展开答案与例子"

    **答案：** 在场集合由样本标签决定，暂时静音的在场槽仍属重混和重建。空槽惩罚只作用于样本声明不含该轨的槽。

    **教学例子：** 鼓在一秒休止且后面进入，仍在 P；完全无鼓的曲目可将鼓槽放进 A。

    对照来源：[deformer](../../../multimodal-models/2612.27220-deformer/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-18** · 增加连续音源多轨的在场/空槽约束，对比离散语音多流。

涉及：[deformer](../../../multimodal-models/2612.27220-deformer/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

**2026-12-11** · 加入 AnyContrast，比较任务候选分母与 Omni-Embed-Mini 的描述教师。固定向量前向和 CoSENT 已做 CPU L1 诊断，完整实验成本过高不复现。

涉及：[anycontrast](../../../foundation-models/2612.11604-anycontrast/README.md) · [omni-embed-mini](../../../foundation-models/2610.02148-omni-embed-mini/README.md)

**2026-12-01** · CLIP提供图文表示而非属性矛盾裁决；AMELI候选召回是后续消歧上界，Gold Attribute是oracle而非系统输入。 本轮仅固定版本文献审查，无执行代码。完整实验高成本终态不复现（审查 DONE），不自动重试。

涉及：[ameli](../../../multimodal-models/2305.14725-ameli/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

**2026-11-30** · 补入Meta历史首发的固定v4审查，区分scalarreward与视觉证据对照，补全不同loss分母、切换时点和prompt混杂边界；完整14B多臂实验成本过高，不复现（审查 DONE），无本地指标。

涉及：[weakness-targeted-rwr](../../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md) · [cv-opd](../../../reproductions/2610.13264-cv-opd/README.md)

**2026-11-30** · 补入西电SEARS11月26日首发，区分VLM视觉接口与持续适配的root访问/ARS保留；记录两种median、空U+、projector输出混合和SVD误差。仅CPU L1外部输入核，完整7B多任务训练成本过高，不复现（审查 DONE）。

涉及：[sears](../../../multimodal-models/2611.36074-sears/README.md) · [llava](../../../reproductions/2304.08485-llava/README.md)

**2026-11-18** · DuoJEPA在对方模态own space做可微target translation；CascadeJEPA同图两crop并使用stop-gradient EMA target。都叫JEPA不代表目标是否detach相同。 本地边界与完整高成本不复现分别记录。

涉及：[cascadejepa](../../../foundation-models/2611.22686-cascadejepa/README.md) · [duojepa](../../../foundation-models/2611.15968-duojepa/README.md)

**2026-11-18** · Unbundling改变视觉专属容量放置；VisHead-Spec改变drafter的直接图像读取位置。二者都不能用“删除视觉模块”概括，且路由attention可见性不同于vision-only投影的token门控。 本地边界与完整高成本不复现分别记录。

涉及：[vishead-spec](../../../foundation-models/2611.21839-vishead-spec/README.md) · [unbundling-vision](../../../foundation-models/2611.17334-unbundling-vision/README.md)

**2026-11-18** · 外部事件在deadline内累计，以VM／IVR／AI优先级仲裁，human默认；独立HFPR和声学human-null接口。 完整实验高成本不复现，局部协议不作能力或Evolve证据。

涉及：[fend-protocol](../../../multimodal-models/2611.18050-fend-protocol/README.md) · [gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

**2026-11-18** · 补入页面MaxSim、独立检索指标和显式计时scope的L0接口；与CLIP训练机制分轴，保留原文并发口径冲突，不跑高成本完整索引。

涉及：[multimodal-library-protocol](../../../multimodal-models/2611.17726-multimodal-library-protocol/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

**2026-11-15** · 补入固定v4理论方法及版本化机构证据，不虚构训练实验或本地指标。

涉及：[spectral-ghost](../../../foundation-models/2601.20154-spectral-ghost/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

**2026-11-15** · 补入固定版本方法、低成本组件或明确资料收录，分开原文结果、本地诊断及高成本不复现范围。

涉及：[duojepa](../../../foundation-models/2611.15968-duojepa/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

**2026-11-15** · 补入固定版本方法、低成本组件或明确资料收录，分开原文结果、本地诊断及高成本不复现范围。

涉及：[d-jepa](../../../foundation-models/2611.16639-d-jepa/README.md) · [clip](../../../reproductions/2103.00020-clip/README.md)

**2026-11-15** · 补入固定版本方法、低成本组件或明确资料收录，分开原文结果、本地诊断及高成本不复现范围。

涉及：[unbundling-vision](../../../foundation-models/2611.17334-unbundling-vision/README.md) · [blip2](../../../reproductions/2301.12597-blip2/README.md)

**2026-11-13** · 补MMEB-V3共享混合池、任务等权和显式NDCG gain，联系MVEB预算协议；只验CPU计分，不报告编码器能力。

涉及：[mmeb-v3](../../../multimodal-models/2604.23321-mmeb-v3/README.md) · [mveb](../../../multimodal-models/2606.14958-mveb/README.md)

**2026-11-13** · 补入Google/Meta合作的历史评测论文，区分文化问答、嵌入排序与L0协议；完整媒体/模型矩阵高成本不复现。

涉及：[avmeme-exam](../../../multimodal-models/2601.17645-avmeme-exam/README.md) · [mmeb-v3](../../../multimodal-models/2604.23321-mmeb-v3/README.md)

**2026-11-07** · 补收 Meta GSLM2，与 EmbeddingGemma 2、NaijaS2ST 区分统一向量、对齐离散流和跨语言生成；核验变化并集、逐流等权与高成本复现边界。

涉及：[gslm2](../../../multimodal-models/2611.01143-gslm2/README.md)

**2026-10-29** · EmbeddingGemma 2新正式论文对应已有10月6日模型，不再增加重复身份。论文明确512维骨干均值后投影到768；固定官方实现已把线性投影放在last_hidden_state返回前，同权mask均值与投影可交换。本地旧16图GPU结果保持原等级，不能因论文发布升级为音频/视频或七套benchmark验收。

涉及：[embedding-gemma2](../../../multimodal-models/embeddinggemma2/README.md)

**2026-10-27** · 首版：比较CLIP/EmbeddingGemma 2检索空间、BLIP-2/LLaVA视觉接口、CV-OPD证据依赖与UMRM奖励；已阅20篇摘要，精读6篇。

覆盖 20 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 36 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](../../../reproductions/2301.12597-blip2/README.md)
- [Learning Transferable Visual Models From Natural Language Supervision](../../../reproductions/2103.00020-clip/README.md)
- [From Visual Cues to Spoken Narration: Rethinking Audio Description](../../../multimodal-models/2609.01725-cue2narrate-drl/README.md)
- [CV-OPD: Contrastive Vision On-policy Distillation](../../../reproductions/2610.13264-cv-opd/README.md)
- [EmbeddingGemma 2: Unified and Efficient Multimodal Representations](../../../multimodal-models/embeddinggemma2/README.md)
- [FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation](../../../multimodal-models/2610.32976-flexglue/README.md)
- [GSLM2: Multi-Stream Speech Representation Learning and Generative Spoken Language Modeling](../../../multimodal-models/2611.01143-gslm2/README.md)
- [Generation as Auxiliary Supervision: Enhancing Visual Understanding at Zero Inference Overhead via Decoupled Embedding Prediction](../../../reproductions/2608.12209-gas/README.md)
- [LAMP: Layerwise Adaptive Mixing of Predictors for Training-Free Few-Shot Vision-Language Adaptation](../../../foundation-models/2610.22182-lamp/README.md)
- [Visual Instruction Tuning](../../../reproductions/2304.08485-llava/README.md)
- [MLLMCLIP: Feature-Level Distillation of MLLM for Robust Vision-Language Representations](../../../reproductions/2608.25575-mllmclip/README.md)
- [MVEB: Massive Video Embedding Benchmark](../../../multimodal-models/2606.14958-mveb/README.md)
- [NaijaS2ST: A Multi-Accent Benchmark for Speech-to-Speech Translation in Low-Resource Nigerian Languages](../../../multimodal-models/2604.16287-naijas2st/README.md)
- [Omni-Embed-Mini: Binding Modalities Without Forgetting via Dense Distillation](../../../foundation-models/2610.02148-omni-embed-mini/README.md)
- [Towards Physics of Multimodal Pretraining: Knowledge Flow, Modality Synergy, Early Unification, and Recipes](../../../reproductions/2608.05000-physics-mm-pretraining/README.md)
- [ReToken: One Token to Improve Vision–Language Models for Visual Retrieval](../../../reproductions/2607.28627-retoken/README.md)
- [SenseNova-U1.5: Towards Native Unified Visual Intelligence](../../../foundation-models/2609.11929-sensenova-u1-5/README.md)
- [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](../../../reproductions/2502.14786-siglip2/README.md)
- [SmolVLM: Redefining small and efficient multimodal models](../../../reproductions/2504.05299-smolvlm/README.md)
- [Unsupervised Multimodal Reward Modeling](../../../reproductions/2610.12707-umrm/README.md)
- [WeMM-Embedding: WeChat Multi-Modal Embedding Technical Report](../../../reproductions/2608.24053-wemm-embedding/README.md)
- [AVMeme Exam: A Multimodal Multilingual Multicultural Benchmark for LLMs&#x27; Contextual and Cultural Knowledge and Thinking](../../../multimodal-models/2601.17645-avmeme-exam/README.md)
- [MMEB-V3: Measuring the Performance Gaps of Omni-Modality Embedding Models](../../../multimodal-models/2604.23321-mmeb-v3/README.md)
- [Unbundling Multimodal Vision Encoding](../../../foundation-models/2611.17334-unbundling-vision/README.md)
- [Asymmetric Multimodal Learning with Decomposed JEPAs](../../../foundation-models/2611.16639-d-jepa/README.md)
- [DuoJEPA: Cross-Modal Translation Between Unaligned Self-Supervised Embedding Spaces](../../../foundation-models/2611.15968-duojepa/README.md)
- [Spectral Ghost in Representation Learning: A Unified View from Component Analysis to Self-Supervised Learning](../../../foundation-models/2601.20154-spectral-ghost/README.md)
- [Towards High-Performance Multimodal Discovery: Evaluating Retrieval Efficacy and Operational Scalability in Digital Libraries](../../../multimodal-models/2611.17726-multimodal-library-protocol/README.md)
- [FEND: Far-End Detection in Outbound Voice AI Calls](../../../multimodal-models/2611.18050-fend-protocol/README.md)
- [VisHead-Spec: Head-Routed Visual Attention for Multimodal Speculative Decoding](../../../foundation-models/2611.21839-vishead-spec/README.md)
- [CascadeJEPA: Enhancing 3D Geometric Representations via Spatially Coupled Cascaded Prediction](../../../foundation-models/2611.22686-cascadejepa/README.md)
- [SEARS: Semantic Expert Allocation with Retention-guided Synthesis for Multimodal Continual Instruction Tuning](../../../multimodal-models/2611.36074-sears/README.md)
- [Unified Text-Image Generation with Weakness-Targeted Post-Training](../../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md)
- [AMELI: Enhancing Multimodal Entity Linking with Fine-Grained Attributes](../../../multimodal-models/2305.14725-ameli/README.md)
- [AnyContrast: Representing Anything with General-Purpose Contrastive Supervision](../../../foundation-models/2612.11604-anycontrast/README.md)
- [DeFormer: Latent-Based Music Source Separation Beyond Four Stems](../../../multimodal-models/2612.27220-deformer/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/multimodal-models/alignment-interfaces.md) · [返回全部精读卡片](../index.md)
