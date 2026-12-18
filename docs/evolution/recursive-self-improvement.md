# 递归自我改进（RSI）

RSI 在本站是**跨领域研究专题**，不是第七套论文代码目录：它研究一个系统能否把上一轮的失败与验证结果，用来改进下一轮的模型、Agent harness、训练数据或研究策略。原论文和 adapter 仍分别归入[基础模型](../foundation-models/README.md)、[LLM 后训练](../post-training/README.md)或[Agent](../agent-research/README.md)；此页串起它们如何形成可审计的多轮闭环。

## 什么才算 RSI

```mermaid
flowchart LR
  A[版本 k：模型 / harness / 研究策略] --> B[执行并记录失败]
  B --> C[提出可追溯的改进]
  C --> D[独立 validation 与成本检查]
  D -->|接受| E[版本 k+1 继承改进]
  D -->|拒绝| A
  E --> B
  E --> F[最后一次隔离 test / OOD 审计]
```

判定关键不是“模型自己写了一段反思”，而是：**改动对象持久化**、下一轮**继承**该改动、用固定预算的外部反馈**验收**，并保留被拒绝的提案和失败轨迹。单题内的自我修正是有用组件，但单独不构成研究层面的递归自改进；论文搜到后未经实现就执行生成代码也不是本仓库的 RSI 路径。

| 改进对象 | 当前可用的本地入口 | 不能据此宣称的能力 |
|---|---|---|
| 模型结构、参数和训练配方 | [定向 Evolve](../model-evolution.md)、[可执行算子约束](../evolution-operators.md) | 自动实现任意实时检索论文 |
| LLM 权重与后训练数据 | [后训练 Evolve](../auto-research.md)、[Recursive OPSD 机制诊断](../reproductions/2609.30652-recursive-opsd/README.md) | 原论文规模的递归学习收益或模型自发改写训练算法 |
| Agent harness、记忆与工具策略 | [Agent Evolve](../agent-research/capability-benchmark.md)、[长周期研究控制器](research-portfolio.md) | 已在未知真实任务上稳定自我提升 |
| 研究流程本身 | [实验提案与负结果记忆](../research-platform-p1.md) | 无人工监督地修改执行器、评测器或安全边界 |

## 论文与评测线索

以下按“已实现的局部机制”和“待复核候选”区分，不把外部论文直接标为本地复现。

### 2026-12-18：任务版本、符号证明进度与提示停滞

[ArtRL](../agent-research/2612.21970-artrl-online/README.md) 在 RL 期间针对全过/全败组提出任务改写，用独立 verifier 的参考解通过、空工作区失败两项检查验收，并用版本信号避免过期改写；本地执行二元组触发与验收合同。真实策略权重训练和环境改写按成本结案。

[ProofEvolve](../agent-research/2608.26334-proofevolve/README.md) 在 Lean 核验接纳的 AND-OR 结构上计算局部闭合度，跨目标复用 kernel 已检查的 schema。闭合度的 CPU 递推能核对前沿增益；跨题证明提升仍须真实 Lean 验证与隔离目标对照。

[Google AIRA](../recommendation-components/2612.19625-aira-retail-ads/README.md) 在离线提示优化中以盲评胜率验收，连续三轮无提升触发结构级重写。局部代码仅执行评分状态的熔断和已公开计分臂，完整 MAD 与线上私有选择公式保留披露边界。本批三者均为 L1 机制证据，Evolve 晋级状态为 false。[批次审计](../research-audits/dec18-latest/README.md)

### 2026-12-11：环境适应与后继版本验证

[上下文持续学习](../agent-research/2612.16519-in-context-continual-learning/README.md)用有无变点提示、上下文保留以及贝叶斯参考的轨迹对照，分析模型面对分布变化时的伪遗憾。局部指标可以定位旧上下文带来的损失，也可出现带符号的反向差异。要把现象解释为递归改进，需要记录下一版本继承了什么持久改动，并用独立任务验证其贡献。[本轮证据](../research-audits/dec11-latest/README.md)

