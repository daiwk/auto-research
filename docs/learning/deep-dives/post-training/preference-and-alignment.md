---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 偏好不是一个分数：先确定反馈格式，再选对齐目标

[LLM 后训练](../index.md) · 更新 2026-12-01 · 35 篇主题资料 / 16 篇重点对照

DPO、KTO、SimPO、ORPO和IPO主要改变“怎样使用反馈”，CleanRM先处理“反馈是否可信”。参考模型、长度归一化、有限间隔和噪声校正是不同设计轴，不能因都在扩大好坏回答差异就当成同一方法。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/post-training/preference-and-alignment.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：监督单位：同题偏好对、单条满意标签、带噪标签 · 参照与尺度：reference log-ratio、长度平均、odds · 目标形状：持续拉开、有限间隔、SFT与偏好联合 · 错误来源：策略目标过强，还是标签本身有噪声

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [DPO](../../../post-training/2305.18290-dpo/README.md) · [原始来源](https://arxiv.org/abs/2305.18290)<br>章节：背景与主要改动、核心公式、复现边界 | 把同题chosen/rejected对转为相对冻结reference的log-ratio二分类，不单独训练RM。 | 流程减少了显式RM与在线RL环节，但仍需要可靠偏好对；本地是候选动作损失验证，未训练原文自回归LLM。 |
| [KTO](../../../post-training/2402.01306-kto/README.md) · [原始来源](https://arxiv.org/abs/2402.01306)<br>章节：背景与主要改动、核心公式、复现边界 | 以单条desirable/undesirable反馈及policy到reference的KL参照点构造效用。 | 不用人为凑同题偏好对，但两类权重、类别不平衡和参照分布仍需明确；本地是六候选线性策略。 |
| [SimPO](../../../post-training/2405.14734-simpo/README.md) · [原始来源](https://arxiv.org/abs/2405.14734)<br>章节：背景与主要改动、核心公式、复现边界 | 以每token平均policy logp作隐式奖励，用固定margin训练偏好，去掉reference前向。 | 长度尺度与偏好压力被明确写入目标；无reference不等于无反馈。已有真实token-loss路径，未复刻原文模型规模与judge。 |
| [ORPO](../../../post-training/2403.07691-orpo/README.md) · [原始来源](https://arxiv.org/abs/2403.07691)<br>章节：背景与主要改动、核心公式、复现边界 | 在同一目标里联合chosen的SFT NLL与chosen/rejected的odds-ratio偏好项。 | 单阶段兼顾绝对似然与相对偏好，但赔率有数值边界；本地完整候选action并非原文语言模型训练。 |
| [IPO](../../../post-training/2310.12036-ipo/README.md) · [原始来源](https://arxiv.org/abs/2310.12036)<br>章节：背景与主要改动、核心公式、复现边界 | 让相对reference的偏好gap拟合有限目标1/(2τ)，而非只要求差距不断增大。 | 超过目标也会被拉回，改变的是目标形状；本地已有缩小的token级自由生成路径，不能据此推断原文大模型效果。 |
| [CleanRM: Reward Modeling from Noisy Feedback with a Few Clean Feedback for RLHF](../../../post-training/2610.21138-clean-rm/README.md) · [原始来源](https://arxiv.org/abs/2610.21138v1)<br>章节：背景与主要改动、核心公式、结果、代码映射与边界 | 先用干净校准子集与语义—恢复偏好的joint OT估计双向噪声，再冻结估计器校正RM风险。 | 校正依赖噪声率与校准代表性，signed loss不能擅自截零；完整RM/RLHF因成本过高未复现，当前是L1组件。 |
| [Similar Models, Broken Odds: Where Luce&#x27;s Axiom Fails in Chatbot Arena](../../../post-training/2610.19095-luce-similarity-audit/README.md) · [原始来源](https://arxiv.org/abs/2610.19095v3)<br>章节：背景与主要改动、核心公式、论文离线与线上效果、结果、负控与边界 | 分开审计BT非平局decisiveness、joint模型的tie增益和兄弟菜单相对强度匹配placebo的赔率偏移。 | Probabilistic Autorater用proper reward校准偏好分布；Luce审计检验从全局分数到相关模型odds的结构假设。proper概率并不保证IIA，合并菜单正偏移也不证明prompt内因果效应。 |
| [Grounding Language Models in Speech Does Not Fix AI Flavor: Calibrated LLM Judges, Goodhart Traps, and a Preference-Tuning Fix](../../../post-training/2611.19840-calibrated-judges-protocol/README.md) · [原始来源](https://arxiv.org/abs/2611.19840v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射 | evaluator-only catch灵敏度gate、两隔离judge与双order还原一致性、分歧tie，训练后另查偏差转导。 | Probabilistic Autorater校准偏好分布及proper reward；RA-Eval先资格考试再加工verdict，但高catch准确率不证明训练偏差消失。fixture映射1/0.5不是LLM能力，普通join不能读取gold。 |
| [Ambient LLMs: Data-Efficient Supervised Fine-tuning via Temperature Matching](../../../post-training/2611.23229-ambient-sft/README.md) · [原始来源](https://arxiv.org/abs/2611.23229v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 原式CE与同位置温度forward-KL、冻结教师、随机clean/matching分支；不乘T²。 | DPO对chosen/rejected的reference-relative log-ratio分类；Ambient SFT在相同观察token的完整词表上匹配冻结base温度分布，既不需要偏好对，也不是奖励优化。 |
| [Margin Dynamics for Large Language Model Alignment](../../../post-training/2611.21766-margin-dynamics-tpo/README.md) · [原始来源](https://arxiv.org/abs/2611.21766v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 长度归一化分数的TPO-S label-smoothed sigmoid与AppendixB精确归一化Huber TPO-H；验证有限吸引点和有界梯度。 | 二者都可用label smoothing，但本式用reference-free长度归一化分数并带目标margin；DPO用相对冻结reference的log-ratio，参考轴不同，不能只比较同一个ε。 |
| [Contrastive Activation-Guided Zeroth-Order Preference Optimisation for Memory-Efficient LLM Alignment](../../../post-training/2611.20635-ca-zodpo/README.md) · [原始来源](https://arxiv.org/abs/2611.20635v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | chosen/rejected activation差的power-iteration子空间、rank归一化双点有限差分、换basis投影的低秩momentum更新。 | 不一定。每步要提取activation basis并做正负两次损失前向，少了反传但增加前向；真实time-to-quality需同数据预算和模型评判，组件不报告该结论。 |
| [Teaching Language Models to Adapt Answer Granularity to Their Confidence](../../../post-training/2611.21211-confidence-adaptive-granularity/README.md) · [原始来源](https://arxiv.org/abs/2611.21211v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 给定已核验hierarchy上的20采样/16共识规则、recognition的逐层全coarser通过规则与归一化information utility；不拿gold选训练共识。 | 这里按模型展示的可辨识知识自训练粒度，不需要chosen/rejected偏好loss；Granola-EQ另用答案和同层distractor的mean-token-logp识别规则。DPO的pair margin不能替代层级知识探测。 |
| [Sample-efficient Personalization of Large Language Model Alignment with Multidimensional User Preference Data](../../../post-training/2611.22210-mpg-dpo/README.md) · [原始来源](https://arxiv.org/abs/2611.22210v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 只收录cone+ridge confidence+非支配trade-off主动选对的完整算法；不将一个pair selector宣称完整个性化DPO。 | 不是，核心在带ridge置信界的主动pair选择及cone在线更新，随后才用标准在线DPO。只调用DPO loss或从固定pair池挑最高差分不能冒充完整MPG-DPO。 |
| [Sparse Hodge Preference Optimization: Fine-Tuning Language Models toward Alignment beyond Transitive Preferences](../../../post-training/2611.30135-shpo/README.md) · [原始来源](https://arxiv.org/abs/2611.30135v1)<br>章节：背景与主要改动、核心公式、与已有方法的关系、结果、负控与边界 | 纯CPU执行response-only mean pool、无bias d×2K投影与L2归一化、antisymmetric plane特征、DPO+curl logistic loss及gamma L1 subgradient；解析返回W/gamma/输入hidden/sequence logp梯度，hidden梯度未detach。zero projection的反向取0及gamma0处subgradient0是显式本地约定。无LLM/QLoRA/GPT judge或完整训练。 | DPO的reference-relative log-ratio保持一维标量势，SHPO在同一logit上加可表示局部循环的反对称残差，并保留对shared hidden的训练梯度。引入更多pairwise容量不意味着生成时直接使用curl head，论文因此把accπ和acc_dpo+c分开报告；本地也不把有环的三点教学例当作真实偏好数据收益。 |
| [Scoring What Matters: Exact Feedback Reduction for Language Model Comparison](../../../post-training/2611.31931-cafa/README.md) · [原始来源](https://arxiv.org/abs/2611.31931v1)<br>章节：核心公式、与已有方法的关系、结果、负控与边界 | 给定fixed/versioned scalar scorer，按精确identity对报告系数做评分前抵消，分开mean与ordinary covariance支持；本地是CPU精确算法，不生成模型或判断文本。 | Probabilistic Autorater优化评分概率的校准与proper reward；CAFA不改变评分者，只减少请求报告所需的分数。exact恢复不等于judge正确，节省评分输入不等于已测总workflow成本下降。 |
| [PhyGDPO: Physics-Aware Groupwise Direct Preference Optimization for Physically Consistent Text-to-Video Generation](../../../post-training/2512.24551-phygdpo/README.md) · [原始来源](https://arxiv.org/abs/2512.24551v6)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定 | 以真实视频胜者和生成负例组推导PL目标双上界，以物理VLM调权和LoRA共享参考；本轮review-only。 | DPO pairwise相对log-ratio不是任意等价的组式目标；共享参考参数不等于省掉参考执行或得到物理保证。 |

</div>

## 取舍分析 {#analysis}

### 先问数据里有什么，别从流行loss反推标签

DPO、SimPO、ORPO和IPO都消费同题回答的相对胜负，但KTO允许单条满意反馈。把不同问题的点赞与点踩拼成一对，等于新增了未观测的比较关系。CleanRM又位于另一层：它估计观察标签怎样偏离干净偏好，再校正训练风险；这不能由简单换一种偏好loss自动完成。

对照来源：[dpo](../../../post-training/2305.18290-dpo/README.md) · [kto](../../../post-training/2402.01306-kto/README.md) · [clean-rm](../../../post-training/2610.21138-clean-rm/README.md)

### “无reference”与“少过拟合”不是同一个开关

SimPO移除reference但保留长度平均隐式奖励和固定margin；ORPO用SFT项与赔率偏好共同训练。IPO保留reference，并把最优间隔设为有限值。三者改变不同部件：部署或训练内存、回答长度尺度、优选文本绝对似然和间隔饱和行为都要分开看，不能用一个本地准确率替代这些区别。

对照来源：[simpo](../../../post-training/2405.14734-simpo/README.md) · [orpo](../../../post-training/2403.07691-orpo/README.md) · [ipo](../../../post-training/2310.12036-ipo/README.md)

### 概率看起来校准，不等于分数之间的所有赔率都可信

Probabilistic Autorater的proper规则针对报告分布的校准；Luce论文针对相关模型比较和菜单变化，评估对象不同。三结果loss的多数增益来自ties，不能包装成非平局发布决策可靠；冻结lineage区间跨零、prompt内偏移衰减都必须保留。本地Eq.2/3只是可审计算术，不拟合Arena、不用test battle构造similarity，也不产生新的judge结果。

对照来源：[luce-similarity-audit](../../../post-training/2610.19095-luce-similarity-audit/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

### 裁判通过资格考试后，训练仍可能把它的偏好放大成捷径

Proper概率强调报告分布，RA-Eval强调catch灵敏度、盲化和位置交换，这些都是不同风险的控制。原文长度75字的拒绝轮次表明可感知judge也会把短文本偏好转导到DPO。SFT anchor不是校准的替代品，训练后长度/风格和heldout检查不可少。本地只加工外部verdict并禁止catch训练ID重用，不调用judge或训练模型。

对照来源：[calibrated-judges-protocol](../../../post-training/2611.19840-calibrated-judges-protocol/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

### 为何这里不能套常见KD的T²缩放？

原式没有T²，T趋无穷时KL项自然消失并还原SFT；乘T²会改变这个极限和温度控制的偏差—方差关系。 DPO对chosen/rejected的reference-relative log-ratio分类；Ambient SFT在相同观察token的完整词表上匹配冻结base温度分布，既不需要偏好对，也不是奖励优化。 本轮边界：原式CE与同位置温度forward-KL、冻结教师、随机clean/matching分支；不乘T²。

对照来源：[ambient-sft](../../../post-training/2611.23229-ambient-sft/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### TPO-S有限吸引点由什么决定？

label smoothing让正负两侧力平衡，δ*=log((1-ε)/ε)，所以原始长度归一化分差还要加μ并除β；不能漏掉margin平移。 二者都可用label smoothing，但本式用reference-free长度归一化分数并带目标margin；DPO用相对冻结reference的log-ratio，参考轴不同，不能只比较同一个ε。 本轮边界：长度归一化分数的TPO-S label-smoothed sigmoid与AppendixB精确归一化Huber TPO-H；验证有限吸引点和有界梯度。

对照来源：[margin-dynamics-tpo](../../../post-training/2611.21766-margin-dynamics-tpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 为何Δ=RAᵀ还需除sqrt(rank)？

原式用该因子使不同rank的扰动规模可比。删掉会把增大rank与增大搜索步长混在一起，使算子和成本/质量对照失去原口径。 不一定。每步要提取activation basis并做正负两次损失前向，少了反传但增加前向；真实time-to-quality需同数据预算和模型评判，组件不报告该结论。 本轮边界：chosen/rejected activation差的power-iteration子空间、rank归一化双点有限差分、换basis投影的低秩momentum更新。

对照来源：[ca-zodpo](../../../post-training/2611.20635-ca-zodpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 共识target为何不能从gold层级选？

Vital Persons规则在20个模型回答中找至少16条共享的最细值，只依赖一致性而非gold正确性。usable不足16则排除；足够却无共识则训练IDK。 这里按模型展示的可辨识知识自训练粒度，不需要chosen/rejected偏好loss；Granola-EQ另用答案和同层distractor的mean-token-logp识别规则。DPO的pair margin不能替代层级知识探测。 本轮边界：给定已核验hierarchy上的20采样/16共识规则、recognition的逐层全coarser通过规则与归一化information utility；不拿gold选训练共识。

对照来源：[confidence-adaptive-granularity](../../../post-training/2611.21211-confidence-adaptive-granularity/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 新反馈与旧偏好冲突就全部丢弃吗？

只有所有旧规则都以超过τ的margin支持相反方向才丢弃；还要处理零score差、dual trivial和候选不足等边界。不能把任一规则反对误读成全体反对。 不是，核心在带ridge置信界的主动pair选择及cone在线更新，随后才用标准在线DPO。只调用DPO loss或从固定pair池挑最高差分不能冒充完整MPG-DPO。 本轮边界：只收录cone+ridge confidence+非支配trade-off主动选对的完整算法；不将一个pair selector宣称完整个性化DPO。

对照来源：[mpg-dpo](../../../post-training/2611.22210-mpg-dpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 含curl的偏好准确率能替代策略生成质量吗？

DPO的reference-relative log-ratio保持一维标量势，SHPO在同一logit上加可表示局部循环的反对称残差，并保留对shared hidden的训练梯度。引入更多pairwise容量不意味着生成时直接使用curl head，论文因此把accπ和acc_dpo+c分开报告；本地也不把有环的三点教学例当作真实偏好数据收益。 来源：§III-B Eq.3–5、§III-C Eq.6–8、§III-D。当投影为0时论文令v=0；本地在该非光滑点选择零反向导数、γ=0选择零L1次梯度，均标为本地边界约定而非上游实现。Remark3明确该参数head不一定等于固定图的正交Hodge curl投影；论文讨论harmonic-free比较结构，不能把head叫任意全局循环的精确分解器。α/γ可互相吸收，存在L1惩罚时尺度会改变有效正则强度。

对照来源：[shpo](../../../post-training/2611.30135-shpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 评测预算优化必须同时固定报告统计量与评分者版本

实际重读Probabilistic Autorater README：proper reward和parser数值核并不构成生成式autorater能力。CAFA同样不能把外部scorer当成本地已实现judge，但它的定义性算法可在固定bank上精确执行。mean支持按跨draw系数和判零，普通covariance支持保留任一draw非零的identity；镜像差值的mean为零不代表variance为零。cache必须区分rubric/deployment版本，identity不做语义合并，缺失反馈不得补0。少买反馈不校准裁判；不同sampler和draw预算的workflow成本也不能全部归给固定bank抵消。

对照来源：[cafa](../../../post-training/2611.31931-cafa/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

### 分清组目标、采样上界和物理监督来源

DPO的pairwise隐式奖励形式在PhyGDPO中扩展到真实胜者与生成负例组，再经时间Jensen和alpha/gamma约束的第二上界变成可采样训练。物理VLM影响权重而非制造真实视频的正确性证明，LoRA-SR只共享冻结backbone参数。一个sigmoid核既没有生成flow误差，也没有数据链；作者部署新闻不提供生产AB的量化流量证据。8H100六天主训练及多seed视频采集打分明确高成本终态不复现。

对照来源：[phygdpo](../../../post-training/2512.24551-phygdpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### 只有用户对单条回答的点赞/点踩，应把记录凑成DPO对，还是先考虑KTO？ {#cross-binary-feedback-versus-pair}

??? note "展开答案与例子"

    **答案：** 先保留原反馈单位。DPO需要同一提示下哪条回答更好的关系，KTO直接使用单条满意标签及KL参照点。不同问题的点赞和点踩不能自动产生相对偏好；若要使用成对目标，应另外收集或可靠构造同题比较，而不是仅为了适配loss硬配对。

    **教学例子：** 教学例子：甲问题的一条点赞答复与乙问题的一条点踩答复，没有告诉我们甲问题中哪条答复比另一条好。

    对照来源：[dpo](../../../post-training/2305.18290-dpo/README.md) · [kto](../../../post-training/2402.01306-kto/README.md)

### SimPO和ORPO都不用reference，是否只要关掉DPO参考模型就能互换？ {#cross-reference-free-two-objectives}

??? note "展开答案与例子"

    **答案：** 不能。SimPO比较长度平均policy logp并减固定margin；ORPO还提高chosen自身似然，并比较赔率。直接删DPO参考项不会补上这两套定义，也不能保证长度与概率边界处理一致。相同的reference内存节省，不意味着相同训练压力。

    **教学例子：** 教学例子：两条回答相对差距变大时，ORPO的chosen NLL仍单独影响梯度；这不是SimPO固定margin项的别名。

    对照来源：[simpo](../../../post-training/2405.14734-simpo/README.md) · [orpo](../../../post-training/2403.07691-orpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 把DPO换成有限间隔IPO，就能修复被误标成rejected的正确回答吗？ {#cross-finite-margin-versus-label-cleaning}

??? note "展开答案与例子"

    **答案：** 不能自动修复。IPO限制模型要达到的相对间隔，但仍依赖给定偏好方向；标签反了，有限目标也可能朝错误方向训练。CleanRM针对的是噪声机制估计与风险校正，且其保证依赖估计准确，不能把目标不过度拉开当作标签已经干净。

    **教学例子：** 教学例子：若甲实际更好却被标为输，较温和地让甲输仍未纠正标签；噪声识别是另一项工作。

    对照来源：[dpo](../../../post-training/2305.18290-dpo/README.md) · [ipo](../../../post-training/2310.12036-ipo/README.md) · [clean-rm](../../../post-training/2610.21138-clean-rm/README.md)

### 一个proper-scored autorater准确报告总体偏好概率，能保证相邻版本的BT胜率也正确吗？ {#cross-cross-nov18-luce-calibration}

??? note "展开答案与例子"

    **答案：** 不能。分布报告与BT的单分数结构是不同层次；相关模型的决断倍率、tie和prompt异质性仍可破坏由全局分数推出的odds。应分拆非平局、三结果和冻结转移指标，不能仅看总体loss。

    **教学例子：** 原文ties-only几乎解释总体增益，但冻结lineage的非平局区间[-2.92,+1.68]仍不能建立改善。

    对照来源：[luce-similarity-audit](../../../post-training/2610.19095-luce-similarity-audit/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

### judge概率校准且catch准确率高，是否可以取消训练后的长度检查？ {#cross-cross-nov18-judge-calibration-transduction}

??? note "展开答案与例子"

    **答案：** 不可以。概率校准、catch敏感度、order一致性和偏差转导是不同检验。judge偏好可能仍偏短，DPO会放大数据中的chosen长度分布；必须独立检查长度/风格及heldout，不把训练标签一致率当能力提升。

    **教学例子：** 原文扩到240对后median75字触发拒绝；本地四条fixture判断一致只应得到协议score1，不应得到100%模型准确率。

    对照来源：[calibrated-judges-protocol](../../../post-training/2611.19840-calibrated-judges-protocol/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

### 它与DPO的reference约束有何不同？ {#cross-nov18-ambient-sft}

??? note "展开答案与例子"

    **答案：** DPO对chosen/rejected的reference-relative log-ratio分类；Ambient SFT在相同观察token的完整词表上匹配冻结base温度分布，既不需要偏好对，也不是奖励优化。

    **教学例子：** 教学例：一条无偏好标注的SFT序列足以算Ambient loss，却不足以构成DPO偏好对。

    对照来源：[ambient-sft](../../../post-training/2611.23229-ambient-sft/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### TPO-S就是带reference的cDPO吗？ {#cross-nov18-margin-dynamics-tpo}

??? note "展开答案与例子"

    **答案：** 二者都可用label smoothing，但本式用reference-free长度归一化分数并带目标margin；DPO用相对冻结reference的log-ratio，参考轴不同，不能只比较同一个ε。

    **教学例子：** 教学例：复制DPO的reference差分到TPO-S会改变原式吸引点所对应的量。

    对照来源：[margin-dynamics-tpo](../../../post-training/2611.21766-margin-dynamics-tpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 与DPO相比，低显存是否一定更快？ {#cross-nov18-ca-zodpo}

??? note "展开答案与例子"

    **答案：** 不一定。每步要提取activation basis并做正负两次损失前向，少了反传但增加前向；真实time-to-quality需同数据预算和模型评判，组件不报告该结论。

    **教学例子：** 教学例：两点差分可在小二次loss上精确匹配方向导数，但没有测1.5B模型wall time。

    对照来源：[ca-zodpo](../../../post-training/2611.20635-ca-zodpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 它与DPO对齐回答偏好有什么不同？ {#cross-nov18-confidence-adaptive-granularity}

??? note "展开答案与例子"

    **答案：** 这里按模型展示的可辨识知识自训练粒度，不需要chosen/rejected偏好loss；Granola-EQ另用答案和同层distractor的mean-token-logp识别规则。DPO的pair margin不能替代层级知识探测。

    **教学例子：** 教学例：最细答案分高但某coarser层败给distractor时，不允许直接选最细层。

    对照来源：[confidence-adaptive-granularity](../../../post-training/2611.21211-confidence-adaptive-granularity/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 与DPO相比，主要新意在loss吗？ {#cross-nov18-mpg-dpo}

??? note "展开答案与例子"

    **答案：** 不是，核心在带ridge置信界的主动pair选择及cone在线更新，随后才用标准在线DPO。只调用DPO loss或从固定pair池挑最高差分不能冒充完整MPG-DPO。

    **教学例子：** 教学例：还没查询的候选不能先读取oracle评分来筛选；应由历史拟合的score predictor估计。

    对照来源：[mpg-dpo](../../../post-training/2611.22210-mpg-dpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 含curl的偏好准确率能替代策略生成质量吗？ {#cross-nov24-shpo}

??? note "展开答案与例子"

    **答案：** 不能。accπ看policy自身序列概率，acc_dpo做reference校正，acc_dpo+c还用额外head；生成时并不自动使用这个pairwise head。必须保留三个指标口径和独立生成评测。

    **教学例子：** 教学例：固定policy不变而只训练head，也可能让pair分类变准，但policy下一token分布不会因此直接改变。

    对照来源：[shpo](../../../post-training/2611.30135-shpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

### 同一bank的均值报告不需要评分，是否表示其置信区间也可以零评分恢复？ {#cross-nov27-cafa-statistic-boundary}

??? note "展开答案与例子"

    **答案：** 不表示。普通协方差需要逐draw向量，镜像draw可在均值抵消却仍有非零方差；即使恢复了样本协方差，区间解释还需要抽样独立性与覆盖方法，且不含judge重复噪声。

    **教学例子：** 教学例：差值3和-3的均值为0，样本方差18。未取得两个score时可以知道均值抵消，却不知道这个方差或任意声称零不确定性。

    对照来源：[cafa](../../../post-training/2611.31931-cafa/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

### 复用DPO sigmoid和LoRA开关是否就复现PhyGDPO？ {#cross-cross-dec01-phygdpo}

??? note "展开答案与例子"

    **答案：** 没有。还需要真实/生成视频组、物理VLM调权、flow误差margin和相应采样；LoRA-SR共享参考backbone只省权重副本，不消除参考前向。

    **教学例子：** 教学例：小矩阵开关可验证动作/参考两种数值，却不能生成物理正确的足球落脚与球轨迹。

    对照来源：[phygdpo](../../../post-training/2512.24551-phygdpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-01** · DPO pairwise相对log-ratio不是任意等价的组式目标；共享参考参数不等于省掉参考执行或得到物理保证。 本轮仅固定版本文献审查，无执行代码。完整实验高成本终态不复现（审查 DONE），不自动重试。

涉及：[phygdpo](../../../post-training/2512.24551-phygdpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-27** · 实际重读Probabilistic Autorater并对照CAFA固定v1 Eq2–4/Algorithm2，增加评分者校准与评分需求规划的区分，明确mean/covariance支持、版本缓存、缺失不补0和fixed-bank/总体不确定性的界限。CAFA仅CPU算法；完整LLM/judge矩阵高成本不复现，审查DONE。

涉及：[cafa](../../../post-training/2611.31931-cafa/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

**2026-11-24** · DPO的reference-relative log-ratio保持一维标量势，SHPO在同一logit上加可表示局部循环的反对称残差，并保留对shared hidden的训练梯度。引入更多pairwise容量不意味着生成时直接使用curl head，论文因此把accπ和acc_dpo+c分开报告；本地也不把有环的三点教学例当作真实偏好数据收益。 L1核心机制组件，diagnostic only；不是完整LLM训练或能力验证。纯CPU，无CUDA宣传路径，不接Evolve晋级。 完整实验成本过高不复现，审查DONE。

涉及：[shpo](../../../post-training/2611.30135-shpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-18** · 只收录cone+ridge confidence+非支配trade-off主动选对的完整算法；不将一个pair selector宣称完整个性化DPO。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[mpg-dpo](../../../post-training/2611.22210-mpg-dpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-18** · 给定已核验hierarchy上的20采样/16共识规则、recognition的逐层全coarser通过规则与归一化information utility；不拿gold选训练共识。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[confidence-adaptive-granularity](../../../post-training/2611.21211-confidence-adaptive-granularity/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-18** · chosen/rejected activation差的power-iteration子空间、rank归一化双点有限差分、换basis投影的低秩momentum更新。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[ca-zodpo](../../../post-training/2611.20635-ca-zodpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-18** · 长度归一化分数的TPO-S label-smoothed sigmoid与AppendixB精确归一化Huber TPO-H；验证有限吸引点和有界梯度。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[margin-dynamics-tpo](../../../post-training/2611.21766-margin-dynamics-tpo/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-18** · 原式CE与同位置温度forward-KL、冻结教师、随机clean/matching分支；不乘T²。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[ambient-sft](../../../post-training/2611.23229-ambient-sft/README.md) · [dpo](../../../post-training/2305.18290-dpo/README.md)

**2026-11-18** · 补校准judge的catch/双judge换序/tie/隔离组件，与proper概率和训练后偏差转导分开；保留语音负结果与长度塌缩，不调用付费judge、不跑0.6B完整训练。

涉及：[calibrated-judges-protocol](../../../post-training/2611.19840-calibrated-judges-protocol/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

**2026-11-18** · 补入相似模型odds与菜单审计，区分proper概率、tie增益与冻结转移负结果；CPU算术不拟合榜单或冒充能力结果，完整票据/裁判实验高成本不复现。

涉及：[luce-similarity-audit](../../../post-training/2610.19095-luce-similarity-audit/README.md) · [probabilistic-autorater](../../../post-training/2510.00263-probabilistic-autorater/README.md)

**2026-10-27** · 首版：比较DPO/KTO反馈格式、SimPO/ORPO无reference目标、IPO有限间隔与CleanRM噪声校正；已阅25篇摘要，精读6篇。

覆盖 25 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 35 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [CleanRM: Reward Modeling from Noisy Feedback with a Few Clean Feedback for RLHF](../../../post-training/2610.21138-clean-rm/README.md)
- [GAW-PO: Preference Optimization with Gradient-Aligned Token Weights](../../../post-training/2610.01511-gaw-po/README.md)
- [A Zeroth-Order Paradigm for LLM Preference Alignment](../../../post-training/2609.19144-compo/README.md)
- [Style-Debiased DPO: Updating LLM Knowledge with Factuality-Aware Synthetic Preference Data](../../../post-training/2609.16532-sd-dpo/README.md)
- [Disentangling Optimization Scale from Preference Scale in DPO](../../../post-training/2608.27032-normalized-dpo/README.md)
- [GRIP: Granular Reward-Guided Parameter Interpolation for Efficient Reasoning](../../../post-training/2608.25583-grip/README.md)
- [Preference Tree Optimization: Enhancing Goal-Oriented Dialogue with Look-Ahead Simulations](../../../post-training/2608.12062-pto/README.md)
- [Context Blindness in DPO: Mitigating Object Hallucination in MLLMs via Context-Calibrated Preference Optimization](../../../post-training/2608.12158-c2-dpo/README.md)
- [What do Reward Models Memorize?](../../../post-training/2607.24484-rm-memorization-protocol/README.md)
- [Mind the Gap: Structure-Aware Consistency in Preference Learning](../../../post-training/2604.27733-sa-dpo/README.md)
- [GroupDPO: Memory-Efficient Group-Wise Direct Preference Optimization](../../../post-training/2604.15602-group-dpo/README.md)
- [Judging with Confidence: Calibrating Autoraters to Preference Distributions](../../../post-training/2510.00263-probabilistic-autorater/README.md)
- [When LLMs Benchmark Themselves: Deconstructing Self-Bias in Automated Evaluation](../../../post-training/2509.26600-benchmark-self-bias/README.md)
- [SimPO](../../../post-training/2405.14734-simpo/README.md)
- [ORPO](../../../post-training/2403.07691-orpo/README.md)
- [KTO](../../../post-training/2402.01306-kto/README.md)
- [Self-Rewarding LM](../../../post-training/2401.10020-self-rewarding/README.md)
- [SPIN](../../../post-training/2401.01335-spin/README.md)
- [IPO](../../../post-training/2310.12036-ipo/README.md)
- [SteerLM](../../../post-training/2310.05344-steerlm/README.md)
- [RLAIF](../../../post-training/2309.00267-rlaif/README.md)
- [DPO](../../../post-training/2305.18290-dpo/README.md)
- [SLiC-HF](../../../post-training/2305.10425-slic-hf/README.md)
- [RRHF](../../../post-training/2304.05302-rrhf/README.md)
- [Constitutional AI](../../../post-training/2212.08073-constitutional-ai/README.md)
- [Similar Models, Broken Odds: Where Luce&#x27;s Axiom Fails in Chatbot Arena](../../../post-training/2610.19095-luce-similarity-audit/README.md)
- [Grounding Language Models in Speech Does Not Fix AI Flavor: Calibrated LLM Judges, Goodhart Traps, and a Preference-Tuning Fix](../../../post-training/2611.19840-calibrated-judges-protocol/README.md)
- [Ambient LLMs: Data-Efficient Supervised Fine-tuning via Temperature Matching](../../../post-training/2611.23229-ambient-sft/README.md)
- [Margin Dynamics for Large Language Model Alignment](../../../post-training/2611.21766-margin-dynamics-tpo/README.md)
- [Contrastive Activation-Guided Zeroth-Order Preference Optimisation for Memory-Efficient LLM Alignment](../../../post-training/2611.20635-ca-zodpo/README.md)
- [Teaching Language Models to Adapt Answer Granularity to Their Confidence](../../../post-training/2611.21211-confidence-adaptive-granularity/README.md)
- [Sample-efficient Personalization of Large Language Model Alignment with Multidimensional User Preference Data](../../../post-training/2611.22210-mpg-dpo/README.md)
- [Sparse Hodge Preference Optimization: Fine-Tuning Language Models toward Alignment beyond Transitive Preferences](../../../post-training/2611.30135-shpo/README.md)
- [Scoring What Matters: Exact Feedback Reduction for Language Model Comparison](../../../post-training/2611.31931-cafa/README.md)
- [PhyGDPO: Physics-Aware Groupwise Direct Preference Optimization for Physically Consistent Text-to-Video Generation](../../../post-training/2512.24551-phygdpo/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/post-training/preference-and-alignment.md) · [返回全部精读卡片](../index.md)
