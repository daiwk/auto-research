---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 从列表边际价值到出价控制：策略权重与约束

[搜广推](../index.md) · 更新 2026-12-29 · 48 篇主题资料 / 16 篇重点对照

CDM把相关性与去冗余的教师选择蒸馏给学生，SORT-Gen直接估计前缀条件下的列表边际价值，PRL-PUTS扫描多目标权重策略，Primal-Dual Decoding则在解码中根据约束松弛量更新乘子。它们分别改变列表上下文、效用模型、策略选择和约束控制，不能把多样性更高或某一目标更好当成全面胜出。 RLBP把相同的多目标治理问题带到日级PID参数选择，但其BU/CPC奖励和控制动作不能当成列表逐项效用。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/recommendation/slates-business-value.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：价值属于单物品、已选前缀还是整套策略 · 训练期蒸馏与推理期搜索的分工 · 固定权重、Pareto筛选与动态乘子 · 软目标与硬可行性及代理收入边界

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Contextual Distillation Model for Diversified Recommendation](../../../reproductions/2406.09021-cdm/README.md) · [原始来源](https://arxiv.org/abs/2406.09021)<br>章节：背景与主要改动、核心公式、复现边界 | 用MMR教师在相关性分数上减已选物品的最大相似度，生成上下文边际监督，再训练学生低延迟模仿。 | 把列表去冗余压入可服务模型，但学生继承教师目标与相似度定义；更不相似不保证更满意，公开数据结果也非生产收益。 |
| [A Generative Re-ranking Model for List-level Multi-objective Optimization at Taobao](../../../reproductions/2505.07197-sort-gen/README.md) · [原始来源](https://arxiv.org/abs/2505.07197)<br>章节：背景与主要改动、核心公式、复现边界 | causal Transformer按前缀预测CLICK/PAY累计计数的ordered-regression概率，估计追加物品的边际价值；多目标队列与mask缩小搜索。 | 显式处理前缀效应，也引入队列候选范围和批量搜索近似；本地点击/交易/GMV是公开数据代理，单次PyTorch调用不等价生产kernel延迟。 |
| [A Production-Ready RL Framework for Personalized Utility Tuning with Pareto Sweeping in Pinterest Recommender Systems](../../../reproductions/2605.16344-prl-puts/README.md) · [原始来源](https://arxiv.org/abs/2605.16344)<br>章节：背景与主要改动、核心公式、复现边界 | 双头Q分别估计Repin和P2P utility，对不同权重策略作Pareto sweeping，再在线选择可治理策略。 | Pareto不劣只表示没有另一候选同时不差且至少一项更好，并不保证两项都超过原策略；策略权重选择与列表内逐项边际估计不同。 |
| [Stochastic Primal-Dual Decoding for Multiobjective Generative Recommender Systems](../../../reproductions/2607.19357-primal-dual-decoding/README.md) · [原始来源](https://arxiv.org/abs/2607.19357)<br>章节：背景与主要改动、核心公式、复现边界 | 不重训生成器，在逐位置选择中加入辅助贡献，并用剩余约束松弛量以镜像下降更新乘子。 | 乘子可随已选前缀改变压力，但软惩罚不是硬可行性证明；若剩余候选无法满足约束，权重再大也不能制造可行解。本地只验证代理机制。 |
| [Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest](../../../recommendation-components/2610.33248-pinterest-rlbp/README.md) · [原始来源](https://arxiv.org/abs/2610.33248v1)<br>章节：背景与主要改动、核心公式、高成本完整实验 | 日级选择九种P/I倍率且D固定，生产gamma0回归BU/CPC相对lift，推理用Qbu−betaQcpc再topK softmax，服务保留PID。 | 不同于PRL-PUTS的Repin/P2P策略扫描；CPC改善的reward仍是负值，多步max/min是扩展，生产beta幅度与数值预处理外置。 |
| [OneTrans-GSR: A Generative Slate Ranking Paradigm Unifying Reranking and Mix-Ranking with One Autoregressive Transformer](../../../recommendation-components/2611.04720-onetrans-gsr/README.md) · [原始来源](https://arxiv.org/abs/2611.04720v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 以单个自回归policy统一重排与混排，RM仅离线训练使用；解码保留硬mask/有限偏置，RM和规则奖励分别标准化后组合。 | 几何奖励与集成惩罚是代理目标，不保证每个真实业务指标改善；局部规则不保证全局可行，本地仅CPU约束/算术参考，未训练整页模型。 |
| [Beyond Independent Predictions: Learning the Browsing Journey for Sequence-Level Re-ranking](../../../recommendation-components/2611.07591-ice/README.md) · [原始来源](https://arxiv.org/abs/2611.07591)<br>章节：核心公式、数据协议、代码映射与结果边界 | 用达到概率与条件点击给固定生成器的候选列表算联合效用，另加列表点击分布监督。 | 深度先验适合顺序浏览，不适用于任意非前缀曝光界面；目标分布匹配不等于新策略。 |
| [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](../../../recommendation-components/2611.35508-rem/README.md) · [原始来源](https://arxiv.org/abs/2611.35508v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果与负控 | 意图policy调节属性权重与两轴tier顺序，以个性化只打破最细joint tier平局；本地是显式tier的CPU计分/融合。 | 词典序不等于加权和，也没有CDM/SORT-Gen的前缀多样性/列表边际建模；本地不生成属性或意图policy。 |
| [RADA: Residual-Aware Dual Adaptation for Online Traffic Allocation in E-Commerce](../../../recommendation-components/2612.01571-rada/README.md) · [原始来源](https://arxiv.org/abs/2612.01571v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | Eq7–20的guardrail、影子score、postbatch逐坐标AMSGrad与raw履约欠账数学核，不含完整traffic算法。 | Dual-Rerank从AR教师向NAR学生蒸馏顺序依赖与效用，学习排序器；RADA用外部候选预测调节周期约束的影子价格与欠账。排序蒸馏不提供周期履约控制，CPU对偶更新也不学习序列评分器，指标不互换。 |
| [Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation](../../../recommendation-components/2612.04447-shopee-odt/README.md) · [原始来源](https://arxiv.org/abs/2612.04447v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | 深层减少未选候选的 K/V 投影，由候选查询共享已选项与稳定前缀。业务分数和可行性仍作用于候选决策。 | 相比 SORT-Gen 通过队列缩小评分集合，ODT 缩小的是注意力支持集合。前缀信息弱时可以回落到稳定上下文，仍需显式处理空上下文。 |
| [CaVE: Comparable-Value Mixture-of-Experts for Ranking Heterogeneous Conversions](../../../recommendation-components/2612.25649-cave-value/README.md) · [原始来源](https://arxiv.org/abs/2612.25649v1)<br>章节：同主题比较与边界 | CaVE 把共同转化概率和条件增量收入拆开，另训练部署效用头保护覆盖。 | 长期视频排序强调会话与跨日价值归因；CaVE 重点是不同类型共享槽位时的可比概率与价值放置。 |
| [Generative Contextual Ranking: Request-Level Global Optimization of Recommendation Slates](../../../recommendation-components/2612.25623-gcr-slate/README.md) · [原始来源](https://arxiv.org/abs/2612.25623v1)<br>章节：同主题比较与边界 | Shopee ODT 为逐项重排保留 KV 与业务 mask；GCR 明确预测随已选列表改变，并将策略层置于同一个服务图。 | 前缀换成相似内容后 GCR 可降低下一候选分。 |
| [From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation](../../../recommendation-components/2612.35210-s2t-po/README.md) · [原始来源](https://arxiv.org/abs/2612.35210v1)<br>章节：背景与主要改动、本地复现 | §3.2–3.5 用自助采样训练的评论家集成对同一请求的候选整页估值，扣除分歧惩罚后在组内标准化。固定其他商品，将一个商品的语义 ID 从全 PAD 依次恢复。各步价值差提供局部贡献，页内中心化后叠加到等分的页面优势。训练用逐 token 裁剪目标与前向 KL，线上无需评论家。 | 表1及§4.2 采用两张48GB L20、8个评论家、8页候选、6商品/页、4级 SID，KR-27K 逾3.22亿条交互，KuaiSim 每种子200条完整轨迹，Agent4Rec 用 GPT-5.4。多轮训练、接口调用和私有流量复验超预算。 |
| [When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation](../../../recommendation-components/2612.44930-codia/README.md) · [原始来源](https://arxiv.org/abs/2612.44930v1)<br>章节：背景与主要改动、本地复现 | 标题和主图分别优化时容易重复卖点，甚至传达矛盾信息。CoDiA 先规划标题和视觉内容，再按图文组合的预期点击表现调整两个生成模块。 | 第 5 页在 B200 上训练规划器约 2 小时，扩散两阶段约 72 和 36 小时，奖励模型约 72 小时，MGRPO 约 50 小时。联合训练与京东线上投放超出本地预算。 |
| [The Company You Keep: Modeling Product Context for Search Advertising Image Generation](../../../recommendation-components/2612.44931-product-context/README.md) · [原始来源](https://arxiv.org/abs/2612.44931v1)<br>章节：背景与主要改动、本地复现 | 同一件商品有哪些值得突出的卖点，取决于旁边出现的商品。作者将历史同屏商品汇总到目标商品层面，用共享的竞争信息生成广告图并比较多张候选。 | 第 5 页在四张 B200 上依次用约 12、10、24、22 小时训练，包含扩散渲染与 GRPO。第 4 页的上下文依赖 14 天京东搜索日志，线上验证还需真实搜索广告流量。 |
| [SGBC: A Stackelberg Game for Bidding and Charge Correction](../../../recommendation-components/2612.44833-sgbc/README.md) · [原始来源](https://arxiv.org/abs/2612.44833v1)<br>章节：背景与主要改动、本地复现 | 广告主先出价，结算模块观察分配和基础收费后才能调整价格。调整会影响后续可用预算，两种策略须结合整条投放轨迹评估。 | 本地在有限策略集和合成轨迹上计算福利与跟随者损失，采用对角映射与欧氏范数，再精确枚举乐观最优响应。未训练 BR-SGBC 的双 Transformer 或 PPO，未验证动态福利界和线上收益。 |

</div>

## 取舍分析 {#analysis}

### 同一个分数需要回答不同层级的问题

CDM的MMR教师认为与已选内容重复会降低新增价值；SORT-Gen把列表前缀放进预测器，让点击和交易预期随前缀变化。PRL-PUTS则在Q估计之上挑不同目标权重的策略，不等于每个物品有一个永远正确的固定分。应分别比较效用估计、候选搜索和策略治理，不把预测器变化与权重调节混为一谈。

对照来源：[cdm](../../../reproductions/2406.09021-cdm/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md) · [prl-puts](../../../reproductions/2605.16344-prl-puts/README.md)

### 多目标偏好不能替代合法性检查

PRL-PUTS用Pareto扫描保留值得权衡的策略，Primal-Dual Decoding用动态乘子调整解码压力；二者都在表达目标取舍。SORT-Gen里的已选mask则阻止重复选择，属于另一种可行性条件。有限权重允许目标相互补偿，所以广告量、库存或去重的硬要求仍应独立验证，不能仅看总reward达标。

对照来源：[prl-puts](../../../reproductions/2605.16344-prl-puts/README.md) · [primal-dual-decoding](../../../reproductions/2607.19357-primal-dual-decoding/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### 相同双头形式，不是相同控制问题

PRL-PUTS分别估计Repin/P2P效用，再扫描权重策略；RLBP的两个头则预测日级BU和CPC相对生产基线的变化，选择的是PID系数而非推荐物品。因为CPC越低越好，负lift不能先翻成正奖励再在融合时再次取负。部署gamma=0也意味着并未用跨日bootstrap学长期Q；生命周期取舍由外部beta表达。两头各自max/min的多步扩展不保证融合后就是组合目标的最优Q，七天A/B与两月非均衡holdout也应分开解释。

对照来源：[pinterest-rlbp](../../../recommendation-components/2610.33248-pinterest-rlbp/README.md) · [prl-puts](../../../reproductions/2605.16344-prl-puts/README.md)

### 从边际价值教师到统一整页策略，仍须分开硬约束与代理奖励

CDM用可控MMR教师产生列表边际监督，OneTrans-GSR则由整页RM指导一个直接生成混合内容序列的policy。后者的几何多目标reward先组内minmax再正值floor，规则reward还要独立标准化；它不是在若干业务分数上随意乘权。硬mask阻止非法动作，有限惩罚允许取舍，局部配额又可能冲突。RM代理得分、最终选择规则与真实A/B应分别记录，不把CPU算术或未曝光页的RM预测写成用户收益。

对照来源：[onetrans-gsr](../../../recommendation-components/2611.04720-onetrans-gsr/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md)

### 区分评估器行为模型与生成策略

ICE 固定生成器，在曝光先于点击的假设下改变候选序列的估值。OneTrans-GSR 改变候选序列如何生成和如何以规则、奖励训练。前者的离线对照应固定候选集合，后者不能把训练奖励分数等同真实线上收入。

对照来源：[ice](../../../recommendation-components/2611.07591-ice/README.md) · [onetrans-gsr](../../../recommendation-components/2611.04720-onetrans-gsr/README.md)

### 强优先级、列表上下文与多样性不是同一个排序目标

REM以schema pair计分，再用离线意图policy规定视觉与属性分级的严格优先级；没有让后级分数跨越前级tier。CDM按已选相似度调节边际收益，SORT-Gen以因果ordered-regression预测前缀累积价值，并结合队列和MMR。因此给REM接一个加权和会丢掉词典序约束，给CDM/SORT-Gen换成静态tier也会丢掉前缀依赖。REM未规定具体Q^g阈值，局部接口必须显式给tier，不可把用test真值构造的分档当成VLM能力。三者的生产收益和本地代理实验协议也不能直接混排比较。

对照来源：[rem](../../../recommendation-components/2611.35508-rem/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### 周期欠账控制不同于排序依赖蒸馏

RADA把外部候选预测经guardrail转换为影子调分，并在batch后使用raw欠账/time-to-go及逐坐标AMSGrad更新下一批价格。Dual-Rerank学习AR教师到NAR学生的顺序依赖与效用。周期履约与排序表示学习可处于不同层，但不是相同机制或可交换保证。RADA canonical iid非负packing定理也不覆盖signed/non-iid生产配置；作者订单share/GMV与本地CPU核必须分开。

对照来源：[rada](../../../recommendation-components/2612.01571-rada/README.md) · [dual-rerank](../../../reproductions/2604.07420-dual-rerank/README.md)

### 将候选搜索、前缀注意力和业务可行性拆开

SORT-Gen 的有序回归和多目标队列决定如何估计列表边际收益并筛选需评分的候选。Shopee ODT 的深层设计保留每个剩余候选的查询，但不为它们生成候选 K/V；公式 8 在稳定前缀和已选项上重新归一化。若把队首掩码与 ODT 候选 K/V 掩码互换，会同时改变集合大小和可计算的上下文。Shopee 表 4 是完整业务系统在线实验，表 5 才是独立 PH 模型切换。两者与本地小张量误差分别对应不同证据。

对照来源：[shopee-odt](../../../recommendation-components/2612.04447-shopee-odt/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### 价值乘数、覆盖与训练目标

同一个外部条件价值可在推理乘概率，也可作为训练 listwise gain。前者支持快速目标替换，但高价值候选可能主导曝光；后者的覆盖要由训练与线上对照共同检验。会话归因论文定义价值的时间分配，不能把归因量与 CaVE 条件值混为同一参数。

对照来源：[cave-value](../../../recommendation-components/2612.25649-cave-value/README.md) · [ltv-video-ranking](../../../reproductions/2602.17058-ltv-video-ranking/README.md)

### GCR：前缀条件化的请求级重排

两者逐项选且有业务控制；GCR 强调每步的条件预测，ODT 明确 KV 续算结构。 选一项后构造反转顺序的后续回调并核对不重复。 初始 0>1>2，选 0 后 2>1，输出 [0,2,1]。

对照来源：[gcr-slate](../../../recommendation-components/2612.25623-gcr-slate/README.md) · [shopee-odt](../../../recommendation-components/2612.04447-shopee-odt/README.md)

### 整页反馈何时能定位到一个码位？

Sort-Gen 沿生成前缀预测累计点击和支付，S2T-PO 固定其余商品后恢复语义码，用差分分摊整页优势。两种前缀的干预对象不同。

对照来源：[s2t-po](../../../recommendation-components/2612.35210-s2t-po/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### CoDiA 和 MAPS 如何把反馈传回生成过程？

MAPS 根据交互反馈判断该更新用户画像还是视频脚本。CoDiA 的奖励面向完整图文对，同一个优势同时进入文字和图像策略的更新。

对照来源：[codia](../../../recommendation-components/2612.44930-codia/README.md) · [maps-creative](../../../recommendation-components/2610.25748-maps-creative/README.md)

### 这篇与 MAPS 都按上下文生成广告，两者如何定义上下文？

MAPS 用个人历史和反馈调整分镜脚本。这里聚合的是同屏商品，直接影响商品级规划和候选排序。同一张图可面向多个请求复用。

对照来源：[product-context](../../../recommendation-components/2612.44931-product-context/README.md) · [maps-creative](../../../recommendation-components/2610.25748-maps-creative/README.md)

### SWAG 的滑动窗口控制和 SGBC 的结算响应是否改变了同一个决策？

SWAG 把七日窗口计划注入当前出价。SGBC 还把拍卖后的实际分配交给结算策略，修正只改变收费和后续状态，不能改写当轮分配。

对照来源：[sgbc](../../../recommendation-components/2612.44833-sgbc/README.md) · [swag-bid](../../../reproductions/2607.25233-swag-bid/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### CDM和SORT-Gen为什么都不应把物品的独立CTR当成列表里永远不变的价值？ {#cross-prefix-changes-marginal-value}

??? note "展开答案与例子"

    **答案：** 已选前缀会改变新增物品的贡献。CDM用与前缀的最大相似度扣除重复性，SORT-Gen则条件于前缀预测累计行为并估计边际价值；两者建模方式不同，但都否定固定点分数足以描述整页收益。是否值得牺牲即时分数仍需按目标评估。

    **教学例子：** 示意：前三个高分视频是同一段滑雪镜头，露营视频独立分略低；当前缀已含滑雪时，露营的新增信息可能更大，但这不是未经测量的CTR提升结论。

    对照来源：[cdm](../../../reproductions/2406.09021-cdm/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### PRL-PUTS保留一条Pareto策略，是否表示它在Repin、P2P和列表质量上都更好？ {#cross-pareto-is-not-universal-win}

??? note "展开答案与例子"

    **答案：** 不表示。Pareto筛选相对给定候选策略和估计目标定义，只排除被同时支配的点；一个策略可以提高Repin却降低P2P。SORT-Gen或CDM的列表上下文目标又是不同层级，不能把双目标不劣直接推广成所有列表指标改善。

    **教学例子：** 示意：策略A的两项效用为(10,6)，B为(8,9)，二者互不支配；保留B不是证明它全面优于A，更没有说明两者的重复曝光率。

    对照来源：[prl-puts](../../../reproductions/2605.16344-prl-puts/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md)

### Primal-Dual Decoding动态增大约束乘子后，为什么仍要单独检查列表可行性？ {#cross-adaptive-weights-not-hard-guarantees}

??? note "展开答案与例子"

    **答案：** 乘子调整的是软选择压力，不改变剩余候选是否存在可行组合。若必须覆盖的类别已被早期选择排除，后续加权无法补回。SORT-Gen的去重mask体现硬排除与价值评分的区别，PRL-PUTS的权重扫描也不能自动承担所有业务硬规则。

    **教学例子：** 示意：最后只剩一个位置，却还要求覆盖两个互斥类别，任何乘子都无法满足；系统应报告不可行或采用预先约定的回退，而非只显示更高总分。

    对照来源：[primal-dual-decoding](../../../reproductions/2607.19357-primal-dual-decoding/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md) · [prl-puts](../../../reproductions/2605.16344-prl-puts/README.md)

### RLBP与PRL-PUTS都有双头Q和可调权重，为什么不能直接共享动作/奖励解释？ {#cross-rlbp-two-heads-not-listwise-q}

??? note "展开答案与例子"

    **答案：** PRL-PUTS围绕Repin/P2P的推荐策略取舍，RLBP按日选PID倍率以平衡预算利用率和CPC。RLBP保留负CPC lift，在Qbu−betaQcpc中让低成本更受偏好；部署gamma0是单步daily目标，不能套用一个通用长期列表Q解释两者。

    **教学例子：** 教学示意：CPC从1降到0.9得到reward -0.1；减beta乘该值会提高融合分数。若先把它改为+0.1再照公式相减，就反而惩罚了成本下降。

    对照来源：[pinterest-rlbp](../../../recommendation-components/2610.33248-pinterest-rlbp/README.md) · [prl-puts](../../../reproductions/2605.16344-prl-puts/README.md)

### OneTrans-GSR的几何均值reward能保证所有目标都不下降吗？ {#cross-geometric-floor-not-business-guarantee}

??? note "展开答案与例子"

    **答案：** 不能。正值floor和几何聚合改变代理目标的取舍，不证明Pareto改善；组内常数目标也只贡献相同因子。真正用户效果需要独立生产A/B，局部mask通过也不能证明所有剩余位置有共同可行解。

    **教学例子：** 教学例：click与GMV代理都归一后乘起来，仍可能偏好在真实数据上被RM高估的页；CPU公式得分变高不是多下订单。

    对照来源：[onetrans-gsr](../../../recommendation-components/2611.04720-onetrans-gsr/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md)

### ICE 和 OneTrans-GSR 都影响最终整页，为什么不能把两者都叫生成策略改进？ {#cross-fixed-evaluator-versus-slate-policy}

??? note "展开答案与例子"

    **答案：** ICE 排同一组生成列表，改变的是评估信号；OneTrans-GSR 直接改变生成分布。对照时先对齐哪个候选池和哪个策略能变化。

    **教学例子：** 示意：固定候选 A/B 两页，改评估器只可能切换 A 或 B；新生成策略可以提出原来没有的 C。

    对照来源：[ice](../../../recommendation-components/2611.07591-ice/README.md) · [onetrans-gsr](../../../recommendation-components/2611.04720-onetrans-gsr/README.md)

### REM、加权打分与CDM的列表重排，排序原则能互换吗？ {#cross-cross-nov30-rem}

??? note "展开答案与例子"

    **答案：** 不能。REM先按两个离散tier的既定优先级词典序，再按个性化打平；加权和允许后项跨越前项。CDM用与已选前缀的相似度改变边际选择，REM该局部融合没有前缀多样性目标。不能用同一toy指标比较能力。

    **教学例子：** 教学例：视觉tier0的候选即使个性化很低，仍优先于视觉tier1；加权和可能逆转，CDM还会根据已选相似商品改变下一选。这是三种不同约束。

    对照来源：[rem](../../../recommendation-components/2611.35508-rem/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### RADA与Dual-Rerank都改变推荐排序，为什么不能当同一类能力？ {#cross-cross-dec04-rada}

??? note "展开答案与例子"

    **答案：** Dual-Rerank从AR教师向NAR学生蒸馏顺序依赖与效用，学习排序器；RADA用外部候选预测调节周期约束的影子价格与欠账。排序蒸馏不提供周期履约控制，CPU对偶更新也不学习序列评分器，指标不互换。

    **教学例子：** 教学例：学生能并行给出较好顺序，却不知道前几批少履约多少；RADA知道欠账，但没有训练AR教师或NAR学生。

    对照来源：[rada](../../../recommendation-components/2612.01571-rada/README.md) · [dual-rerank](../../../reproductions/2604.07420-dual-rerank/README.md)

### 能用把候选池裁成 15 个替代 ODT 去掉 candidate K/V 来验证相同机制吗？ {#cross-cross-dec08-odt-search-support}

??? note "展开答案与例子"

    **答案：** 不能。在固定预测器下，裁候选改变可以选出的商品集合；移除 candidate K/V 仍可保留所有查询，只改变对这些查询归一化的上下文支持。控制候选集合与所用数据，分别比较两种变化。

    **教学例子：** 教学例：排除所有视频候选的规则使任何视频都不会入列。移除候选自环仍可选视频，只改变它读取已选内容的方式。

    对照来源：[shopee-odt](../../../recommendation-components/2612.04447-shopee-odt/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### 为什么部署的 CaVE-V 不应再乘一次条件价值？ {#cross-cross-dec18-cave-value}

??? note "展开答案与例子"

    **答案：** 其效用头训练中的 listwise gain 已经被价值加权。服务再乘可能重复施加目标并改变曝光构成。

    **教学例子：** 两个效用分 0.7/0.4 已经携带价值训练结果；若再次乘 1/5 会改变排序而并非同一模型的原部署规则。

    对照来源：[cave-value](../../../recommendation-components/2612.25649-cave-value/README.md) · [ltv-video-ranking](../../../reproductions/2602.17058-ltv-video-ranking/README.md)

### 和 Shopee ODT 哪个更关注？ 如何用固定输入核对该差异？ {#cross-cross-closure-gcr-slate}

??? note "展开答案与例子"

    **答案：** 两者逐项选且有业务控制；GCR 强调每步的条件预测，ODT 明确 KV 续算结构。 选一项后构造反转顺序的后续回调并核对不重复。

    **教学例子：** 前缀换成相似内容后 GCR 可降低下一候选分。 初始 0>1>2，选 0 后 2>1，输出 [0,2,1]。

    对照来源：[gcr-slate](../../../recommendation-components/2612.25623-gcr-slate/README.md) · [shopee-odt](../../../recommendation-components/2612.04447-shopee-odt/README.md)

### 整页反馈何时能定位到一个码位？ {#cross-dec26-s2t-po}

??? note "展开答案与例子"

    **答案：** Sort-Gen 沿生成前缀预测累计点击和支付，S2T-PO 固定其余商品后恢复语义码，用差分分摊整页优势。两种前缀的干预对象不同。

    **教学例子：** 假设页面优势为 −0.4，有两步，归一化残差为 0.5 和 −0.5。两步分别获得 0.3 和 −0.7，总和仍为 −0.4。

    对照来源：[s2t-po](../../../recommendation-components/2612.35210-s2t-po/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

### CoDiA 和 MAPS 如何把反馈传回生成过程？ {#cross-dec29-codia}

??? note "展开答案与例子"

    **答案：** MAPS 根据交互反馈判断该更新用户画像还是视频脚本。CoDiA 的奖励面向完整图文对，同一个优势同时进入文字和图像策略的更新。

    **教学例子：** 1.441% 对 1.378% 相对约增 4.6%，CTOP 加 AutoPP 的 1.376% 是另一行。

    对照来源：[codia](../../../recommendation-components/2612.44930-codia/README.md) · [maps-creative](../../../recommendation-components/2610.25748-maps-creative/README.md)

### 这篇与 MAPS 都按上下文生成广告，两者如何定义上下文？ {#cross-dec29-product-context}

??? note "展开答案与例子"

    **答案：** MAPS 用个人历史和反馈调整分镜脚本。这里聚合的是同屏商品，直接影响商品级规划和候选排序。同一张图可面向多个请求复用。

    **教学例子：** 9.04% 减 8.41% 为 0.63 个百分点，再除以 8.41% 得约 7.49%。

    对照来源：[product-context](../../../recommendation-components/2612.44931-product-context/README.md) · [maps-creative](../../../recommendation-components/2610.25748-maps-creative/README.md)

### SWAG 的滑动窗口控制和 SGBC 的结算响应是否改变了同一个决策？ {#cross-dec29-sgbc}

??? note "展开答案与例子"

    **答案：** SWAG 把七日窗口计划注入当前出价。SGBC 还把拍卖后的实际分配交给结算策略，修正只改变收费和后续状态，不能改写当轮分配。

    **教学例子：** 损失为 1、1、2，福利为 4、8、99，选择第二项。

    对照来源：[sgbc](../../../recommendation-components/2612.44833-sgbc/README.md) · [swag-bid](../../../reproductions/2607.25233-swag-bid/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-29** · SWAG 把七日窗口计划注入当前出价。SGBC 还把拍卖后的实际分配交给结算策略，修正只改变收费和后续状态，不能改写当轮分配。

涉及：[sgbc](../../../recommendation-components/2612.44833-sgbc/README.md)

**2026-12-29** · MAPS 用个人历史和反馈调整分镜脚本。这里聚合的是同屏商品，直接影响商品级规划和候选排序。同一张图可面向多个请求复用。

涉及：[product-context](../../../recommendation-components/2612.44931-product-context/README.md)

**2026-12-29** · MAPS 根据交互反馈判断该更新用户画像还是视频脚本。CoDiA 的奖励面向完整图文对，同一个优势同时进入文字和图像策略的更新。

涉及：[codia](../../../recommendation-components/2612.44930-codia/README.md)

**2026-12-26** · Sort-Gen 沿生成前缀预测累计点击和支付，S2T-PO 固定其余商品后恢复语义码，用差分分摊整页优势。两种前缀的干预对象不同。

涉及：[s2t-po](../../../recommendation-components/2612.35210-s2t-po/README.md)

**2026-12-18** · Shopee ODT 为逐项重排保留 KV 与业务 mask；GCR 明确预测随已选列表改变，并将策略层置于同一个服务图。

涉及：[gcr-slate](../../../recommendation-components/2612.25623-gcr-slate/README.md) · [shopee-odt](../../../recommendation-components/2612.04447-shopee-odt/README.md)

**2026-12-18** · 加入异构转化的共同概率、候选条件 gate 与价值双放置方式。

涉及：[cave-value](../../../recommendation-components/2612.25649-cave-value/README.md) · [ltv-video-ranking](../../../reproductions/2602.17058-ltv-video-ranking/README.md)

**2026-12-08** · 新增 Shopee ODT，区分深层注意力支持、SORT-Gen 的候选搜索与业务可行性约束。保留整套 PDP A/B、独立 PH 模型切换和 CPU 诊断证据的各自边界。

涉及：[shopee-odt](../../../recommendation-components/2612.04447-shopee-odt/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

**2026-12-04** · 周期欠账控制不同于排序依赖蒸馏；保留生产负/零结果与本地证据边界。

涉及：[rada](../../../recommendation-components/2612.01571-rada/README.md) · [dual-rerank](../../../reproductions/2604.07420-dual-rerank/README.md)

**2026-11-30** · 补入rem的原文机制、生产证据与CPU边界；按操作对象区分同主题方法，完整实验高成本不复现。

涉及：[rem](../../../recommendation-components/2611.35508-rem/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md) · [sort-gen](../../../reproductions/2505.07197-sort-gen/README.md)

**2026-11-06** · 加入 ICE，区分固定生成器下的曝光条件估值与 OneTrans-GSR 生成策略；L1 公式检查不与线上提升混算。

涉及：[ice](../../../recommendation-components/2611.07591-ice/README.md) · [onetrans-gsr](../../../recommendation-components/2611.04720-onetrans-gsr/README.md)

**2026-11-04** · 补入OneTrans-GSR，区分单policy整页生成、RM离线代理、几何多目标奖励与独立标准化；相对CDM保留教师/策略差异，并明确局部约束和线上证据不可互相代替。

涉及：[onetrans-gsr](../../../recommendation-components/2611.04720-onetrans-gsr/README.md) · [cdm](../../../reproductions/2406.09021-cdm/README.md)

**2026-10-30** · 精读RLBP日级九动作、部署gamma0、负CPC lift、Q融合与外部预处理；相对PRL-PUTS双目标策略扫描区分状态/动作/回报，扩宽专题标题但保留稳定id和原阅读路径。

涉及：[pinterest-rlbp](../../../recommendation-components/2610.33248-pinterest-rlbp/README.md) · [prl-puts](../../../reproductions/2605.16344-prl-puts/README.md)

**2026-10-27** · 首版：比较cdm、sort-gen、prl-puts、primal-dual-decoding，围绕价值属于单物品、已选前缀还是整套策略与训练期蒸馏与推理期搜索的分工建立分析和跨论文问答。

覆盖 36 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 48 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment](../../../reproductions/2607.14418-adaptive-ad-load/README.md)
- [Contextual Distillation Model for Diversified Recommendation](../../../reproductions/2406.09021-cdm/README.md)
- [Constraint-Aware Generative Re-ranking for Multi-Objective Optimization in Advertising Feeds](../../../reproductions/2603.04227-cgr/README.md)
- [Challenges and Solutions for Bandits in the Wild: Warm-Started Mixture Bandits for Cross-Cohort Slate Recommendation](../../../reproductions/2609.37800-cohortmix-ts/README.md)
- [DEGR: Dual Exploration-Driven Generative Re-Ranking for Adaptive Cross-Request Context Bridging](../../../reproductions/2608.04809-degr/README.md)
- [DeGRe: Listwise Generative Reranking with Offline Lookahead Distillation](../../../reproductions/2605.25749-degre/README.md)
- [DIRECTOR: Dynamic Index-based Recommendation with Transport-Optimized Retrieval](../../../reproductions/2607.26418-director/README.md)
- [Long-term User Engagement Optimization through Model-agnostic Downstream Rewards Learning](../../../reproductions/2607.14192-downstream-rewards/README.md)
- [DREAM: A Dual-Loop Recommendation Evolution Framework Powered by Large Language Models](../../../reproductions/2608.09408-dream/README.md)
- [DrEM: Dual-Side Robust Ensemble Ranking from Noisy User Preference Predictions in Video Recommendation](../../../reproductions/2608.12778-drem/README.md)
- [Deep Reinforcement Learning for Ranking Utility Tuning in the Ad Recommender System at Pinterest](../../../reproductions/2509.05292-drl-put/README.md)
- [Dual-Rerank: Fusing Sequential Dependencies and Utility for Generative Reranking](../../../reproductions/2604.07420-dual-rerank/README.md)
- [GenPage: Towards End-to-End Generative Homepage Construction at Netflix](../../../reproductions/2606.31031-genpage/README.md)
- [Generate to Explore, Select to Exploit: Aligning LLM-based Headline Generation with Personalized Recommendation](../../../reproductions/2609.15094-gese/README.md)
- [From Local Indices to Global Identifiers: Generative Reranking via Global Action Space](../../../reproductions/2604.25291-glorank/README.md)
- [Rethinking Multi-objective Ranking Ensemble in Recommender System: From Score Fusion to Rank Consistency](../../../reproductions/2601.02955-harmonrank/README.md)
- [Hierarchical Contextual Uplift Bandits for Catalog Personalization](../../../reproductions/2601.14333-hcub/README.md)
- [HiGR: Industrial-Scale Hierarchical Generative Slate Recommendation Framework in Tencent](../../../reproductions/2512.24787-higr/README.md)
- [A Long-term Value Prediction Framework In Video Ranking](../../../reproductions/2602.17058-ltv-video-ranking/README.md)
- [MAPS: A Multi-Agent Personalized Script-Driven Video Advertising System Enhanced by Reinforcement Learning](../../../recommendation-components/2610.25748-maps-creative/README.md)
- [MetaStrategy: Generative Ranking with Executable LLM Strategies](../../../reproductions/2608.09440-metastrategy/README.md)
- [Once Generated, Ranked: End-to-End Generative Slate Recommendation with Unified Semantic-Collaborative IDs](../../../reproductions/2608.17613-ogr/README.md)
- [PIANO: Personalized Reranking via Information Aggregation Node for Music Search Optimization](../../../reproductions/2606.16641-piano/README.md)
- [PinDCO: Whole-Page Aware Dynamic Creative Optimization at Scale](../../../reproductions/2609.11943-pindco/README.md)
- [Stochastic Primal-Dual Decoding for Multiobjective Generative Recommender Systems](../../../reproductions/2607.19357-primal-dual-decoding/README.md)
- [A Production-Ready RL Framework for Personalized Utility Tuning with Pareto Sweeping in Pinterest Recommender Systems](../../../reproductions/2605.16344-prl-puts/README.md)
- [PSG: Pair-Space Generation for Efficient Generative Reranking](../../../reproductions/2607.26427-psg/README.md)
- [LLM-Based Re-Ranking for Real Estate Search](../../../reproductions/2607.14835-real-estate-rerank/README.md)
- [SaFRO: Satisfaction-Aware Fusion via Dual-Relative Policy Optimization for Short-Video Search](../../../reproductions/2603.19585-safro/README.md)
- [A Generative Re-ranking Model for List-level Multi-objective Optimization at Taobao](../../../reproductions/2505.07197-sort-gen/README.md)
- [Online Advertising with Spatial Interactions](../../../recommendation-components/2602.12481-spatial-ads/README.md)
- [A Self-Triggered Agentic Push Recommendation System](../../../reproductions/2608.01949-steps/README.md)
- [Beyond Single-Episode Optimization: Sliding-Window Aware Generative Auto-Bidding for Long-Term Advertising Effectiveness](../../../reproductions/2607.25233-swag-bid/README.md)
- [Taiji: Pareto Optimal Policy Optimization with Semantics-IDs Trade-off for Industrial LLM-Enhanced Recommendation](../../../reproductions/2606.03866-taiji/README.md)
- [Uncertainty as Remedy: Mitigating Satisfaction Label Bias in Short Video Multi-Objective Ensemble Ranking](../../../reproductions/2607.17092-uame/README.md)
- [Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music](../../../reproductions/2607.23749-youtube-freshness/README.md)
- [Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest](../../../recommendation-components/2610.33248-pinterest-rlbp/README.md)
- [OneTrans-GSR: A Generative Slate Ranking Paradigm Unifying Reranking and Mix-Ranking with One Autoregressive Transformer](../../../recommendation-components/2611.04720-onetrans-gsr/README.md)
- [Beyond Independent Predictions: Learning the Browsing Journey for Sequence-Level Re-ranking](../../../recommendation-components/2611.07591-ice/README.md)
- [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](../../../recommendation-components/2611.35508-rem/README.md)
- [RADA: Residual-Aware Dual Adaptation for Online Traffic Allocation in E-Commerce](../../../recommendation-components/2612.01571-rada/README.md)
- [Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation](../../../recommendation-components/2612.04447-shopee-odt/README.md)
- [CaVE: Comparable-Value Mixture-of-Experts for Ranking Heterogeneous Conversions](../../../recommendation-components/2612.25649-cave-value/README.md)
- [Generative Contextual Ranking: Request-Level Global Optimization of Recommendation Slates](../../../recommendation-components/2612.25623-gcr-slate/README.md)
- [From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation](../../../recommendation-components/2612.35210-s2t-po/README.md)
- [When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation](../../../recommendation-components/2612.44930-codia/README.md)
- [The Company You Keep: Modeling Product Context for Search Advertising Image Generation](../../../recommendation-components/2612.44931-product-context/README.md)
- [SGBC: A Stackelberg Game for Bidding and Charge Correction](../../../recommendation-components/2612.44833-sgbc/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/recommendation/slates-business-value.md) · [返回全部精读卡片](../index.md)