### 2026-12-09：区分训练监督与持续改进

[OSCP](../agent-research/2612.13675-oscp/README.md)从成功轨迹构造有顺序的未来状态变化，作为策略训练的辅助监督。[Google 自训练样本效率](../post-training/2612.10086-self-training-efficiency/README.md)用独立分半估计每千生成 token 的奖励方差。前者的本地执行限于给定变更与掩码损失，后者限于给定采样结果的统计。判断后继系统是否持续改善还需要真实训练、后继版本继承与独立评测。[本轮证据](../research-audits/dec09-latest/README.md)

### 2026-12-08：陪审规则与自动改进的验收

[AI Agents Can Self-Govern](../agent-research/2612.07908-peer-governance/README.md)为不同提案配置固定席位、票数阈值与期限。论文在模拟社会中检验这种治理机制，本地组件只计算离线票据是否达标。研究系统如果用类似规则验收改动，仍需要单独记录证据、改动继承和后续验证。[本轮证据](../research-audits/dec08-latest/README.md)

### 2026-12-07：单任务计分与跨阶段交接

[Mini-Frontier-Lab](../agent-research/mini-frontier-lab/README.md)用隔离评分器比较固定预算下的研究提交。单任务的前沿分数按任务与硬件校准，五阶段实验另外评估 checkpoint 和笔记能否支持下一阶段。本地只汇总已批阅的合成分数，未执行 Agent 或跨阶段训练。[本轮证据](../research-audits/dec07-latest/README.md)

### 2026-12-04：改进规则、改进运行时与认证能力要分开

[REAL](../recommendation-components/2612.03806-real-labeling/README.md)用人工错误驱动行业相关性 rubric 的多轮修订；本地只实现混淆格与外部 validation patch 选择簿记，没有生成规则或训练标签模型。[X-Harness](../agent-research/2611.34778-x-harness/README.md)优化机器人 Agent 的运行时与资源使用；新释码不等于新首发，完整大规模 VLM/机器人实验高成本不复现，本地仅收录资料。

[RankCert](../agent-research/2612.04061-rankcert/README.md)则是验收侧的统计组件：用假阳性审计、污染预算和部分序区分可认证结论与弃权。本地固定可预测下注和 Hoeffding 核不自动验证 A1/A3/A4，也不复现原文全部区间方法。三者分别涉及规则版本、运行时和认证，不可用同一个局部分数代表完整递归改进；本批没有可执行 Evolve 晋级或未知任务上的持续能力声明。完整高成本实验均终态不复现，详情见[本轮交付](../research-audits/dec04-latest/README.md)。

### 2026-12-02：共用评测成本，不共用未经验证的结论

[BranchCert](../agent-research/2611.41181-branchcert/README.md)在每轮比较多个程序与父代时，缓存已付费单元、共享无放回随机前缀，以整数总差假设上的双向 mixture confidence sequence 进行接纳与排除。预测和范围须在本轮随机读取前冻结；缓存复用不意味着可根据已看的结果重写统计假设。本地只有显式二元单元回调与证书核，没有程序提案器、LLM评估或可执行Evolve晋级。

[No Reset](../post-training/2611.41417-no-reset/README.md)提供另一个边界：跨任务保留会话/状态，不等于系统继承了可验证的研究改进。其完整30B多场景Seq-RL训练成本过高、不复现；只做原文与成本审查，也不能用一个可算奖励公式来代替持久Agent能力。[本批交付](../research-audits/dec02-latest/README.md)区分CPU机制、证据接口和仅资料收录。

### 2026-12-01：接纳、统计假设与证明审计各有边界

