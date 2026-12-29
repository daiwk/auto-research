---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 从CTR到满意度与uplift：先定义监督对象，再决定怎样共享

[搜广推](../index.md) · 更新 2026-12-29 · 46 篇主题资料 / 16 篇重点对照

ESMM约束点击—转化漏斗概率，MMoE和PLE安排不同任务怎样共享专家，FLVM尝试把消费、主动参与和正负方向分开，Incrementality则比较采取与不采取动作的潜在结果。预测更多头、共享更多参数或拆出潜因子，都不自动解决因果识别。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/recommendation/feedback-multitask-causality.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：标签是条件事件、反馈测量还是潜在结果差 · 任务共享发生在哪些参数和路由上 · 观测缺失、混杂与反事实假设 · 局部机制正确与真实策略增量的证据差别

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Entire Space Multi-Task Model: An Effective Approach for Estimating Post-Click Conversion Rate](../../../reproductions/1804.07931-esmm/README.md) · [原始来源](https://arxiv.org/abs/1804.07931)<br>章节：背景与主要改动、核心公式、本地复现 | 全曝光空间监督CTR和CTCVR，用p(click&amp;conversion)=pCTR·pCVR连接条件转化塔。 | 借漏斗关系缓解只在点击样本训练的选择问题和稀疏性，但未点击不是CVR条件负例；概率关系本身不证明随机干预下的增量。 |
| [Modeling Task Relationships in Multi-task Learning with Multi-gate Mixture-of-Experts](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [原始来源](https://research.google/pubs/modeling-task-relationships-in-multi-task-learning-with-multi-gate-mixture-of-experts/)<br>章节：背景与主要改动、核心公式 | 一组共享experts供所有任务使用，每个任务有独立softmax gate，按样本组合专家。 | 提供灵活共享而非全独立模型，但专家仍共同承接任务梯度；门控存在不代表任务冲突或曝光偏差已经消除。 |
| [Progressive Layered Extraction (PLE): A Novel Multi-Task Learning Model for Personalized Recommendations](../../../reproductions/recsys2020-ple-ple/README.md) · [原始来源](https://doi.org/10.1145/3383313.3412236)<br>章节：背景与主要改动、核心公式 | 将共享专家与任务专属专家分组，CGC逐层抽取共同信息和任务特定信息。 | 专属路径有助于表达冲突任务，但增加容量与路由复杂度；是否缓解跷跷板须分任务看，不能由总体均值判定全部改善。 |
| [Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](../../../reproductions/2609.32839-flvm/README.md) · [原始来源](https://arxiv.org/abs/2609.32839)<br>章节：背景与主要改动、核心公式、本地复现 | 三维潜因子表达消费、主动参与、正负方向；反馈头按固定稀疏语义路由，叠加停止梯度的受限基线。 | 把时长等测量因素与偏好通道分开，但该结构不自动识别真实因果偏好；原文mask未公开，本地路由是明确的可检验选择，缺失反馈也不能补零标签。 |
| [From Prediction to Incrementality: Causal Optimization for Large-Scale Targeting and Recommendation](../../../reproductions/2608.10182-incrementality/README.md) · [原始来源](https://arxiv.org/abs/2608.10182)<br>章节：背景与主要改动、核心公式、复现边界 | 估计处理/不处理的潜在结果差，再按uplift及不确定度在固定触达预算下分配动作。 | 目标是动作带来的额外价值，不是高响应人群本来的结果；需要可信处理对照和识别条件，本地代理任务不能证明真实用户增量。 |
| [KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](../../../recommendation-components/2610.36973-kl-mopd/README.md) · [原始来源](https://arxiv.org/abs/2610.36973v1)<br>章节：背景与主要改动、核心公式 | 一次校准位置级教师差距，以固定alpha最小化两项student\|\|teacher KL。 | 没有初始/当前学生采样器、推荐骨干或语义ID评测，不继承线上收益。 |
| [COTTI: Contrastive Training and Time-Aware Inference for Robust Industrial Recommendation under Promotional Drift](../../../recommendation-components/2611.22597-cotti/README.md) · [原始来源](https://arxiv.org/abs/2611.22597v1)<br>章节：背景与主要改动、核心公式、同主题对照、高成本完整实验 | COTTI把训练时历史偏好连续性和上线时促销概率修正分开。CPC比较同一用户常态/促销双视图并用可微门控调节一致性；RW按相对历史距离重加权但截断其梯度；ABA在冻结预测器的logit上添加事件强度与预测头方差决定的有界修正。 | BAFF按竞价策略干扰过滤日志，COTTI按用户历史距离改变促销样本影响；两种权重/过滤都不自动成为因果无偏估计，COTTI的校准也不能证明A/B日志无污染。 |
| [Antom 3-in-1 Transformer: A Payment Foundation Model](../../../recommendation-components/2611.25403-antom-3-in-1/README.md) · [原始来源](https://arxiv.org/abs/2611.25403v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | Antom把用户/卡/设备历史、当前交易字段和滚动用户图分开编码，再用任务query、共享注意力与稀疏专家做多任务融合。序列先做prefix-future对比，图先做视图对比及关系计数重建；下游图encoder冻结，图表示离线生成并按交易时间查询，其余主要模块在线打分。 | MMoE通过每任务gate组合共享专家；Antom在多模态编码之后，用任务query聚合共享信息再路由，并额外查离线图表示。多任务路由这一共性不表示两者可等价替换。原文生产对照是XGB/SAINT，不是MMoE；不能捏造两者实测胜负。 |
| [ELBO_TDS: Temporal Distribution Shift Generalization for Industry-Scale Recommender Systems](../../../recommendation-components/2511.21032-elbo-tds/README.md) · [原始来源](https://arxiv.org/abs/2511.21032v2)<br>章节：与已有方法的关系、结果、负控与边界 | 本地L1只实现Eq3–7/Algorithm1的小型双encoder/decoder与dot-product预测器、单位高斯重参数采样和slot级增广。输入为调用者给定的分桶ID或已嵌入浮点slot：不读取生产特征或学习真实稳定因素。slot选择、各slot独立mask、MSE的元素均值是显式本地配置；没有完整字段embedding/dropout分组、时序增量trainer、MMoE、私有排序链路或公开benchmark效果比较。 | COTTI的CPC用常态/促销两视图的可微门控控制对比一致性，RW对历史距离重加权，ABA在服务logit上作促销校准。ELBO-TDS用多视图高斯prior与输入重建约束稳定因素，并把有标签任务留在原始观测上；没有ABA式上线概率修正。两者都依赖稳定语义假设，不能从对齐或重建直接推断因果可识别，也不能用不同生产A/B宣称彼此胜负。 |
| [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](../../../recommendation-components/2611.35395-duoformer/README.md) · [原始来源](https://arxiv.org/abs/2611.35395v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果与负控 | 并行feature/hub/facet交互、任务低秩K/V与按前步梯度分歧路由；本地是CPU角色/梯度核。 | 不是共享expert gate或CGC抽取；未训练完整骨干，不能拿旧MMoE/PLE公开实验数字当DuoFormer的可比baseline。 |
| [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](../../../recommendation-components/2612.04106-job-person-multitask/README.md) · [原始来源](https://arxiv.org/abs/2612.04106v1)<br>章节：背景与主要改动、核心公式与训练协议、同主题比较与边界、完整实验与成本决定 | 单4B+LoRA的SFT/GSPO多任务与分层线上证据审查；review-only，不实现门控/训练/scorer。 | MMoE学习不同任务如何组合共享experts，改变参数共享结构；51job用同语言模型加LoRA，通过独立任务样本、reward和课程安排更新，不存在MMoE gates。避免同batch奖励混合不保证所有任务正迁移，整体匹配RL零增益仍需承认。 |
| [RoLGaL: Robust Learning for CVR Prediction via Guardrail-Guided Labeling](../../../recommendation-components/2612.15876-rolgal-cvr/README.md) · [原始来源](https://arxiv.org/abs/2612.15876v1)<br>章节：同主题比较与边界 | COTTI 在常态/促销视图间做偏好去偏，且上线时调整冻结 logit；RoLGaL 的修正位置是训练辅助标签。 | 主 CTR/CVR 标签不应被本地护栏改写。 |
| [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](../../../recommendation-components/2612.04785-cure-coupled/README.md) · [原始来源](https://arxiv.org/abs/2612.04785v1)<br>章节：同主题比较与边界 | KL-MOPD 由初始学生与多教师 KL 确定蒸馏权重；CURE 从同一用户当前 rollout 的矩动态校准跨域。 | 同模型换用户会重新算 CURE 校准。 |
| [Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction](../../../recommendation-components/2612.33820-ceos/README.md) · [原始来源](https://arxiv.org/abs/2612.33820v1)<br>章节：背景与主要改动、本地复现 | 用户没点本次曝光也可能在别处下单。CEOS 在转化骨干上并列训练点击与未点击两类订单头，使跨入口订单也能更新共享表示，线上仍沿用点击路径。 | ceos_loss 在八行合成曝光上隔离梯度路径。关闭分解项后只置换未点击订单，再关闭辅助项做负控。另用完整目标执行一次 SGD，并检查 serving_score 不读辅助头。 |
| [Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling](../../../recommendation-components/2612.35836-etsy-mint/README.md) · [原始来源](https://arxiv.org/abs/2612.35836v1)<br>章节：背景与主要改动、本地复现 | §2–3 用近三个月是否与该类目交互区分活跃与新购物任务。点击、收藏、搜索、加购和购买各自建塔，使用候选类目、历史类目和时间间隔桶多头加权。训练只打开匹配的点击损失，收藏、加购、购买始终学习。推理时融合各任务分数。 | §4.1 Etsy 私有28天移动首页行为、商品与长期活动预训练嵌入、五塔各三头、多模型网格调参与线上流量复验均需内部资源，单机无法复现完整链路。 |
| [Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter](../../../recommendation-components/2612.44087-burst-push/README.md) · [原始来源](https://arxiv.org/abs/2612.44087v1)<br>章节：背景与主要改动、本地复现 | 连续推送会争夺同一次点击。Meta 利用实际过滤器在打分后独立随机扣留推送的日志，估计少发一条时，后续候选能接回多少点击。做决策时只看上一条候选的间隔和类型。 | 本地输入是预先分组的合成净效应及相邻对对比量。用训练半样本确定排序和部分删减比例，评测半样本只计算损失。假设部分删减独立抽样，忽略不相邻对和三阶以上项。未访问用户日志，未估算生产收益。 |

</div>

## 取舍分析 {#analysis}

### 共享机制不替代标签语义

ESMM先把CTR、条件CVR和联合CTCVR说清，MMoE与PLE再决定这些或其他任务怎样共享参数。即便换成PLE，如果把未点击一律写成条件CVR负例，训练含义仍然错误；反过来，概率链正确也不表示任务梯度不会冲突。标签定义、可观测性和网络共享必须分别审计。

对照来源：[esmm](../../../reproductions/1804.07931-esmm/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [ple](../../../reproductions/recsys2020-ple-ple/README.md)

### 分离测量因素不等于证明策略增量

FLVM用受限基线和三因子路由区分观看、主动参与与正负方向，试图避免把长视频观看直接当喜欢。Incrementality要求比较同一动作有无干预时的潜在结果。前者是观测反馈的表示/测量设计，后者是反事实决策目标；更准的满意度代理仍不能替代可信对照。

对照来源：[flvm](../../../reproductions/2609.32839-flvm/README.md) · [incrementality](../../../reproductions/2608.10182-incrementality/README.md) · [esmm](../../../reproductions/1804.07931-esmm/README.md)

### 10月29日：新方法与来源变化

KL-MOPD把点击/价值的竞争定位到SID位置，而非只合并整物品分数：初始学生到两教师的KL差距校准一次并冻结，当前学生在自己前缀上计算加权反向KL。这与动态追逐当前KL或算术平均教师概率不同；线上收入+1.63%属于完整系统，本地只验损失与梯度，不推出业务因果效果。

对照来源：[esmm](../../../reproductions/1804.07931-esmm/README.md) · [kl-mopd](../../../recommendation-components/2610.36973-kl-mopd/README.md)

### COTTI：促销漂移中的跨周期对比与时变校准：区别机制与能力

严格保留Eq6–16：CPC门控用未归一化表示距离并参与反传；RW不裁剪、不均值归一化，权重是正影响量而非可靠性概率；ABA使用预测头多次dropout logit的总体方差，不是全编码器不确定性。事件中心须事先公告、宽度来自历史，幅度只在验证集选；修正只能向上，不能解决过预测。 BAFF按竞价策略干扰过滤日志，COTTI按用户历史距离改变促销样本影响；两种权重/过滤都不自动成为因果无偏估计，COTTI的校准也不能证明A/B日志无污染。

对照来源：[cotti](../../../recommendation-components/2611.22597-cotti/README.md) · [baff](../../../reproductions/2609.08725-baff/README.md)

### Antom 3-in-1 Transformer: A Payment Foundation Model

MMoE通过每任务gate组合共享专家；Antom在多模态编码之后，用任务query聚合共享信息再路由，并额外查离线图表示。多任务路由这一共性不表示两者可等价替换。原文生产对照是XGB/SAINT，不是MMoE；不能捏造两者实测胜负。 这里列的是附录A已公开的固定预算评测口径，不是未公开的完整训练loss或router算法。采样数据使用逆纳入权重；预算边界同分交易可共享分数配额，保证总权重仍等于q倍总体。金额损失率的分母是成功交易金额，不是交易笔数。§2明确未公开详细架构、训练配置和数据构造，不能补写猜测的实现。

对照来源：[antom-3-in-1](../../../recommendation-components/2611.25403-antom-3-in-1/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

### ELBO-TDS和COTTI如何分别应对促销漂移？

COTTI的CPC用常态/促销两视图的可微门控控制对比一致性，RW对历史距离重加权，ABA在服务logit上作促销校准。ELBO-TDS用多视图高斯prior与输入重建约束稳定因素，并把有标签任务留在原始观测上；没有ABA式上线概率修正。两者都依赖稳定语义假设，不能从对齐或重建直接推断因果可识别，也不能用不同生产A/B宣称彼此胜负。

对照来源：[elbo-tds](../../../recommendation-components/2511.21032-elbo-tds/README.md) · [cotti](../../../recommendation-components/2611.22597-cotti/README.md)

### 任务专属性有不同位置：专家、表示解释与梯度路径

MMoE在共享expert的组合权重上分任务，PLE再分共享/专属expert并渐进抽取。DuoFormer把细粒度任务view放到早期feature交互，并通过gate调整同一feature的K/V解释；hub承担跨任务汇总，facet保持局部。CDGR不是再选expert，而是按上一时刻的梯度方向分歧重新分配共享和低秩更新。它前向不变、反向不同，因此仅做forward相等的检查不足。三篇在本库的保真与数据协议不同，局部CPU控制不能推出哪一种线上多任务模型更优。

对照来源：[duoformer](../../../recommendation-components/2611.35395-duoformer/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [ple](../../../reproductions/recsys2020-ple-ple/README.md)

### 后训练任务调度不等于专家门控的正迁移保证

51job在一个4B语言模型上用独立任务样本、单任务step和GSPO课程组织后训练；MMoE通过任务gate组合共享experts，改变参数共享结构。两种机制不能互相冒名，抽取改善也不能覆盖整体匹配的零增益。六教师标签融合与四独立baseline须分开；offline固定正确抽取不测online级联误差，全局AB无显著提升，posthoc无多重校正的家族子集只支持方向。完整训练高成本审查DONE，无本地operator或metrics。

对照来源：[job-person-multitask](../../../recommendation-components/2612.04106-job-person-multitask/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

### RoLGaL：CVR 软标签的时序护栏

RoLGaL 修训练辅助标签；COTTI 的 ABA 修冻结模型服务 logit。 高风险样本分别保留软恢复标签或全部替换为参考。 y*=.5、g=.1，c=.5 时输出 .3。

对照来源：[rolgal-cvr](../../../recommendation-components/2612.15876-rolgal-cvr/README.md) · [cotti](../../../recommendation-components/2611.22597-cotti/README.md)

### CURE：同用户跨域奖励校准与合组

CURE 是每用户奖励矩与合组优势，KL-MOPD 是蒸馏教师权重。 校准后仍使用联合均值/方差，跨域变成常数会改变联合标准差。 因此本域 reward 相同也可得到不同优势。

对照来源：[cure-coupled](../../../recommendation-components/2612.04785-cure-coupled/README.md) · [kl-mopd](../../../recommendation-components/2610.36973-kl-mopd/README.md)

### 服务公式相同，训练信号从哪里变？

ESMM 从全曝光预测点击和点击后转化的联合事件。CEOS 保留相同的线上乘积，但未点击域的真实订单能经共享骨干更新点击订单头所依赖的特征。要定位来源，需先关闭分解项。

对照来源：[ceos](../../../recommendation-components/2612.33820-ceos/README.md) · [esmm](../../../reproductions/1804.07931-esmm/README.md)

### 任务选择发生在损失还是表示层？

MMoE 用门控混合共享专家，MINT 的类目标识决定哪个点击损失参与学习。修改损失掩码并不会自动改变专家路由。

对照来源：[etsy-mint](../../../recommendation-components/2612.35836-etsy-mint/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

### CEOS 和推送留出实验都看到其他入口的反馈，为什么只有后一项能估计少发一条的影响？

CEOS 在点击与未点击路径间分解下单概率，目标是利用更多观测标签。推送实验通过随机扣留获得反事实对照，仍需候选到达不受扣留影响的假设。相邻候选共享点击时，即使单条估计准确，也不能直接相加。

对照来源：[burst-push](../../../recommendation-components/2612.44087-burst-push/README.md) · [ceos](../../../recommendation-components/2612.33820-ceos/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### 把ESMM的两塔换成MMoE或PLE，是否就可以不再区分CVR与CTCVR？ {#cross-probability-chain-versus-expert-sharing}

??? note "展开答案与例子"

    **答案：** 不能。MMoE/PLE改变参数共享路径，ESMM的条件概率定义仍成立：CVR以已点击为条件，CTCVR是曝光后点击且转化的联合事件。网络再灵活也不能把两种标签混用，更不能把无点击样本直接当成条件CVR的负例。

    **教学例子：** 示意：1000次曝光有100次点击、20次转化，CTR为10%、条件CVR为20%、CTCVR为2%；换专家门控不会把这三个分母变成同一个。

    对照来源：[esmm](../../../reproductions/1804.07931-esmm/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [ple](../../../reproductions/recsys2020-ple-ple/README.md)

### MMoE已经每任务独立gate，PLE为什么还要增加任务专属专家？ {#cross-gates-versus-private-paths}

??? note "展开答案与例子"

    **答案：** MMoE的gate不同，但被组合的专家仍供所有任务共享，任务梯度可能在同一组参数里冲突。PLE再划出专属专家，给任务保留不必与其他任务共用的变换路径，同时维持共享部分。这是共享边界的改变，不是保证每个任务指标都更好。

    **教学例子：** 示意：点击喜欢吸睛标题，满意度可能惩罚标题党；两个gate若仍反复调用同一专家会争改参数，专属路径允许各自保留一部分处理方式。

    对照来源：[mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [ple](../../../reproductions/recsys2020-ple-ple/README.md)

### FLVM预测某用户很喜欢内容，为什么Incrementality仍可能决定不额外触达他？ {#cross-engagement-not-incrementality}

??? note "展开答案与例子"

    **答案：** FLVM估计的是反馈背后的潜在价值方向；触达决策还要比较用户不受干预时是否本来也会消费。Incrementality在预算下看潜在结果差及不确定度，高自然偏好人群的额外收益可能很低。观测预测和因果增量对应不同问题。

    **教学例子：** 示意：用户本来有90%概率回访，触达后92%；另一人从10%到20%。前者绝对回访率高，后者的触达增量更大；数字仅为教学算例。

    对照来源：[flvm](../../../reproductions/2609.32839-flvm/README.md) · [incrementality](../../../reproductions/2608.10182-incrementality/README.md)

### 两位教师的权重为何不能每一步按当前学生差距重新计算？ {#cross-oct29-method-boundary}

??? note "展开答案与例子"

    **答案：** 原方法的alpha来自固定初始策略，构成训练期间固定目标的一部分；动态计算会改变目标和梯度语义。即使某动态方案也有效，仍需作为不同方法单独验证。

    **教学例子：** 教学例：初始差距1比3给出1/4与3/4，后续差距变了仍保持原权重。

    对照来源：[esmm](../../../reproductions/1804.07931-esmm/README.md) · [kl-mopd](../../../recommendation-components/2610.36973-kl-mopd/README.md)

### COTTI能代替BAFF解决实验干扰吗？ {#cross-cross-nov18-latest-cotti}

??? note "展开答案与例子"

    **答案：** 不能。历史距离不是反事实曝光或竞价干扰证据，促销概率修正和实验日志污染是不同问题。

    **教学例子：** 教学例：HDR线上control与TEN离线control不能当成同一因果基线。

    对照来源：[cotti](../../../recommendation-components/2611.22597-cotti/README.md) · [baff](../../../reproductions/2609.08725-baff/README.md)

### 为什么不能把37.88%和26.09%当成同一指标的重复验证？ {#cross-nov20-antom-3-in-1}

??? note "展开答案与例子"

    **答案：** 前者是业务组合总体损失率相对变化，后者是II阶段CB率按共同日期重加权的相对变化；分子、样本聚合和阶段不同。

    **教学例子：** 教学例：赔付争议追回会改变最终损失，但不一定同幅改变原始CB金额。

    对照来源：[antom-3-in-1](../../../recommendation-components/2611.25403-antom-3-in-1/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

### ELBO-TDS和COTTI如何分别应对促销漂移？ {#cross-nov27-elbo-tds}

??? note "展开答案与例子"

    **答案：** COTTI的CPC用常态/促销两视图的可微门控控制对比一致性，RW对历史距离重加权，ABA在服务logit上作促销校准。ELBO-TDS用多视图高斯prior与输入重建约束稳定因素，并把有标签任务留在原始观测上；没有ABA式上线概率修正。两者都依赖稳定语义假设，不能从对齐或重建直接推断因果可识别，也不能用不同生产A/B宣称彼此胜负。

    **教学例子：** 教学例：当所有视图只保留促销价时，重建不能凭空恢复常态偏好；COTTI的上调校准也不能纠正过预测。

    对照来源：[elbo-tds](../../../recommendation-components/2511.21032-elbo-tds/README.md) · [cotti](../../../recommendation-components/2611.22597-cotti/README.md)

### DuoFormer与MMoE/PLE的任务专属机制一样吗？ {#cross-cross-nov30-duoformer}

??? note "展开答案与例子"

    **答案：** 不一样。MMoE以任务gate混合共享expert；PLE把共享和专属expert逐层抽取。DuoFormer以角色掩码组织feature/hub/facet交互，低秩适配K/V，并用分歧梯度协调两路径。它们都管理共享与个性，但操作对象和信息路由不同。

    **教学例子：** 教学例：关闭一个MMoE专家权重不等于禁止另一任务facet的边；后者是DuoFormer角色约束，且允许hub间交换汇总信息。

    对照来源：[duoformer](../../../recommendation-components/2611.35395-duoformer/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [ple](../../../reproductions/recsys2020-ple-ple/README.md)

### 单任务batch的共享4B后训练，与MMoE的任务专属gate有什么根本区别？ {#cross-cross-dec04-job-person-multitask}

??? note "展开答案与例子"

    **答案：** MMoE学习不同任务如何组合共享experts，改变参数共享结构；51job用同语言模型加LoRA，通过独立任务样本、reward和课程安排更新，不存在MMoE gates。避免同batch奖励混合不保证所有任务正迁移，整体匹配RL零增益仍需承认。

    **教学例子：** 教学例：轮流做抽取batch和整体匹配batch不会自动产生两个softmax专家gate；若整体匹配噪声大，抽取提高也不能推出它同样提高。

    对照来源：[job-person-multitask](../../../recommendation-components/2612.04106-job-person-multitask/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

### 与 COTTI 的修正位置差异？ 如何用固定输入核对该差异？ {#cross-cross-closure-rolgal-cvr}

??? note "展开答案与例子"

    **答案：** RoLGaL 修训练辅助标签；COTTI 的 ABA 修冻结模型服务 logit。 高风险样本分别保留软恢复标签或全部替换为参考。

    **教学例子：** 主 CTR/CVR 标签不应被本地护栏改写。 y*=.5、g=.1，c=.5 时输出 .3。

    对照来源：[rolgal-cvr](../../../recommendation-components/2612.15876-rolgal-cvr/README.md) · [cotti](../../../recommendation-components/2611.22597-cotti/README.md)

### 与 KL-MOPD 权重区别？ 如何用固定输入核对该差异？ {#cross-cross-closure-cure-coupled}

??? note "展开答案与例子"

    **答案：** CURE 是每用户奖励矩与合组优势，KL-MOPD 是蒸馏教师权重。 校准后仍使用联合均值/方差，跨域变成常数会改变联合标准差。

    **教学例子：** 同模型换用户会重新算 CURE 校准。 因此本域 reward 相同也可得到不同优势。

    对照来源：[cure-coupled](../../../recommendation-components/2612.04785-cure-coupled/README.md) · [kl-mopd](../../../recommendation-components/2610.36973-kl-mopd/README.md)

### 服务公式相同，训练信号从哪里变？ {#cross-dec26-ceos}

??? note "展开答案与例子"

    **答案：** ESMM 从全曝光预测点击和点击后转化的联合事件。CEOS 保留相同的线上乘积，但未点击域的真实订单能经共享骨干更新点击订单头所依赖的特征。要定位来源，需先关闭分解项。

    **教学例子：** 在论文表 3 的业务 A 上，HoME 去掉一致性项后 pCVR AUC 为 0.7859，去掉共享骨干后为 0.7823，完整 CEOS 为 0.7874。这是该组离线消融结果。

    对照来源：[ceos](../../../recommendation-components/2612.33820-ceos/README.md) · [esmm](../../../reproductions/1804.07931-esmm/README.md)

### 任务选择发生在损失还是表示层？ {#cross-dec26-etsy-mint}

??? note "展开答案与例子"

    **答案：** MMoE 用门控混合共享专家，MINT 的类目标识决定哪个点击损失参与学习。修改损失掩码并不会自动改变专家路由。

    **教学例子：** 新类目商品被点击，训练时只启用新任务点击损失。即使这次没有购买，购买头仍能从该条样本学习负标签，活跃任务点击头则跳过该条。

    对照来源：[etsy-mint](../../../recommendation-components/2612.35836-etsy-mint/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

### CEOS 和推送留出实验都看到其他入口的反馈，为什么只有后一项能估计少发一条的影响？ {#cross-dec29-burst-push}

??? note "展开答案与例子"

    **答案：** CEOS 在点击与未点击路径间分解下单概率，目标是利用更多观测标签。推送实验通过随机扣留获得反事实对照，仍需候选到达不受扣留影响的假设。相邻候选共享点击时，即使单条估计准确，也不能直接相加。

    **教学例子：** 只删甲或乙损失 2 和 1，合删可能损失 5。

    对照来源：[burst-push](../../../recommendation-components/2612.44087-burst-push/README.md) · [ceos](../../../recommendation-components/2612.33820-ceos/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-29** · CEOS 在点击与未点击路径间分解下单概率，目标是利用更多观测标签。推送实验通过随机扣留获得反事实对照，仍需候选到达不受扣留影响的假设。相邻候选共享点击时，即使单条估计准确，也不能直接相加。

涉及：[burst-push](../../../recommendation-components/2612.44087-burst-push/README.md)

**2026-12-26** · MMoE 用门控混合共享专家，MINT 的类目标识决定哪个点击损失参与学习。修改损失掩码并不会自动改变专家路由。

涉及：[etsy-mint](../../../recommendation-components/2612.35836-etsy-mint/README.md)

**2026-12-26** · ESMM 从全曝光预测点击和点击后转化的联合事件。CEOS 保留相同的线上乘积，但未点击域的真实订单能经共享骨干更新点击订单头所依赖的特征。要定位来源，需先关闭分解项。

涉及：[ceos](../../../recommendation-components/2612.33820-ceos/README.md)

**2026-12-18** · KL-MOPD 由初始学生与多教师 KL 确定蒸馏权重；CURE 从同一用户当前 rollout 的矩动态校准跨域。

涉及：[cure-coupled](../../../recommendation-components/2612.04785-cure-coupled/README.md) · [kl-mopd](../../../recommendation-components/2610.36973-kl-mopd/README.md)

**2026-12-18** · COTTI 在常态/促销视图间做偏好去偏，且上线时调整冻结 logit；RoLGaL 的修正位置是训练辅助标签。

涉及：[rolgal-cvr](../../../recommendation-components/2612.15876-rolgal-cvr/README.md) · [cotti](../../../recommendation-components/2611.22597-cotti/README.md)

**2026-12-04** · 后训练任务调度不等于专家门控的正迁移保证；保留生产负/零结果与本地证据边界。

涉及：[job-person-multitask](../../../recommendation-components/2612.04106-job-person-multitask/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

**2026-11-30** · 补入duoformer的原文机制、生产证据与CPU边界；按操作对象区分同主题方法，完整实验高成本不复现。

涉及：[duoformer](../../../recommendation-components/2611.35395-duoformer/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md) · [ple](../../../reproductions/recsys2020-ple-ple/README.md)

**2026-11-27** · ELBO-TDS假设短期变化围绕相对稳定的用户/商品因素发生。它不只对齐增广表示：固定单位方差的encoder后验经重参数采样，decoder保留个体特征，跨视图prior约束抑制暂态噪声；任务预测只用原始观测的确定性均值。统计特征做分桶邻域扰动，序列随机mask，类别embedding dropout，再用全局特征选择限制增广强度。 本地L1只实现Eq3–7/Algorithm1的小型双encoder/decoder与dot-product预测器、单位高斯重参数采样和slot级增广。输入为调用者给定的分桶ID或已嵌入浮点slot：不读取生产特征或学习真实稳定因素。slot选择、各slot独立mask、MSE的元素均值是显式本地配置；没有完整字段embedding/dropout分组、时序增量trainer、MMoE、私有排序链路或公开benchmark效果比较。

涉及：[elbo-tds](../../../recommendation-components/2511.21032-elbo-tds/README.md) · [cotti](../../../recommendation-components/2611.22597-cotti/README.md)

**2026-11-20** · MMoE通过每任务gate组合共享专家；Antom在多模态编码之后，用任务query聚合共享信息再路由，并额外查离线图表示。多任务路由这一共性不表示两者可等价替换。原文生产对照是XGB/SAINT，不是MMoE；不能捏造两者实测胜负。 本地证据层级与完整实验不复现分别记录。

涉及：[antom-3-in-1](../../../recommendation-components/2611.25403-antom-3-in-1/README.md) · [mmoe](../../../reproductions/kdd2018-mmoe-mmoe/README.md)

**2026-11-18** · 本地只运行CPC/RW/ABA张量；没有历史构造、缺失常态视图回退或服务融合策略。保留paid-item新类目召回下降的作者负结果，不能拿整体AUC覆盖探索代价。 完整实验高成本不复现，未作能力或Evolve晋级证据。

涉及：[cotti](../../../recommendation-components/2611.22597-cotti/README.md) · [baff](../../../reproductions/2609.08725-baff/README.md)

**2026-10-29** · KL-MOPD把点击/价值的竞争定位到SID位置，而非只合并整物品分数：初始学生到两教师的KL差距校准一次并冻结，当前学生在自己前缀上计算加权反向KL。这与动态追逐当前KL或算术平均教师概率不同；线上收入+1.63%属于完整系统，本地只验损失与梯度，不推出业务因果效果。

涉及：[kl-mopd](../../../recommendation-components/2610.36973-kl-mopd/README.md)

**2026-10-27** · 首版：比较esmm、mmoe、ple、flvm、incrementality，围绕标签是条件事件、反馈测量还是潜在结果差与任务共享发生在哪些参数和路由上建立分析和跨论文问答。

覆盖 35 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 46 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [Statistical Learning from Attribution Sets](../../../recommendation-components/2602.06276-attribution-sets/README.md)
- [BAFF: Bid-Aware Filter Family for Mitigating Training Data Interference in RTB A/B Tests](../../../reproductions/2609.08725-baff/README.md)
- [Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking](../../../recommendation-components/2610.27423-baseline-incremental/README.md)
- [CASI: Credit Assignment via Set Intervention for Agentic Retrieval](../../../reproductions/2610.20293-casi/README.md)
- [Causal Representation Learning for Generalisable Recommendation](../../../reproductions/2605.27043-causal-representation/README.md)
- [Deep-learning Causal Retrieval Optimization for Efficient e-commerce Distribution in Pinterest](../../../reproductions/2607.14161-causal-retrieval/README.md)
- [Click A, Buy B: Rethinking Conversion Attribution in E-Commerce Recommendations](../../../reproductions/2507.15113-click-a-buy-b/README.md)
- [Learned Cross-Task Relationships in Multi-Task Models](../../../recommendation-components/2609.28776-cross-task-relationships/README.md)
- [Counteracting Duration Bias in Video Recommendation via Counterfactual Watch Time](../../../reproductions/2406.07932-cwm/README.md)
- [DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](../../../reproductions/2605.17863-dadf/README.md)
- [Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System](../../../reproductions/2607.12578-danet/README.md)
- [DCEO: Direct Causal Effect Optimization for Long-Term User Value Modeling in E-commerce Search](../../../reproductions/2608.25635-dceo/README.md)
- [Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](../../../reproductions/2601.20215-easq/README.md)
- [Effective Knowledge Transfer for Multi-Task Recommendation Models](../../../reproductions/2605.05730-ektm/README.md)
- [Entire Space Multi-Task Model: An Effective Approach for Estimating Post-Click Conversion Rate](../../../reproductions/1804.07931-esmm/README.md)
- [Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](../../../reproductions/2609.32839-flvm/README.md)
- [Generative Pseudo-Labeling for Pre-Ranking with LLMs](../../../reproductions/2602.20995-gpl-prerank/README.md)
- [Hierarchical GTV Estimation: Bridging the Gap between Container-Level Ranking and Item-Level Conversion](../../../recommendation-components/2610.32420-hge/README.md)
- [From Prediction to Incrementality: Causal Optimization for Large-Scale Targeting and Recommendation](../../../reproductions/2608.10182-incrementality/README.md)
- [Lightweight Ranking Heads: Accelerating Multi-Task Experimentation in Production Recommender Systems](../../../reproductions/2609.25433-light-heads/README.md)
- [LLM-Derived Priors for Thompson Sampling in Cold-Start Comment Recommendation](../../../reproductions/2608.03382-llm-ts-prior/README.md)
- [Macro Graph of Experts for Billion-Scale Multi-Task Recommendation](../../../reproductions/2506.10520-mgoe/README.md)
- [Modeling Task Relationships in Multi-task Learning with Multi-gate Mixture-of-Experts](../../../reproductions/kdd2018-mmoe-mmoe/README.md)
- [Bridging Passive and Active: Enhancing Conversation Starter Recommendation via Active Expression Modeling](../../../reproductions/2605.05855-pa-bridge/README.md)
- [PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](../../../reproductions/2605.21752-pearl-percentile/README.md)
- [PinEqualizer: Full Funnel Content Exploration and Debiasing System at Pinterest](../../../reproductions/2607.22518-pinequalizer/README.md)
- [Progressive Layered Extraction (PLE): A Novel Multi-Task Learning Model for Personalized Recommendations](../../../reproductions/recsys2020-ple-ple/README.md)
- [Cold-Starting Podcast Ads and Promotions with Multi-Task Learning on Spotify](../../../reproductions/2601.02306-podcast-mtl/README.md)
- [Measuring and Mitigating Identity-Cue Preference Drift in LLM-based Recommender Systems](../../../reproductions/2609.34229-promptshift/README.md)
- [RAMP: Robust Ad Recommendation Under Limited Personalized-Feature Availability via Masking and Alignment Pathways](../../../reproductions/2607.17473-ramp/README.md)
- [Synthetic Data from Cross-Domain Events for Large-Scale Recommendation Systems](../../../reproductions/2606.00282-scalr/README.md)
- [SMES: Towards Scalable Multi-Task Recommendation via Expert Sparsity](../../../reproductions/2602.09386-smes/README.md)
- [TWICE: Two-Clock, Two-Window Learning for Long-Horizon Conversion Prediction in Online Advertising](../../../reproductions/2607.25404-twice/README.md)
- [Multi-Objective Ranking for Live-Streaming: Balancing Fresh and Delayed Signals with Segment-Aware Targeting](../../../reproductions/2608.04455-twitch-mor/README.md)
- [Jointly Optimizing Debiased CTR and Uplift for Coupons Marketing: A Unified Causal Framework](../../../reproductions/2602.12972-unimvt/README.md)
- [KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](../../../recommendation-components/2610.36973-kl-mopd/README.md)
- [COTTI: Contrastive Training and Time-Aware Inference for Robust Industrial Recommendation under Promotional Drift](../../../recommendation-components/2611.22597-cotti/README.md)
- [Antom 3-in-1 Transformer: A Payment Foundation Model](../../../recommendation-components/2611.25403-antom-3-in-1/README.md)
- [ELBO_TDS: Temporal Distribution Shift Generalization for Industry-Scale Recommender Systems](../../../recommendation-components/2511.21032-elbo-tds/README.md)
- [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](../../../recommendation-components/2611.35395-duoformer/README.md)
- [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](../../../recommendation-components/2612.04106-job-person-multitask/README.md)
- [RoLGaL: Robust Learning for CVR Prediction via Guardrail-Guided Labeling](../../../recommendation-components/2612.15876-rolgal-cvr/README.md)
- [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](../../../recommendation-components/2612.04785-cure-coupled/README.md)
- [Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction](../../../recommendation-components/2612.33820-ceos/README.md)
- [Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling](../../../recommendation-components/2612.35836-etsy-mint/README.md)
- [Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter](../../../recommendation-components/2612.44087-burst-push/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/recommendation/feedback-multitask-causality.md) · [返回全部精读卡片](../index.md)
