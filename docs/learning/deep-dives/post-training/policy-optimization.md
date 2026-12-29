---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 同一个GRPO名字之外：优势尺度、裁剪单位与训推失配

[LLM 后训练](../index.md) · 更新 2026-12-29 · 81 篇主题资料 / 33 篇重点对照

GRPO家族的差别可拆成三问：奖励怎样变成优势、哪种概率比被裁剪、样本到底由哪个分布生成。Dr. GRPO、DAPO、GSPO与TIS/IcePop分别改动这些环节，不能把所有ratio都叫同一种off-policy校正。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/post-training/policy-optimization.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：优势尺度：组均值、组标准差、长度归一化 · 更新单位：token surrogate或sequence ratio · 采样有效性：零方差组与动态补采 · 分布角色：当前训练、旧训练、rollout引擎

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](../../../post-training/2611.02455-rlid/README.md) · [原始来源](https://arxiv.org/abs/2611.02455v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 将优化单位从自由文本改为合法菜单动作概率，单前向label readout后做决策级PPO；同策略内边缘化措辞可去掉对应方差。 | 菜单、记忆和afterstate改变接口；方差恒等式不比较不同模型，也不消除时序信用噪声。本地仅概率/PPO/枚举审计，完整多环境训练成本过高不复现。 |
| [DeepSeekMath / GRPO](../../../post-training/2402.03300-grpo/README.md) · [原始来源](https://arxiv.org/abs/2402.03300)<br>章节：背景与主要改动、核心公式、复现边界 | 用同题组的奖励均值和标准差替代critic，保留old-policy ratio、clip和reference KL。 | 省去价值模型，却需要同题多响应；全组同奖励没有相对方向。本地是完整候选action，不是DeepSeekMath训练。 |
| [Dr. GRPO](../../../post-training/2503.20783-dr-grpo/README.md) · [原始来源](https://arxiv.org/abs/2503.20783)<br>章节：背景与主要改动、核心公式、复现边界 | 去掉response内长度平均和组标准差，保留组内中心化，审查隐含难度与长度权重。 | 去归一化改变不同组与轨迹的梯度相对尺度，不会创造全错组信号；本地伪长度仅用于诊断。 |
| [DAPO](../../../post-training/2503.14476-dapo/README.md) · [原始来源](https://arxiv.org/abs/2503.14476)<br>章节：背景与主要改动、核心公式、复现边界 | 组合Clip-Higher、零方差组过滤、token-level loss和过长奖励处理。 | 有效更新样本与实际生成预算要分别计数；本地长度来自伪token，未复刻长CoT分布式训练。 |
| [GSPO](../../../post-training/2507.18071-gspo/README.md) · [原始来源](https://arxiv.org/abs/2507.18071)<br>章节：背景与主要改动、核心公式、复现边界 | 先对响应内log-ratio取平均再指数化，整条response共享sequence clip。 | 改变异常token如何影响整条轨迹，不等于重新定义奖励；本地没有真实token轨迹或MoE路由。 |
| [TIS](../../../post-training/web-2025-tis/README.md) · [原始来源](https://fengyao.notion.site/off-policy-rl)<br>章节：背景与主要改动、核心公式、复现边界 | 用训练侧与rollout引擎概率比校正训推差异，只对过大权重单侧截断。 | 小ratio仍保留，重尾被限制；它不替代old-policy陈旧校正。本地用确定性引擎扰动验证梯度路径。 |
| [IcePop](../../../post-training/2510.18855-icepop/README.md) · [原始来源](https://arxiv.org/abs/2510.18855)<br>章节：背景与主要改动、核心公式、复现边界 | 对训推ratio使用双侧有效区间，区间内保留原ratio，区间外策略梯度为零。 | 会丢弃严重失配token，而不是把所有ratio夹回边界；本地未运行真实MoE集群。 |
| [Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards](../../../post-training/2611.09448-rcea/README.md) · [原始来源](https://arxiv.org/abs/2611.09448)<br>章节：核心公式、原文结果与限制、诊断与边界 | 不改更新目标，先按验证结果、过程有效性和解法模式拆开轨迹熵，再用同前缀协方差解释局部变化方向。 | 精确分解需要确定性分区；局部协方差不是策略模式或因果归因。CPU 只覆盖数值核，未跑多目标 RLVR 矩阵。 |
| [Off-policy Learning with Excursion Policies](../../../post-training/2611.13275-excursion-td/README.md) · [原始来源](https://arxiv.org/abs/2611.13275v1)<br>章节：核心公式、数据协议与代码映射、结果、负控与边界 | 对目标策略持续若干步后永久回到行为策略的 excursion 时长作混合，以递归权重构造 Ex-TD/Ex-Retrace；本地计算5状态3动作精确算子和实际轨迹target。 | beta在目标偏差、方差与收缩间取舍，不是TIS的训推引擎ratio截断；中间beta不保证目标固定点无偏。完整七任务MPO每run约12小时不复现。 |
| [A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](../../../post-training/2611.14467-apmd-reference-reset/README.md) · [原始来源](https://arxiv.org/abs/2611.14467v1)<br>章节：核心公式、结果、负控与边界、理论与实验范围 | 每轮把KL reference更新为最新策略，再近似求解reference×exp(eta×reward)的镜像目标；有限核检查精确重置路径、Kimi均值baseline的平方KL偏差与Rebel=2×centered-MSE。 | 参考重置不等于刷新PPO/GRPO old policy，也不等于把学生退回base；保证依赖策略/reward可实现性及内层精度。纯理论无大型实证方案，不编高成本或把数值检查当完整证明。 |
| [Is the Importance Ratio Necessary for Stable Reinforcement Learning in LLMs?](../../../post-training/2611.15404-lgpo/README.md) · [原始来源](https://arxiv.org/abs/2611.15404v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界、高成本完整实验 | 按当前策略响应平均logp作单侧stop-gradient门控，幸存token优势加权求和、对全部响应平均，不计算old-policy ratio。 | Dr.GRPO去组std/长度归一化，LGPO改变梯度响应集合；两者不是同一归一化开关。高似然负优势也门控，小logits验证不证明LLM更稳或更快。 |
| [Safety as a Budget: Calibrating the Control Channel of Constrained GRPO for Vision-Language Models](../../../post-training/2611.16628-safety-budget-cgrpo/README.md) · [原始来源](https://arxiv.org/abs/2611.16628v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界 | 保持raw base reward，把训练轨迹PAV映射只放入penalty和dual control，并用不除总std的优势保留multiplier尺度。 | Dr.GRPO移除std以修正训练偏置；这里同一算术还关系到约束控制是否生效。校准排序与均值level不同，CPU单调映射不是VLM安全或预算达成证据。 |
| [SpeCal: Spectral Calibration for Unsupervised RLVR](../../../post-training/2611.20691-specal/README.md) · [原始来源](https://arxiv.org/abs/2611.20691v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 归一化response表示的中心Gram谱、质量×effective-rank带通、LOO去噪SVD条件支持及双层RMS advantage校准。 | GRPO使用组内reward均值/方差；SpeCal还依赖跨层token平均后的表示谱和LOO条件支持，并在batch/group两级RMS校准，不能只换一个reward标准差来冒充。 |
| [Regularized Score Centering](../../../post-training/2611.21791-regularized-score-centering/README.md) · [原始来源](https://arxiv.org/abs/2611.21791v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 独立auxiliary actions的加权score center、detached TIS权重、独立KL cap的reverse-KL梯度估计；不是reward减均值。 | RSC专门惩罚learner相对产生本批数据的behavior分布的reverse KL，参考随sampler刷新；GRPO常以较固定pretrained reference约束。行为概率不能被另一个reference概率替换。 |
| [Get Hint-Augmented GRPO Done Right Through Activation Steering](../../../post-training/2611.23124-ash-hint-steering/README.md) · [原始来源](https://arxiv.org/abs/2611.23124v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 只收录每步先训练steering再GRPO、hint/plain独立归一化advantage及最后一步不更新model的完整顺序；不把DPO公式当实现。 | GRPO消除critic但仍依赖同组相对reward；ASH在hint/plain双组上分别标准化，在GRPO之前另训activation steering并在最终步停model更新，防止返回stale向量。旧GRPO候选成功率不能当无hint生成能力。 |
| [Beyond Replacement: Levenshtein Editing for Diffusion Language Models](../../../post-training/2611.23750-led-edits/README.md) · [原始来源](https://arxiv.org/abs/2611.23750v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 最长公共子序列的固定block edit标签、每gap单次Ins、末尾gap不造锚点、mask阈值fallback、visible-token edit阈值以及同时编辑后截断/补mask。没有扩散模型forward、多阶段SFT或循环重采样decoder。 | ORL让扩散模型在自身诱导的残差状态上学习并需专用推理链；LED改变离散序列的长度对齐与edit监督，插删由LCS提供标签。二者都处理训练/推理状态差异，但残差分布不等于编辑动作，两个review边界也不能互相补成完整模型。 |
| [Decision-Focused Reinforcement Learning for LLM Post-Training](../../../post-training/2611.25597-dfrl/README.md) · [原始来源](https://arxiv.org/abs/2611.25597v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 纯stdlib、CPU-only的实际成本RLOO优势、单批共享Bernoulli逆概率校正与lazy整批精确成本回调、显式warm-start边界、小规模枚举knapsack。诊断对三个可采样参数预测的真实可行决策计算观测成本，穷举两个独立categorical样本的score-gradient期望并与解析梯度比较；偏置cheap成本仅为明确的负控输入，不冒充训练好的估计器。没有LLM、token生成、参数JSON解析器、H&amp;M处理、Adam训练或能力评测；非Evolve算子。 | 已有RLOO实现把整条response作为action，用其他response的奖励均值作baseline，并可加KL shaping。DFRL在这里指定奖励来自下游真实决策成本；其文中RLOO分析抵消共同hindsight常数，reward correction用整批开关减少昂贵反馈调用。RLOO没有自动定义什么是业务regret；DFRL也没有使任意归一化、clipping或候选相关baseline都保持无偏。两者是目标/反馈与估计器两个维度，而非互斥算法。 |
| [How Far Does Lossless Re-tokenization Move an RLVR Update?](../../../post-training/2611.27083-retokenization-update/README.md) · [原始来源](https://arxiv.org/abs/2611.27083v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 纯CPU prefix-softmax表从同一正的完整字符串分布按chain rule初始化，执行λ_t(e_token−π_row)完整梯度；检验未访问行、coarse未采样logit和字符串分布差异。独立实现c及ratio-of-means R，但不把两套独立tabular参数假装成共享LLM参数来计算R；R函数仅接受调用方已在同一参数空间测得的更新。包含均匀分布非零一致步的对称正控，避免过度概括定理。没有真实BPE、LoRA、AdamW、rollout或修复算法；这是一项机制诊断，不是后训练能力实现。 | DFRL改变奖励来自何种下游决策成本，RLOO消去同一实例共有常数；本篇固定奖励和优势，检查编码怎样改变score-gradient。baseline消去共同regret常数并不使不同token路径的Jacobian相同；不能把reward不变误写成更新不变。 |
| [EPRO: Robust Policy Optimization Through an Imperfect Execution-Policy Predictor](../../../post-training/2611.32810-epro/README.md) · [原始来源](https://arxiv.org/abs/2611.32810v1)<br>章节：核心公式、与已有方法的关系、结果、负控与边界 | 从旧执行锚点按训练分布变化transport中心，结合old-training下log-ratio方差与outward-only软衰减；importance和gate在反传时冻结。CPU执行full-vocab和附B head-tail公式，不运行执行引擎或RL。 | RSC在固定behavior下用独立auxiliary动作估计center并加reverse-KL；EPRO使center随transport变化，再按分布移动衰减outward更新。固定behavior校正、预测执行策略和实际执行误差是不同对象，不能把两者都简化成reward减均值。没有共同LLM训练测量，不比较能力。 |
| [TAP: Learning to Execute Real-World Tasks Safely through Tail-Aware Post-training](../../../post-training/2611.39004-tap/README.md) · [原始来源](https://arxiv.org/abs/2611.39004v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定 | 标准化后用softmin重加权随机结局低尾；本地只执行组公式与真实采样的合成二臂bandit。 | Safety as a Budget校准平均约束控制通道并保留dual尺度，TAP没有预算控制器；风险偏好与约束校准不同。 |
| [Don&#x27;t Let Gains FADE: Breaking Down Policy Gradient Weights in RL](../../../post-training/2607.01490-fade/README.md) · [原始来源](https://arxiv.org/abs/2607.01490v2)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定 | 以batch成功率和熵的独立EMA调度难度指数与失败质量，逐prompt均值不变；本轮无实现。 | GRPO以组内标准化给相对优势；FADE不等于固定时间衰减或固定安全penalty，两个在线信号各有作用。 |
| [No Reset: Evaluating and Training Persistent Agents on Task Sequences](../../../post-training/2611.41417-no-reset/README.md) · [原始来源](https://arxiv.org/abs/2611.41417v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果、同主题比较与边界、完整实验与成本决定 | 持久历史状态分布、六场景续段与下游平均奖励；同prefill跨位置token加权中心，无标准差归一化；本轮review-only。 | GRPO同题组内z-score不能直接替代该baseline；prefill-only已恢复大部分准确率，下游信用单独效果只有有限证据。 |
| [Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards](../../../post-training/2611.41862-sampler-replay/README.md) · [原始来源](https://arxiv.org/abs/2611.41862v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 前向重放sampler记录而反向沿trainer图，保留bit与恒等Jacobian，提供真实expert选择重放、全词表SC梯度等价及detach的最大层余弦ATW。 | 只在全词表冻结q下梯度相同，损失值可不同。RSC另有TIS权重、独立辅助采样和reverse-KL正则；hidden/router replay与ATW也超出logit特例，不能把完整算法混为一谈。 |
| [Toward a Science of RL Dynamics: Introducing Trait Selection Decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md) · [原始来源](https://arxiv.org/abs/2612.04323v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 对已有SGD样本更新执行真实score梯度的S/W分解，保留独立readout与空类边界。 | RSC修正behavior下learner score均值并带reverse-KL，是要执行的梯度估计器；TSD对已有update的行为变化作S/W归因。奖励中心化不能替代RSC的分布score中心，也不能消掉TSD的W。 |
| [How Fast Should a Model Commit to Supervision? Training Reasoning Models on the JQ Loss Continuum](../../../post-training/2604.25907-commitment-tuning/README.md) · [原始来源](https://arxiv.org/abs/2604.25907v3)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | GARL 用规范答案概率构造去一基线，在推理轨迹梯度之外保留条件答案路径项。参数 q 调整边缘成功率较低的训练样本相对权重。 | 经典 RLOO 中基线作用于完整回答的 KL 整形奖励。两者都用已有样本构造去一均值，但对轨迹与答案的拆分不同。本地 CPU 核不能比较两种训练方式的最终能力。 |
| [Sample-Efficient Self-Training and Self-Play for Large Language Models](../../../post-training/2612.10086-self-training-efficiency/README.md) · [原始来源](https://arxiv.org/abs/2612.10086v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界、同主题比较与边界 | 静态库以 A 半推断难度、B 半估计奖励方差每生成 token，识别题数与 token 成本口径差异。 | DAPO 训练时动态剔除零方差组并按保留 token 求损失。分半估计在生成后衡量生成成本，读数不能替代训练更新。 |
| [CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors](../../../post-training/2611.39202-cfa-anchors/README.md) · [原始来源](https://arxiv.org/abs/2611.39202v1)<br>章节：同主题比较与边界 | Commitment tuning 重塑低成功率推理样本的训练梯度；CFA 通过另一组固定锚点约束 RL 对未训练能力的漂移。 | 两个项可单独计算，不能混作同一效应。 |
| [Selective Transfer of RL Updates for Visual Reasoning](../../../post-training/2610.08659-selective-rl-transfer/README.md) · [原始来源](https://arxiv.org/abs/2610.08659v1)<br>章节：同主题比较与边界 | Trait Selection Decomposition 从训练梯度解释行为变动；Selective RL Transfer 在端点权重上分开阶段位移与谱方向。 | 无需 recipient 梯度训练。 |
| [APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR](../../../post-training/2612.28864-apex-projection/README.md) · [原始来源](https://arxiv.org/abs/2612.28864v1)<br>章节：背景与主要改动、本地复现 | APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR adds a dated mechanism or review boundary to this topic. | The fixed source and local scope preserve the mechanism boundary while leaving full-model or production evidence separate. |
| [Curse of Corpus: Do Models Reason Beyond Counting and Composition?](../../../post-training/2612.29403-curse-corpus/README.md) · [原始来源](https://arxiv.org/abs/2612.29403v1)<br>章节：背景与主要改动、本地复现 | Curse of Corpus: Do Models Reason Beyond Counting and Composition? adds a dated mechanism or review boundary to this topic. | The fixed source and local scope preserve the mechanism boundary while leaving full-model or production evidence separate. |
| [Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment](../../../post-training/2612.45238-dga/README.md) · [原始来源](https://arxiv.org/abs/2612.45238v1)<br>章节：背景与主要改动、本地复现 | 扩散语言模型的序列似然需要考虑多种解码顺序。DGA 先学习奖励偏好的能量排序，再用能量和验证器信号为去噪目标分配权重。 | 本地实现排序损失、两种权重和式 15–16 聚合。负权重混合调用方提供的负 ELBO 和负 EUBO。未估计似然界、生成掩码或训练扩散模型。 |
| [Aligning LLMs with Human Response Distributions via Energy Score Post-Training](../../../post-training/2612.44975-espot/README.md) · [原始来源](https://arxiv.org/abs/2612.44975v1)<br>章节：背景与主要改动、本地复现 | ESPOT 让同一提示的多次生成接近人类回答的分布。书评实验区分只有评分的记录和同时有正文的记录，让两类记录都能提供监督。 | CPU 接收已解析评分、归一化向量和分档人类样本。用总体标准差，常量组贡献为零。未采样书评、调用编码器或训练 GRPO。 |
| [Bounding Token Divergence to Unlock Stable Reinforcement Learning for Large Language Models](../../../post-training/2612.42394-kpop-combined/README.md) · [原始来源](https://arxiv.org/abs/2612.42394v1)<br>章节：背景与主要改动、本地复现 | 相同权重下，采样与训练引擎给出的概率也可能不同。KPop 在采样 token 和其余词表构成的二元事件上衡量差异，减少固定比值窗口对稀有 token 的误删。 | CPU 检验双向掩码、组合比裁剪与反向梯度。分母包括被屏蔽 token，使用外部对数概率，没有运行双引擎或训练模型。 本条是 Yan Sun 等人的 2612.42394v1。保留 2606.15079 的旧 kpop 适配器，新增组件分别输入两份旧概率和当前概率。 |

</div>

## 取舍分析 {#analysis}

### 先画概率比的分子分母，再讨论稳定性

GSPO聚合的是当前策略相对旧策略的响应内log-ratio；TIS与IcePop关注相同权重在训练引擎和rollout引擎中的概率差。前者管理策略更新幅度，后者处理采样实现失配。同一训练流程可以同时需要两类因子，不能删掉一种后声称另一种已经覆盖全部偏差。

对照来源：[gspo](../../../post-training/2507.18071-gspo/README.md) · [tis](../../../post-training/web-2025-tis/README.md) · [icepop](../../../post-training/2510.18855-icepop/README.md)

### 归一化改变权重，不等于补上缺失信号

GRPO组标准差、Dr. GRPO移除该尺度、DAPO按有效token汇总，都会改变样本之间的相对贡献。然而同题全对或全错时，中心化后仍可能没有方向。DAPO动态采样处理的是这类组进入更新的问题，代价应把被过滤前的生成也计入，不能仅按optimizer步数对齐成本。

对照来源：[grpo](../../../post-training/2402.03300-grpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md) · [dapo](../../../post-training/2503.14476-dapo/README.md)

### 更新单位先于裁剪公式：文本和决策不是同一变量

GRPO/GSPO主要调整既有文本策略的优势或ratio单位，RLiD先把被优化的概率事件改成编译菜单中的动作。其Rao-Blackwell解释只在同一文本策略里对同动作措辞求条件期望；不能凭这个恒等式断言另训LDM更强。菜单是否包含afterstate、记忆来自何处、标签校准及接口对齐，都需在比较前写清；PPO公式相同并不能抹去这些差别。

对照来源：[rlid](../../../post-training/2611.02455-rlid/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md) · [gspo](../../../post-training/2507.18071-gspo/README.md)

### 先确认离策略发生在哪一层，再选择校正

TIS比较同一权重在training与rollout引擎产生的概率，处理数值实现失配；Ex-Retrace比较目标策略与行为策略，按整段excursion持续时间构造多步值target。两者都出现重要性比，不表示可交换：逐token训推ratio不能直接替代状态动作价值target里的持续时长前缀，后者也不消除LM训练引擎的数值差异。

对照来源：[excursion-td](../../../post-training/2611.13275-excursion-td/README.md) · [tis](../../../post-training/web-2025-tis/README.md)

### old policy负责采样比，KL reference决定优化锚点，二者不能混称旧模型

GRPO用old-policy ratio和组优势形成更新，同时另有reference KL；APMD讨论的是KL锚点随外层迭代重置，允许在强局部约束下累积前进。刷新采样行为的old policy不自动满足APMD的reference条件，组内去均值也不消除Kimi均值baseline相对镜像目标的平方KL偏差。这里的有限响应恒等式不能替代真实LLM的假设核验或采样误差分析。

对照来源：[apmd-reference-reset](../../../post-training/2611.14467-apmd-reference-reset/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 门控对象与优势尺度是独立的设计轴

Dr.GRPO保留中心化奖励但移除组std与长度偏置；LGPO不定义新的奖励估计器，而在当前策略平均logp高于门槛时去掉整条响应梯度。把幸存响应重新归一化会按接受率改变更新尺度，与去组std不是等价选择。比较或组合应分别固定采样策略、优势尺度、有效token集合和全响应分母，不能把原文两H100耗时直接外推为本地加速。

对照来源：[lgpo](../../../post-training/2611.15404-lgpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md)

### 保留乘子不等于校准成本：控制器有两道独立门槛

Dr.GRPO式未缩放优势能避免总reward组std抵消乘子，但scorer若均值偏高或偏低，dual仍会饱和或关闭。Safety as a Budget因此把训练轨迹拟合的映射仅用于penalty/control，raw base reward保留组内差别。PAV的平台、训练/测试隔离、EMA前态和插值约定都需显式声明；既不能把单调性当校准保证，也不能把另一种逐目标标准化结果写成本地unscaled效果。

对照来源：[safety-budget-cgrpo](../../../post-training/2611.16628-safety-budget-cgrpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md)

### 为什么rollout不能用含自身的子空间证明自己？

一个异常方向可能完全由该rollout创造。LOO先删去该行，中心化其余表示，用group有效秩截断SVD，才测被留出向量的投影能量比例。 GRPO使用组内reward均值/方差；SpeCal还依赖跨层token平均后的表示谱和LOO条件支持，并在batch/group两级RMS校准，不能只换一个reward标准差来冒充。 本轮边界：归一化response表示的中心Gram谱、质量×effective-rank带通、LOO去噪SVD条件支持及双层RMS advantage校准。

对照来源：[specal](../../../post-training/2611.20691-specal/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### TIS和reverse-KL cap能共用一个clip后的ratio吗？

不能默默混用。reward项sample与aux各自计算原ratio后TIS clip；KL项可用独立cap，所有系数对score surrogate detach，behavior在内层固定。 RSC专门惩罚learner相对产生本批数据的behavior分布的reverse KL，参考随sampler刷新；GRPO常以较固定pretrained reference约束。行为概率不能被另一个reference概率替换。 本轮边界：独立auxiliary actions的加权score center、detached TIS权重、独立KL cap的reverse-KL梯度估计；不是reward减均值。

对照来源：[regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 为什么每步必须先更新steering再更新model？

steering loss拟合产生当前hint/plain样本的同一模型。先改model再拟合会用stale对应关系；最后一步只更新steering不改model，避免返回过时向量。 GRPO消除critic但仍依赖同组相对reward；ASH在hint/plain双组上分别标准化，在GRPO之前另训activation steering并在最终步停model更新，防止返回stale向量。旧GRPO候选成功率不能当无hint生成能力。 本轮边界：只收录每步先训练steering再GRPO、hint/plain独立归一化advantage及最后一步不更新model的完整顺序；不把DPO公式当实现。

对照来源：[ash-hint-steering](../../../post-training/2611.23124-ash-hint-steering/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### LED能直接替代ORL的残差学习吗？

ORL让扩散模型在自身诱导的残差状态上学习并需专用推理链；LED改变离散序列的长度对齐与edit监督，插删由LCS提供标签。二者都处理训练/推理状态差异，但残差分布不等于编辑动作，两个review边界也不能互相补成完整模型。 不是。当前程序真实执行确定性LCS与单轮编辑，gold target只用于监督标签构造；没有模型预测、扩散SFT、多阶段训练或基准答案生成，因此只属L1机制诊断。

对照来源：[led-edits](../../../post-training/2611.23750-led-edits/README.md) · [orl-diffusion](../../../post-training/2610.20687-orl-diffusion/README.md)

### DFRL是替代RLOO的另一种优化器吗？

已有RLOO实现把整条response作为action，用其他response的奖励均值作baseline，并可加KL shaping。DFRL在这里指定奖励来自下游真实决策成本；其文中RLOO分析抵消共同hindsight常数，reward correction用整批开关减少昂贵反馈调用。RLOO没有自动定义什么是业务regret；DFRL也没有使任意归一化、clipping或候选相关baseline都保持无偏。两者是目标/反馈与估计器两个维度，而非互斥算法。 不能把先求全批exact再屏蔽当作节省求解。本地I=0分支不调用lazy exact回调；I=1只调用一次整批supplier。p必须大于0且不大于1，p很小时方差和溢出风险需显式处理。

对照来源：[dfrl](../../../post-training/2611.25597-dfrl/README.md) · [rloo](../../../post-training/2402.14740-rloo/README.md)

### RLOO消去共同常数是否也消去重分词漂移？

DFRL改变奖励来自何种下游决策成本，RLOO消去同一实例共有常数；本篇固定奖励和优势，检查编码怎样改变score-gradient。baseline消去共同regret常数并不使不同token路径的Jacobian相同；不能把reward不变误写成更新不变。 来源：§2 Eq.1–2、§4 Proposition1及AppendixE。采样ab时，coarse完整score步为λ(e_ab−π)；fine只更新root和a后继行，b行不动，所以fine的ba/bb比不变。若π(ba)≠π(bb)，共同更新仅能为零；均匀分布的对称例外不满足这个前提，不能宣称所有分布绝无非零一致步。论文AppendixE还明确区分仅更新sampled-logit的较弱模拟器，本地使用完整softmax梯度而非该替代。

对照来源：[retokenization-update](../../../post-training/2611.27083-retokenization-update/README.md) · [dfrl](../../../post-training/2611.25597-dfrl/README.md)

### 分布预测不是分布观测，score中心也不是reward中心

EPRO Eq.2通过mu0*pi_current/pi0归一化构造当前执行策略预测；当learner不动时恢复mu0。RSC固定behavior中心并用reverse-KL限制漂移，EPRO中心随transport演进，再由Policy Shift衰减outward贡献。预测误差上界的理论假设不由一个低Policy Shift自动保证；附B单tail bucket还会隐藏尾部内部变化。CPU有限差分必须固定importance与SSC系数，否则检验的是另一条梯度。full/head-tail梯度差是公开的近似边界，不是要求消掉的失败。

对照来源：[epro](../../../post-training/2611.32810-epro/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

### 低尾效用与平均成本约束不要混成一个惩罚

对同一请求随机结局的风险厌恶聚合，和用校准概率控制平均安全预算是不同合同。TAP每组先做人口标准化，再用负温度指数将负优势集中到最差rollout；固定更大penalty可能被GRPO标准差抵消。Safety as a Budget拆分原始排序与映射控制信号。一个bandit能实测两种目标学出不同策略，但不包含危险识别、工具核实或语言能力；双方完整LLM安全训练仍高成本终态不复现。

对照来源：[tap](../../../post-training/2611.39004-tap/README.md) · [safety-budget-cgrpo](../../../post-training/2611.16628-safety-budget-cgrpo/README.md)

### 先分正负梯度质量，再问难题是否学得更多

GRPO的组内中心化/标准化与FADE的难度和符号双轴合同不同。成功率EMA决定梯度集中在哪个solve-rate区域，熵EMA决定失败权重，不能把当前batch成功率替代逐题均值。更高entropy target也可能导致rank-1更新集中；pass@1与长预算多样性需分别检验。本轮仅固定v2方法审查，没有把新SWE表当算法新首发或声称完成全部版本差分；64/256GPU及32GB300完整实验终态不复现。

对照来源：[fade](../../../post-training/2607.01490-fade/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 先固定状态分布与对照，再解释跨任务信用

GRPO按同题回答的组内均值和标准差构造相对优势；No Reset把优化单位放到固定prefill后的多场景续段，跨位置共享token加权baseline并把未来平均局部奖励加入当前场景。SWE仓库每题仍重置，GAIA2应用状态才完全传递，状态定义不能由方法名称代替。作者prefill-only对照恢复大部分准确率，因此总收益不等于下游信用的因果效果；β=.85对1区间重叠。当前完整25K H200 GPU-hour配置成本终态不复现，也不做公式核；既有GRPO候选动作诊断与本篇持久Agent能力没有可比的本地分数。

对照来源：[no-reset](../../../post-training/2611.41417-no-reset/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 前向代理、score中心化与信赖约束不可混写

Sampler Replay让前向跟随sampler记录、反向沿trainer图；logits-only在全词表q冻结时等价SC梯度而非loss数值。RSC还包含TIS加权、辅助估计与独立KL约束；状态重放和ATW既不替代KL，也不获得无偏保证。应分别审前向位置、Jacobian、估计器系数与信赖偏置。CPU负控证明这些局部数学性质，不证明量化RLVR返回或跨机器传输可行。

对照来源：[sampler-replay](../../../post-training/2611.41862-sampler-replay/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

### 解释更新压力不同于修正训练梯度

TSD把行为概率的一阶变化分成奖励类间差距乘梯度迁移与类内奖励变化；独立readout、Nro−1以及逐prompt乘积决定估计对象。RSC则修正behavior下learner score均值并用reverseKL约束漂移。一个是归因分解，另一个是训练估计器；奖励中心化既不替代score center，也不令W消失。本地只实现SGD数学核，不执行LLM训练或检验安全因果效应。

对照来源：[trait-selection-decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

### 去一基线在两种估计器里作用于不同的随机变量

经典 RLOO 把完整响应的 KL 整形奖励作为控制变量的输入，去一基线调整整个响应的 score。GARL 对先验采样的推理轨迹做基线校正，从其条件规范答案概率同时获得轨迹系数和可微的答案项。两轨迹的权重相同会让轨迹优势归零，但答案路径项可以保留。有限样本下对成功率的估计还会引入 q 依赖的偏差。降低方差、加快冷启动和发现真实任务的能力提升是三种需要分别验证的效果。

对照来源：[commitment-tuning](../../../post-training/2604.25907-commitment-tuning/README.md) · [rloo](../../../post-training/2402.14740-rloo/README.md)

### 用分半统计测量生成效率与用 token 归一训练损失

DAPO 用非零方差组更新策略，训练损失按保留 token 汇总。本文先在固定历史记录中独立分半，再在通过率相同的难度箱内将 B 半样本方差均值除以输出 token 均值。两者的 token 分母涵盖不同步骤。离线观察可提示题数预算与生成预算不一致，但训练结果还要单独验证。

对照来源：[self-training-efficiency](../../../post-training/2612.10086-self-training-efficiency/README.md) · [dapo](../../../post-training/2503.14476-dapo/README.md)

### CFA：内容无关锚点上的分布保持

CFA 是独立 retention 正则项；commitment tuning 改已训练任务的监督损失。 特征差为 0，MMD 为 0；移动有权重的概率会产生正损失。 将 [.8,.2] 对调，非零损失。

对照来源：[cfa-anchors](../../../post-training/2611.39202-cfa-anchors/README.md) · [commitment-tuning](../../../post-training/2604.25907-commitment-tuning/README.md)

### Selective RL Transfer：隔离与选取谱更新

前者从训练梯度和奖励分组解释更新；此法使用固定端点矩阵。 不迁移初始化位移，仅加 RL 来源选定的增量。 两路 β 相同，结果之差应为 αΓ。

对照来源：[selective-rl-transfer](../../../post-training/2610.08659-selective-rl-transfer/README.md) · [trait-selection-decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md)

### APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR in this batch

Verifier labels define a reference-supported accuracy projection. APEX uses the KL reward-policy coordinate and a prompt-level normalizer to estimate the density-ratio target. This update keeps the source result separate from the local diagnostic or cost decision.

对照来源：[apex-projection](../../../post-training/2612.28864-apex-projection/README.md) · [rcea](../../../post-training/2611.09448-rcea/README.md)

### Curse of Corpus: Do Models Reason Beyond Counting and Composition? in this batch

A_hazard restricts first-error comparisons to the same corpus, position and solution length so corpus and position shortcuts score 0.5. This update keeps the source result separate from the local diagnostic or cost decision.

对照来源：[curse-corpus](../../../post-training/2612.29403-curse-corpus/README.md) · [rcea](../../../post-training/2611.09448-rcea/README.md)

### 如果同组所有回答奖励相同，DGA 和只用该奖励的 GRPO 还有学习信号吗？

只有相同标量奖励时，GRPO 减去组均值后信号为零。DGA 的排序阶段也没有严格偏好对，但已学习的能量差仍能产生权重。验证器在平局时不裁掉这些差异，能量失准也会传入更新。

对照来源：[dga](../../../post-training/2612.45238-dga/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### GRPO 和 ESPOT 如何分别处理同一提示下的多种合理答案？

GRPO 将给定奖励相对组内均值归一化。ESPOT 在此之前用其余生成和人类参考构造奖励，因此同一答案的优势随同组样本变化。在单一向量表示上匹配分布并不保证写作质量。

对照来源：[espot](../../../post-training/2612.44975-espot/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### IcePop 和 KPop 会怎样处理比例相同、绝对概率不同的两处偏差？

固定比值窗口对两者给出相同决定。KPop 还看未采样事件的剩余概率，因而可能保留低概率位置而屏蔽高概率位置。二元判据无法约束剩余词表内部的重新分配。

对照来源：[kpop-combined](../../../post-training/2612.42394-kpop-combined/README.md) · [icepop](../../../post-training/2510.18855-icepop/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### 把文本映射到动作后方差下降，为什么不意味着RLiD在每个任务都胜过带推理token的策略？ {#cross-same-policy-marginalization-not-new-model-win}

??? note "展开答案与例子"

    **答案：** 该结论固定同一个文本策略和只依赖动作的优势，边缘化措辞后保持期望更新并删去措辞方差。真正LDM有不同参数化和训练路径，文本推理还提供额外计算；时序信用和菜单接口也未被恒等式解决。论文ARC的Qwen3.5-2B上token策略仍更高，必须保留这个反例。

    **教学例子：** 教学例：一个策略用两种句子表达open可被边缘化；把它换成另一个只看label的网络，已超出同策略恒等式的比较范围。

    对照来源：[rlid](../../../post-training/2611.02455-rlid/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 同题四条回答全错，把GRPO改成Dr. GRPO就能得到学习方向吗？ {#cross-all-failed-group}

??? note "展开答案与例子"

    **答案：** 若奖励仍完全相同，去掉组标准差也不会改变减均值后全零的事实。Dr. GRPO主要改变尺度偏置，DAPO则会过滤零方差组并继续采样。若预算内始终没有可区分结果，仍需另外解决探索或监督，不能靠重命名归一化获得新信息。

    **教学例子：** 教学例子：奖励全为0时，0减组均值仍为0；把分母从标准差改成常量不会令某条轨迹突然更好。

    对照来源：[grpo](../../../post-training/2402.03300-grpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md) · [dapo](../../../post-training/2503.14476-dapo/README.md)

### GSPO是否等于先逐token做PPO裁剪，再把结果求平均？ {#cross-sequence-ratio-not-token-average}

??? note "展开答案与例子"

    **答案：** 不等于。GSPO先平均log-ratio形成一个响应级ratio，再用它裁剪整条响应；逐token裁剪是先分别作非线性选择。平均与裁剪不能任意交换，某个异常词元在两种流程里的影响不同。序列级奖励也不在数学上强制唯一一种surrogate。

    **教学例子：** 教学例子：一枚token的ratio很高，其余接近一；逐token方案可只裁它，GSPO则依据聚合后的单一ratio决定整条响应的权重。

    对照来源：[grpo](../../../post-training/2402.03300-grpo/README.md) · [gspo](../../../post-training/2507.18071-gspo/README.md) · [dapo](../../../post-training/2503.14476-dapo/README.md)

### 某token的训推ratio非常小，TIS与IcePop会怎样处理，和策略变旧是一回事吗？ {#cross-tis-versus-icepop}

??? note "展开答案与例子"

    **答案：** TIS单侧上截断仍保留这个小权重，IcePop若低于下界会把本次策略梯度置零。它们审查的是训练引擎与rollout引擎的差异；当前权重相对旧采样权重的变化还需另算。不能把区间外mask称作普通PPO clip，也不能用它自动消除策略陈旧。

    **教学例子：** 教学例子：同一份权重因两套kernel给出不同概率，是训推问题；拿几步更新前的权重采样，则另有策略陈旧问题。

    对照来源：[tis](../../../post-training/web-2025-tis/README.md) · [icepop](../../../post-training/2510.18855-icepop/README.md) · [gspo](../../../post-training/2507.18071-gspo/README.md)

### TIS的单侧ratio截断能否直接替代Ex-Retrace？ {#cross-engine-ratio-versus-excursion}

??? note "展开答案与例子"

    **答案：** 不能。TIS校正training/rollout引擎概率失配；Ex-Retrace定义目标/行为策略之间多步价值target，并对先目标后行为的时长混合。必须先对齐分子、分母、条件变量和更新对象。

    **教学例子：** 教学例：两个引擎给同一token .2与.1时TIS比为2；Ex-Retrace里的比则比较给定状态下目标与行为动作概率，还需要gamma、lambda、beta和后续Q值。

    对照来源：[excursion-td](../../../post-training/2611.13275-excursion-td/README.md) · [tis](../../../post-training/web-2025-tis/README.md)

### GRPO已经周期更新old policy，为什么还不能说实现了APMD reference reset？ {#cross-cross-old-policy-versus-kl-anchor-reset}

??? note "展开答案与例子"

    **答案：** old policy在概率比分母中记录行为分布；KL reference是正则化锚点。两者可不同步，且APMD还要求近似解满足内层误差条件，不能因名字都叫旧模型就认为等价。

    **教学例子：** 教学例：每批采样前刷新old policy，但KL始终惩罚偏离最初base，仍是固定reference；APMD下一轮锚定最新pi_t。

    对照来源：[apmd-reference-reset](../../../post-training/2611.14467-apmd-reference-reset/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 只保留一半响应时，LGPO应除幸存数来补回学习信号吗？ {#cross-cross-nov15-lgpo-normalization}

??? note "展开答案与例子"

    **答案：** 固定本地保真口径不应。论文期望的全响应分母让门控样本贡献为零；除幸存数会增加有效步长。Dr.GRPO的去std也不能为这种分母改动提供等价性证明。

    **教学例子：** 教学例：4条响应仅2条保留且总贡献6，应取-6/4而非-6/2。

    对照来源：[lgpo](../../../post-training/2611.15404-lgpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md)

### 从GRPO改成Dr.GRPO式不除std，就保证安全预算是真实事件率了吗？ {#cross-cross-nov15-budget-std}

??? note "展开答案与例子"

    **答案：** 不能。它保留multiplier对梯度的尺度，但预算还读scorer概率均值；偏差未校准时，控制器可能在错误level稳定。还需独立标签、训练轨迹拟合、held-out评估和明确控制状态。

    **教学例子：** 教学例：reward尺度保留下来，但scorer始终低估有害率，lambda仍可能归零。

    对照来源：[safety-budget-cgrpo](../../../post-training/2611.16628-safety-budget-cgrpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md)

### 与GRPO组内标准化相比新增了什么？ {#cross-nov18-specal}

??? note "展开答案与例子"

    **答案：** GRPO使用组内reward均值/方差；SpeCal还依赖跨层token平均后的表示谱和LOO条件支持，并在batch/group两级RMS校准，不能只换一个reward标准差来冒充。

    **教学例子：** 教学例：整体乘某条表示7倍应被L2归一化抵消，但改变方向会改变谱和支持。

    对照来源：[specal](../../../post-training/2611.20691-specal/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 它与普通GRPO的reference KL有什么区别？ {#cross-nov18-regularized-score-centering}

??? note "展开答案与例子"

    **答案：** RSC专门惩罚learner相对产生本批数据的behavior分布的reverse KL，参考随sampler刷新；GRPO常以较固定pretrained reference约束。行为概率不能被另一个reference概率替换。

    **教学例子：** 教学例：同token有behavior=.2、reference=.1时，importance ratio分母必须仍为.2。

    对照来源：[regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 已有GRPO实现是否足以宣称ASH无hint行为迁移已接入？ {#cross-nov18-ash-hint-steering}

??? note "展开答案与例子"

    **答案：** GRPO消除critic但仍依赖同组相对reward；ASH在hint/plain双组上分别标准化，在GRPO之前另训activation steering并在最终步停model更新，防止返回stale向量。旧GRPO候选成功率不能当无hint生成能力。

    **教学例子：** 教学例：分别归一化hint/plain组后，还需先更新真实activation向量再更新model，并在最后一步停model更新。

    对照来源：[ash-hint-steering](../../../post-training/2611.23124-ash-hint-steering/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### LED能直接替代ORL的残差学习吗？ {#cross-nov19-led-edits}

??? note "展开答案与例子"

    **答案：** 不能。LED在离散token位置上重建插删监督，ORL传递模型残差分布并在线收集状态。共同关注exposure bias，不代表输入状态、训练目标和推理引擎相同。

    **教学例子：** 教学例：LCS输出Ins标签没有提供下一轮完整残差概率张量，也没有训练过扩散模型。

    对照来源：[led-edits](../../../post-training/2611.23750-led-edits/README.md) · [orl-diffusion](../../../post-training/2610.20687-orl-diffusion/README.md)

### DFRL是替代RLOO的另一种优化器吗？ {#cross-nov21-dfrl}

??? note "展开答案与例子"

    **答案：** 不是。DFRL指定决策regret目标和反馈，RLOO可作为其无偏score-gradient估计器。相同实例的hindsight最优成本在baseline中抵消，但任意优势标准化或KL shaping都会改变原文分析的目标/更新。

    **教学例子：** 教学例：成本2和5给优势3和负3；同时减去共同hindsight成本1，优势仍是3和负3，不需要多求一次真实参数下的最优解。

    对照来源：[dfrl](../../../post-training/2611.25597-dfrl/README.md) · [rloo](../../../post-training/2402.14740-rloo/README.md)

### RLOO消去共同常数是否也消去重分词漂移？ {#cross-nov23-retokenization-update}

??? note "展开答案与例子"

    **答案：** 不会。DFRL的hindsight成本作为同实例常数在优势中抵消；重分词改变乘在优势上的score-gradient。奖励轴的抵消与参数化轴的不变性是两回事。

    **教学例子：** 教学例：同一优势1分别乘两个不同方向的score向量，结果仍不同；给两者reward同时减10不会让向量重合。

    对照来源：[retokenization-update](../../../post-training/2611.27083-retokenization-update/README.md) · [dfrl](../../../post-training/2611.25597-dfrl/README.md)

### EPRO和RSC都做score centering，为何仍要区分固定behavior与transport分布？ {#cross-nov25-epro-centering}

??? note "展开答案与例子"

    **答案：** learner多次更新后，旧执行behavior不变，而transport分布借训练变化移动。两种中心对同一score的期望可不同；再加RSC的reverse-KL与EPRO的SSC并非等价约束。

    **教学例子：** 教学例：训练与执行旧锚点有偏差时，零learner变化必须恢复旧执行锚点；后续改变训练概率时移动中心，而不是只把reward减去组均值。

    对照来源：[epro](../../../post-training/2611.32810-epro/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

### TAP和Safety as a Budget都追求安全，为什么不能互换？ {#cross-cross-dec01-tap}

??? note "展开答案与例子"

    **答案：** TAP针对同一善意请求的随机结局，用低尾效用改变rollout优势；后者校准控制通道并用dual multiplier约束平均成本。风险偏好、预算和信号校准是三个不同选择。

    **教学例子：** 教学例：两策略平均伤害相同但最坏损失不同，TAP可区分；一个平均成本预算控制器未必区分。

    对照来源：[tap](../../../post-training/2611.39004-tap/README.md) · [safety-budget-cgrpo](../../../post-training/2611.16628-safety-budget-cgrpo/README.md)

### FADE只是在GRPO上乘一个时间衰减系数吗？ {#cross-cross-dec01-fade}

??? note "展开答案与例子"

    **答案：** 不是。它根据在线solve-rate和熵分别调难度指数与失败权重；论文确定性时间表消融会损失多样性。静态Power的幅度常数也不能无声明地加入动态算法。

    **教学例子：** 教学例：两run到相同步数，一条熵已低于目标另一条尚未，FADE的delta可以不同，固定时间表却相同。

    对照来源：[fade](../../../post-training/2607.01490-fade/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### 同样称critic-free，为什么不能把GRPO的逐题标准化直接搬进Seq-RL？ {#cross-cross-dec02-no-reset}

??? note "展开答案与例子"

    **答案：** Seq-RL在同prefill的多个续段和位置上按生成token数加权一个baseline，优势不除标准差，且奖励包含后续场景平均值。逐题标准化会改变中心和信用尺度；critic-free只说明没有独立critic，不说明两个更新相同。

    **教学例子：** 教学例：长场景9个token、奖励1和短场景1个token、奖励0，Seq-RL中心为0.9而非等权0.5；此计算不等于运行持久会话。

    对照来源：[no-reset](../../../post-training/2611.41417-no-reset/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### logits replay 等价 Score Centering，是否就等价完整 RSC？ {#cross-cross-dec02-sampler-replay}

??? note "展开答案与例子"

    **答案：** 只在全词表冻结q下梯度相同，损失值可不同。RSC另有TIS权重、独立辅助采样和reverse-KL正则；hidden/router replay与ATW也超出logit特例，不能把完整算法混为一谈。

    **教学例子：** 教学例：加入RSC的KL项后，即使采样token与logit重放梯度吻合，总梯度仍多一项正则。

    对照来源：[sampler-replay](../../../post-training/2611.41862-sampler-replay/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

### TSD和Regularized Score Centering都中心化，为什么不是同一个训练技巧？ {#cross-cross-dec04-trait-selection-decomposition}

??? note "展开答案与例子"

    **答案：** RSC修正behavior下learner score均值并带reverse-KL，是要执行的梯度估计器；TSD对已有update的行为变化作S/W归因。奖励中心化不能替代RSC的分布score中心，也不能消掉TSD的W。

    **教学例子：** 教学例：reward都加10不应改变TSD分解；但换behavior概率会改变RSC需要减去的weighted score期望。

    对照来源：[trait-selection-decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

### 经典 RLOO 和 GARL 都用去一基线，两者的梯度由什么构成？ {#cross-cross-dec07-commitment-tuning}

??? note "展开答案与例子"

    **答案：** 经典 RLOO 用完整响应的 KL 整形奖励差乘响应 score。GARL 用规范答案的条件概率构造推理轨迹优势，并保留固定轨迹后对答案 log-likelihood 求导的路径项。q=0 的 GARL 仍有后者。

    **教学例子：** 教学例：两条推理轨迹对同一规范答案的条件概率都为 0.2。GARL 的轨迹优势相消，但只要条件概率可随模型参数变化，答案路径项仍可非零。

    对照来源：[commitment-tuning](../../../post-training/2604.25907-commitment-tuning/README.md) · [rloo](../../../post-training/2402.14740-rloo/README.md)

### 这个分半统计核与 DAPO 的 Dynamic Sampling 分别作用在哪一步？ {#cross-cross-dec09-self-training-efficiency}

??? note "展开答案与例子"

    **答案：** DAPO 在在线训练里过滤已生成的零方差小组，让保留组进入策略更新。本地核只用固定记录估计不同难度箱的信号代理，不选择训练题或更新模型。

    **教学例子：** 教学例：B 半虽含对错两类，本地只累计该箱的方差和生成成本。DAPO 的保留组还要计算优势与策略损失。

    对照来源：[self-training-efficiency](../../../post-training/2612.10086-self-training-efficiency/README.md) · [dapo](../../../post-training/2503.14476-dapo/README.md)

### CFA 与 commitment tuning 的目标？ 如何用固定输入核对该差异？ {#cross-cross-closure-cfa-anchors}

??? note "展开答案与例子"

    **答案：** CFA 是独立 retention 正则项；commitment tuning 改已训练任务的监督损失。 特征差为 0，MMD 为 0；移动有权重的概率会产生正损失。

    **教学例子：** 两个项可单独计算，不能混作同一效应。 将 [.8,.2] 对调，非零损失。

    对照来源：[cfa-anchors](../../../post-training/2611.39202-cfa-anchors/README.md) · [commitment-tuning](../../../post-training/2604.25907-commitment-tuning/README.md)

### 与 Trait Selection Decomposition 的输入差异？ 如何用固定输入核对该差异？ {#cross-cross-closure-selective-rl-transfer}

??? note "展开答案与例子"

    **答案：** 前者从训练梯度和奖励分组解释更新；此法使用固定端点矩阵。 不迁移初始化位移，仅加 RL 来源选定的增量。

    **教学例子：** 无需 recipient 梯度训练。 两路 β 相同，结果之差应为 αΓ。

    对照来源：[selective-rl-transfer](../../../post-training/2610.08659-selective-rl-transfer/README.md) · [trait-selection-decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md)

### What should be checked before transferring apex-projection into a production or capability claim? {#cross-dec21-apex-projection}

??? note "展开答案与例子"

    **答案：** Check the paper protocol, local fidelity tier, data and model boundaries, and the independent validation required by the source.

    **教学例子：** A passing CPU control can verify a formula or state transition while leaving model quality and production impact unmeasured.

    对照来源：[apex-projection](../../../post-training/2612.28864-apex-projection/README.md) · [rcea](../../../post-training/2611.09448-rcea/README.md)

### What should be checked before transferring curse-corpus into a production or capability claim? {#cross-dec21-curse-corpus}

??? note "展开答案与例子"

    **答案：** Check the paper protocol, local fidelity tier, data and model boundaries, and the independent validation required by the source.

    **教学例子：** A passing CPU control can verify a formula or state transition while leaving model quality and production impact unmeasured.

    对照来源：[curse-corpus](../../../post-training/2612.29403-curse-corpus/README.md) · [rcea](../../../post-training/2611.09448-rcea/README.md)

### 如果同组所有回答奖励相同，DGA 和只用该奖励的 GRPO 还有学习信号吗？ {#cross-dec29-dga}

??? note "展开答案与例子"

    **答案：** 只有相同标量奖励时，GRPO 减去组均值后信号为零。DGA 的排序阶段也没有严格偏好对，但已学习的能量差仍能产生权重。验证器在平局时不裁掉这些差异，能量失准也会传入更新。

    **教学例子：** 两个同分回答的能量不同，优势可异号。

    对照来源：[dga](../../../post-training/2612.45238-dga/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### GRPO 和 ESPOT 如何分别处理同一提示下的多种合理答案？ {#cross-dec29-espot}

??? note "展开答案与例子"

    **答案：** GRPO 将给定奖励相对组内均值归一化。ESPOT 在此之前用其余生成和人类参考构造奖励，因此同一答案的优势随同组样本变化。在单一向量表示上匹配分布并不保证写作质量。

    **教学例子：** 用一条重复评论替换不同评论会降低同伴距离。

    对照来源：[espot](../../../post-training/2612.44975-espot/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

### IcePop 和 KPop 会怎样处理比例相同、绝对概率不同的两处偏差？ {#cross-dec29-kpop-combined}

??? note "展开答案与例子"

    **答案：** 固定比值窗口对两者给出相同决定。KPop 还看未采样事件的剩余概率，因而可能保留低概率位置而屏蔽高概率位置。二元判据无法约束剩余词表内部的重新分配。

    **教学例子：** 0.001 到 0.004 与 0.1 到 0.4 的差异不同。

    对照来源：[kpop-combined](../../../post-training/2612.42394-kpop-combined/README.md) · [icepop](../../../post-training/2510.18855-icepop/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-29** · 固定比值窗口对两者给出相同决定。KPop 还看未采样事件的剩余概率，因而可能保留低概率位置而屏蔽高概率位置。二元判据无法约束剩余词表内部的重新分配。

涉及：[kpop-combined](../../../post-training/2612.42394-kpop-combined/README.md)

**2026-12-29** · GRPO 将给定奖励相对组内均值归一化。ESPOT 在此之前用其余生成和人类参考构造奖励，因此同一答案的优势随同组样本变化。在单一向量表示上匹配分布并不保证写作质量。

涉及：[espot](../../../post-training/2612.44975-espot/README.md)

**2026-12-29** · 只有相同标量奖励时，GRPO 减去组均值后信号为零。DGA 的排序阶段也没有严格偏好对，但已学习的能量差仍能产生权重。验证器在平局时不裁掉这些差异，能量失准也会传入更新。

涉及：[dga](../../../post-training/2612.45238-dga/README.md)

**2026-12-21** · Added Curse of Corpus: Do Models Reason Beyond Counting and Composition? with its fixed source, mechanism/cost boundary and local review scope.

涉及：[curse-corpus](../../../post-training/2612.29403-curse-corpus/README.md)

**2026-12-21** · Added APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR with its fixed source, mechanism/cost boundary and local review scope.

涉及：[apex-projection](../../../post-training/2612.28864-apex-projection/README.md)

**2026-12-18** · Trait Selection Decomposition 从训练梯度解释行为变动；Selective RL Transfer 在端点权重上分开阶段位移与谱方向。

涉及：[selective-rl-transfer](../../../post-training/2610.08659-selective-rl-transfer/README.md) · [trait-selection-decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md)

**2026-12-18** · Commitment tuning 重塑低成功率推理样本的训练梯度；CFA 通过另一组固定锚点约束 RL 对未训练能力的漂移。

涉及：[cfa-anchors](../../../post-training/2611.39202-cfa-anchors/README.md) · [commitment-tuning](../../../post-training/2604.25907-commitment-tuning/README.md)

**2026-12-09** · 用 Google 的 8/8 分半分析补入生成 token 成本维度，与 DAPO 的训练损失 token 归一及动态筛组区分。

涉及：[self-training-efficiency](../../../post-training/2612.10086-self-training-efficiency/README.md) · [dapo](../../../post-training/2503.14476-dapo/README.md)

**2026-12-07** · 补入 Google 官方 12 月博客发现的历史论文，记录 GARL 的逐样本放大、去一基线与答案路径项，区分经典 RLOO。定值合成梯度上的 CPU 核验证数值行为，作者的多模型冷启动矩阵按成本结案。

涉及：[commitment-tuning](../../../post-training/2604.25907-commitment-tuning/README.md) · [rloo](../../../post-training/2402.14740-rloo/README.md)

**2026-12-04** · 解释更新压力不同于修正训练梯度；CPU局部机制或固定artifact重析不作模型能力证据。

涉及：[trait-selection-decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

**2026-12-02** · 前向代理、score中心化与信赖约束不可混写。CPU局部机制与review-only不作模型能力证据。

涉及：[sampler-replay](../../../post-training/2611.41862-sampler-replay/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

**2026-12-02** · 新增持久状态与多场景信用的区别，并以prefill-only控制限制因果归因。固定v1只读审查；完整训练成本过高，不复现（审查DONE），无小核、模型或能力测量。旧workshop精确日期与全文差分另记检索例外。

涉及：[no-reset](../../../post-training/2611.41417-no-reset/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

**2026-12-01** · GRPO以组内标准化给相对优势；FADE不等于固定时间衰减或固定安全penalty，两个在线信号各有作用。 本轮仅固定版本文献审查，无执行代码。完整实验高成本终态不复现（审查 DONE），不自动重试。

涉及：[fade](../../../post-training/2607.01490-fade/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

**2026-12-01** · Safety as a Budget校准平均约束控制通道并保留dual尺度，TAP没有预算控制器；风险偏好与约束校准不同。 本轮仅CPU L1数学与合成bandit，非模型能力。完整实验高成本终态不复现（审查 DONE），不自动重试。

涉及：[tap](../../../post-training/2611.39004-tap/README.md) · [safety-budget-cgrpo](../../../post-training/2611.16628-safety-budget-cgrpo/README.md)

**2026-11-25** · 实际重读RSC当前README并对照EPRO固定v1 Eq.2/8/10–12与附B，新增固定behavior中心和transport预测中心的区别，保留STE/预测误差假设、冻结乘数和tail粗粒化边界。两者本地组件不能构成同预算能力比较；EPRO完整四模型RL高成本不复现，审查DONE。

涉及：[epro](../../../post-training/2611.32810-epro/README.md) · [regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md)

**2026-11-23** · DFRL改变奖励来自何种下游决策成本，RLOO消去同一实例共有常数；本篇固定奖励和优势，检查编码怎样改变score-gradient。baseline消去共同regret常数并不使不同token路径的Jacobian相同；不能把reward不变误写成更新不变。 L1核心机制组件，diagnostic only；不是LLM能力或完整论文复现。纯CPU、无CUDA路径，不作为Evolve晋级证据。 完整实验成本过高不复现，审查DONE。

涉及：[retokenization-update](../../../post-training/2611.27083-retokenization-update/README.md) · [dfrl](../../../post-training/2611.25597-dfrl/README.md)

**2026-11-21** · 纯stdlib、CPU-only的实际成本RLOO优势、单批共享Bernoulli逆概率校正与lazy整批精确成本回调、显式warm-start边界、小规模枚举knapsack。诊断对三个可采样参数预测的真实可行决策计算观测成本，穷举两个独立categorical样本的score-gradient期望并与解析梯度比较；偏置cheap成本仅为明确的负控输入，不冒充训练好的估计器。没有LLM、token生成、参数JSON解析器、H&M处理、Adam训练或能力评测；非Evolve算子。 完整实验成本过高不复现；组件不构成能力晋级。

涉及：[dfrl](../../../post-training/2611.25597-dfrl/README.md) · [rloo](../../../post-training/2402.14740-rloo/README.md)

**2026-11-19** · 最长公共子序列的固定block edit标签、每gap单次Ins、末尾gap不造锚点、mask阈值fallback、visible-token edit阈值以及同时编辑后截断/补mask。没有扩散模型forward、多阶段SFT或循环重采样decoder。 完整实验高成本不复现；组件或资料不构成能力晋级。

涉及：[led-edits](../../../post-training/2611.23750-led-edits/README.md) · [orl-diffusion](../../../post-training/2610.20687-orl-diffusion/README.md)

**2026-11-18** · 只收录每步先训练steering再GRPO、hint/plain独立归一化advantage及最后一步不更新model的完整顺序；不把DPO公式当实现。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[ash-hint-steering](../../../post-training/2611.23124-ash-hint-steering/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

**2026-11-18** · 独立auxiliary actions的加权score center、detached TIS权重、独立KL cap的reverse-KL梯度估计；不是reward减均值。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[regularized-score-centering](../../../post-training/2611.21791-regularized-score-centering/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

**2026-11-18** · 归一化response表示的中心Gram谱、质量×effective-rank带通、LOO去噪SVD条件支持及双层RMS advantage校准。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[specal](../../../post-training/2611.20691-specal/README.md) · [grpo](../../../post-training/2402.03300-grpo/README.md)

**2026-11-15** · 加入Safety as a Budget，区分优势尺度保留与控制level校准；仅实现训练限定PAV、双通道reward和显式EMA dual，不把CPU算术包装成安全训练，完整矩阵成本过高不复现。

涉及：[safety-budget-cgrpo](../../../post-training/2611.16628-safety-budget-cgrpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md)

**2026-11-15** · 补入LGPO的当前似然门控，与Dr.GRPO的优势尺度分开；保留双符号门控、token求和和全响应分母。完整LLM训练因成本过高不复现，局部梯度不作能力或速度证据。

涉及：[lgpo](../../../post-training/2611.15404-lgpo/README.md) · [dr-grpo](../../../post-training/2503.20783-dr-grpo/README.md)

**2026-11-12** · 补审coverage/reference-reset理论，分清行为old policy、KL reference和student初始化；增加Kimi偏差与Rebel中心化恒等式。仅CPU精确有限核，纯理论大型实证不适用，不宣称普适GRPO收敛。

涉及：[apmd-reference-reset](../../../post-training/2611.14467-apmd-reference-reset/README.md)

**2026-11-11** · 加入 Google DeepMind 相关 Excursion TD，区分持续时长混合与逐动作混合，也区分目标/行为校正与 TIS 训推引擎校正；实现可负担的表格型核心，完整约12小时/run的控制实验不复现。

涉及：[excursion-td](../../../post-training/2611.13275-excursion-td/README.md)

**2026-11-09** · 加入 RCEA，把策略优化目标与熵诊断分开。全局熵变小不能证明正确策略模式变少，本地只验证轨迹链式分解与局部一阶近似。

涉及：[rcea](../../../post-training/2611.09448-rcea/README.md)

**2026-11-04** · 精读RLiD，增加文本概率事件与可执行动作事件这一比较轴，明确同策略方差边缘化不等于不同LDM优越性，并补充标签边际KL与逐行entropy的区别；仅L1组件，完整训练成本过高不复现。

涉及：[rlid](../../../post-training/2611.02455-rlid/README.md)

**2026-10-27** · 首版：比较GRPO/Dr. GRPO/DAPO的优势与归一化、GSPO序列ratio、TIS/IcePop训推校正；已阅54篇摘要，精读6篇。

覆盖 54 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 81 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards](../../../post-training/2611.09448-rcea/README.md)
- [RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](../../../post-training/2611.02455-rlid/README.md)
- [MOER: Mix-Policy Optimization under Expert Prefix Guidance with Selective Rollback](../../../post-training/2610.30873-moer/README.md)
- [CORD: Conflict-Aware Optimization for Joint RL and Distillation in Agents](../../../post-training/2610.29965-cord/README.md)
- [On-Policy Residual Learning for Diffusion Language Models](../../../post-training/2610.20687-orl-diffusion/README.md)
- [Gibbs-Gap Policy Optimization for Off-Policy RL with Verifiable Rewards](../../../post-training/2610.20814-ggpo/README.md)
- [Trajectory-Aware Policy Optimization: Closing the State Distribution Gap in Long-Horizon LLM RL](../../../reproductions/2610.13020-tapo-trajectory/README.md)
- [Generalized Proximal Policy Optimization: Unifying LLM RL Algorithms from the Perspective of Divergence](../../../reproductions/2610.13015-gppo-framework/README.md)
- [When KL Regularization Misfires in Group Policy Optimization](../../../post-training/2610.12161-zcpo/README.md)
- [Sharpening Tax in Post-Training](../../../post-training/2610.01509-sharpening-tax/README.md)
- [RLCPR: Rethinking Probability-Based Reinforcement Learning From Posterior Concentration](../../../post-training/2610.01458-rlcpr/README.md)
- [Range-GRPO: Policy Optimization via Pairwise Relations among Reward Intervals](../../../post-training/2610.01548-range-grpo/README.md)
- [Asynchronous LLM Post-Training: Group-Mass Capping and Convergence Analysis](../../../post-training/2610.01896-gmc-grpo/README.md)
- [Unlocking the Critic: Reward-Free Policy Optimization for LLM Post-Training](../../../post-training/2609.37119-rfpo/README.md)
- [Learning Beyond What You Sample: Off-Policy-Aware Cross-Model Trajectory Exchange for RLVR](../../../post-training/2609.37868-graft/README.md)
- [Turn-level Multiscale Density Ratio Estimation for LLM Agents](../../../post-training/2609.16760-tlm-dre/README.md)
- [MaD-RL: Matching Distributions for Calibrating LLMs with Reinforcement Learning](../../../post-training/2609.31644-mad-rl/README.md)
- [Beyond Confidence: Stability-Aware Test-Time Adaptation for LLM Reasoning](../../../post-training/2609.11393-tasco/README.md)
- [Entropy-Regularized Rank-Masked Policy Optimization for Test-Time Reinforcement Learning in Code Generation](../../../post-training/2609.09135-probe-erpo/README.md)
- [TTPO: Test-Time Policy Optimization](../../../post-training/2608.27448-ttpo/README.md)
- [Consolidating RLVR Capabilities Across Domains: A Deep Dive into Fusion Paradigms](../../../post-training/2608.27409-rlvr-fusion/README.md)
- [From Memorization to Absorption: Mixed-Policy RL for Continual Knowledge Injection](../../../post-training/2608.25243-grin/README.md)
- [Beyond the Stability-Exploration Dilemma: Environmental Regularization for LLM Policy Optimization](../../../post-training/2608.23311-erpo/README.md)
- [GCPO: Diagnosing and Constraining Subspace Geometry in Rollout RL for LLMs](../../../post-training/2608.11674-gcpo/README.md)
- [Beyond On-Policy Exploration: Integrating External Policy Rollouts for Reinforcement Learning in Diffusion Language Models](../../../post-training/2608.01717-erils/README.md)
- [ReCo](../../../post-training/2607.26862-reco/README.md)
- [Reinforcement Learning for Code Optimization](../../../post-training/2607.25970-code-optimization-rl/README.md)
- [Off-Context GRPO: Learning to Reason on Hard Problems using Privileged Information](../../../reproductions/2607.19313-off-context-grpo/README.md)
- [ISO: An RLVR-Native Optimization Stack](../../../post-training/2607.19331-iso-rlvr/README.md)
- [RIPO](../../../post-training/2607.10169-ripo/README.md)
- [Turning Off-Policy Tokens On-Policy: A Plug-in Approach for Improving LLM Alignment](../../../reproductions/2607.04728-sis/README.md)
- [STARE](../../../post-training/2606.19236-stare/README.md)
- [KPop](../../../post-training/2606.15079-kpop/README.md)
- [GPRL](../../../post-training/2605.18721-gprl/README.md)
- [ConSPO](../../../post-training/2605.12969-conspo/README.md)
- [Missing Old Logits](../../../post-training/2605.12070-missing-old-logits/README.md)
- [LUSPO](../../../post-training/2602.05261-luspo/README.md)
- [Balancing Classification and Calibration Performance in Decision-Making LLMs via Calibration Aware Reinforcement Learning](../../../post-training/2601.13284-calibration-aware-rl/README.md)
- [Online IcePop](../../../post-training/web-2025-online-icepop/README.md)
- [Stabilizing RL with LLMs](../../../post-training/2512.01374-minirl/README.md)
- [IcePop](../../../post-training/2510.18855-icepop/README.md)
- [GPPO](../../../post-training/2508.07629-gppo/README.md)
- [TIS](../../../post-training/web-2025-tis/README.md)
- [GSPO](../../../post-training/2507.18071-gspo/README.md)
- [Beyond Binary Rewards: Training LMs to Reason About Their Uncertainty](../../../post-training/2507.16806-rlcr/README.md)
- [CISPO / MiniMax-M1](../../../post-training/2506.13585-cispo/README.md)
- [TTRL](../../../post-training/2504.16084-ttrl/README.md)
- [LUFFY](../../../post-training/2504.14945-luffy/README.md)
- [VAPO](../../../post-training/2504.05118-vapo/README.md)
- [Dr. GRPO](../../../post-training/2503.20783-dr-grpo/README.md)
- [DAPO](../../../post-training/2503.14476-dapo/README.md)
- [REINFORCE++](../../../post-training/2501.03262-reinforce-plus/README.md)
- [RLOO](../../../post-training/2402.14740-rloo/README.md)
- [DeepSeekMath / GRPO](../../../post-training/2402.03300-grpo/README.md)
- [ReMax](../../../post-training/2310.10505-remax/README.md)
- [InstructGPT / PPO-RLHF](../../../post-training/2203.02155-ppo-rlhf/README.md)
- [Off-policy Learning with Excursion Policies](../../../post-training/2611.13275-excursion-td/README.md)
- [A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](../../../post-training/2611.14467-apmd-reference-reset/README.md)
- [Is the Importance Ratio Necessary for Stable Reinforcement Learning in LLMs?](../../../post-training/2611.15404-lgpo/README.md)
- [Safety as a Budget: Calibrating the Control Channel of Constrained GRPO for Vision-Language Models](../../../post-training/2611.16628-safety-budget-cgrpo/README.md)
- [SpeCal: Spectral Calibration for Unsupervised RLVR](../../../post-training/2611.20691-specal/README.md)
- [Regularized Score Centering](../../../post-training/2611.21791-regularized-score-centering/README.md)
- [Get Hint-Augmented GRPO Done Right Through Activation Steering](../../../post-training/2611.23124-ash-hint-steering/README.md)
- [Beyond Replacement: Levenshtein Editing for Diffusion Language Models](../../../post-training/2611.23750-led-edits/README.md)
- [Decision-Focused Reinforcement Learning for LLM Post-Training](../../../post-training/2611.25597-dfrl/README.md)
- [How Far Does Lossless Re-tokenization Move an RLVR Update?](../../../post-training/2611.27083-retokenization-update/README.md)
- [EPRO: Robust Policy Optimization Through an Imperfect Execution-Policy Predictor](../../../post-training/2611.32810-epro/README.md)
- [TAP: Learning to Execute Real-World Tasks Safely through Tail-Aware Post-training](../../../post-training/2611.39004-tap/README.md)
- [Don&#x27;t Let Gains FADE: Breaking Down Policy Gradient Weights in RL](../../../post-training/2607.01490-fade/README.md)
- [No Reset: Evaluating and Training Persistent Agents on Task Sequences](../../../post-training/2611.41417-no-reset/README.md)
- [Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards](../../../post-training/2611.41862-sampler-replay/README.md)
- [Toward a Science of RL Dynamics: Introducing Trait Selection Decomposition](../../../post-training/2612.04323-trait-selection-decomposition/README.md)
- [How Fast Should a Model Commit to Supervision? Training Reasoning Models on the JQ Loss Continuum](../../../post-training/2604.25907-commitment-tuning/README.md)
- [Sample-Efficient Self-Training and Self-Play for Large Language Models](../../../post-training/2612.10086-self-training-efficiency/README.md)
- [CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors](../../../post-training/2611.39202-cfa-anchors/README.md)
- [Selective Transfer of RL Updates for Visual Reasoning](../../../post-training/2610.08659-selective-rl-transfer/README.md)
- [APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR](../../../post-training/2612.28864-apex-projection/README.md)
- [Curse of Corpus: Do Models Reason Beyond Counting and Composition?](../../../post-training/2612.29403-curse-corpus/README.md)
- [Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment](../../../post-training/2612.45238-dga/README.md)
- [Aligning LLMs with Human Response Distributions via Energy Score Post-Training](../../../post-training/2612.44975-espot/README.md)
- [Bounding Token Divergence to Unlock Stable Reinforcement Learning for Large Language Models](../../../post-training/2612.42394-kpop-combined/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/post-training/policy-optimization.md) · [返回全部精读卡片](../index.md)