[TAME](../agent-research/2611.40416-tame/README.md)用平均margin和逐类start/record锚点控制每轮接纳；本地只计算外部分数的门槛与统计界，不认证iid或保密条件。[HybridCertified](../post-training/2611.41071-hybrid-certified/README.md)在预分配child和iid二元parent选择条件下复用面板，以精确McNemar和保终点停时减少读取。固定作者outcome的CPU统计重放不是新模型学习，也不把有限sample的结果自动移植到相关任务簇。

[IDS](../agent-research/2605.23109-ids/README.md)共同演化代码与证明，partial state的type-check不是最终闭合、非空洞证明；完整Rocq/LLM/集群矩阵高成本不复现。既有[FUSE](../agent-research/2609.17496-fuse-evaluator/README.md)已补作者公开源码事实，不因此冒称本地运行过新模型或完整环境。本批没有可执行Evolve晋级或持续自我改进能力声明，详见[12月1日交付与来源边界](../research-audits/dec01-latest/README.md)。

### 2026-11-30：更新记忆后，派生状态也需要验收

[Memory Descendant](../agent-research/2611.35443-memory-descendant/README.md)区分记忆条目和依赖它的派生结论：修改父状态后，仅改缓存文字并不能保证下游仍有效。本地只对显式Boolean DAG执行证书充分性、值一致性和拓扑修复，不从LLM文本推断真实因果关系，也没有接入统一Evolve。它是多轮闭环的状态完整性组件，不是持续自我改进能力证据。

[SWE-sweep](../agent-research/2611.35250-swe-sweep/README.md)的自主找错/修错可以作为外部验收参照，但发现一个补丁不等于跨任务继承了研究能力；完整强模型与仓库容器矩阵高成本不复现，仅补正式身份和双语资料。本轮没有模型调用或Agent能力晋级。

### 2026-11-29：改提示的数据选择与可靠性验收是两件事

[APEX](../agent-research/2606.11459-apex-prompt/README.md)根据开发集谱系的有效历史区分Easy/Hard/Mixed，优先使用可区分候选的样本安排变异与选择预算。本地只执行样本ID、数值反馈与缓存计划，不生成提示或调用模型；未知稀疏分母由调用方显式提供，不读测试集填空，也没有接入统一Evolve。论文6月首发，本次是历史方法补录。

[HFE](../foundation-models/hfe/README.md)提醒下一轮的验收不能只看“多次里答对一次”：四个变体各四次全对，和十六次里任意一次成功是不同事件。其本地counts统计核没有测量模型；不能把换题、少测或数学分数变化说成系统自我提升。11月24日官方报告的完整多配置评测与APEX完整优化矩阵均高成本不复现（审查DONE）。

[Verified Quantum Wiki](../agent-research/2611.09822-verified-quantum-wiki/README.md)的作者Lean库、规格和发现解现已可读，已纠正早期未发布的当前状态；这不等于本地验证过证明。作者报告的大内存Comparator与多团队长搜索仍高成本不复现，本地只保留外部可信核验结果后的合并规则，不自动重开。

### 2026-11-28：目标进化不等于固定目标下的程序进化

[Habitats](../agent-research/2611.31160-habitats/README.md)固定环境动力学，进化奖励程序及其训练策略，用全策略×全奖励的交叉适应度辨别行为多样性；这与 AlphaEvolve 在人给定评价目标下搜索程序不同。只有目标文本变了、没有策略训练与外部执行，不能称为发现新行为。

本地仅实现论文定义的 CPU 交叉适应度、niche 生存选择与 SQ/BD/GC 数学核，明确记录其与作者源码的归一化差异；没有 Planner/Mutator、策略训练或可执行 Evolve 闭环。多环境、多臂、多种子的完整实验成本过高，不复现（审查 DONE）。本篇于11月23日首发，本次由作者新增引用完成历史身份补录，不是今日新发。

### 2026-11-23：经验选取与递归共进化评测

[From Acting to Learning](../agent-research/2611.27159-acting-to-learning/README.md)研究哪些历史经验值得用于下一轮学习。本地只执行显式外部梯度的优化器感知评分、选择去重和global/quota调度；没有生成轨迹、训练学生或让Agent自主改变研究策略。经验筛选是闭环中的数据侧组件，不等于已实现持续自我改进。

