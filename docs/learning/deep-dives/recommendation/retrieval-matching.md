---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 召回覆盖从哪里来：用户表示、正例组织与负例难度

[搜广推](../index.md) · 更新 2026-12-18 · 48 篇主题资料 / 16 篇重点对照

候选生成先决定后续排序能看见什么。YouTube DNN说明单用户向量如何进入近邻检索，Airbnb EBR把监督放回搜索—浏览—预订旅程，MIMA让同请求多正例分配给互补兴趣，MDCNS改变负例的难度与多视角监督。这四种改动分别作用于表示、标签、兴趣分工和梯度，不能用召回数变大统一解释。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/recommendation/retrieval-matching.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：召回接口：单向量还是多兴趣通道 · 正例来自下一行为、旅程还是同请求集合 · 负例难度与教师监督如何改变梯度 · 固定候选预算及库存/数据替代边界

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Deep Neural Networks for YouTube Recommendations](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md) · [原始来源](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/)<br>章节：背景与主要改动、核心公式、本地复现 | 聚合观看历史和上下文，经DNN形成用户向量，以下一视频大规模分类训练，服务时按与视频向量的点积近邻检索。 | 独立物品向量便于索引，单个用户向量需承载多种兴趣；召回阶段仍需与精排分工。本地公开小数据不等于百万级生产索引。 |
| [Applying Embedding-Based Retrieval to Airbnb Search](../../../reproductions/2601.06873-airbnb-ebr/README.md) · [原始来源](https://arxiv.org/abs/2601.06873)<br>章节：背景与主要改动、核心公式、复现边界 | 仍使用query/item内积双塔，但按搜索、浏览、预订旅程构造正例与hard negatives，并用流量replay对齐首阶段召回。 | 训练标签更贴近市场旅程，实际覆盖还受地理过滤、库存更新和索引影响；本地MovieLens代理不能验证住宿库存约束或线上收益。 |
| [MIMA: Multi-Interest Recommendation via Multi-Positive Exclusive Assignment](../../../reproductions/2609.12842-mima/README.md) · [原始来源](https://arxiv.org/abs/2609.12842)<br>章节：背景与主要改动、核心公式、复现边界 | causal decoder产生多个兴趣，同请求多正例用一对一最优匹配监督，再以兴趣激活概率校准多通道分数。 | 排他分配抑制所有正例挤到同一兴趣，但依赖真实多正例集合及路由校准；本地相邻行为组替代同请求成交，不能直接证明生产兴趣分解。 |
| [Divergence Meets Consensus: A Multi-Source Negative Sampling Framework for Sequential Recommendation](../../../reproductions/2605.19651-mdcns/README.md) · [原始来源](https://arxiv.org/abs/2605.19651)<br>章节：背景与主要改动、核心公式、本地复现 | Self、Peer、Teacher多视角在候选池上评分，以模型分歧修正难负例排序，再把Teacher整池软分布蒸馏回Self。 | 比单一高分负例提供更多监督，但难负例仍可能是假负例，分歧也不等于标签真错；需要对齐候选池、采样预算和训练成本。 |
| [WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search](../../../recommendation-components/2611.00530-wesearch/README.md) · [原始来源](https://arxiv.org/abs/2611.00530v1)<br>章节：背景与主要改动、核心公式、代码映射 | 簇只收缩候选空间，再对原子文档做OPQ粗排和特征FFN精排；固定簇/码本还能挂载新文档，不必逐SID前缀解码。 | 簇选择仍有漏召回风险；查表精确仅说明对既有量化向量的距离恒等，不等于训练表示或生产质量更好。局部快照也不等于分布式原子刷新。 |
| [From Waste to Discovery: Recycling High-Scored Unexposed Candidates in Taobao Feed Recommendation](../../../recommendation-components/2611.05997-ured/README.md) · [原始来源](https://arxiv.org/abs/2611.05997)<br>章节：核心公式、数据协议、代码映射与结果边界 | 从既有排序日志回收高分未展示项，按时间建用户池，再按曝光类目筛选。 | 只重用已经被打过分的候选，不创造语义索引里的新命中；依赖历史新鲜度和曝光记录。 |
| [From Relevance to Utility: Rubric Alignment in Yuanbao Search](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md) · [原始来源](https://arxiv.org/abs/2611.22503v1)<br>章节：背景与主要改动、核心公式、同主题对照、高成本完整实验 | 传统逐文档相关性不等于给下游推理提供有用证据。元宝先生成查询特定的加权正向标准和扣分标准，用蒸馏标签统一训练召回与四头排序，再用集合奖励训练选择器。低于组均值的轨迹并不接受负优势惩罚，而是按奖励差蒸馏组内最佳轨迹。 | WeSearch用簇和原子文档匹配收缩候选空间；元宝用rubric统一上游标签和最终集合奖励。两者不是同一种SID/召回架构，局部ADC或双分支loss都不能替代端到端搜索验证。 |
| [IntentFlow: An Intent-Driven Real-Time Multimodal Search System with Image-Text Queries at Xiaohongshu](../../../recommendation-components/2611.20448-intentflow/README.md) · [原始来源](https://arxiv.org/abs/2611.20448v1)<br>章节：背景与主要改动、核心公式、同主题对照、高成本完整实验 | 相同图片上的找同款、找搭配和问使用信息需要不同证据，纯视觉相似性不足。IntentFlow将意图层级、可验证三档相关性、agentic数据构造、多模态检索和意图条件重排统一起来。索引固定后只在查询侧进行高层LoRA与六专家残差投影，避免全库重算。 | WeSearch用簇限制候选并原子匹配；IntentFlow先定义请求满足所需证据，再让查询编码适配固定文档空间。一个侧重候选组织，一个侧重意图监督与查询表示，均不能仅凭组件前后向推断线上收益。 |
| [From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation](../../../recommendation-components/2611.26096-lser-serving/README.md) · [原始来源](https://arxiv.org/abs/2611.26096v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | LSER在双塔召回的用户侧融合会话、较长期历史、请求特征与可选LLM语义向量。较重encoder异步nearline计算，在线请求只读取已完成向量并融合/ANN检索。LLM路径并不替代BERT4Rec式encoder，而提供同一时间窗口的补充语义视角。 | YouTube DNN把聚合观看历史与上下文经非线性用户塔变成召回向量，训练为下一次观看分类；LSER显式区分session/history序列encoder，并可加入LLM辅助语义向量与nearline刷新。两者都能以用户向量查询离线item索引，差异是表征和更新合同，不是把ANN改为LLM逐token生成。原文线上对照是规则引擎，不是YouTube DNN；本地接口不提供两者质量胜负。 |
| [LARF: Learning-aligned Reasoning Framework for Search Relevance](../../../recommendation-components/2611.32125-larf/README.md) · [原始来源](https://arxiv.org/abs/2611.32125v1)<br>章节：核心公式、与已有方法的关系、论文离线与线上效果、结果、负控与边界 | 五维ordinal相关性奖励、同query文档PNR与terminal六digit margin，再以训练期生成监督辅助五分类head；本地仅CPU reward/目标及logit梯度，不构造CoT或运行网络。 | Yuanbao Rubric以query特定标准统一检索、排序与集合选择；LARF把训练信号落到单文档五维等级和terminal决策。PNR有序pair不等于跨文档rubric覆盖，dual-head联合目标也不是蒸馏组内最佳轨迹；线上链路和指标不能相加。 |
| [OneQuery: Unified Sequence-to-Structure Generation for Multilingual E-commerce Query Understanding](../../../recommendation-components/2611.33653-onequery/README.md) · [原始来源](https://arxiv.org/abs/2611.33653v1)<br>章节：与已有方法的关系、结果、负控与边界 | 本地只执行Eq5–13的reward、优势和clipping算术。QT输入为显式tuple列表，不发明私有标注串的parser；无效schema直接拒绝，不猜造格式reward。空串对空串编辑相似度取1、sigma采用总体标准差、delta=1e-8是显式边界约定。没有语言模型、schema约束解码、部分标注补齐、SFT、GRPO参数训练、蒸馏或服务；gold只作为reward计算输入，不存在读取gold的Agent。 | LARF把单文档相关性建成五维ordinal标签，并使用PNR、规则反馈和terminal digit margin；OneQuery监督的是同一query的四个异构结构字段。OneQuery的QT reward是完整集合exact match，不能换成LARF的分级距离或文档间有序pair。LARF训练期生成head/服务分类head也不等于OneQuery的头部缓存/尾部蒸馏。两篇作者线上指标不可直接比较。 |
| [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance](../../../recommendation-components/2612.03806-real-labeling/README.md) · [原始来源](https://arxiv.org/abs/2612.03806v1)<br>章节：背景与主要改动、核心公式与选择合同、论文离线与线上效果、同主题比较与边界 | REAL把人工核查错误按行业与混淆格组织，诊断/聚类后生成规则patch，先排除单项退化再在固定validation选subset；低置信度替代label复核服务离线标注。 | 元宝用query-specificutilityrubric统一召回/排序标签与集合奖励；REAL优化grade规则版本，不执行元宝setreward/GRPO。生产新增标签和teacher更新蒸馏是整体干预，局部核不支持两系统能力比较。 |
| [Where Taste Meets Intent: Relevance-Gated Personalization for Apple Music Search](../../../recommendation-components/2612.26242-apple-music-gated/README.md) · [原始来源](https://arxiv.org/abs/2612.26242v1)<br>章节：同主题比较与边界 | Apple Music 在已存在基础相关性的候选上施加品味与历史匹配门控。 | ELISE 的候选补全与分数校准影响可召回范围；新门控影响个人化重排可以超越基础相关性的幅度。 |
| [From Relevance to Utility: Yuanbao Search for LLM Agents](../../../recommendation-components/2612.29115-yuanbao-utility/README.md) · [原始来源](https://arxiv.org/abs/2612.29115v1)<br>章节：同主题比较与边界 | 新元宝论文明确交给下游 Agent 的证据集合效用，先资格判断再覆盖并集，最后冲突冗余扣分。 | 旧 Yuanbao Rubric Alignment 本地重点是布尔奖励和双分支 GRPO，新稿显式文档年龄、权威、否决与逐子标准集合效用。 |
| [Approximate Reverse Indexing for Ephemeral Content Retrieval](../../../recommendation-components/2612.00284-ari-reverse/README.md) · [原始来源](https://arxiv.org/abs/2612.00284v1)<br>章节：同主题比较与边界 | LSER 把较重的用户向量 nearline 计算并读取最近完成值，ARI 把新内容的检索工作移到发布路径。两者均要版本一致，但缓存对象不同。 | 开播更新影响 ARI；用户新会话影响 LSER。 |
| [RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval](../../../recommendation-components/2612.03359-rlef-retrieval/README.md) · [原始来源](https://arxiv.org/abs/2612.03359v1)<br>章节：同主题比较与边界 | Yuanbao Search 将集合效用用于检索、排序与证据选择；RLEF 的奖励来自固定 app 索引中生态反馈加权的目标排名。 | 同样相关的重复片段可能不增加 Yuanbao 的集合效用。 |

</div>

## 取舍分析 {#analysis}

### 先判断瓶颈在覆盖、监督还是兴趣坍缩

YouTube DNN把历史压到一个用户向量，Airbnb EBR保留类似检索接口而重新组织旅程监督；这两者不能仅凭双塔外形判成同一训练问题。MIMA的关键也不只是多输出几个向量，而是同请求多正例的一对一分配，否则多个兴趣仍可能追同一个正例。比较必须固定最终返回预算，才能分清表示改进和检索更多的收益。

对照来源：[youtube-dnn](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md) · [airbnb-ebr](../../../reproductions/2601.06873-airbnb-ebr/README.md) · [mima](../../../reproductions/2609.12842-mima/README.md)

### 难负例与多正例承担不同职责

MDCNS从未交互候选中寻找模型认为困难且有分歧的负例，让Self接收整池教师信号；MIMA则从真实正例集合学习兴趣分工。把未点击候选一律当负例，或把时间相邻行为自动当同请求互补正例，都会改变监督含义。Airbnb EBR的旅程定义提醒我们：先记录行为阶段和曝光条件，再解释损失变小意味着什么。

对照来源：[mdcns](../../../reproductions/2605.19651-mdcns/README.md) · [mima](../../../reproductions/2609.12842-mima/README.md) · [airbnb-ebr](../../../reproductions/2601.06873-airbnb-ebr/README.md)

### 簇的职责是约束候选，不是替文章决定唯一语义路径

WeSearch在簇并集内保留原子文档，再区分粗排与特征精排；MIMA则让多个用户兴趣各自提出候选。两者都应在最终去重预算固定时比较覆盖，不能因多取候选宣称表征改善。ADC恒等式只验证同一量化向量的计算，新文档挂载复用固定参数也不能替代完整训练或模型/索引联合刷新。

对照来源：[wesearch](../../../recommendation-components/2611.00530-wesearch/README.md) · [mima](../../../reproductions/2609.12842-mima/README.md)

### 日志再利用不是新的匹配表征

WeSearch 先用簇收缩检索空间，再以 OPQ 和特征打分；URED 反过来依赖既有打分，把当时没展示的高分项积累成独立通道。比较应固定召回与展示配额，另检查去重、索引新鲜度和重复曝光。

对照来源：[ured](../../../recommendation-components/2611.05997-ured/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

### 元宝搜索：Rubric 对齐检索、排序与集合选择：区别机制与能力

对应§2.1、Eq4–6。正向标准允许多文档共同覆盖，负向标准由任一文档触发扣分；focal pairwise 是标签差减分数差的 hinge，不是普通 CE。两分支分别求均值；较差轨迹的权重作用于同一个最佳轨迹的 token NLL，保留 padding mask、空分支和奖励并列时零更新。参考 KL 由调用者显式提供，不擅自选择估计器。 WeSearch用簇和原子文档匹配收缩候选空间；元宝用rubric统一上游标签和最终集合奖励。两者不是同一种SID/召回架构，局部ADC或双分支loss都不能替代端到端搜索验证。

对照来源：[yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

### IntentFlow：意图条件多模态搜索与固定索引适配：区别机制与能力

实现Eq16、18–21、24：同一查询门控混合两个共享瓶颈分支（原设置rank8/64），保留冻结基础投影；蒸馏两方向使用相同合法候选并detach教师；CSLS只减去文档对训练query参考库的离线密度项。零初始化up projection是本地稳定初始化约定，原文未明确此初始化，不伪称完整模型配方。 WeSearch用簇限制候选并原子匹配；IntentFlow先定义请求满足所需证据，再让查询编码适配固定文档空间。一个侧重候选组织，一个侧重意图监督与查询表示，均不能仅凭组件前后向推断线上收益。

对照来源：[intentflow](../../../recommendation-components/2611.20448-intentflow/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

### From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation

YouTube DNN把聚合观看历史与上下文经非线性用户塔变成召回向量，训练为下一次观看分类；LSER显式区分session/history序列encoder，并可加入LLM辅助语义向量与nearline刷新。两者都能以用户向量查询离线item索引，差异是表征和更新合同，不是把ANN改为LLM逐token生成。原文线上对照是规则引擎，不是YouTube DNN；本地接口不提供两者质量胜负。 session使用已记录的session ID，历史窗口止于session起点；所有事件严格早于label/request cutoff。通道资格、ID映射、回看长度和session规则是外部合同，未公开的receipt schema不能猜造。原文没有给出通用TTL；本地按(as_of,written_at)防异步乱序回退是接口防护，不冒称论文算法。

对照来源：[lser-serving](../../../recommendation-components/2611.26096-lser-serving/README.md) · [youtube-dnn](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md)

### 同在元宝搜索，监督对象仍要区分文档等级与集合效用

LARF Eq.3–5排除gold tie，把predicted tie计半分，再按组规模缩放有序一致性；Yuanbao Rubric允许多个文档共同覆盖正标准、任一文档触发负标准。LARF Eq.8–10对所有非gold六digit取最强竞争者，不只相邻等级；其Eq.12在训练保留生成head，服务时才删除。Gold-conditioned CoT仅是训练target构造，不能转化为评测Agent可见gold。两篇生产A/B的真实对照均有价值，但HSR/LSR与GSB不是同一指标，LARF8B离线50.98也不属于1.7B部署学生。

对照来源：[larf](../../../recommendation-components/2611.32125-larf/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

### OneQuery的QT reward能换成LARF的ordinal距离吗？

LARF把单文档相关性建成五维ordinal标签，并使用PNR、规则反馈和terminal digit margin；OneQuery监督的是同一query的四个异构结构字段。OneQuery的QT reward是完整集合exact match，不能换成LARF的分级距离或文档间有序pair。LARF训练期生成head/服务分类head也不等于OneQuery的头部缓存/尾部蒸馏。两篇作者线上指标不可直接比较。

对照来源：[onequery](../../../recommendation-components/2611.33653-onequery/README.md) · [larf](../../../recommendation-components/2611.32125-larf/README.md)

### 同叫rubric，规则版本与训练奖励不是同一对象

元宝rubric描述查询需要怎样的证据，正向标准可由多文档共同覆盖，负向标准由任一文档触发，并用于召回/排序与集合选择训练。REALrubric界定query–item四级相关性，错误模式触发行业规则修订；candidate由固定validation做singleton非退化过滤和subset选择。相似的术语不意味着REAL本地selector保留了元宝训练算法，也不意味着两篇线上收益来自同一机制。REAL下游只固定人工H而总数据增至11H，线上还经过teacher继续训练/蒸馏，必须保留整体干预和扩量混杂边界。

对照来源：[real-labeling](../../../recommendation-components/2612.03806-real-labeling/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

### 个性化增量的相关性约束

相同 embeddings 可以产生候选相似性或用户品味相似性。门控把后者乘以查询条件，避免用历史证明当前意图。ELISE 的分位数匹配与门控分别约束召回分数和个性化增量。

对照来源：[apple-music-gated](../../../recommendation-components/2612.26242-apple-music-gated/README.md) · [elise](../../../reproductions/2607.10239-elise/README.md)

### 从集合奖励到可审计的证据分量

上一份论文已说明多文档共同覆盖正向标准与扣分触发；新稿把合格证据和 raw 匹配分开，允许消减重复与矛盾。两份管线的线上结果属于不同论文实验，能共用概念但不能混合数值。

对照来源：[yuanbao-utility](../../../recommendation-components/2612.29115-yuanbao-utility/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

### ARI：短时直播内容的两跳逆索引

ARI 缓存短时内容的 seed posting，LSER 缓存用户侧较重向量。 相似度正确也无法保证候选还在播，结束身份需由调用者提供。 排名第一的结束直播被删除，下一项晋升。

对照来源：[ari-reverse](../../../recommendation-components/2612.00284-ari-reverse/README.md) · [lser-serving](../../../recommendation-components/2611.26096-lser-serving/README.md)

### RLEF：冻结索引上的生态反馈奖励

RLEF 折扣目标排序；Yuanbao 关注证据集合对答案的 utility。 把缺失目标当零可能隐藏截断造成的收益偏差。 传入只有前两项而目标在第 3 项时，应显式报错。

对照来源：[rlef-retrieval](../../../recommendation-components/2612.03359-rlef-retrieval/README.md) · [yuanbao-utility](../../../recommendation-components/2612.29115-yuanbao-utility/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### MIMA返回多个兴趣后Recall上升，怎样区分兴趣互补与单纯多取候选？ {#cross-more-interests-not-more-budget}

??? note "展开答案与例子"

    **答案：** 把多个通道合并去重后的总K固定，再与单向量召回比较；检查不同兴趣的正例分配和命中是否互补。MIMA的一对一监督与激活校准才是机制，YouTube DNN的单向量接口是比较起点。若每个兴趣都额外拿K个候选，覆盖上升不能单独归功于兴趣建模。

    **教学例子：** 示意：跑步与摄影两个通道各取50条，合并后固定100条；应与单通道100条比较，不能与单通道50条比较后宣称兴趣翻倍有效。

    对照来源：[mima](../../../reproductions/2609.12842-mima/README.md) · [youtube-dnn](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md)

### 为什么Airbnb EBR和MDCNS都强调负例，却不能直接把模型最高分的未点击项当最好的负例？ {#cross-hard-negative-is-not-ground-truth}

??? note "展开答案与例子"

    **答案：** Airbnb的难负例要放在搜索旅程和行为阶段中解释，MDCNS再用多视角分歧避免只追Self偏好。未点击可能来自未充分曝光、替代关系或标注缺失；最高分只表示当前模型认为相近，不保证它确实无关。应同时控制假负例、多样性及采样预算。

    **教学例子：** 示意：用户只预订了一家房，另两家同样合适但已满房。把这两家当绝对无关负例，会把库存结果错误写成语义偏好。

    对照来源：[airbnb-ebr](../../../reproductions/2601.06873-airbnb-ebr/README.md) · [mdcns](../../../reproductions/2605.19651-mdcns/README.md)

### 精排更强为什么仍补不回召回漏掉的兴趣，换训练目标又能改变哪一步？ {#cross-recall-versus-ranking-boundary}

??? note "展开答案与例子"

    **答案：** 精排只在已有候选中排序，无法创造未入池物品。YouTube DNN明确分开召回与精排，MIMA用多正例分工改变哪些兴趣能提出候选，MDCNS改变检索表征接收的负例梯度。三者应分别检查候选覆盖、固定K质量和后续排序，不能只看最终点击就定位瓶颈。

    **教学例子：** 示意：100个候选全是跑鞋时，精排无法展示相机；多兴趣召回先提名相机，精排才有机会比较它与跑鞋的当前价值。

    对照来源：[youtube-dnn](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md) · [mima](../../../reproductions/2609.12842-mima/README.md) · [mdcns](../../../reproductions/2605.19651-mdcns/README.md)

### URED 能找回从未进入任何历史排序候选池的文档吗？ {#cross-candidate-pool-history-versus-clusters}

??? note "展开答案与例子"

    **答案：** 不能，它的输入来自历史排序器。WeSearch 的检索索引可以在其可用快照中为文档产生首次候选；两个入口不互相替代。

    **教学例子：** 示意：刚上线的商品可进更新后的索引；在任何请求给它打分之前，它不会从 URED 日志池凭空出现。

    对照来源：[ured](../../../recommendation-components/2611.05997-ured/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

### 元宝和WeSearch改动的是同一层吗？ {#cross-cross-nov18-latest-yuanbao-rubric}

??? note "展开答案与例子"

    **答案：** 不是。前者统一效用监督并优化集合；后者主要改变簇内原子文档匹配。

    **教学例子：** 教学例：ADC距离正确不能证明最终三个证据文档没有重复、缺漏或过期信息。

    对照来源：[yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

### 它和WeSearch的簇约束有什么区别？ {#cross-cross-nov18-latest-intentflow}

??? note "展开答案与例子"

    **答案：** 固定索引适配改变query如何落入已有文档空间；簇约束改变候选空间组织，两者可组合但不是相互替代。

    **教学例子：** 教学例：query残差改变而doc向量逐位不变，只证明固定索引接口成立。

    对照来源：[intentflow](../../../recommendation-components/2611.20448-intentflow/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

### 与YouTube DNN候选生成相比，LSER新增什么而不是LLM直接生成推荐？ {#cross-nov20-lser-serving}

??? note "展开答案与例子"

    **答案：** YouTube DNN聚合历史/上下文后用用户塔召回；LSER区分短长序列编码，增加可选LLM辅助特征与异步时效合同。两者仍可用用户向量查离线item索引，不是让LLM逐token生成item ID。

    **教学例子：** 教学例：关闭LSER的LLM向量后仍是学习双塔召回，在线A/B也正是这个未启用LLM的版本。

    对照来源：[lser-serving](../../../recommendation-components/2611.26096-lser-serving/README.md) · [youtube-dnn](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md)

### PNR奖励很高是否说明证据集合已满足query rubric？ {#cross-nov25-larf-pnr}

??? note "展开答案与例子"

    **答案：** 不说明。PNR只看同query文档的预测等级是否复现gold顺序；rubric集合效用关心多文档覆盖与负标准触发。正确顺序仍可能缺关键事实或包含触发扣分的文档。

    **教学例子：** 教学例：两个文档顺序都排对但都遗漏日期证据，PNR可高而时效rubric未覆盖；补一篇日期文档可能提高集合覆盖而不改变原pair顺序。

    对照来源：[larf](../../../recommendation-components/2611.32125-larf/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

### OneQuery的QT reward能换成LARF的ordinal距离吗？ {#cross-nov26-onequery}

??? note "展开答案与例子"

    **答案：** LARF把单文档相关性建成五维ordinal标签，并使用PNR、规则反馈和terminal digit margin；OneQuery监督的是同一query的四个异构结构字段。OneQuery的QT reward是完整集合exact match，不能换成LARF的分级距离或文档间有序pair。LARF训练期生成head/服务分类head也不等于OneQuery的头部缓存/尾部蒸馏。两篇作者线上指标不可直接比较。

    **教学例子：** 教学例：参考含brand和product，少一个字段时QT reward=0；不能按匹配了一半给0.5，或按等级距离衰减。

    对照来源：[onequery](../../../recommendation-components/2611.33653-onequery/README.md) · [larf](../../../recommendation-components/2611.32125-larf/README.md)

### REAL与元宝都用rubric，是否在优化同一种对象？ {#cross-cross-dec04-real-labeling}

??? note "展开答案与例子"

    **答案：** 不是。REAL从人工标注错误修订行业grade规则并在validation选版本；元宝以query-specific utility rubric对齐召回/排序与集合选择训练信号。规则subset准确率不是set reward或GRPO loss。

    **教学例子：** 教学例：REAL澄清游戏下载query的grade边界；元宝判断多篇证据共同覆盖问题需求，两者的成功单位不同。

    对照来源：[real-labeling](../../../recommendation-components/2612.03806-real-labeling/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

### 为什么历史很长也可能不应增加某一候选分数？ {#cross-cross-dec18-apple-music-gated}

??? note "展开答案与例子"

    **答案：** 若文本匹配低于相关性门槛，公式把整个个性化分量乘零。历史次数的饱和发生在门控内部。

    **教学例子：** 候选 A 曾被反复播放，但用户这次搜索完全不同风格，A 的词匹配不足时基础排序不变。

    对照来源：[apple-music-gated](../../../recommendation-components/2612.26242-apple-music-gated/README.md) · [elise](../../../reproductions/2607.10239-elise/README.md)

### 集合正向覆盖已达 1，还可能得到小于 1 的净效用吗？ {#cross-cross-dec18-yuanbao-utility}

??? note "展开答案与例子"

    **答案：** 可以。冲突与冗余按选中的原始证据计数，从覆盖中减去，再裁剪及检查必需条件。

    **教学例子：** 互补文档覆盖所有标准，再加入一条无新增证据的矛盾文档，覆盖仍为 1 但净效用下降。

    对照来源：[yuanbao-utility](../../../recommendation-components/2612.29115-yuanbao-utility/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

### ARI 与 LSER 缓存哪一侧？ 如何用固定输入核对该差异？ {#cross-cross-closure-ari-reverse}

??? note "展开答案与例子"

    **答案：** ARI 缓存短时内容的 seed posting，LSER 缓存用户侧较重向量。 相似度正确也无法保证候选还在播，结束身份需由调用者提供。

    **教学例子：** 开播更新影响 ARI；用户新会话影响 LSER。 排名第一的结束直播被删除，下一项晋升。

    对照来源：[ari-reverse](../../../recommendation-components/2612.00284-ari-reverse/README.md) · [lser-serving](../../../recommendation-components/2611.26096-lser-serving/README.md)

### 与 Yuanbao 的效用差异？ 如何用固定输入核对该差异？ {#cross-cross-closure-rlef-retrieval}

??? note "展开答案与例子"

    **答案：** RLEF 折扣目标排序；Yuanbao 关注证据集合对答案的 utility。 把缺失目标当零可能隐藏截断造成的收益偏差。

    **教学例子：** 同样相关的重复片段可能不增加 Yuanbao 的集合效用。 传入只有前两项而目标在第 3 项时，应显式报错。

    对照来源：[rlef-retrieval](../../../recommendation-components/2612.03359-rlef-retrieval/README.md) · [yuanbao-utility](../../../recommendation-components/2612.29115-yuanbao-utility/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-18** · Yuanbao Search 将集合效用用于检索、排序与证据选择；RLEF 的奖励来自固定 app 索引中生态反馈加权的目标排名。

涉及：[rlef-retrieval](../../../recommendation-components/2612.03359-rlef-retrieval/README.md) · [yuanbao-utility](../../../recommendation-components/2612.29115-yuanbao-utility/README.md)

**2026-12-18** · LSER 把较重的用户向量 nearline 计算并读取最近完成值，ARI 把新内容的检索工作移到发布路径。两者均要版本一致，但缓存对象不同。

涉及：[ari-reverse](../../../recommendation-components/2612.00284-ari-reverse/README.md) · [lser-serving](../../../recommendation-components/2611.26096-lser-serving/README.md)

**2026-12-18** · 在旧元宝对齐路线旁增加文档与集合的分解效用、证据合格与冗余分母。

涉及：[yuanbao-utility](../../../recommendation-components/2612.29115-yuanbao-utility/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

**2026-12-18** · 增加 Apple Music 的四区相关性门控，与语义召回尺度校准并列。

涉及：[apple-music-gated](../../../recommendation-components/2612.26242-apple-music-gated/README.md) · [elise](../../../reproductions/2607.10239-elise/README.md)

**2026-12-04** · 补入REAL固定v1、11天生产AB和L1外部验证簿记；区分行业grade规则修订与元宝utility训练奖励，保留扩量混杂和完整高成本DONE。

涉及：[real-labeling](../../../recommendation-components/2612.03806-real-labeling/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

**2026-11-26** · 本地只执行Eq5–13的reward、优势和clipping算术。QT输入为显式tuple列表，不发明私有标注串的parser；无效schema直接拒绝，不猜造格式reward。空串对空串编辑相似度取1、sigma采用总体标准差、delta=1e-8是显式边界约定。没有语言模型、schema约束解码、部分标注补齐、SFT、GRPO参数训练、蒸馏或服务；gold只作为reward计算输入，不存在读取gold的Agent。

涉及：[onequery](../../../recommendation-components/2611.33653-onequery/README.md) · [larf](../../../recommendation-components/2611.32125-larf/README.md)

**2026-11-25** · 实际重读Yuanbao Rubric当前README与LARF固定v1全文，补充单文档ordinal/PNR/terminal监督和多文档rubric集合效用的界线，并分开训练期gold构造、生成head训练、仅分类服务及8B/1.7B指标。LARF仅CPU公式组件；64H20私有完整流程成本过高不复现，审查DONE。

涉及：[larf](../../../recommendation-components/2611.32125-larf/README.md) · [yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)

**2026-11-21** · 复核 HILL 原文表 8：单层 MoNN Small 是基线，Medium → Small 的线上广告指标提升 1.22%，Large → Small 提升 2.57%。这项更正不改变召回机制对比，也不是本地复现结果。

涉及：[hill-index](../../../reproductions/2604.12965-hill-index/README.md)

**2026-11-20** · YouTube DNN把聚合观看历史与上下文经非线性用户塔变成召回向量，训练为下一次观看分类；LSER显式区分session/history序列encoder，并可加入LLM辅助语义向量与nearline刷新。两者都能以用户向量查询离线item索引，差异是表征和更新合同，不是把ANN改为LLM逐token生成。原文线上对照是规则引擎，不是YouTube DNN；本地接口不提供两者质量胜负。 原文线上证据与本地合同分开记录。

涉及：[lser-serving](../../../recommendation-components/2611.26096-lser-serving/README.md) · [youtube-dnn](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md)

**2026-11-18** · 输入仅为外部融合特征和候选分数；没有用规则假装0.8B意图识别器，也未实现完整LoRA/VLM、agentic核验或NDCG权重训练链。文档输入在诊断中保持不变，不意味着语义召回已提升。 完整实验高成本不复现，未作能力或Evolve晋级证据。

涉及：[intentflow](../../../recommendation-components/2611.20448-intentflow/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

**2026-11-18** · 没有运行 rubric 生成、DeepSeek judge、Qwen 编码器或真实搜索。诊断检查最佳轨迹有蒸馏梯度、失败轨迹没有模仿梯度、奖励不反传、padding 梯度为零；它们不是答案准确率。 完整实验高成本不复现，未作能力或Evolve晋级证据。

涉及：[yuanbao-rubric](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

**2026-11-06** · 加入 URED，区分候选的日志回收与 WeSearch 的语义索引召回，记录时间截断和曝光去重边界。

涉及：[ured](../../../recommendation-components/2611.05997-ured/README.md) · [wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

**2026-11-04** · 加入WeSearch，区分簇约束候选、兴趣分工、ADC距离等价和固定参数挂载；L1 CPU证据不升级为完整检索器能力，生产A/B与本地机制继续分开。

涉及：[wesearch](../../../recommendation-components/2611.00530-wesearch/README.md)

**2026-10-27** · 首版：比较youtube-dnn、airbnb-ebr、mima、mdcns，围绕召回接口：单向量还是多兴趣通道与正例来自下一行为、旅程还是同请求集合建立分析和跨论文问答。

覆盖 36 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 48 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search](../../../recommendation-components/2611.00530-wesearch/README.md)
- [Applying Embedding-Based Retrieval to Airbnb Search](../../../reproductions/2601.06873-airbnb-ebr/README.md)
- [Beyond Co-purchase Relation: Evolution of Complementary Recommendations at Allegro](../../../reproductions/2609.05063-allecompanion/README.md)
- [ASARL: Autonomous Social-Aware Relevance Learning for QQ Search](../../../reproductions/2607.26593-asarl/README.md)
- [Large Language Model based Long-tail Query Rewriting in Taobao Search](../../../reproductions/2311.03758-beque/README.md)
- [CAPTS: Channel-Aware, Preference-Aligned Trigger Selection for Multi-Channel Item-to-Item Retrieval](../../../reproductions/2602.12564-capts/README.md)
- [Real-Time Hard Negative Sampling via LLM-based Clustering for Large-Scale Two-Tower Retrieval](../../../reproductions/2607.00448-cluster-goobs/README.md)
- [CORE: A Unified Cascaded Ordinal Relevance Estimation Framework for E-commerce Search](../../../reproductions/2607.24417-core-relevance/README.md)
- [From Reasoning LLMs to BERT: A Two-Stage Distillation Framework for Search Relevance](../../../reproductions/2510.11056-crsd/README.md)
- [CS3: Efficient Online Capability Synergy for Two-Tower Recommendation](../../../reproductions/2604.19269-cs3/README.md)
- [Multilingual Semantic Retrieval for Apple Music Search](../../../reproductions/2607.10239-elise/README.md)
- [Scaling Graph Neural Networks for Friend Recommendation: Multi-Hash User Embeddings and Temporal Neighbor Sampling](../../../reproductions/2608.27413-friend-gnn/README.md)
- [GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](../../../reproductions/2603.19665-genfacet/README.md)
- [Not All Candidates are Created Equal: Heterogeneity-Aware Pre-ranking](../../../reproductions/2603.03770-hap/README.md)
- [HARNESS-LM: A Three-Phase Training Recipe for Harnessing SLMs in Sponsored Search Retrieval](../../../reproductions/2605.23572-harness-lm/README.md)
- [Efficient Retrieval Scaling with Hierarchical Indexing for Large Scale Recommendation](../../../reproductions/2604.12965-hill-index/README.md)
- [LLM Retrieval for Stable and Predictable Ad Recommendations](../../../reproductions/2605.21969-llm-ad-retrieval/README.md)
- [Divergence Meets Consensus: A Multi-Source Negative Sampling Framework for Sequential Recommendation](../../../reproductions/2605.19651-mdcns/README.md)
- [Melo: A Production LLM-Powered Music Recommendation Agent](../../../reproductions/2607.23718-melo/README.md)
- [MESH: Scaling Up Retrieval with Heterogeneous Content Unification](../../../reproductions/2607.12392-mesh/README.md)
- [Rethinking ANN-based Retrieval: Multifaceted Learnable Index for Large-scale Recommendation System](../../../reproductions/2602.16124-mfli/README.md)
- [MIMA: Multi-Interest Recommendation via Multi-Positive Exclusive Assignment](../../../reproductions/2609.12842-mima/README.md)
- [MPFormer: Adaptive Framework for Industrial Multi-Task Personalized Sequential Retriever](../../../reproductions/2508.20400-mpformer/README.md)
- [MuSeR: Scalable Long-sequence Recommendation with Multi-interest Modeling](../../../reproductions/2609.23677-muser/README.md)
- [NEXT: Reasoning-Driven Video Recommendation via a Vision-Language Model](../../../reproductions/2607.24789-next-vlm/README.md)
- [OneShot: Index-in-Ranking with Neural Scoring for Large-Scale Retrieval](../../../reproductions/2607.27475-oneshot-index/README.md)
- [PAIR: Preference-Aligned Intent Retrieval for Premium People Recommendation at LinkedIn](../../../recommendation-components/2610.30941-pair/README.md)
- [Policy-Grounded Dynamic Facet Suggestions for Job Search](../../../reproductions/2605.16479-policy-facet/README.md)
- [RankGraph-2: Lifecycle Co-Design for Billion-Node Graph Learning in Recommendation](../../../reproductions/2606.18379-rankgraph2/README.md)
- [RPTune: Learned Context Curation for LLM Catalog Search](../../../reproductions/2610.00964-rptune/README.md)
- [SetMIR: Multi-Interest Retrieval as Set Prediction](../../../reproductions/2608.30251-setmir/README.md)
- [LLM-based User-Product Relevance Evaluation for Dynamic Product Advertising](../../../reproductions/2610.14550-snap-dpa-relevance/README.md)
- [SPEAR: Selection-aware Personalized End-to-end Adaptive Rewriting and Retrieval for Community Search](../../../reproductions/2608.01738-spear/README.md)
- [ToolRec: Calibrated Preference Alignment for Query Recommendation in On-Device Assistants](../../../reproductions/2606.08466-toolrec/README.md)
- [TransRetrieval: Scaling Up Transformer-Based Retrieval for Industrial Recommendation](../../../reproductions/2608.25528-transretrieval/README.md)
- [Deep Neural Networks for YouTube Recommendations](../../../reproductions/recsys2016-youtube-dnn-youtube-dnn/README.md)
- [ZoRRO: A Zero-Weight Personalized Recommender System for Scalable News Recommendation](../../../reproductions/2607.10910-zorro/README.md)
- [From Waste to Discovery: Recycling High-Scored Unexposed Candidates in Taobao Feed Recommendation](../../../recommendation-components/2611.05997-ured/README.md)
- [From Relevance to Utility: Rubric Alignment in Yuanbao Search](../../../recommendation-components/2611.22503-yuanbao-rubric/README.md)
- [IntentFlow: An Intent-Driven Real-Time Multimodal Search System with Image-Text Queries at Xiaohongshu](../../../recommendation-components/2611.20448-intentflow/README.md)
- [From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation](../../../recommendation-components/2611.26096-lser-serving/README.md)
- [LARF: Learning-aligned Reasoning Framework for Search Relevance](../../../recommendation-components/2611.32125-larf/README.md)
- [OneQuery: Unified Sequence-to-Structure Generation for Multilingual E-commerce Query Understanding](../../../recommendation-components/2611.33653-onequery/README.md)
- [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance](../../../recommendation-components/2612.03806-real-labeling/README.md)
- [Where Taste Meets Intent: Relevance-Gated Personalization for Apple Music Search](../../../recommendation-components/2612.26242-apple-music-gated/README.md)
- [From Relevance to Utility: Yuanbao Search for LLM Agents](../../../recommendation-components/2612.29115-yuanbao-utility/README.md)
- [Approximate Reverse Indexing for Ephemeral Content Retrieval](../../../recommendation-components/2612.00284-ari-reverse/README.md)
- [RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval](../../../recommendation-components/2612.03359-rlef-retrieval/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/recommendation/retrieval-matching.md) · [返回全部精读卡片](../index.md)
