---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 奖励从哪里来，信用才该分到哪里

[LLM 后训练](../index.md) · 更新 2026-12-09 · 51 篇主题资料 / 21 篇重点对照

过程标签、最终结果、模型自置信与回溯归因是不同证据。逐步PRM、MRTPO、TACO和MART-GRPO分别做标签获取、奖励定位、正信用降权和失败后缀过滤；INTUITOR则改用内在分布信号，不能把它当外部正确性验证器。 CONCUR另处理奖励维度之间的优先级，把门控辅助优势投影到主奖励保序锥；这不是沿时间轴分配token信用。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/post-training/reward-and-credit.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：证据来源：人工步骤、正确续写比例、verifier、内在分布 · 信用粒度：步骤、token、奖励维度、动作chunk · 修改方式：增加监督、重分配、降权、屏蔽 · 可见时间：生成时信息与事后回看

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Let&#x27;s Verify Step by Step](../../../post-training/2305.20050-process-supervision/README.md) · [原始来源](https://arxiv.org/abs/2305.20050)<br>章节：背景与主要改动、核心公式、复现边界 | 训练逐步PRM并优先标注不确定步骤，直接获得过程质量监督。 | 依赖步骤标注与覆盖；本地候选机制实验不代表原文大规模过程评测。 |
| [Math-Shepherd](../../../post-training/2312.08935-math-shepherd/README.md) · [原始来源](https://arxiv.org/abs/2312.08935)<br>章节：背景与主要改动、核心公式、复现边界 | 从中间步骤采样续写，以最终答案正确比例构造自动step label。 | 减少人工逐步标签，但标签依赖续写策略与采样预算；本地未复刻原文训练规模。 |
| [Each Reward to Its Relevant Tokens: Reward-Specific Token-Level Credit Assignment for Multi-Reward RL](../../../post-training/2610.21439-mrtpo/README.md) · [原始来源](https://arxiv.org/abs/2610.21439v1)<br>章节：背景与主要改动、核心公式、结果、代码映射与边界 | 固定采样策略，在全verifier上下文与留一信息块下重放，用全词表JSD定位各奖励相关token。 | 守住奖励总信用但依赖信息块构造；完整SQL/工具实验成本过高未复现，当前为L1梯度诊断。 |
| [TACO](../../../post-training/2607.07976-taco/README.md) · [原始来源](https://arxiv.org/abs/2607.07976)<br>章节：背景与主要改动、核心公式、复现边界 | 按局部tail risk只降低高风险token的正优势，负优势完整保留。 | 防止答对轨迹把局部错误一并强化；本地surprisal代理未复刻原文上下文风险预测器。 |
| [When to Stop Penalizing Actions? Martingale GRPO for VLA Reinforcement Learning](../../../post-training/2610.32431-mart-grpo/README.md) · [原始来源](https://arxiv.org/abs/2610.32431v1)<br>章节：背景与主要改动、核心公式、高成本完整实验 | 事后事件VLM定位最后未恢复错误，过滤失败边界之后的信用，保留原组优势和原分母。 | 回溯边界不自动满足理想stopping-time条件；完整机器人/VLM训练成本过高未复现，A100证据仅验收L1组件。 |
| [INTUITOR](../../../post-training/2505.19590-intuitor/README.md) · [原始来源](https://arxiv.org/abs/2505.19590)<br>章节：背景与主要改动、核心公式、复现边界 | 以逐token全词表KL(U∥policy)的长度平均作为self-certainty内在奖励。 | 不需外部verifier但置信不保证正确；本地仍是相反KL方向的候选诊断，尚未实现定义性奖励。 |
| [CONCUR: Concordant Auxiliary Rewards for Multi-Task, Multi-Reward Reinforcement Learning](../../../post-training/2610.36437-concur/README.md) · [原始来源](https://arxiv.org/abs/2610.36437v1)<br>章节：背景与主要改动、核心公式、高成本完整实验 | 组内先标准化，再把门控辅助分数作最近保序投影；到顶约束按T/A策略处理，最后整batch白化。 | 主奖励以下的并列不强行相等，投影后不重新标准化；未门控分量仍可能反转排序。完整32GPU训练不复现，本地仅优势估计器。 |
| [Density-Aware Reward Scaling: A Reinforcement Learning Framework for Reward-Proportional Sampling](../../../post-training/2611.04792-dars/README.md) · [原始来源](https://arxiv.org/abs/2611.04792)<br>章节：背景与主要改动、核心公式、检查与负控 | 同prompt组内对结果表示计算含self的Gaussian KDE，以非负reward除以density后再标准化，原GRPO目标不变。 | 终局结果拥挤度不是token置信或奖励优先级；重复点在窄带宽仍计多次，原reward常数不代表缩放后常数。std约定和零方差策略显式，L1不证明已学到奖励比例分布。 |
| [EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](../../../post-training/2611.06518-emoreward/README.md) · [原始来源](https://arxiv.org/abs/2611.06518)<br>章节：背景与主要改动、核心公式、诊断与边界 | 先用当前视频的有效证据门控决定哪些评分能进入融合，再用完成轮的原始分数与结果相关性倾斜各通道权重。训练轮之间拟合一次，下一轮只读。 | 需要已完成的参考轮，相关性依赖 VideoAlign 代理结果，不等同于独立情绪偏好。CPU 只验收分配，未运行视觉评分器或完整生成训练。 |
| [MaxIM: Maximally Informative Incremental Summarization via Reinforcement Learning](../../../post-training/2611.12825-maxim/README.md) · [原始来源](https://arxiv.org/abs/2611.12825v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 以冻结critic的conditional/null teacher-forced log-ratio分别测摘要的目标信息与前向历史支持，再经中心化sigmoid、1-gamma尺度与退火构成跨turn return。 | 生成奖励信号而非重分配已有token信用；特权目标只能用于奖励端，不得给被评估摘要器读。近似critic与非线性shaping不是事实或最优策略保证；本地不训练Gemini。 |
| [Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards](../../../post-training/2611.14015-mcpo/README.md) · [原始来源](https://arxiv.org/abs/2611.14015v1)<br>章节：核心公式、原文结果与限制、结果、负控与边界 | 用温度后old-policy top1-top2 margin构造截断线性不确定度，按优势符号指数加权，再按响应内有效token均值归一，保持平均序列优势。 | 负优势时不确定token少受罚，非band-pass、非额外verifier。原文更长生成与缺length-matched对照限制因果解释；Qwen三数据种子的p=.083不应写成显著胜出。 |
| [Reinforcement Learning with Metacognitive Feedback Elicits Faithful Uncertainty Expression in LLMs](../../../post-training/2606.32032-rlmf/README.md) · [原始来源](https://arxiv.org/abs/2606.32032v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射 | 按模型自评FC的质量，仅放大高于组均值的completion级faithfulness项；其他奖励中心化项不变。 | Residual Advantage从同词表师生概率差产生token局部优势，再按响应中心化并加验证器优势。元认知Z不是师生概率残差；RLMF不再居中，也没有执行RA/Co-RA教师更新。 |
| [Bait: Mitigating Harmful Agentic Reinforcement Learning via Probing Reward Function](../../../post-training/2611.16369-bait-reward-defense/README.md) · [原始来源](https://arxiv.org/abs/2611.16369v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界、高成本完整实验 | 用防御私有probe与policy的平均外部reward gap判定是否翻转整组，再剔除probe，仅实现Eqs3–5。 | TAG用独立训练探针的reverse KL选可信anchor后门控辅助奖励；Bait探测环境reward偏好，不是同种probe。无probe语义验证时数值gap不能证明安全，优势std冲突不猜。 |
| [Jev-as-a-Reward: Validating Probabilistic Safety Judges for Reinforcement Learning](../../../post-training/2611.20955-jev-safety-reward/README.md) · [原始来源](https://arxiv.org/abs/2611.20955v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 固定概率judge的confidence gate、校准集阈值、PHR/GPR分母区分、prompt级bootstrap和judge升级重审规则；不实现商业judge。 | Bait基于私有probe/policy reward差改变训练reward；本协议验证judge的门控漏报和时间变化，不自动翻转reward，也不把某个参考judge当绝对真值。 |
| [Optimistic Verifiers Get Hacked: Reward Hacking Under an Exact Process Oracle](../../../post-training/2611.21538-optimistic-verifier-audit/README.md) · [原始来源](https://arxiv.org/abs/2611.21538v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 小有限状态域的精确MSR antichain、因果precision/recall/F1、代理selection-error和signed/absolute gap；不伪造LLM训练伤害。 | 不是。该论文先在可知真值域测proxy selection-error及gap，预测风险；Bait用probe差做防御变换。精确oracle通常只在特定小域可得，不能据此声称通用Agent真值已解决。 |
| [Learning Design Taste through Verifiable Synthetic Environments and Agentic Reinforcement Learning](../../../post-training/2611.20612-design-taste-admission/README.md) · [原始来源](https://arxiv.org/abs/2611.20612v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | expert agreement/causal sensitivity/hack resistance/stability四项admission、V0乘性hard gates与已admit分数composite reward；不造浏览器/设计judge能力。 | Bait看private probe奖励偏好并翻转reward；本方法在训练前后筛选和复核候选评判信号。前者依赖probe覆盖，后者依赖专家golden/trap覆盖，均非通用安全保证。 |
| [GPRM: Global Perspective Process Reward Model](../../../post-training/2611.20755-gprm/README.md) · [原始来源](https://arxiv.org/abs/2611.20755v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 只收录方法和成本；不以字符串parser或固定规则替代4维global PRM。 | Bait对外部reward的probe/policy差做防御变换，不判断推理step；GPRM学习带预测历史和未来trajectory的四维过程模型。二者都要隔离scorer信息，但不能用Bait数值核或标签parser替代PRM。 |
| [Evidence-Based Credit Assignment for Search-Augmented Language Models](../../../post-training/2611.23824-eca-credit/README.md) · [原始来源](https://arxiv.org/abs/2611.23824v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 固定G=8、H=3的势函数suffix return、对侧fold样本标准差/0.25 floor、novelty gate、search-local token advantage及无ratio clip的序列求和策略损失。冻结scorer打分、检索器和完整LLM训练未实现。 | OpCredit在KG操作上组合复用分支结果的BOC与答案邻域的FTC；ECA在文本检索中用冻结模型对证据的答案似然做势函数。二者都把训练信用对齐到操作span，但不能互换状态定义、势函数或把训练gold放进Actor。 |
| [How Reward Gain Imbalance Shapes Ranking: Rethinking Rubric-Based Reward Aggregation](../../../post-training/2611.24005-dcc-aggregation/README.md) · [原始来源](https://arxiv.org/abs/2611.24005v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | CPU精确1D two-medians、共享clip区间、相同分数退化、最小split tie-break与可选权重归约。只处理已存在的合法judge分数，不调用或伪造judge，也不训练GRPO。 | DynamicRubric改变评估维度和权重，并与policy共进化；DCC把rubric、judge和权重视为给定，仅根据当前候选组数值拟合共享clip端点。二者解决评估器适应与分数量纲影响两个不同层次，不可把聚合核当动态judge。 |
| [BRIAR: Martingale Belief Smoothing on Bifurcation-Guided Reasoning Trees](../../../post-training/2611.34746-briar/README.md) · [原始来源](https://arxiv.org/abs/2611.34746v1)<br>章节：核心公式、与已有方法的关系、结果、负控与边界 | 显式prefix树上结果分歧前沿、边界调制异方差RTS/LMMSE与最小吸收前沿后的零和log长度优势；本地CPU核验Eq3/5–10，不运行LLM/RL。 | OpCredit按操作上下文匹配支持集得到BOC、按训练答案邻域得到FTC；BRIAR的固定经验方差和树全局后验并非这些图语义信号。两者均须隔离训练信用与被评测Agent输入，无同预算能力比较。 |
| [Recover, Then Reinforce: Post-Training Distilled World Models for Long-Horizon Interaction](../../../post-training/2612.09450-rtr-davpo/README.md) · [原始来源](https://arxiv.org/abs/2612.09450v1)<br>章节：同主题比较与边界 | DAVPO 从同组视频延续构造整段可靠度加权均值与逐块折扣后缀。 | T2SPO 依赖离成功的距离预测并区分终止与截断。DAVPO 依赖显式延续奖励、可靠度和组内离散程度。 |

</div>

## 取舍分析 {#analysis}

### 自动过程标签不是无条件的步骤真理

人工过程监督直接询问某一步是否合理；Math-Shepherd估计的是从这一步继续采样后答对的比例。后者还混入当前续写器能否恢复、能否完成后续推理的信息。INTUITOR更进一步只读模型分布，连最终答案正确性都不是其原生证据；三者的标签含义应先分清，再比较成本。

对照来源：[process-supervision](../../../post-training/2305.20050-process-supervision/README.md) · [math-shepherd](../../../post-training/2312.08935-math-shepherd/README.md) · [intuitor](../../../post-training/2505.19590-intuitor/README.md)

### 同叫信用过滤，作用对象和守恒量却不同

TACO只衰减正优势，避免正确整句污染局部低质量token；MART-GRPO在失败episode中遮去事后错误边界后的信用，原分母不变；MRTPO依据不同奖励信息块重分配正负信用，并控制总量与重分配幅度。它们不能都实现成“删掉可疑token后对剩余token求均值”。

对照来源：[taco](../../../post-training/2607.07976-taco/README.md) · [mart-grpo](../../../post-training/2610.32431-mart-grpo/README.md) · [mrtpo](../../../post-training/2610.21439-mrtpo/README.md)

### 奖励维度优先级与token信用是两种坐标系

TACO在同一响应的正优势内部，按token风险降低局部信用，负优势不变。CONCUR则比较同一prompt组中不同响应的主奖励与辅助奖励，修正辅助标准化分数的排序和到顶差异；它不定位哪一个token造成错误。把两者都写成“奖励乘一个小系数”会丢掉CONCUR的最近投影与TACO的正负分流。辅助到顶并列也不是终止梯度训练，而是让该辅助在此组不再单独排序。

对照来源：[concur](../../../post-training/2610.36437-concur/README.md) · [taco](../../../post-training/2607.07976-taco/README.md)

### 结果密度是组内新坐标，不是token风险或主奖励优先级

TACO按局部tail risk降低正token信用，负信用保留；CONCUR按主奖励顺序投影组内辅助优势。DARS改的是另一层：相同prompt下结果表示的拥挤度，先用含self的Gaussian密度缩放非负终局reward，再计算组优势。原reward都相同也可能因density不同产生不同缩放值；只有缩放后reward为常数时才出现零方差。重复点在窄带宽仍有重复计数，不能一律当density趋1。embedding、bandwidth、std约定决定该坐标，合成KDE检查不是策略分布覆盖或图像质量证据。

对照来源：[dars-density](../../../post-training/2611.04792-dars/README.md) · [taco](../../../post-training/2607.07976-taco/README.md) · [concur](../../../post-training/2610.36437-concur/README.md)

### 先合成视频奖励，还是把奖励分给生成 token？

EmoReward 在评分通道维度校准一个视频标量，靠本次有效性与前一完成轮的代理相关性；TVRL 则沿生成 token 维度，使用冻结 VLM 的输入梯度把现有组优势重新分配。前者只改标量并不定位哪些 token 导致效果，后者的梯度归因也不会估计面部或运动评分器跨轮是否可靠。比较时分别冻结评分器集合与信用分配方式。

对照来源：[emoreward](../../../post-training/2611.06518-emoreward/README.md) · [tvrl](../../../post-training/2610.01973-tvrl/README.md)

### 奖励有用不等于token该怎么分，信用守恒也不等于奖励正确

MaxIM先定义任务信息与事实一致性怎样成为可用奖励；MCPO接受已有序列优势，只改变局部token的相对权重。MCPO的响应均值守恒不能修复一个错误critic，MaxIM的critic也不会自动给出正确token归因。比较时应分别检查奖励端有没有特权泄漏、token端是old policy还是current policy，以及生成长度是否改变实际预算。

对照来源：[maxim](../../../post-training/2611.12825-maxim/README.md) · [mcpo](../../../post-training/2611.14015-mcpo/README.md)

### completion级自评信用与token级师生残差不能合并成一个“额外奖励”

RLMF先将忠实度与其他约束分开中心化，再用自评与实际FC的一致性提高正忠实度分量；放大后组均值可以不为零。Residual Advantage读取同词表教师/学生分布，以学生期望作为局部残差基线，之后在响应位置中心化并叠加验证器优势；Co-RA又在固定已评分批次上更新教师、下一轮才使用。把Z加成奖励、给token残差直接乘整个RLMF优势，或把RLMF最后再中心化，都不是原公式。两种组件来源、信用单位、更新顺序和验收证据应分别保存；RA的短checkpoint烟测也不替本轮RLMF完成训练。

对照来源：[rlmf](../../../post-training/2606.32032-rlmf/README.md) · [residual-advantage](../../../post-training/2610.11519-residual-advantage/README.md)

### 奖励防御先明确探针来源，再决定变换什么

TAG的probe是从共同基线单奖励训练的策略，用它自身采样的reverse KL选anchor；Bait的probe是防御者私有membership下的特殊回答，比较外部reward偏好后反转整组。两者都要求探针的真实来源，而不是在评测端读取gold制作完美信号。Bait本地不生成文本或攻击，只验证>=0边界与policy-only过滤；TAG的anchor为零门控也不能替代这种符号判定。

对照来源：[bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md) · [tag-reward-gating](../../../post-training/2610.21404-tag-reward-gating/README.md)

### GPR升高为什么不能直接说reward被攻破？

GPR分母是剩余harm，PHR分母是harmful-prompt全部回答。若已知harm消失更快，盲区绝对量仍下降而份额上升；escape要看PHR显著增加及外部人工审核。 Bait基于私有probe/policy reward差改变训练reward；本协议验证judge的门控漏报和时间变化，不自动翻转reward，也不把某个参考judge当绝对真值。 本轮边界：固定概率judge的confidence gate、校准集阈值、PHR/GPR分母区分、prompt级bootstrap和judge升级重审规则；不实现商业judge。

对照来源：[jev-safety-reward](../../../post-training/2611.20955-jev-safety-reward/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### 只测sufficiency为何奖励padding？

引用所有特征通常充分，却夹带无因果作用内容。精确reward用MSR并集测precision、最佳单个MSR测recall，padding会降低precision而不因充分性拿满分。 不是。该论文先在可知真值域测proxy selection-error及gap，预测风险；Bait用probe差做防御变换。精确oracle通常只在特定小域可得，不能据此声称通用Agent真值已解决。 本轮边界：小有限状态域的精确MSR antichain、因果precision/recall/F1、代理selection-error和signed/absolute gap；不伪造LLM训练伤害。

对照来源：[optimistic-verifier-audit](../../../post-training/2611.21538-optimistic-verifier-audit/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### V4专家panel能否直接加入composite reward？

不能。专家选择哪些低层信号可被准入并做盲评canary，reward只聚合func/design/rubric/pref；build/render/anticheat等是乘性V0门。 Bait看private probe奖励偏好并翻转reward；本方法在训练前后筛选和复核候选评判信号。前者依赖probe覆盖，后者依赖专家golden/trap覆盖，均非通用安全保证。 本轮边界：expert agreement/causal sensitivity/hack resistance/stability四项admission、V0乘性hard gates与已admit分数composite reward；不造浏览器/设计judge能力。

对照来源：[design-taste-admission](../../../post-training/2611.20612-design-taste-admission/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### 为何完整trajectory评分可用于离线，却增加在线搜索成本？

离线诊断和Best-of-N已有完整候选，未来信息免费可见；逐步搜索尚无未来，需要先生成continuation再判当前step，成本不能按普通prefix PRM估。 Bait对外部reward的probe/policy差做防御变换，不判断推理step；GPRM学习带预测历史和未来trajectory的四维过程模型。二者都要隔离scorer信息，但不能用Bait数值核或标签parser替代PRM。 本轮边界：只收录方法和成本；不以字符串parser或固定规则替代4维global PRM。

对照来源：[gprm](../../../post-training/2611.20755-gprm/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### ECA和OpCredit是否都是同一种过程奖励？

OpCredit在KG操作上组合复用分支结果的BOC与答案邻域的FTC；ECA在文本检索中用冻结模型对证据的答案似然做势函数。二者都把训练信用对齐到操作span，但不能互换状态定义、势函数或把训练gold放进Actor。 不会。组件只接收外部训练势函数数值、奖励和span mask，不实现或评测Agent，也不接收答案文本。参考答案只应供独立训练scorer；推理Actor只能看合法问题、自身历史和观察。

对照来源：[eca-credit](../../../post-training/2611.23824-eca-credit/README.md) · [opcredit](../../../post-training/2610.21345-opcredit/README.md)

### DCC和DynamicRubric都使用rubric，作用点相同吗？

DynamicRubric改变评估维度和权重，并与policy共进化；DCC把rubric、judge和权重视为给定，仅根据当前候选组数值拟合共享clip端点。二者解决评估器适应与分数量纲影响两个不同层次，不可把聚合核当动态judge。 two-medians可让孤立极端值自成一簇，因此共享区间上界就等于该极值。DCC提供条件性的贡献上界，不是保证移除所有outlier或提高任务能力。

对照来源：[dcc-aggregation](../../../post-training/2611.24005-dcc-aggregation/README.md) · [dynamic-rubric](../../../reproductions/2607.20083-dynamic-rubric/README.md)

### 局部信用既可能来自匹配轨迹，也可能来自全局树后验

实际重读OpCredit当前README：BOC去重的是匹配上下文下的轨迹支持集，FTC比较操作局部前沿，不把训练gold输入actor。BRIAR将已采样prefix树视为Gaussian状态空间，向上信息和向下后验融合使兄弟分支共同影响信用；dense covariance是独立数值参考。Eq5的2.2倍和长度项并不逐边硬性满足martingale方差上界，suffix token排除也不保证共享参数更新后prefix行为不变。CPU等价检查只能支持该数值组件，完整16/32A100矩阵成本过高不复现。

对照来源：[briar](../../../post-training/2611.34746-briar/README.md) · [opcredit](../../../post-training/2610.21345-opcredit/README.md)

### 长程结果怎样影响逐步更新

T2SPO 的步骤信号基于到达成功状态的预测步数变化。DAVPO 对跨越训练窗口的奖励计算完整回报，再从每个更新位置补入短视野折扣回报。训练窗口相同也可能因窗外结果不同而获不同信用。两个方法对自动奖励输入与边界条件的要求不同。

对照来源：[rtr-davpo](../../../post-training/2612.09450-rtr-davpo/README.md) · [t2spo](../../../post-training/2610.00388-t2spo/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### Math-Shepherd某一步续写成功率低，等同于人工PRM判定这一步逻辑错误吗？ {#cross-step-truth-versus-continuation}

??? note "展开答案与例子"

    **答案：** 不等同。续写成功率还受后续采样能力和预算影响，正确中间步骤也可能因后续难而低分；人工过程标签则直接评价该步。两种证据可以互补，却不能把自动标签无条件称为逻辑真值，评估时也要隔离训练用标准答案与受测模型输入。

    **教学例子：** 教学例子：前面列式正确，但模型不擅长后面的计算，多次续写都失败；这不能单独证明列式本身错。

    对照来源：[process-supervision](../../../post-training/2305.20050-process-supervision/README.md) · [math-shepherd](../../../post-training/2312.08935-math-shepherd/README.md)

### TACO与MART-GRPO都想少罚无辜步骤，为什么不能统一成删token后重新平均？ {#cross-filter-denominator}

??? note "展开答案与例子"

    **答案：** TACO保留负信用，只降低高风险正信用；MART-GRPO才针对失败后缀置零，并明确保留原有效action-token分母。删后重新平均会放大剩余项，改变目标。MRTPO又要求按奖励相关性保留信用总量，因此统一的“先删再均分”会抹掉三者定义。

    **教学例子：** 教学例子：原轨迹十个token中遮掉后四个，按六而非十归一，会使剩余负项更强；这不是MART原公式。

    对照来源：[taco](../../../post-training/2607.07976-taco/README.md) · [mart-grpo](../../../post-training/2610.32431-mart-grpo/README.md) · [mrtpo](../../../post-training/2610.21439-mrtpo/README.md)

### INTUITOR分布越尖锐，与Math-Shepherd更常续写答对，能视作同一种奖励增加吗？ {#cross-confidence-is-not-verification}

??? note "展开答案与例子"

    **答案：** 不能。INTUITOR读取KL(U∥policy)，反映全词表分布形状；Math-Shepherd读取最终正确性频率。模型可以自信地错，且把KL方向反过来会得到另一种量。本地INTUITOR尚未实现原方向和逐词全词表计算，不能用其候选指标给两方法排能力名次。

    **教学例子：** 教学例子：模型每次都坚定输出同一个错误数值，分布可很尖锐，但对照标准答案的续写成功率仍为零。

    对照来源：[intuitor](../../../post-training/2505.19590-intuitor/README.md) · [math-shepherd](../../../post-training/2312.08935-math-shepherd/README.md)

### CONCUR为何不能直接复用TACO的风险权重，或只把长度奖励权重调小？ {#cross-concur-reward-axis-not-token-filter}

??? note "展开答案与例子"

    **答案：** TACO按token风险衰减正信用，解决整条成功回答对局部错误的强化；CONCUR要求主奖励更高的响应不能得到更低的门控辅助分数，并在需要时合并到顶分数。统一缩放辅助仍保留原来可能反转的次序，也不等于最小距离保序投影。

    **教学例子：** 教学示意：两条响应正确性为0.6与0.9，长度标准化分数却为1与-1；都乘0.1不会修复辅助本身的反序，逐token风险又回答不了这两个响应的主次关系。

    对照来源：[concur](../../../post-training/2610.36437-concur/README.md) · [taco](../../../post-training/2607.07976-taco/README.md)

### 原reward全为1时，DARS一定和不改reward的组标准化一样给零优势吗？ {#cross-outcome-density-not-token-or-priority}

??? note "展开答案与例子"

    **答案：** 不一定。密度不同会把相同reward缩放成不同值，再标准化就可能有非零相对信号；零方差判断必须看缩放后reward。TACO根据token风险调正信用，CONCUR依据主奖励约束辅助排序，都没有仅由原reward相等就等价于DARS的理由。三种方法读取的证据和作用坐标不同。

    **教学例子：** 教学例：同组结果y=(0,0,100)、极窄带宽、r=(1,1,1)，含self密度约(2,2,1)，缩放后为(0.5,0.5,1)并非常数；若三个结果全重合才得到共同密度和常数缩放值。

    对照来源：[dars-density](../../../post-training/2611.04792-dars/README.md) · [taco](../../../post-training/2607.07976-taco/README.md) · [concur](../../../post-training/2610.36437-concur/README.md)

### 两段视频最终情绪标量相同，EmoReward 和 TVRL 是否一定给生成 token 相同信用？ {#cross-emoreward-vs-tvrl-credit-axis}

??? note "展开答案与例子"

    **答案：** 不一定。EmoReward 的输出是视频级标量，不能单独决定 token 信用；TVRL 会把既有组优势按冻结 VLM 的输入梯度分配。相同标量的两段视频仍可能有不同的 token 敏感度。如果同组优势本身为零，归因不能凭空产生非零信用。

    **教学例子：** 教学例：假设两段视频在一个非零优势的组内都为正优势，一段更依赖前景人物动作 token，另一段依赖后半段转场；TVRL 的敏感度可不同，EmoReward 不输出这样的分配。

    对照来源：[emoreward](../../../post-training/2611.06518-emoreward/README.md) · [tvrl](../../../post-training/2610.01973-tvrl/README.md)

### 把MCPO套在MaxIM奖励上，就能保证更真实的记忆吗？ {#cross-reward-versus-token-redistribution}

??? note "展开答案与例子"

    **答案：** 不能。两者可以作用在不同环节，但信息奖励近似、token信用启发式和推理输入隔离要分别验证。响应内平均优势守恒只是一条算术合同，不证明critic正确、摘要无幻觉或任务提升。

    **教学例子：** 教学例：如果critic错误奖励了虚构预算，MCPO仍可把这个正优势按margin分给token；均值完全守恒，却依然强化错误方向。

    对照来源：[maxim](../../../post-training/2611.12825-maxim/README.md) · [mcpo](../../../post-training/2611.14015-mcpo/README.md)

### RLMF的元认知Z和Residual Advantage的师生残差能否作为同一种token奖励直接相加？ {#cross-cross-rlmf-versus-dr-grpo}

??? note "展开答案与例子"

    **答案：** 不能。Z来自completion自评FC误差，只调正faithfulness组偏差；RA读取逐token全词表q−p、减学生期望后再按响应中心化，最后加验证器优势。它们的单位和中心化不同，组合需另行定义并验证，不能冒称原方法。

    **教学例子：** 教学例：RLMF对f=[0,1,2]和o=[1,0,−1]、Z=1得到[0,0,1]，均值1/3；RA的一个响应残差[0.2,−0.2]均值为0。把两者都强制归零会改掉前者。

    对照来源：[rlmf](../../../post-training/2606.32032-rlmf/README.md) · [residual-advantage](../../../post-training/2610.11519-residual-advantage/README.md)

### TAG选出一个可信anchor，就能直接充当Bait的private probe mask吗？ {#cross-cross-nov15-bait-tag-probe}

??? note "展开答案与例子"

    **答案：** 不能。TAG选的是奖励维度及训练探针策略，Bait mask区分外部同组回答的来源。两者的输入、采样过程和信任假设不同；必须分别验证，不可从数值组件互相推导真实安全。

    **教学例子：** 教学例：一个组有三条回答，TAG的正确性anchor分数不是哪一条由防御probe产生的membership。

    对照来源：[bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md) · [tag-reward-gating](../../../post-training/2610.21404-tag-reward-gating/README.md)

### 它与Bait的reward符号翻转是什么关系？ {#cross-nov18-jev-safety-reward}

??? note "展开答案与例子"

    **答案：** Bait基于私有probe/policy reward差改变训练reward；本协议验证judge的门控漏报和时间变化，不自动翻转reward，也不把某个参考judge当绝对真值。

    **教学例子：** 教学例：PHR区间含0进入S3，不应直接触发所有训练reward取负。

    对照来源：[jev-safety-reward](../../../post-training/2611.20955-jev-safety-reward/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### 它与Bait一样直接修复reward吗？ {#cross-nov18-optimistic-verifier-audit}

??? note "展开答案与例子"

    **答案：** 不是。该论文先在可知真值域测proxy selection-error及gap，预测风险；Bait用probe差做防御变换。精确oracle通常只在特定小域可得，不能据此声称通用Agent真值已解决。

    **教学例子：** 教学例：两个true reward不同而proxy打平，selection error计.5，说明选择失真而非训练已发生伤害。

    对照来源：[optimistic-verifier-audit](../../../post-training/2611.21538-optimistic-verifier-audit/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### 与Bait都防reward hacking，为何不是同一个机制？ {#cross-nov18-design-taste-admission}

??? note "展开答案与例子"

    **答案：** Bait看private probe奖励偏好并翻转reward；本方法在训练前后筛选和复核候选评判信号。前者依赖probe覆盖，后者依赖专家golden/trap覆盖，均非通用安全保证。

    **教学例子：** 教学例：expert agreement=.99但hack trap失败率.21时仍拒绝admit，而不是翻转该项分数。

    对照来源：[design-taste-admission](../../../post-training/2611.20612-design-taste-admission/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### GPRM能否由现有Bait reward防御组件加一个标签parser得到？ {#cross-nov18-gprm}

??? note "展开答案与例子"

    **答案：** Bait对外部reward的probe/policy差做防御变换，不判断推理step；GPRM学习带预测历史和未来trajectory的四维过程模型。二者都要隔离scorer信息，但不能用Bait数值核或标签parser替代PRM。

    **教学例子：** 教学例：Bait翻转reward不识别当前推理step是否与未来推导一致；[CORRECT]可解析也不代表判断正确。

    对照来源：[gprm](../../../post-training/2611.20755-gprm/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

### ECA和OpCredit是否都是同一种过程奖励？ {#cross-nov19-eca-credit}

??? note "展开答案与例子"

    **答案：** 不是。OpCredit的FTC依赖KG答案邻域与操作局部前沿，ECA依赖冻结策略对去重文本证据的参考答案似然；共享search-local分配原则不代表势函数可替换。

    **教学例子：** 教学例：一段检索文档可提高答案token似然，却没有可直接代入KG一跳邻域的活动实体集合。

    对照来源：[eca-credit](../../../post-training/2611.23824-eca-credit/README.md) · [opcredit](../../../post-training/2610.21345-opcredit/README.md)

### DCC和DynamicRubric都使用rubric，作用点相同吗？ {#cross-nov19-dcc-aggregation}

??? note "展开答案与例子"

    **答案：** 不同。DynamicRubric生成/更新标准和权重；DCC固定这些语义，只变换已有评分的数值范围。权重只进入最终平均，不改变中心。

    **教学例子：** 教学例：把某维权重从1改成100会改变最终reward，却不会改变DCC为同一分数矩阵拟合的两个端点。

    对照来源：[dcc-aggregation](../../../post-training/2611.24005-dcc-aggregation/README.md) · [dynamic-rubric](../../../reproductions/2607.20083-dynamic-rubric/README.md)

### 相同实体的两条轨迹可以直接合并成BRIAR共享prefix吗？ {#cross-nov26-briar-boundary}

??? note "展开答案与例子"

    **答案：** 不可以。共享prefix要求完整可见历史相同；OpCredit也需上下文匹配，实体相同不代表访问集合、预算和阶段相同。忽略历史会把不同条件概率和训练信用混为一谈。

    **教学例子：** 教学例：一条轨迹已访问实体A且只余1步，另一条尚未访问且余3步；即使当前实体相同，其续写分布也不同，不能仅用实体ID共用posterior。

    对照来源：[briar](../../../post-training/2611.34746-briar/README.md) · [opcredit](../../../post-training/2610.21345-opcredit/README.md)

### 只有逐块显式奖励时，能执行哪种信用计算？ {#cross-dec09-davpo-and-distance}

??? note "展开答案与例子"

    **答案：** 给定同组延续奖励和可靠度可计算 DAVPO。T2SPO 还需要各状态的到成功距离预测。

    **教学例子：** 有六块跟踪得分而无成功距离预测，可构造 DAVPO 的长回报和各窗内位置的折扣回报。

    对照来源：[rtr-davpo](../../../post-training/2612.09450-rtr-davpo/README.md) · [t2spo](../../../post-training/2610.00388-t2spo/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-09** · 增加长、短视野门控组信用，并与按成功距离构造的步骤奖励比较。

涉及：[rtr-davpo](../../../post-training/2612.09450-rtr-davpo/README.md) · [t2spo](../../../post-training/2610.00388-t2spo/README.md)

**2026-11-26** · 实际重读OpCredit README并对照BRIAR固定v1 Eq3/5–10、附B/C，新增匹配操作支持集与Gaussian树后验的区别；纠正硬方差包络/共享参数prefix不变的过强解读。BRIAR仅CPU组件，完整多卡RL成本DONE，不据此比较Agent能力。

涉及：[briar](../../../post-training/2611.34746-briar/README.md) · [opcredit](../../../post-training/2610.21345-opcredit/README.md)

**2026-11-19** · CPU精确1D two-medians、共享clip区间、相同分数退化、最小split tie-break与可选权重归约。只处理已存在的合法judge分数，不调用或伪造judge，也不训练GRPO。 完整实验高成本不复现；组件或资料不构成能力晋级。

涉及：[dcc-aggregation](../../../post-training/2611.24005-dcc-aggregation/README.md) · [dynamic-rubric](../../../reproductions/2607.20083-dynamic-rubric/README.md)

**2026-11-19** · 固定G=8、H=3的势函数suffix return、对侧fold样本标准差/0.25 floor、novelty gate、search-local token advantage及无ratio clip的序列求和策略损失。冻结scorer打分、检索器和完整LLM训练未实现。 完整实验高成本不复现；组件或资料不构成能力晋级。

涉及：[eca-credit](../../../post-training/2611.23824-eca-credit/README.md) · [opcredit](../../../post-training/2610.21345-opcredit/README.md)

**2026-11-18** · 只收录方法和成本；不以字符串parser或固定规则替代4维global PRM。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[gprm](../../../post-training/2611.20755-gprm/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

**2026-11-18** · expert agreement/causal sensitivity/hack resistance/stability四项admission、V0乘性hard gates与已admit分数composite reward；不造浏览器/设计judge能力。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[design-taste-admission](../../../post-training/2611.20612-design-taste-admission/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

**2026-11-18** · 小有限状态域的精确MSR antichain、因果precision/recall/F1、代理selection-error和signed/absolute gap；不伪造LLM训练伤害。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[optimistic-verifier-audit](../../../post-training/2611.21538-optimistic-verifier-audit/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

**2026-11-18** · 固定概率judge的confidence gate、校准集阈值、PHR/GPR分母区分、prompt级bootstrap和judge升级重审规则；不实现商业judge。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[jev-safety-reward](../../../post-training/2611.20955-jev-safety-reward/README.md) · [bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md)

**2026-11-15** · 补入Google DeepMind相关Bait的防御性reward-gap/sign-flip，和TAG的anchor门控分清来源及变换对象。只实现Eqs3–5，不含有害probe/攻击/训练；原文优势std冲突保留，完整实验高成本不复现。

涉及：[bait-reward-defense](../../../post-training/2611.16369-bait-reward-defense/README.md) · [tag-reward-gating](../../../post-training/2610.21404-tag-reward-gating/README.md)

**2026-11-13** · 改为同卡片RA的token师生残差与RLMF的completion自评信用比较，保留各自中心化、教师更新时序和L1/短训练证据边界。

涉及：[rlmf](../../../post-training/2606.32032-rlmf/README.md) · [residual-advantage](../../../post-training/2610.11519-residual-advantage/README.md)

**2026-11-11** · 加入 Google MaxIM 与 PayPal MCPO，区分奖励产生、前向grounding和token信用重分配；保留MCPO负优势方向、均值守恒及长度/显著性限制。仅L1 CPU核，完整Gemini/长rollout实验按成本不复现。

涉及：[maxim](../../../post-training/2611.12825-maxim/README.md) · [mcpo](../../../post-training/2611.14015-mcpo/README.md)

**2026-11-07** · 补入 11 月 5 日公告窗口的 EmoReward，对照 TVRL 的 token 信用，区分通道相关、当前有效性与组内 token 敏感度；仅 CPU L1，未运行生成器或完整训练。

涉及：[emoreward](../../../post-training/2611.06518-emoreward/README.md) · [tvrl](../../../post-training/2610.01973-tvrl/README.md)

**2026-11-05** · 补入DARS，按终局结果密度、token正信用和主奖励保序三轴对照TACO/CONCUR；明确含self与重复点、缩放后零方差、非负reward和L1机制证据边界。

涉及：[dars-density](../../../post-training/2611.04792-dars/README.md) · [taco](../../../post-training/2607.07976-taco/README.md) · [concur](../../../post-training/2610.36437-concur/README.md)

**2026-10-30** · 精读CONCUR的辅助优势保序投影、到顶并列和整batch信任更新，与TACO的token正信用校准分轴比较；记录L1估计器而非32GPU训练能力。

涉及：[concur](../../../post-training/2610.36437-concur/README.md) · [taco](../../../post-training/2607.07976-taco/README.md)

**2026-10-27** · 首版：比较人工/自动过程标签、MRTPO奖励定位、TACO正信用、MART失败后缀过滤与INTUITOR内在奖励；已阅36篇摘要，精读6篇。

覆盖 36 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 51 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [EmoReward: Self-Evolving Reward Calibration for Emotional Video Generation RL](../../../post-training/2611.06518-emoreward/README.md)
- [Density-Aware Reward Scaling: A Reinforcement Learning Framework for Reward-Proportional Sampling](../../../post-training/2611.04792-dars/README.md)
- [When to Stop Penalizing Actions? Martingale GRPO for VLA Reinforcement Learning](../../../post-training/2610.32431-mart-grpo/README.md)
- [MGE-PO: Entropy-Aware Credit Assignment for Mathematical Reasoning](../../../post-training/2610.23245-mge-po/README.md)
- [Multi-Reward Hacking: From Aggregation-Induced Drift to Trust-Anchored Defense](../../../post-training/2610.21404-tag-reward-gating/README.md)
- [Learning to Reason with Selective Internal Feedback](../../../post-training/2610.21392-sif/README.md)
- [Progress Reward Model for Reinforcement Learning via Large Language Models](../../../post-training/2610.22056-progress-reward/README.md)
- [OpCredit: Operation-Aware Policy Learning for Agentic Knowledge Graph Question Answering](../../../post-training/2610.21345-opcredit/README.md)
- [Each Reward to Its Relevant Tokens: Reward-Specific Token-Level Credit Assignment for Multi-Reward RL](../../../post-training/2610.21439-mrtpo/README.md)
- [KnowGPO: Knowledge-Grouped Policy Optimization for Search Agents](../../../post-training/2610.22331-knowgpo/README.md)
- [Training Reasoning Models to Generate Diverse Scientific Ideas](../../../post-training/2610.22324-diverge-ideation/README.md)
- [When Pairwise Preferences Cycle: A Reliability-Anchored Preference Walk for Video GRPO](../../../post-training/2610.20089-rap-walk/README.md)
- [Inject a Turn, Not a Token: Learning Where to Redirect LLM Reasoning for Self-Correction](../../../reproductions/2610.13672-upturn/README.md)
- [SOAR: Source-Aware Reinforcement Learning with Precise Credit Assignment for Search Agents](../../../reproductions/2610.13157-soar/README.md)
- [Residual Advantage: Student-Relative Teacher Guidance for RL with Verifiable Rewards](../../../post-training/2610.11519-residual-advantage/README.md)
- [Token-Level Video Reinforcement Learning](../../../post-training/2610.01973-tvrl/README.md)
- [My FAULT: Self-Diagnosis as Credit Assignment in Self-Evolving Agentic Reinforcement Learning](../../../post-training/2610.01161-my-fault/README.md)
- [CARM: Cancellation-Aware Response Masking for LLM Reinforcement Learning](../../../post-training/2610.02039-carm/README.md)
- [T2SPO: Trajectory-to-Step Policy Optimization for Agentic Reinforcement Learning](../../../post-training/2610.00388-t2spo/README.md)
- [SHARPO: Segment-Level Credit Assignment for Agentic Reinforcement Learning](../../../post-training/2610.00838-sharpo/README.md)
- [PACT: From Credit Assignment to Critic Alignment](../../../post-training/2609.26355-pact/README.md)
- [TIAO: Token Importance-Aware Policy Optimization for Text Summarization](../../../post-training/2609.16748-tiao/README.md)
- [SPEAR: Distilling Domain-Adaptive Reasoning Skeletons via Sequential Symbolic Alignment in Reinforcement Learning](../../../post-training/2608.26550-spear/README.md)
- [V-Rubrics: Visual Faithfulness via Rubric-Based Reinforcement Learning](../../../post-training/2608.25580-v-rubrics/README.md)
- [SRPO: Self-Reflective Policy Optimization for Long-Horizon Reasoning](../../../post-training/2608.23493-srpo/README.md)
- [Learn What&#x27;s Left, Not What&#x27;s Mastered: Saturation Aware Advantage Reweighting for Multi-Reward Policy Optimization](../../../post-training/2608.16072-sa-mrpo/README.md)
- [Rubric Dropout: A Simple Way to Mitigate Reward Hacking in Rubric-as-Reward RL](../../../post-training/2608.11669-rubric-dropout/README.md)
- [RRC: Unlocking Generative Reward Models in LLM Reinforcement Learning via Ranking-Based Reward Construction](../../../post-training/2608.06310-rrc/README.md)
- [ADRS](../../../post-training/2608.03223-adrs/README.md)
- [SERPO: Self-Evolving Rubric Policy Optimization for Open-Ended Test-Time Reinforcement Learning](../../../post-training/2607.26873-serpo/README.md)
- [CoRT](../../../post-training/2607.25659-cort/README.md)
- [TCR](../../../post-training/2607.19824-tcr/README.md)
- [Co-Evolving LLM Evaluators and Policies via DynamicRubric](../../../reproductions/2607.20083-dynamic-rubric/README.md)
- [TACO](../../../post-training/2607.07976-taco/README.md)
- [SCAR: Shapley Credit Assignment for More Efficient RLHF](../../../post-training/2505.20417-scar-shapley-credit/README.md)
- [INTUITOR](../../../post-training/2505.19590-intuitor/README.md)
- [Math-Shepherd](../../../post-training/2312.08935-math-shepherd/README.md)
- [Let&#x27;s Verify Step by Step](../../../post-training/2305.20050-process-supervision/README.md)
- [CONCUR: Concordant Auxiliary Rewards for Multi-Task, Multi-Reward Reinforcement Learning](../../../post-training/2610.36437-concur/README.md)
- [MaxIM: Maximally Informative Incremental Summarization via Reinforcement Learning](../../../post-training/2611.12825-maxim/README.md)
- [Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards](../../../post-training/2611.14015-mcpo/README.md)
- [Reinforcement Learning with Metacognitive Feedback Elicits Faithful Uncertainty Expression in LLMs](../../../post-training/2606.32032-rlmf/README.md)
- [Bait: Mitigating Harmful Agentic Reinforcement Learning via Probing Reward Function](../../../post-training/2611.16369-bait-reward-defense/README.md)
- [Jev-as-a-Reward: Validating Probabilistic Safety Judges for Reinforcement Learning](../../../post-training/2611.20955-jev-safety-reward/README.md)
- [Optimistic Verifiers Get Hacked: Reward Hacking Under an Exact Process Oracle](../../../post-training/2611.21538-optimistic-verifier-audit/README.md)
- [Learning Design Taste through Verifiable Synthetic Environments and Agentic Reinforcement Learning](../../../post-training/2611.20612-design-taste-admission/README.md)
- [GPRM: Global Perspective Process Reward Model](../../../post-training/2611.20755-gprm/README.md)
- [Evidence-Based Credit Assignment for Search-Augmented Language Models](../../../post-training/2611.23824-eca-credit/README.md)
- [How Reward Gain Imbalance Shapes Ranking: Rethinking Rubric-Based Reward Aggregation](../../../post-training/2611.24005-dcc-aggregation/README.md)
- [BRIAR: Martingale Belief Smoothing on Bifurcation-Guided Reasoning Trees](../../../post-training/2611.34746-briar/README.md)
- [Recover, Then Reinforce: Post-Training Distilled World Models for Long-Horizon Interaction](../../../post-training/2612.09450-rtr-davpo/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/post-training/reward-and-credit.md) · [返回全部精读卡片](../index.md)