[CoEvoBench](../agent-research/2611.27116-coevobench/README.md)把研究Agent和它修改的目标系统分开评测，不能把上游toy researcher生命周期fixture当作真实RSI。完整多域、多研究者、每run四卡与24小时配置成本过高，不复现（审查 DONE）；本地仅双语资料、原图与评测边界，没有可执行Evolve算子或伪造能力指标。

### 2026-11-21：改变研究观察，不更换验收目标

[Sage-Evolve-Preview / AdaObs](../agent-research/2611.26132-sage-evolve/README.md)将固定anchor与当前active observation分开：停滞后按诊断细化、同任务难度层、相关任务的顺序改变观察，仍守住固定anchor的回退上限。失败记忆针对具体gap与配置，不是一种方法失败就永久封禁整个层级；切换观察后重置EMA历史，不能把不同量尺的分数直接相减。

本地只有显式validation分数、边际收益与首个可行提案的CPU控制核；没有LLM研究员、数据生成、SFT或统一Evolve执行链。35B、64张H200的完整训练成本过高，不复现（审查DONE）。此专题收录不等于已实现持续自我提升。

### 2026-11-13：自主研究与算法发现的历史补漏

这些论文首发于 2025–2026 年，不是本次新增公告；[本轮交付与来源边界](../research-audits/nov13-history-repair/README.md)将局部组件和完整系统分开：

- [ScientistTwo](../agent-research/2609.19644-scientist-two/README.md)以成功和失败实验历史继续生成想法，并严格比较后继版本；[MLE-STAR](../agent-research/2506.15692-mle-star/README.md)用真实消融定位代码块做两层细化。前者本地只有有界 CPU 控制，后者仅资料和成本审查；均未实现科研能力或统一 Evolve 集成。
- [ERA](../agent-research/2509.06503-era-flat-puct/README.md)与[AlphaEvolve](../agent-research/2506.13131-alphaevolve/README.md)针对已执行程序的任务分数搜索。ERA 本地只做平铺 PUCT 算术；AlphaEvolve 未发布原运行系统，本轮不以自创进化档案冒充复现。二者完整科研／生产矩阵高成本不复现（审查 DONE）。
- [DS-STAR](../agent-research/2509.21825-ds-star/README.md)的追加／回溯是**任务内规划修正**，不自动等于跨任务可继承 RSI。本地只验证外部语义判据驱动的控制流，完整商业 Agent 未运行，不虚构高成本训练。
- [EnvHarness](../agent-research/2608.19880-envharness/README.md)让环境脚手架随策略弱点变化，是学习闭环的环境侧组件；本地包装器不含 EnvRigger 或策略学习，不能把可组合 reset/step 写成已自进化。

### 先前更新：2026-11-05

以下三篇均于 2026-11-04 公告，各自 v1 日期仍以论文详情为准。Meta² 是任务内编辑与跨任务指导的边界对照，Continual AutoResearch 是持续经验的评测协议；纳入专题不意味着三者都已实现完整 RSI。

- [Meta²](../agent-research/2611.05139-meta-square/README.md)：冻结离线 Meta-Skill，在同一环境与轨迹的 checkpoint 上作有界 KEEP/EVOLVE，具体编辑只在当前任务生效，跨任务保留演化指导而非最终 harness。本地仅实现 CPU 状态生命周期与反馈隔离合同，没有 LLM 演化器或 Meta-Skill 学习；完整多模型/API 实验高成本不复现（审查 DONE）。Meta² 不是 Meta 公司论文。
- [Continual AutoResearch](../agent-research/2611.05108-continual-autoresearch/README.md)：配对持续、重置会话和工作区，分别衡量首解、预算内 best-so-far 曲线与实际最终选择，避免把更快找到好候选写成最终效果提升。本地仅实现关闭运行后的 CPU 离线评分与配对协议，不执行自主研究，也不向被评 Agent 提供隐藏评分；完整多任务、多模型研究矩阵高成本不复现（审查 DONE）。
- [RSI-Dojo](../agent-research/2611.03698-rsi-dojo/README.md)：筛选可执行训练环境与过程、结果均合格的轨迹，微调自动后训练 Agent，把研究过程内化进模型权重。9B/35B-A3B 模型及每任务 5 至 10 小时的完整矩阵高成本不复现（审查 DONE）；本地仅资料收录，无运行时、训练结果或能力指标，不用环境注册或阈值过滤器冒充已完成训练。

- [DiscernMem](../agent-research/2610.36652-discernmem/README.md)：配对重放区分范围与内容问题，修复同时守住父记忆和无记忆基线，新版本重置旧效果证据；本地仅CPU测量/版本合同，不运行LLM修复或真实记忆环境。
- [RuHarness](../agent-research/2610.36826-ruharness/README.md)：让rubric与harness协同进化，以六格联合后验的保守utility分位选准则，再通过独立validation决定更新；本地只实现统计frontier与门槛，没有完整自进化Agent。
- [Google Sleep](../foundation-models/2606.03979-sleep-lti/README.md)：离线巩固将快记忆迁移到扩展慢模块；本地只实现LTI奖励，不生成梦境、不训练LoRA，也不把奖励核说成已实现递归学习。

- [ImageRSI](../agent-research/2610.32120-image-rsi/README.md)：以真实图像生成、独立验证/修复和配对接纳扩展经验，再训练judge；本轮仅资料，完整生成/API/训练闭环成本过高，不复现（审查DONE），不以分数算术冒充judge。
- [RSI-Opt](../agent-research/2610.32026-rsi-opt/README.md)：代码Agent修改优化器并通过真实多任务训练继承改进；仅资料收录，高成本搜索不复现，明确保留原文披露的held-out lineage与archive传播疑点。
- [HarnessMM](../agent-research/2610.32813-harnessmm/README.md)：通过可审计的事件依赖图和callback边界证书减少重复调用；仅资料收录，完整原生harness矩阵不复现，不生成假的物理调用receipt。
- [OPST](../post-training/2610.32770-opst/README.md)：模型自生成、验证与EMA教师构成多轮自训练。本地仅实现无歧义的门控/外部散度归约/EMA，原PDF散度权重矛盾未被静默修复；不宣称已实现完整自我改进或接入Evolve。

- [Harness²](../agent-research/2610.14224-harness2/README.md)：固定模型、每个新任务重置到共同初始 Harness，在任务内执行 Propose–Probe–Compose，再持久保留有执行对照支撑的改进经验。本地已实现并行/顺序控制器、匿名既有产物选择与同域经验库，实跑 96 次 Python 探针；编辑器和选择器仍是确定性机制替身，不是模型支持的开放世界 RSI，也未接入 Evolve。完整模型/API 基准成本过高，不复现（审查 DONE）。
- [Harmony Harness](../agent-research/2610.15150-harmony-harness/README.md)：用多目标分解保留功能与安全的不同权衡，并按通用/环境范围演化工具、技能和逻辑。本轮仅资料收录；完整多配置、反复容器构建与漏洞执行的模型实验成本过高，不复现，不是本地可执行 Evolve 算子。
- [SEER](../agent-research/2610.04109-seer-forecasting/README.md)：对时间序列预测维护检索、筛选和因果经验，在训练回测中等待反馈成熟后更新，测试冻结记忆。本轮仅资料收录；闭源多模型、网络检索和回测完整实验不复现，不将时间隔离协议当作预测能力验证。
- [RSIFlow](../agent-research/2610.21791-rsiflow/README.md)：可执行冻结父代、M/H/A回调干预、配对接纳和失败经验保留。当前验证固定 meta-program 的数值 fixture，不是自主训练大模型或统一 Evolve 集成。
- [Terminal-RSI](../agent-research/2610.22192-terminal-rsi/README.md)：已实现跳过 observation 的 TB-GAE、分块续传及 FDR/SPR奖励组件；完整27B训练不复现，也不把主表收益归因于未确认进入该checkpoint的 TB-GAE。
- [Athanor](../agent-research/2610.21055-athanor/README.md)：自主后训练研究系统的资料收录；原文32卡、104小时研究 campaign成本过高，**完整实验不复现（审查 DONE）**，不是已接入本地的研究执行器。
- [Self-Refine](../agent-research/2303.17651-self-refine/README.md) 与 [Reflexion](../agent-research/2303.11366-reflexion/README.md)：单任务修正与跨 episode 语言记忆，是反馈循环的组件；是否改善后继版本要看隔离评测。
- [Recursive Self-Improvement via On-Policy Distillation](../reproductions/2609.30652-recursive-opsd/README.md)：动态教师与学生共用更新后的权重，本地已有小预算 Qwen 诊断；三种子对照未测出收益，尚未完成原论文训练与评测协议。
- [Video-RSI](../agent-research/2609.37950-video-rsi/README.md)：用主动视频调查诊断失败，再按准确率—视觉成本 Pareto 门槛接纳可继承 harness 修订；本地已实现接纳协议，完整视频环境仍未复现。
- [FrugalEvo](../agent-research/2610.03675-frugalevo/README.md)：强模型提出策略、弱模型编程，按固定成本与外部几何检查保留更好的程序；已有独立真实 checkpoint 运行路径，未接入统一 Evolve，也没有跨请求前缀 KV 缓存。
- [Sentry](../agent-research/2610.02994-sentry/README.md)：失败时检索经验，只在结果盲的恢复验证后写入记忆；本地使用真实 Qwen 与只读文档工具，测试冻结 playbook。恢复判断不等于最终答对，不宣称原文浏览器/软件工程结果。
- [RRSI](https://arxiv.org/abs/2609.24972)：针对 Agent harness 的提案和选择加正则，强调分布外能力与 token 成本；**待审候选，尚无本地 adapter**。
- [RSIBench-Data](https://arxiv.org/abs/2607.25886)：固定后训练栈，测 Agent 能否根据训练反馈改进数据策略；**待审评测候选，尚未接入本地统一评测**。
- [RSIPO](../reproductions/2610.15772-rsipo/README.md)：技能与策略共同进化，用分离的重放对照估计技能收益，并结合可靠性加权的 OPD/RL。**已完成论文解读与成本审查；成本过高，暂不复现／待验收**，不是可执行 evolve 算子。
- [LoOPSD](../reproductions/2610.18162-loopsd/README.md)：在当前模型中搜索循环层路径形成自教师，再交替在线蒸馏和重新搜索。**已收录，完整多轮训练延期**；不是已经验证的递归能力提升。
- [MemCon](../agent-research/2607.13591-memcon/README.md)：已实现低成本记忆控制器和持久化学习状态，但仅是 RSI 的可继承组件，不将局部 UCB 反馈循环直接称为通用自我进化。

## 验收协议

一次 RSI 实验至少记录初始版本、每轮改动及其来源、训练和推理预算、validation 决策、失败候选、最终隔离 test、分布外/回归集和成本。保留 **best-so-far** 与最后一轮两条曲线：末轮变差不能被中间峰值掩盖，反之亦然。比较不同方法时锁定数据修订、模型起点、种子及工具预算；不能让被评测 Agent 读取标准答案或验证集反馈之外的 test 信息。

新论文先走[发现审计](../paper-discovery-audit.md)和对应领域的论文信息合同，再决定是 evidence-only、独立 adapter，还是已实现算子的可执行组合。RSI 入口只聚合与解释，不复制论文页、指标文件，也不绕开 CUDA 验证门槛。
