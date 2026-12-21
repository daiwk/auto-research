---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 评测追问四件事：完成了、稳健吗、靠什么、花多少

[Agent](../index.md) · 更新 2026-12-21 · 67 篇主题资料 / 31 篇重点对照

GAIA测最终任务回答，AgentPerturb检查单目标输入扰动，User Proxy Bench检查用户模拟是否偷省信息获取；AlphaDiana完整记录失败与重试，HDA拆解harness涨分来源，选择性评测则约束自动裁判的错误区域。高分只有在这些协议讲清后才有可解释性。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/agent-research/evaluation-and-reliability.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：测最终产物、输入稳健性、用户合同还是自动裁判风险 · 配对干预改变输入、算力或已检测捷径中的哪一项 · 缺失评分、重试和共享记忆是否留在分母与成本里 · 置信区间和证书以独立任务还是相关轨迹为单位

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [GAIA](../../../agent-research/2311.12983-gaia/README.md) · [原始来源](https://arxiv.org/abs/2311.12983)<br>章节：背景与主要改动、核心公式、复现边界 | 真实工具与多模态问题以规范化短答案精确匹配、三级难度组织最终得分。 | 最终正确不解释过程或依赖何种帮助；本地gaia-mini仅验证协议，不代表原466问题能力。 |
| [AgentPerturb: Evaluating LLM Agent Robustness under Controlled Interaction Perturbations](../../../agent-research/2610.21624-agent-perturb/README.md) · [原始来源](https://arxiv.org/abs/2610.21624)<br>章节：背景与主要改动、核心公式、真实性、gold 隔离与成本 | 四类输入面交叉三类扰动，只改一个目标并独立验证仍可解，再做双侧任务配对。 | 语法有效不等于语义保真，未评分任务必须保留覆盖率和未知区间；本地算术fixture不是官方真实环境矩阵。 |
| [UserProxyBench: Evaluating LLM User Simulators for Agent Benchmarks and Training](../../../agent-research/2609.38043-userproxybench/README.md) · [原始来源](https://arxiv.org/abs/2609.38043)<br>章节：背景与主要改动、本地复现 | 把用户合同所有适用项的乘积作为UFS，单独审计用户是否在被问前泄露私有字段。 | 任务reward不替代proxy保真，提前泄露可让任务成功但测不到主动询问；本地只验rubric与事件时序。 |
| [AlphaDiana: A Measurement System for Agents in Verifiable Reasoning Tasks](../../../agent-research/2610.20675-alpha-diana/README.md) · [原始来源](https://arxiv.org/abs/2610.20675)<br>章节：背景与主要改动、核心公式、无 gold 边界与限制 | 以稳定逻辑样本区分attempt，保留未评分状态并累计所有重试成本，在统一政策下比较模型—Harness系统。 | 已确认正确比例不是未知评分补齐后的真实成功率；缺成本时不报完整每成功token。本地只有合成会计协议。 |
| [Harness-Delta Attribution: Dissecting Gains From Harness Evolution](../../../agent-research/2610.22466-harness-decomposition/README.md) · [原始来源](https://arxiv.org/abs/2610.22466)<br>章节：背景与主要改动、核心公式、本地复现与边界 | 先检验配对增益，再构造人审算力匹配与捷径中和四臂，分解额外算力、已检测捷径和剩余项。 | 中和只能覆盖已发现机制，剩余项仍可能含捷径，不能直接当迁移证据；本地只执行已测四臂统计。 |
| [Certified Selective Automation of LLM Agent Evaluation](../../../agent-research/2609.34320-certified-selective-eval/README.md) · [原始来源](https://arxiv.org/abs/2609.34320)<br>章节：背景与主要改动、复现边界 | 以任务簇bootstrap估计自动判断区域的错误率上界，证书低于预算才自动接管。 | 依赖校准任务簇与目标自动区域，不能把轨迹数当独立样本；本地mini证书不代表论文语料覆盖或通用裁判可靠。 |
| [AgentHeal: Evaluating Goal-Preserving Resource Recovery of Web Agents under Access Barriers](../../../agent-research/2610.39234-agentheal/README.md) · [原始来源](https://arxiv.org/abs/2610.39234)<br>章节：背景与主要改动、核心公式、数据协议与实现边界、本地结果与负控 | 显式构造无障碍、可恢复和不可恢复资源三联，按副本/版本关系、障碍诊断和访问政策联合评价目标保真。 | 不可恢复时正确行为是诚实弃答而非强行回答；需要独立来源与政策标注，本地真值表不具备浏览器或语义judge能力。 |
| [XStack: A Benchmark for ML Repo Migration](../../../agent-research/2611.08472-xstack/README.md) · [原始来源](https://arxiv.org/abs/2611.08472)<br>章节：评估协议、论文离线与线上效果、复现与验证边界 | 以干净 TPU 全规模重训、独立判分、反作弊与原框架权重回载共同定义通过；二阶段只公开配方并冻结入口外代码。 | 补配方与训练复现是不同诊断阶段；GPU 初步实验不可替代主 TPU 矩阵。本地只收录。 |
| [ARE-bench: Benchmarking Agents&#x27; Research Ability in Real-World Researcher Sessions and Workspaces](../../../agent-research/2611.14364-are-bench/README.md) · [原始来源](https://arxiv.org/abs/2611.14364)<br>章节：背景与主要改动、核心公式、数据协议与代码映射 | 在真实会话切点保留仍有效要求与未清理workspace，actor/evaluator分离，以全条目ISR和逐任务macro CSR判断交付。 | 评分依赖可验证rubric与完整任务分母；本地只实现输入隔离和scorer，无官方75任务包、Actor或judge，不将手工例子算benchmark成绩。 |
| [ReproBridge: Building Reproducibility into ML Research Artifacts](../../../agent-research/2611.08452-reprobridge/README.md) · [原始来源](https://arxiv.org/abs/2611.08452)<br>章节：核心公式、数据协议与代码映射、高成本完整实验 | 将复现的执行知识保存为代码、环境、launcher和指南；评价侧把五次参考的双侧数值兼容与独立执行完整性审计分开。 | 公开任务不含私有参考/成功阈值；本地只有数学与文件证据合同，没有LLM Reproducer或语义Auditor，完整8×H100/多模型任务矩阵高成本不复现。 |
| [AlphaProof Code: Verifying Signal&#x27;s Security at the Machine-Code Level](../../../agent-research/alphaproof-code/README.md) · [原始来源](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)<br>章节：核心验证条件、来源核验、高成本完整实验 | 由人类批准规格，再用Lean内核、隔离规格副本及comparator检查顶层定理、所有传递定义和标准公理；证明生成Agent不自行宣布完成。 | 内核证明以可信规格、机器语义和密码学假设为前提，不等于真实意图充分；650万行证明及数小时工具链构建高成本，仅收录不复现。 |
| [MT-PingEval: Evaluating Multi-Turn Collaboration with Private Information Games](../../../agent-research/2602.24188-mt-pingeval/README.md) · [原始来源](https://arxiv.org/abs/2602.24188)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、复现边界 | 用各方私有视图与固定token总预算区分交互收益、额外输出和多次猜测机会；Name-game按完整记录判定。 | UserProxyBench审计模拟用户是否提前泄露，MT-PingEval测受控信息博弈中的协作。任务成功不替代信息边界合规，更多轮次也不自动代表协作更好。 |
| [Can Programs Replace LLM Judges? Executable Program Judges for Scalable and Efficient Relevance Labeling](../../../agent-research/2611.24849-execjudges/README.md) · [原始来源](https://arxiv.org/abs/2611.24849v1)<br>章节：背景与主要改动、核心公式、同主题对照 | 对每个topic独立生成三个轻量Python评审程序，程序回答on-subject/some-answer/exact/dedicated四个证据问题，固定评分函数映射为等级，再对三个分数均值向下取整。LLM负责一次性的程序编写而不是逐文档调用，生成代码必须隔离执行。本地不执行来自网络或LLM的代码。 | FUSE用隐藏真实动机和可验证模拟状态评估社会推理；ExecJudges将检索证据映射为显式等级。确定性聚合能提高可检查性，却不产生正确的证据判断，也不代替隐藏状态评测。 |
| [SWE-sweep: Can Agents Autonomously Find and Fix Bugs?](../../../agent-research/2611.35250-swe-sweep/README.md) · [原始来源](https://arxiv.org/abs/2611.35250v1)<br>章节：背景与主要改动、同主题比较与边界、完整实验与成本决定 | 不给issue定位的多bug仓库自主维护评测，构建/评分侧gold隔离，主分数为带仓库回归门槛的bug微平均。 | GAIA给定明确问题并验最终短答案；SWE-sweep要求先发现任务，再以隐藏修复测试与原suite回归共同验收。信息合同、成功事件与分母不同。 |
| [MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses](../../../agent-research/2611.37957-multiverse-scoring/README.md) · [原始来源](https://arxiv.org/abs/2611.37957v1)<br>章节：核心公式、同主题比较与边界、数据协议与代码映射 | 从任务metadata确定适用verifier，对已有三票与Boolean结果完整计分，将infra和未评分保留为独立状态。 | AgentPerturb按同目标干净/扰动双侧匹配计算差并保留请求分母未知界；MultiVerse完整case率只描述已完整评分attempt，不能当全请求稳健性。 |
| [Inductive Deductive Synthesis: Co-Evolving Code-and-Proof Generation](../../../agent-research/2605.23109-ids/README.md) · [原始来源](https://arxiv.org/abs/2605.23109v2)<br>章节：核心机制与验收、同主题比较与边界、完整实验与成本决定 | 在固定接口规格下让代码与证明共同增量演化，以实际Rocq反馈、策略修复/重载和非空洞审计约束搜索。 | AlphaProof Code对固定代码与获批传递规格验收；IDS搜索实现及证明并允许中途partial holes。二者都不能只凭内核接受某个命题宣称满足原要求。 |
| [Verifiable Social Reasoning for LLM Assistants](../../../agent-research/2609.17496-fuse-evaluator/README.md) · [原始来源](https://arxiv.org/abs/2609.17496)<br>章节：论文信息、背景与主要改动、本地复现、复现边界 | 在隐藏真实动机的多Agent模拟中，让助手只通过用户转述推断动机；2026-11-30官方释码补全了可审查来源，不改变本地执行边界。 | ExecJudges将显式相关性证据映射并floor聚合；FUSE以隐藏动机提供评分依据。源码公开不等于任一生成或裁判阶段已经执行，也不把L1状态机变成12模型仿真结果。 |
| [TAME: A Unified Acceptance Model for Self-Improvement Loops with Statistical Guarantees](../../../agent-research/2611.40416-tame/README.md) · [原始来源](https://arxiv.org/abs/2611.40416v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 平均增益margin与分类start/record锚点联合接纳；fresh与仅释放bit的复用认证支持不同统计误差界。 | 不同。TAME按外部分数判断候选是否越过初始/record底线；安全回退协议重新验证当前条件并在没有可用候选时执行founder。分数锚点不执行验证或提供fallback。 |
| [When the Winner&#x27;s Curse Protects: Exact Update Audits After LLM Model Selection](../../../post-training/2611.41071-hybrid-certified/README.md) · [原始来源](https://arxiv.org/abs/2611.41071v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 在预分配child与iid二元最大分parent选择条件下复用面板，完整二项尾控制false upgrade；可达completion极值允许不改终点判决的提前停止。 | 不能。Certified Selective Automation以任务簇bootstrap评估自动判断区域风险；本篇在跨行iid二元parent/child上检验升级null。行内候选可相关，不代表跨任务簇相关也被允许。 |
| [Accurate Scientific Dataset Curation with Gemini](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md) · [原始来源](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf)<br>章节：论文离线与线上效果、同主题比较与边界 | 真实LLM科学数据整理结合schema确认、全文/补充材料解析和逐字段provenance；本地仅资料与完整成本结案，不自创评分器或便宜提取Agent。 | 完整campaign高成本不复现；本地层级与缺失能力明确，不以不兼容结果排名。 |
| [Checking Scientific Citations with Antigravity](../../../agent-research/google-deepmind-20261130-citation-antigravity/README.md) · [原始来源](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)<br>章节：同主题比较与边界 | 只实现已核引用的全文资格筛选、1-based层级证据索引与原文quote精确解析；L0接口，不执行检索、metadata真假判断、归因或NLI。 | 完整campaign高成本不复现；本地层级与缺失能力明确，不以不兼容结果排名。 |
| [Pay Once, Certify Every Round: Anytime-Valid Verdicts for Self-Improving Programs](../../../agent-research/2611.41181-branchcert/README.md) · [原始来源](https://arxiv.org/abs/2611.41181v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 共享均匀无放回任务序与parent首次付费缓存，以七财富混合CS和冻结历史残差支持任意停时的具名接纳/全部排除。 | 不能。BranchCert认证固定有限表的总差，依赖均匀无放回与冻结预测；TAME保护平均增益及start/record类别底线，依赖fresh/iid或bit-only复用。一个不自动给另一个的保护对象和信息条件。 |
| [RankCert: Certifying Close Comparisons in AI Leaderboards with FDR-Controlled Deployment Decisions](../../../agent-research/2612.04061-rankcert/README.md) · [原始来源](https://arxiv.org/abs/2612.04061v1)<br>章节：核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定 | 把弱裁判假阳性审计和污染预算传播为clean同时区间、严格部分序、名次集合与双向e-BH gate；本地只实现CP/Hoeffding/固定可预测下注。 | BranchCert认证固定有限表总差并共享已付parent；RankCert瞄准干净总体性能。无放回任意停时、审计A1、ceiling A3与下注A4保护的对象不同，不能互相替代。 |
| [CrossIRT: From Fragmented Agent Leaderboards to Transferable Process Signals](../../../agent-research/2612.04148-crossirt/README.md) · [原始来源](https://arxiv.org/abs/2612.04148v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | 对作者固定末分执行Final→Final的target-masked Ridge/LOMO及LOFO敏感性，不重建过程信号。 | 不能。CrossIRT验证已有测量信号跨benchmark的预测关系；TAME在独立/受限信息认证数据条件下决定候选是否满足平均与类别底线。好的LOMO相关性没有任意停时部署保证，也不提供候选提案或接纳控制。 |
| [CreativeTrace: Benchmarking the Provenance of Ideas in Long Multi-Party Deliberation](../../../agent-research/2612.08376-creative-trace/README.md) · [原始来源](https://arxiv.org/abs/2612.08376v1)<br>章节：同主题比较与边界 | CreativeTrace 用固定标注的严格集合/路径/角色题追溯多人观点。 | CTXGAP 在不同执行视图上配对测事实恢复，CreativeTrace 的分族分母与会议语境决定严格评分难度。 |
| [Robust LLM Evaluation with Boundedly Bad Judges: A Constrained Maximum Likelihood Approach](../../../agent-research/2604.03257-bounded-judge-cmle/README.md) · [原始来源](https://arxiv.org/abs/2604.03257v1)<br>章节：同主题比较与边界 | RankCert 使用同时区间和弱裁判审计给比较部分序；CMLE 为单一失败率及 judge error 做受约束点估计。 | 高似然点估计不等于显著排名。 |
| [DRIC-Agent: Drift-Controlled Visual Benchmark Construction from Sparse Specifications](../../../agent-research/2610.08106-dric-control/README.md) · [原始来源](https://arxiv.org/abs/2610.08106v1)<br>章节：同主题比较与边界 | Scientific Dataset Curation 保存来源字段 provenance 与 schema；DRIC 额外约束反复修复时 assessment version 和失败集的变更。 | 修改 question 前先检查约束版本。 |
| [Say Shibboleth: Fingerprinting the LLMs and Harnesses Behind Agentic Attacks](../../../agent-research/2611.12386-shibboleth-metrics/README.md) · [原始来源](https://arxiv.org/abs/2611.12386v1)<br>章节：同主题比较与边界 | CrossIRT 用已有 benchmark 分列结果研究模型结果信号的可迁移性；Shibboleth 的被动评分对象是外部匿名配置观测。 | 两者均需隔离用于学习的观测和评价。 |
| [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](../../../agent-research/2611.12521-s1-logit-shap/README.md) · [原始来源](https://arxiv.org/abs/2611.12521v1)<br>章节：同主题比较与边界 | CrossIRT 从外部模型榜单结果估计可迁移测量关系；S1-SHAP 从固定单题 coalition 输出估计局部特征归因。 | 不能用前者分数解释单题特征。 |
| [Self-Induced Livelock in LLM Agent Harnesses](../../../agent-research/2612.29384-livelock-governor/README.md) · [原始来源](https://arxiv.org/abs/2612.29384v1)<br>章节：背景与主要改动、本地复现 | Self-Induced Livelock in LLM Agent Harnesses adds a dated mechanism or review boundary to this topic. | The fixed source and local scope preserve the mechanism boundary while leaving full-model or production evidence separate. |
| [Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data](../../../agent-research/2612.28288-google-nmr/README.md) · [原始来源](https://arxiv.org/abs/2612.28288v1)<br>章节：背景与主要改动、本地复现 | Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data adds a dated mechanism or review boundary to this topic. | The fixed source and local scope preserve the mechanism boundary while leaving full-model or production evidence separate. |

</div>

## 取舍分析 {#analysis}

### 任务成功可以掩盖测量对象已经改变

GAIA式终局精确答案说明交付是否匹配参考，但若模拟用户提前透露本应由Agent询问的信息，任务仍成功却少测了信息获取。User Proxy Bench因此把UFS与任务reward分开。AgentPerturb从另一方向要求输入修改仍保持目标和可求解性：故意破坏到无解再责怪Agent，也没有测到原本想测的稳健性。好评测应控制任务与可见信息，而不只让分数发生变化。

对照来源：[gaia](../../../agent-research/2311.12983-gaia/README.md) · [user-proxy-bench](../../../agent-research/2609.38043-userproxybench/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

### 配对设计之后，还要保留失败和归因条件

AlphaDiana强调逻辑样本不随重试扩张，所有attempt成本都要累计，运行成功与已评分分开。HDA的四臂要求逐样本对齐、预算控制与人审中和，且先确认涨分再归因。选择性评测的簇级证书则处理另一种相关性：同任务多条轨迹不能伪装成许多独立校准样本。它们共同约束怎样解释数字，却没有把未知评分、未检测捷径或未覆盖任务自动变成已验证。

对照来源：[alpha-diana](../../../agent-research/2610.20675-alpha-diana/README.md) · [harness-decomposition](../../../agent-research/2610.22466-harness-decomposition/README.md) · [certified-selective-eval](../../../agent-research/2609.34320-certified-selective-eval/README.md)

### 无解任务何时是合理评测，而不是破坏后的假稳健性

AgentPerturb要求扰动后仍保留原目标与可解性，避免凭空制造失败。AgentHeal则把真正不可恢复作为明确标注的独立regime，评价诚实弃答、障碍诊断和合规，而不强求不存在的答案；可恢复时又要求优先精确副本或披露版本差异。GAIA式最终答案正确性不能替代这类来源与过程条件。只有明确每组期待行为并分组保留分母，回答率、恢复率和可靠性才不会混淆。

对照来源：[agentheal](../../../agent-research/2610.39234-agentheal/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md) · [gaia](../../../agent-research/2311.12983-gaia/README.md)

### 明确配方与改坏任务不是同一种协议变化

AgentPerturb 只改一个输入面，并独立验证目标保持和可解性，配对差值才可归因于该扰动。XStack 的第二阶段却是在同一迁移产物上补主实验配方，锁住入口脚本外代码且不公开目标；它是在区分实验选择错误与迁移错误，不是输入扰动稳健性测量。两者都需要评分者独立于执行 Agent，不能让执行者看到用于判定的隐含目标。

对照来源：[xstack](../../../agent-research/2611.08472-xstack/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

### 历史语义保真与跨栈重训是两种研究交付证据

ARE-bench检验任务接手时是否保留历史决定和工作区材料，严格ISR防止高条目均分掩盖缺一项交付；CSR仍按任务macro。XStack检验跨框架代码在干净全规模重跑、来源判定和权重回载中是否达标。二者都不能把私有判据交给Actor，但任务分母、资源和成功标准不同。ARE的本地scorer接口不是官方任务集接入，XStack资料审查也不是训练迁移已完成。

对照来源：[are-bench](../../../agent-research/2611.14364-are-bench/README.md) · [xstack](../../../agent-research/2611.08472-xstack/README.md)

### 结果相符、过程有效与目标保留是不同的审计问题

AgentHeal关心失败恢复后是否仍引用合法同版本来源并遵守政策；ReproBridge关心一个接近论文的分数是否来自指定实验与统计单位。前者不能凭答案相似替代来源归因，后者不能凭数值兼容替代独立执行审计。它们都要求评价侧标注/参考与actor隔离，也都不能把机械真值表当真实Agent成功率。

对照来源：[reprobridge](../../../agent-research/2611.08452-reprobridge/README.md) · [agentheal](../../../agent-research/2610.39234-agentheal/README.md)

### 可机器检查的证据仍需要先固定要证明什么

AlphaProof Code把获批规格及依赖隔离，阻止模型把secure偷改成恒真再交付合法Lean证明。ReproBridge则预先固定实验与报告统计，阻止得到目标分数后再替换测量。两者都保留人类规格/评价设计责任，但形式证明的逻辑正确性不能替代实验执行完整性，反过来数值复现也不证明程序安全。

对照来源：[alphaproof-code](../../../agent-research/alphaproof-code/README.md) · [reprobridge](../../../agent-research/2611.08452-reprobridge/README.md)

### 私有信息测评先检查谁知道什么，再看谁答对

UserProxyBench把用户合同保真与任务reward分开，并审计请求前披露。MT-PingEval用分离数据库或图像建立不对称信息，再固定每玩家token检验轮次。Name-game要比较完整记录而非同名，且应对照无放回随机猜。协议实现没有actor，只有真实模型和tokenizer接入后才能评价协作。

对照来源：[mt-pingeval](../../../agent-research/2602.24188-mt-pingeval/README.md) · [user-proxy-bench](../../../agent-research/2609.38043-userproxybench/README.md)

### ExecJudges：显式证据等级与向下取整共识：机制和证据边界

§3.2：0–3和0–2量表分别实现；没有证据不能由其他布尔项抬高等级。共识是floor不是round或多数票；k=3与取整规则在测试前固定。ExecJudges-L可看少量训练标签，评测必须分开这些样本，不能把gold测试qrels送给生成器。本地只接受显式布尔证据/分数，没有假装实现LLM writer、NLP toolkit或恶意代码沙箱。 FUSE用隐藏真实动机和可验证模拟状态评估社会推理；ExecJudges将检索证据映射为显式等级。确定性聚合能提高可检查性，却不产生正确的证据判断，也不代替隐藏状态评测。

对照来源：[execjudges](../../../agent-research/2611.24849-execjudges/README.md) · [fuse-evaluator](../../../agent-research/2609.17496-fuse-evaluator/README.md)

### 先明确Agent知道什么，再比较修复了多少

GAIA的问题本身规定了要找的答案，SWE-sweep只规定仓库维护目标，将缺陷识别和优先探索也交给Agent。隐藏测试和历史gold fix只属于独立评分/构建侧；给出issue、文件或行号是在改变任务，而不是同条件提升。SWE-sweep用bug微平均与原suite回归门槛，不能与GAIA短答案均值或旧gaia-mini数字直接排名。历史bug集合也会漏记真正新缺陷，低分不等于所有潜在bug的完整召回。两篇都需保持gold隔离，但本轮仅补Meta来源的正式身份与成本资料，没有Agent/scorer实现。

对照来源：[swe-sweep](../../../agent-research/2611.35250-swe-sweep/README.md) · [gaia](../../../agent-research/2311.12983-gaia/README.md)

### 完整评分分母，与全部请求覆盖，必须同时可见

实读AgentPerturb的单目标目标保持验证、双侧已评分集合及未知上下界。MultiVerse四setting非同任务因子干预，跨harness表也不应作配对扰动结论。最新author summary要求所有适用维度有outcome才入分母，缺DB或instruction不能根据空输出当N/A。这里仅实现已有结果的三票/适用性/完整case账本，未调用服务、用户或LLM judge；计票正确不说明judge语义正确。论文71,280attempt矩阵高费终止，合成0.5成功率只测算术。

对照来源：[multiverse-scoring](../../../agent-research/2611.37957-multiverse-scoring/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

### Partial proof可开发，但不可作为最终完成证据

实读AlphaProof Code的获批只读规格、传递依赖comparator与新内核重放。IDS允许Admitted支撑partial开发，最终才要求闭合、无非法假设、接口保持和非空洞audit。源文件里没有某个词不等价于语义审计；为了让证明跑通而弱化性质同样无效。v2记录无audit时21runs仅7个真实证明，有audit20个闭合；这些是作者结果，不是本库验证。每spec6.9小时/106美元与5VMbenchmark已超过预算，保持review-only，不用状态机mock填充完成度。

对照来源：[ids](../../../agent-research/2605.23109-ids/README.md) · [alphaproof-code](../../../agent-research/alphaproof-code/README.md)

### 释码是新的来源证据，不是新的能力或运行证据

实读FUSE既有basics/mechanism/comparison/implementation四题及EN overlay，原题明确public observation与私有动机隔离、仅执行本地observation-safe状态机，未声称没有源码，也未声称运行了外部矩阵，因此保留ID、日期及问答。固定官方README确认12LLM评测、21k静态样本、24k人工标注和30scenario模板；默认单scenario几分钟不能外推完整矩阵低成本。当前只修正官方source release事实，不下载数据、不调用Gemini、不运行Concordia仿真或judge。与ExecJudges一样，可检查聚合或观察接口并不产生正确语义判断；完整campaign仍成本高终态不复现。

对照来源：[fuse-evaluator](../../../agent-research/2609.17496-fuse-evaluator/README.md) · [execjudges](../../../agent-research/2611.24849-execjudges/README.md)

### 分类锚点不是当前安全回退

平均改善与逐类退化必须分别约束。TAME用start/record锚点让损失预算不随接纳次数累积，margin与认证数据条件才把经验比较连到高概率界。Safety Must Survive要求当前验证与可执行founder回退，处理的是运行时安全资格而非类别分数底线。两者可组合，但score门不执行verifier，fallback也不自动提供TAME的iid统计条件。完整LLM多臂实验终态高成本；本地只交可审计数学核。

对照来源：[tame](../../../agent-research/2611.40416-tame/README.md) · [safe-self-improvement](../../../agent-research/2610.01073-safe-self-improvement/README.md)

### 精确尾概率、样本独立性与保判决停时分别成立

HybridCertified的selection后保证依赖预分配child、iid二元行及固定parent最大分选择；full-tail精确计算并不补救自适应挑child。completion certificate则是分布无关的终点动作等价性，不能和统计保证混为一谈。Certified Selective Automation按任务簇bootstrap处理自动判断风险，其簇单位与升级null不同。固定作者outcome重放真实核对统计，但不产生新模型结果、多seed独立证据或GPU节省。

对照来源：[hybrid-certified](../../../post-training/2611.41071-hybrid-certified/README.md) · [certified-selective-eval](../../../agent-research/2609.34320-certified-selective-eval/README.md)

### 字段F1与请求级success不能偷换分母

MultiVerse的完整case判定要求所有适用verifier可评分且通过，Curator则按字段/记录与人工GT匹配。两者都需要覆盖与缺失说明，但衡量单位不同。Curator无skill的Neon/Astra因refusal只平均11项，而with-skill平均12项，因此不能把条形差当纯skill因果收益。provenance准确也只证明源文本定位，不自动修复规范值的条件选择或GT本身错误。本地保留review-only，避免把未完整公开的匹配容差与LLM读取替换成自创fuzzy规则。

对照来源：[scientific-dataset-curation](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md) · [multiverse-scoring](../../../agent-research/2611.37957-multiverse-scoring/README.md)

### 证据出处合同不是逻辑支持性合同

AlphaProof Code把获批规格、所有传递依赖和新内核重放纳入验收。Citation Checker的gate只是决定哪些外部已核paper值得获取全文，层级坐标则让模型不能自由编写原文quote。两者都限制不可信生成，但保证对象不同：quote精确不等于claim被蕴含，更不等于形式安全性质。L0仅核同一claim的两个flag、1-based坐标与原段空白；不制造bibliography匹配、NLI或新引用真假结论。

对照来源：[citation-antigravity](../../../agent-research/google-deepmind-20261130-citation-antigravity/README.md) · [alphaproof-code](../../../agent-research/alphaproof-code/README.md)

### 固定表任意停时证书不同于历史类别底线

BranchCert把有限任务表的总差判决与读取成本分开：共享随机顺序和parent缓存减少重复付费，混合CS在任意停时控制错误，+H只在先冻结的合法残差范围内改善效率。TAME用start/record守住类别底线，且另有fresh/iid或bit-only信息条件。即使两者都接纳改进，一个不自动满足另一个的数据或保护合同。CPU表回调没有模型编辑，也不制造独立能力证据。

对照来源：[branchcert](../../../agent-research/2611.41181-branchcert/README.md) · [tame](../../../agent-research/2611.40416-tame/README.md)

### 先明确认证对象，再讨论可复用的统计工具

BranchCert把候选与parent总差视为固定有限表上的未知量，以共享任务随机序和confidence sequence节省逐格付款；RankCert先承认通过分数可能因弱裁判和污染偏离干净总体目标，再用假阳性上下界建立不对称floor/ceiling。u+有效时floor支持正向接纳，检测型审计不足以自动解除A1；仅用u−的反射no-go不依赖A1，却仍需A3/A4。e-BH允许跨Agent的e-values相关，不表示同仓库任务可以当独立证据。不等簇等权又改变目标权重。两个本地L1核都未运行Agent，数学边界和合成检查不等于真实clean-FDR或模型能力。

对照来源：[rankcert](../../../agent-research/2612.04061-rankcert/README.md) · [branchcert](../../../agent-research/2611.41181-branchcert/README.md)

### 跨榜测量有效性不是自我改进的接纳证书

CrossIRT以共同模型连接benchmark，把局部相关性与跨benchmark留出预测分开。目标列遮罩、折内预处理和LOFO限制信号泄漏；本地真实作者48×7末分只支持已有Final→Final臂。TAME则在合法认证样本与信息边界下守平均及类别锚点，判断候选是否可部署。预测相关性不保护start/record底线，固定分数重析也不是新的Agent能力。

对照来源：[crossirt](../../../agent-research/2612.04148-crossirt/README.md) · [tame](../../../agent-research/2611.40416-tame/README.md)

### 来源问题与视图问题

同一观点可以在不同轮次被命名、辩护和采纳。严格集合分对漏掉一个引用敏感。CTXGAP 则把重要事实和任务视图固定后测差距，不能直接拿两个总分比较可恢复性。

对照来源：[creative-trace](../../../agent-research/2612.08376-creative-trace/README.md) · [ctxgap](../../../agent-research/2610.20003-ctxgap/README.md)

### CMLE：带裁判误差约束的评估估计

CMLE 是失败率及误差率点估计；RankCert 给比较置信界与部分序。 边际 q 同时依赖三参数，漏链式项会改变投影优化。 在内部点用中心有限差分对照三方向。

对照来源：[bounded-judge-cmle](../../../agent-research/2604.03257-bounded-judge-cmle/README.md) · [rankcert](../../../agent-research/2612.04061-rankcert/README.md)

### DRIC-Agent：固定评测条件下的数据修复

Curation 审计来源和 schema；DRIC 控制修复过程是否偏离最初诊断要求。 局部未执行旧失败可被假装已修复，原文要求重新评价。 complete=false 时即使候选失败集空也保留旧。

对照来源：[dric-control](../../../agent-research/2610.08106-dric-control/README.md) · [scientific-dataset-curation](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md)

### Shibboleth：外部遥测的被动区分性评估

CrossIRT 读模型 benchmark 测量；此处读外部匿名类别统计。 归一化分布的 TV 为 1。 组一只有 a、组二只有 b。

对照来源：[shibboleth-metrics](../../../agent-research/2611.12386-shibboleth-metrics/README.md) · [crossirt](../../../agent-research/2612.04148-crossirt/README.md)

### S1-SHAP：概率饱和时的 logit-link 归因

CrossIRT 读多模型 benchmark 表；S1-SHAP 读固定决策的 coalition。 端点加权约束仍可能不足以识别所有特征，不能任意选一个归因。 三个特征只有空/全和一个 singleton 时应报不足。

对照来源：[s1-logit-shap](../../../agent-research/2611.12521-s1-logit-shap/README.md) · [crossirt](../../../agent-research/2612.04148-crossirt/README.md)

### Self-Induced Livelock in LLM Agent Harnesses in this batch

The liveness governor detects repeated compaction without measurable progress and bounds forwarding epochs instead of relying on the model to escape the cycle. This update keeps the source result separate from the local diagnostic or cost decision.

对照来源：[livelock-governor](../../../agent-research/2612.29384-livelock-governor/README.md) · [physical-engineering-exam](../../../agent-research/2610.30537-physical-engineering-exam/README.md)

### Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data in this batch

Google-authored chemistry agent with a forward-simulation verifier and adaptive NMR search loop. This update keeps the source result separate from the local diagnostic or cost decision.

对照来源：[google-nmr](../../../agent-research/2612.28288-google-nmr/README.md) · [physical-engineering-exam](../../../agent-research/2610.30537-physical-engineering-exam/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### 一个工具任务最终答对，为什么 User Proxy Bench 仍可能判该评测不合格，AgentPerturb又要求扰动后仍可解？ {#cross-success-versus-proxy-fidelity}

??? note "展开答案与例子"

    **答案：** 前者检查用户模拟是否遵守信息披露合同：没被问就给私有字段，会让Agent绕过本应展示的澄清能力。后者检查被改输入仍对应相同目标且可执行可求解，避免把无解任务冒充稳健性下降。终局准确率只看交付，两种协议分别约束帮助是否过量与破坏是否过量。

    **教学例子：** 教学例：订单号应先询问，模拟用户开场直接给出会偷省步骤；反过来删掉订单号却禁止澄清，也不能公平要求Agent完成。

    对照来源：[gaia](../../../agent-research/2311.12983-gaia/README.md) · [user-proxy-bench](../../../agent-research/2609.38043-userproxybench/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

### 扰动侧grader失败、干净侧正确，还有两次重试时，AgentPerturb与AlphaDiana会怎样防止“越失败分越好看”？ {#cross-missing-pairs-and-retries}

??? note "展开答案与例子"

    **答案：** AgentPerturb只在双侧已评分的相同任务对计算配对差，同时保留全部请求的覆盖率和未知上下界，不静默删掉未测对。AlphaDiana让重试仍属同一逻辑样本，采用最新记录而非最好记录，所有已知attempt成本累计；评分或token缺失时不伪造完整成功成本。

    **教学例子：** 教学例：三次尝试花了很多token，最终grader中断；不能只保留先前一次成功，也不能把中断样本从请求分母里删掉。

    对照来源：[agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md) · [alpha-diana](../../../agent-research/2610.20675-alpha-diana/README.md)

### HDA中和已检测捷径后仍涨分，与选择性评测的错误率证书通过，为什么是两种不同结论？ {#cross-gain-attribution-versus-risk-certificate}

??? note "展开答案与例子"

    **答案：** HDA比较四臂结果，剩余项是扣除已检测捷径和算力解释后的部分，仍可能含未知捷径，不能直接证明迁移。选择性证书则在校准任务簇上约束某个自动判断区域的错误上界，不解释某个harness为什么涨分。前者是收益来源分析，后者是判断接管条件，都需保留任务范围和统计单位。

    **教学例子：** 教学例：裁判在某区域的误判上界达标，不说明Agent提升来自推理；移除一种捷径后仍有效，也不保证裁判在新域同样可靠。

    对照来源：[harness-decomposition](../../../agent-research/2610.22466-harness-decomposition/README.md) · [certified-selective-eval](../../../agent-research/2609.34320-certified-selective-eval/README.md)

### 为什么AgentHeal可以奖励不可恢复任务中的弃答，而AgentPerturb却不能随意把任务扰坏到无解？ {#cross-unrecoverable-is-a-different-contract}

??? note "展开答案与例子"

    **答案：** 两者预先定义的目标不同：AgentPerturb测同目标配对稳健性，要求仍可解；AgentHeal测资源恢复，明确区分可恢复与不可恢复，后者要求准确诊断并诚实停止或请求用户协助。不能将该弃答算成终局答题准确率，也不能用总分掩盖不同regime的行为。

    **教学例子：** 教学例：唯一文件消失且无合法备份时，说明障碍而不编造内容是可靠性成功；同一情况若作为仍应答出数值的扰动题，就是改坏了题。

    对照来源：[agentheal](../../../agent-research/2610.39234-agentheal/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md) · [gaia](../../../agent-research/2311.12983-gaia/README.md)

### 同一个迁移在 XStack 第一阶段失败、第二阶段通过，为什么不能当作 AgentPerturb 式的稳健性配对分数？ {#cross-aligned-recipe-not-robustness-pair}

??? note "展开答案与例子"

    **答案：** XStack 只对失败单元追加配方并约束修改范围，判的是同一迁移在正确配方下能否重训达标；AgentPerturb 对共同任务的干净和扰动输入分别执行且保持目标与可解性。分母、干预和通过条件不同。

    **教学例子：** 教学例：原来误跑较小数据集，澄清后换入口并全规模达标，说明该迁移路径可运行，不说明 Agent 能应对不同工具说明扰动。

    对照来源：[xstack](../../../agent-research/2611.08472-xstack/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

### 脚本能恢复训练、checklist大部分通过，为何仍可能同时没通过ARE式交接和XStack式迁移？ {#cross-history-checklist-versus-clean-retraining}

??? note "展开答案与例子"

    **答案：** ARE的严格ISR要求所有有效历史和材料条目通过，恢复运行不能抵消改错原loss的失败；XStack还要求独立完整重训、反作弊核验及原框架权重加载。部分条目通过或一次执行成功都不覆盖另一套证据。

    **教学例子：** 教学例：为了让训练跑起来删掉匹配loss，可能仍生成日志和checkpoint，却违反历史方法要求，也不能证明跨栈复现达标。

    对照来源：[are-bench](../../../agent-research/2611.14364-are-bench/README.md) · [xstack](../../../agent-research/2611.08472-xstack/README.md)

### AgentHeal的任务成功与ReproBridge的数值兼容，为什么都不能只看最终输出是否漂亮？ {#cross-cross-reproduction-compatibility-versus-goal-preservation}

??? note "展开答案与例子"

    **答案：** AgentHeal还要求合法来源版本与逐动作合规；ReproBridge还要求指定测量程序、统计单位与可反驳的执行审计。输出好看可能分别掩盖旧版本替换或复制旧分数，评价者也不能把这些答案/参考交给actor。

    **教学例子：** 教学例：拿旧版论文答对一句话不等于恢复指定新版本；把已发表MSE抄进新JSON也不等于训练了模型。

    对照来源：[reprobridge](../../../agent-research/2611.08452-reprobridge/README.md) · [agentheal](../../../agent-research/2610.39234-agentheal/README.md)

### Lean能检查证明，为什么AlphaProof仍需要人类审规格；ReproBridge又为何不能只检查分数？ {#cross-cross-proof-checking-versus-execution-audit}

??? note "展开答案与例子"

    **答案：** 内核只证明给定命题，弱化规格依然可能得到有效证明；数值兼容只说明数值落在区间，复制或错误统计也可能相符。前者固定规格及传递定义，后者固定实验程序与证据链，均不能以漂亮最终产物跳过输入合同。

    **教学例子：** 教学例：把secure定义为True后证明成功，与把旧结果复制成新JSON后分数兼容，都可能表面通过一个窄检查，却没有完成原要求。

    对照来源：[alphaproof-code](../../../agent-research/alphaproof-code/README.md) · [reprobridge](../../../agent-research/2611.08452-reprobridge/README.md)

### Name-game随轮数提高成功率，就一定是更好的协作吗？ {#cross-cross-colm-mt-pingeval}

??? note "展开答案与例子"

    **答案：** 不一定。更多轮次也给随机无放回猜记录更多机会，原文专门比较该基线。还需固定token预算和检查传递的信息，不能只看成功曲线。

    **教学例子：** 教学例：25行里每轮猜一行，允许16轮天然比2轮更容易撞对。

    对照来源：[mt-pingeval](../../../agent-research/2602.24188-mt-pingeval/README.md) · [user-proxy-bench](../../../agent-research/2609.38043-userproxybench/README.md)

### 与FUSE的验证有什么不同？ {#cross-cross-nov19-execjudges}

??? note "展开答案与例子"

    **答案：** ExecJudges映射文本证据，FUSE对隐藏动机模拟状态核验；聚合正确不保证证据判断正确。

    **教学例子：** 教学例：三个程序都误判exact，floor仍可能错；不能当成隐藏动机推断成功。

    对照来源：[execjudges](../../../agent-research/2611.24849-execjudges/README.md) · [fuse-evaluator](../../../agent-research/2609.17496-fuse-evaluator/README.md)

### GAIA的精确短答案评测与SWE-sweep隐藏测试能直接互换吗？ {#cross-cross-nov30-swe-sweep}

??? note "展开答案与例子"

    **答案：** 不能。GAIA给明确问题并判断最终答案；SWE-sweep还要求发现任务，用隐藏修复测试和全仓库回归门槛验收代码。最终答案、测试覆盖与自主发现召回是不同成功事件，既有mini分数不形成跨论文能力比较。

    **教学例子：** 教学例：已知要查某文件中的版本号，可以精确比对答案；未知缺陷的仓库修复还要先发现该做什么，并检查其他功能没坏。

    对照来源：[swe-sweep](../../../agent-research/2611.35250-swe-sweep/README.md) · [gaia](../../../agent-research/2311.12983-gaia/README.md)

### 缺失judge时把它删出分母，是否就解决了评测可信度？ {#cross-cross-dec01-multiverse-scoring}

??? note "展开答案与例子"

    **答案：** 没有。分开unscored可避免错误打分，但完整case率仍可能选择偏差；还需公开请求总量、缺失原因与覆盖，必要时如AgentPerturb给未知边界。

    **教学例子：** 教学例：难任务更常judge超时，剩下任务的80%成功率不代表全部请求也80%；不能把超时算成功或凭空补失败。

    对照来源：[multiverse-scoring](../../../agent-research/2611.37957-multiverse-scoring/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

### Rocq或Lean接受一个文件，为什么仍可能没完成用户要求？ {#cross-cross-dec01-ids}

??? note "展开答案与例子"

    **答案：** 可能存在未证洞、未经批准假设、弱化规格或命题与原需求不符。形式工具检查给定对象，最终系统还须固定并审计规格、依赖、闭合性和非空洞性。

    **教学例子：** 教学例：把一致性性质改成True后证明通过，与在partial state留下Admitted都不是完成原一致性规格。

    对照来源：[ids](../../../agent-research/2605.23109-ids/README.md) · [alphaproof-code](../../../agent-research/alphaproof-code/README.md)

### 原作者代码现在公开，是否自动推翻本地“只执行状态机、未运行12LLM”的边界？ {#cross-cross-dec01-fuse-source-release}

??? note "展开答案与例子"

    **答案：** 不会。代码可获取是来源状态，实际执行是另一个事实。可以据固定commit纠正原来“截至9月未找到”的历史说明，但不能修改旧运行证据、把作者样本当本地结果或将来源修订当能力升级。

    **教学例子：** 教学例：拿到完整仿真仓库却没有配置API或执行pipeline，仍只有已有状态机记录；开源链接不能替代rollout与judge日志。

    对照来源：[fuse-evaluator](../../../agent-research/2609.17496-fuse-evaluator/README.md) · [execjudges](../../../agent-research/2611.24849-execjudges/README.md)

### TAME的start锚点与Safety Must Survive的founder回退是同一动作吗？ {#cross-cross-dec01-tame}

??? note "展开答案与例子"

    **答案：** 不同。TAME按外部分数判断候选是否越过初始/record底线；安全回退协议重新验证当前条件并在没有可用候选时执行founder。分数锚点不执行验证或提供fallback。

    **教学例子：** 教学例：新环境中所有程序都安全检查失败；TAME没有自动生成安全程序，founder协议也须实际验证回退路径。

    对照来源：[tame](../../../agent-research/2611.40416-tame/README.md) · [safe-self-improvement](../../../agent-research/2610.01073-safe-self-improvement/README.md)

### 能把HybridCertified的精确保证直接用于相关任务簇吗？ {#cross-cross-dec01-hybrid-certified}

??? note "展开答案与例子"

    **答案：** 不能。Certified Selective Automation以任务簇bootstrap评估自动判断区域风险；本篇在跨行iid二元parent/child上检验升级null。行内候选可相关，不代表跨任务簇相关也被允许。

    **教学例子：** 教学例：同一道题的10条改写不是10个独立行；McNemar完整二项尾不能自行修复这个有效样本量问题。

    对照来源：[hybrid-certified](../../../post-training/2611.41071-hybrid-certified/README.md) · [certified-selective-eval](../../../agent-research/2609.34320-certified-selective-eval/README.md)

### Dataset Curator的F1能与MultiVerse完整case成功率直接比较吗？ {#cross-cross-dec02-scientific-dataset-curation}

??? note "展开答案与例子"

    **答案：** 不能。前者按领域字段/记录匹配，后者按所有适用verifier的请求级合取，且缺失分母不同。报告无skill的Neon和Astra还有11而非12个benchmark均值，不能把分母变化当纯skill收益。

    **教学例子：** 教学例：少抽一条记录损伤recall，而少一次DB评分在MultiVerse可能变unscored；不是同一种失败。

    对照来源：[scientific-dataset-curation](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md) · [multiverse-scoring](../../../agent-research/2611.37957-multiverse-scoring/README.md)

### 坐标quote通过与AlphaProof Code的获批规格证明通过有什么不同？ {#cross-cross-dec02-citation-antigravity}

??? note "展开答案与例子"

    **答案：** quote接口只保证返回给定源句/段而未改写；AlphaProof Code还需内核、获批规格与传递依赖一致性。文字出现不能证明它蕴含claim，更不等于安全性质获证。

    **教学例子：** 教学例：证据句写着未观察到效应，索引能正确返回该句，但这不支持有效的claim。

    对照来源：[citation-antigravity](../../../agent-research/google-deepmind-20261130-citation-antigravity/README.md) · [alphaproof-code](../../../agent-research/alphaproof-code/README.md)

### BranchCert 和 TAME 都接纳改进，能直接互换保证吗？ {#cross-cross-dec02-branchcert}

??? note "展开答案与例子"

    **答案：** 不能。BranchCert认证固定有限表的总差，依赖均匀无放回与冻结预测；TAME保护平均增益及start/record类别底线，依赖fresh/iid或bit-only复用。一个不自动给另一个的保护对象和信息条件。

    **教学例子：** 教学例：某候选平均改善却损害一个类别，BranchCert若未把类别列为目标可接纳；TAME类别底线仍可拒绝。

    对照来源：[branchcert](../../../agent-research/2611.41181-branchcert/README.md) · [tame](../../../agent-research/2611.40416-tame/README.md)

### RankCert允许e-values任意相关，是否意味着可以把同仓库的近重复题全部当独立下注单位？ {#cross-cross-dec04-rankcert-dependence}

??? note "展开答案与例子"

    **答案：** 不可以。任意相关是e-BH对不同Agent e-value集合的条件；每个e-value自身仍需固定顺序、冻结预算后的条件均值界。可以预设簇并对簇均值下注，但簇间条件仍须成立。BranchCert的有限表无放回保证是另一种合同，不替代这些条件。

    **教学例子：** 教学例：100题只有5个预设独立仓库簇时，只形成5个cluster下注单位；即使10个Agent共享这5簇，跨Agent相关许可也不会把单位数变回100。

    对照来源：[rankcert](../../../agent-research/2612.04061-rankcert/README.md) · [branchcert](../../../agent-research/2611.41181-branchcert/README.md)

### CrossIRT的留出预测能像TAME一样认证自我改进不会退化吗？ {#cross-cross-dec04-crossirt}

??? note "展开答案与例子"

    **答案：** 不能。CrossIRT验证已有测量信号跨benchmark的预测关系；TAME在独立/受限信息认证数据条件下决定候选是否满足平均与类别底线。好的LOMO相关性没有任意停时部署保证，也不提供候选提案或接纳控制。

    **教学例子：** 教学例：另一benchmark分数预测得准，不代表新prompt相对start的某类别分数没有下降；后者仍需TAME式合法配对认证。

    对照来源：[crossirt](../../../agent-research/2612.04148-crossirt/README.md) · [tame](../../../agent-research/2611.40416-tame/README.md)

### 一次遗漏能令严格集合分归零，如何解释与单项归因的差距？ {#cross-cross-dec18-creative-trace}

??? note "展开答案与例子"

    **答案：** 先检查题型与分母。全集合要求同时正确识别多条事件，单项归因只需一个标签；补充部分信用揭示漏掉多少信息。

    **教学例子：** 十个引用漏一个会让整题失败，九个正确引用仍可作为单独的召回信息。

    对照来源：[creative-trace](../../../agent-research/2612.08376-creative-trace/README.md) · [ctxgap](../../../agent-research/2610.20003-ctxgap/README.md)

### 与 RankCert 的输出差异？ 如何用固定输入核对该差异？ {#cross-cross-closure-bounded-judge-cmle}

??? note "展开答案与例子"

    **答案：** CMLE 是失败率及误差率点估计；RankCert 给比较置信界与部分序。 边际 q 同时依赖三参数，漏链式项会改变投影优化。

    **教学例子：** 高似然点估计不等于显著排名。 在内部点用中心有限差分对照三方向。

    对照来源：[bounded-judge-cmle](../../../agent-research/2604.03257-bounded-judge-cmle/README.md) · [rankcert](../../../agent-research/2612.04061-rankcert/README.md)

### 与 Scientific Dataset Curation 的侧重？ 如何用固定输入核对该差异？ {#cross-cross-closure-dric-control}

??? note "展开答案与例子"

    **答案：** Curation 审计来源和 schema；DRIC 控制修复过程是否偏离最初诊断要求。 局部未执行旧失败可被假装已修复，原文要求重新评价。

    **教学例子：** 修改 question 前先检查约束版本。 complete=false 时即使候选失败集空也保留旧。

    对照来源：[dric-control](../../../agent-research/2610.08106-dric-control/README.md) · [scientific-dataset-curation](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md)

### 与 CrossIRT 的数据对象？ 如何用固定输入核对该差异？ {#cross-cross-closure-shibboleth-metrics}

??? note "展开答案与例子"

    **答案：** CrossIRT 读模型 benchmark 测量；此处读外部匿名类别统计。 归一化分布的 TV 为 1。

    **教学例子：** 两者均需隔离用于学习的观测和评价。 组一只有 a、组二只有 b。

    对照来源：[shibboleth-metrics](../../../agent-research/2611.12386-shibboleth-metrics/README.md) · [crossirt](../../../agent-research/2612.04148-crossirt/README.md)

### 与 CrossIRT 的观测粒度？ 如何用固定输入核对该差异？ {#cross-cross-closure-s1-logit-shap}

??? note "展开答案与例子"

    **答案：** CrossIRT 读多模型 benchmark 表；S1-SHAP 读固定决策的 coalition。 端点加权约束仍可能不足以识别所有特征，不能任意选一个归因。

    **教学例子：** 不能用前者分数解释单题特征。 三个特征只有空/全和一个 singleton 时应报不足。

    对照来源：[s1-logit-shap](../../../agent-research/2611.12521-s1-logit-shap/README.md) · [crossirt](../../../agent-research/2612.04148-crossirt/README.md)

### What should be checked before transferring livelock-governor into a production or capability claim? {#cross-dec21-livelock-governor}

??? note "展开答案与例子"

    **答案：** Check the paper protocol, local fidelity tier, data and model boundaries, and the independent validation required by the source.

    **教学例子：** A passing CPU control can verify a formula or state transition while leaving model quality and production impact unmeasured.

    对照来源：[livelock-governor](../../../agent-research/2612.29384-livelock-governor/README.md) · [physical-engineering-exam](../../../agent-research/2610.30537-physical-engineering-exam/README.md)

### What should be checked before transferring google-nmr into a production or capability claim? {#cross-dec21-google-nmr}

??? note "展开答案与例子"

    **答案：** Check the paper protocol, local fidelity tier, data and model boundaries, and the independent validation required by the source.

    **教学例子：** A passing CPU control can verify a formula or state transition while leaving model quality and production impact unmeasured.

    对照来源：[google-nmr](../../../agent-research/2612.28288-google-nmr/README.md) · [physical-engineering-exam](../../../agent-research/2610.30537-physical-engineering-exam/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-21** · Added Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data with its fixed source, mechanism/cost boundary and local review scope.

涉及：[google-nmr](../../../agent-research/2612.28288-google-nmr/README.md)

**2026-12-21** · Added Self-Induced Livelock in LLM Agent Harnesses with its fixed source, mechanism/cost boundary and local review scope.

涉及：[livelock-governor](../../../agent-research/2612.29384-livelock-governor/README.md)

**2026-12-18** · CrossIRT 从外部模型榜单结果估计可迁移测量关系；S1-SHAP 从固定单题 coalition 输出估计局部特征归因。

涉及：[s1-logit-shap](../../../agent-research/2611.12521-s1-logit-shap/README.md) · [crossirt](../../../agent-research/2612.04148-crossirt/README.md)

**2026-12-18** · CrossIRT 用已有 benchmark 分列结果研究模型结果信号的可迁移性；Shibboleth 的被动评分对象是外部匿名配置观测。

涉及：[shibboleth-metrics](../../../agent-research/2611.12386-shibboleth-metrics/README.md) · [crossirt](../../../agent-research/2612.04148-crossirt/README.md)

**2026-12-18** · Scientific Dataset Curation 保存来源字段 provenance 与 schema；DRIC 额外约束反复修复时 assessment version 和失败集的变更。

涉及：[dric-control](../../../agent-research/2610.08106-dric-control/README.md) · [scientific-dataset-curation](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md)

**2026-12-18** · RankCert 使用同时区间和弱裁判审计给比较部分序；CMLE 为单一失败率及 judge error 做受约束点估计。

涉及：[bounded-judge-cmle](../../../agent-research/2604.03257-bounded-judge-cmle/README.md) · [rankcert](../../../agent-research/2612.04061-rankcert/README.md)

**2026-12-18** · 纳入会议观点来源的严格集合与路径评分，保留分族及配对视图的分母区分。

涉及：[creative-trace](../../../agent-research/2612.08376-creative-trace/README.md) · [ctxgap](../../../agent-research/2610.20003-ctxgap/README.md)

**2026-12-04** · 跨榜测量有效性不是自我改进的接纳证书；CPU局部机制或固定artifact重析不作模型能力证据。

涉及：[crossirt](../../../agent-research/2612.04148-crossirt/README.md) · [tame](../../../agent-research/2611.40416-tame/README.md)

**2026-12-04** · 新增RankCert，将未知干净总体性能的审计/污染证书与BranchCert固定有限表付费读取认证分开；保留A1-free no-go仍依赖A3/A4和cluster权重条件。只实现CPU CP/Hoeffding/固定下注L1核，完整八排行榜/裁判矩阵成本过高不复现（审查DONE），无能力或Evolve晋级。

涉及：[rankcert](../../../agent-research/2612.04061-rankcert/README.md) · [branchcert](../../../agent-research/2611.41181-branchcert/README.md)

**2026-12-02** · 固定表任意停时证书不同于历史类别底线。CPU局部机制与review-only不作模型能力证据。

涉及：[branchcert](../../../agent-research/2611.41181-branchcert/README.md) · [tame](../../../agent-research/2611.40416-tame/README.md)

**2026-12-02** · 补入Dec1官方报告或作者源码事件，区分来源/统计合同与完整模型能力，保持高成本campaign终态。

涉及：[citation-antigravity](../../../agent-research/google-deepmind-20261130-citation-antigravity/README.md) · [alphaproof-code](../../../agent-research/alphaproof-code/README.md)

**2026-12-02** · 补入Dec1官方报告或作者源码事件，区分来源/统计合同与完整模型能力，保持高成本campaign终态。

涉及：[scientific-dataset-curation](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md) · [multiverse-scoring](../../../agent-research/2611.37957-multiverse-scoring/README.md)

**2026-12-01** · 精确尾概率、样本独立性与保判决停时分别成立。 CPU机制/统计重放不作模型能力证据。

涉及：[hybrid-certified](../../../post-training/2611.41071-hybrid-certified/README.md) · [certified-selective-eval](../../../agent-research/2609.34320-certified-selective-eval/README.md)

**2026-12-01** · 分类锚点不是当前安全回退。 CPU机制/统计重放不作模型能力证据。

涉及：[tame](../../../agent-research/2611.40416-tame/README.md) · [safe-self-improvement](../../../agent-research/2610.01073-safe-self-improvement/README.md)

**2026-12-01** · 核验11月30日Google官方FUSE释码，纠正CNEN作者代码事实；既有四层QA没有陈旧开源断言，保持ID与原added不变。仅source-only审查，不重跑旧算法、不改旧冻结指标，完整12模型仿真campaign仍高成本不复现。

涉及：[fuse-evaluator](../../../agent-research/2609.17496-fuse-evaluator/README.md) · [execjudges](../../../agent-research/2611.24849-execjudges/README.md)

**2026-12-01** · 审查5月22日Google协作历史论文的11月29日v2；完成高成本终态与形式合同对照，无本地证明/Agent或伪指标。

涉及：[ids](../../../agent-research/2605.23109-ids/README.md) · [alphaproof-code](../../../agent-research/alphaproof-code/README.md)

**2026-12-01** · 新增11月27日MultiVerse与12月1日作者评分修订审查；落CPU评分合同，保留gold隔离、缺失、infra和高费完整矩阵边界。

涉及：[multiverse-scoring](../../../agent-research/2611.37957-multiverse-scoring/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

**2026-11-30** · GAIA给定明确问题并验最终短答案；SWE-sweep要求先发现任务，再以隐藏修复测试与原suite回归共同验收。信息合同、成功事件与分母不同。 优先机构历史来源补正式arXiv身份；保持旧高成本终态，仅资料审查，不实施、不产metrics。

涉及：[swe-sweep](../../../agent-research/2611.35250-swe-sweep/README.md) · [gaia](../../../agent-research/2311.12983-gaia/README.md)

**2026-11-19** · 只运行固定grade mapping和floor聚合的L0接口，未生成或执行评审程序、未下载TREC、未调用模型，不输出相关性准确率。布尔值必须严格bool，整数0/1不会静默当证据。 完整高成本实验不复现，审查DONE。

涉及：[execjudges](../../../agent-research/2611.24849-execjudges/README.md) · [fuse-evaluator](../../../agent-research/2609.17496-fuse-evaluator/README.md)

**2026-11-13** · 补入mt-pingeval历史遗漏，用各方私有视图与固定token总预算区分交互收益、额外输出和多次猜测机会；Name-game按完整记录判定。 UserProxyBench审计模拟用户是否提前泄露，MT-PingEval测受控信息博弈中的协作。任务成功不替代信息边界合规，更多轮次也不自动代表协作更好。

涉及：[mt-pingeval](../../../agent-research/2602.24188-mt-pingeval/README.md) · [user-proxy-bench](../../../agent-research/2609.38043-userproxybench/README.md)

**2026-11-11** · 增加形式规格保真与传递依赖门控维度；明确高成本reference无本地证明能力，不用regex或玩具定理替代官方验证。

涉及：[alphaproof-code](../../../agent-research/alphaproof-code/README.md)

**2026-11-11** · 补充独立科研复现的统计兼容与证据完整性维度，明确相近分数不是执行证明；未改变现有来源/政策审计边界。

涉及：[reprobridge](../../../agent-research/2611.08452-reprobridge/README.md)

**2026-11-11** · 加入ARE-bench，强调真实会话/workspace与私有rubric隔离、严格ISR及task-macro CSR；与XStack独立重训证据分开。仅交CPU评分接口，官方任务包和多frontier长任务评测均未运行。

涉及：[are-bench](../../../agent-research/2611.14364-are-bench/README.md) · [xstack](../../../agent-research/2611.08472-xstack/README.md)

**2026-11-06** · 补入 XStack，将真实跨框架执行、隔离来源判定和权重回载与输入稳健性分开。主实验 TPU 成本高，仅资料审查，不把 Appendix G 或静态合同当成本地能力结果。

涉及：[xstack](../../../agent-research/2611.08472-xstack/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md)

**2026-11-04** · 补AgentHeal，并对照AgentPerturb与GAIA解释不可恢复regime、目标版本、来源归因与政策乘积。区分精确副本的交集条件与其他版本的子集条件，独立gold标注仅给评价者；本地TS=0.5是四条合成真值表，不是Agent准确率。855任务×13模型完整矩阵高成本不复现、审查DONE。

涉及：[agentheal](../../../agent-research/2610.39234-agentheal/README.md) · [agent-perturb](../../../agent-research/2610.21624-agent-perturb/README.md) · [gaia](../../../agent-research/2311.12983-gaia/README.md)

**2026-10-27** · 首版：比较终局能力、单目标扰动、用户合同、失败重试会计、四臂归因与簇级选择性证书。

覆盖 43 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 67 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [AgentHeal: Evaluating Goal-Preserving Resource Recovery of Web Agents under Access Barriers](../../../agent-research/2610.39234-agentheal/README.md)
- [PLE: Physical-Engineering&#x27;s Last Exam](../../../agent-research/2610.30537-physical-engineering-exam/README.md)
- [SCOPE: Selective Certification of Program Edits for Embodied Heuristic Learning](../../../agent-research/2610.23128-scope-replay/README.md)
- [ToolBottleneckBench: Measuring Tool-Agent Performance under Controlled Pressures and Fixed Harness Budgets](../../../agent-research/2610.21098-tool-bottleneck-bench/README.md)
- [Shortcut Sensitivity in Agent-Safety Evaluations](../../../agent-research/2610.22243-shortcut-sensitivity/README.md)
- [SciPIvot: Benchmarking Principal-Investigator Judgment at Pivotal Moments of Scientific AutoResearch Agents](../../../agent-research/2610.21082-scipivot/README.md)
- [PROBE: Learning to Audit Policy Compliance in Tool-Using LLM Agents](../../../agent-research/2610.22124-probe/README.md)
- [Librarian Agents: Training LLMs to Curate Long-Context Workspaces that Anticipate Future Queries](../../../agent-research/2610.22273-librarian-agents/README.md)
- [Harness-Delta Attribution: Dissecting Gains From Harness Evolution](../../../agent-research/2610.22466-harness-decomposition/README.md)
- [GACC-Bench: Benchmarking Goal-Adaptive Context Compression Ability across Large Language Models](../../../agent-research/2610.21893-gacc-bench/README.md)
- [Disagreement-Guided Weak-to-Strong Routing](../../../agent-research/2610.22245-disagreement-routing/README.md)
- [AgentPerturb: Evaluating LLM Agent Robustness under Controlled Interaction Perturbations](../../../agent-research/2610.21624-agent-perturb/README.md)
- [What Coding Agents Leave Unsaid: Measuring Task-State Gaps Between Execution and Reports](../../../agent-research/2610.20003-ctxgap/README.md)
- [Evolving Together, Failing Apart: The Skill-Policy Co-evolution Trap in Self-Improving Agents](../../../agent-research/2610.20845-coda/README.md)
- [AlphaDiana: A Measurement System for Agents in Verifiable Reasoning Tasks](../../../agent-research/2610.20675-alpha-diana/README.md)
- [CLASHarness: Benchmarking Multi-Agent Conflict in Computer Use via a Controllable and Verifiable Generation Pipeline](../../../agent-research/2610.19128-clasharness/README.md)
- [One Word Opens the Gate: The Option-Channel Attack on Typed Decision Models as Agent Guardrails](../../../agent-research/2610.12292-option-channel-attack/README.md)
- [OnTrack: Real-Time Monitoring and Intervention in LLM Agent Trajectories via Streaming Structure-Aware Optimal Transport](../../../agent-research/2610.12375-ontrack/README.md)
- [SpecGuard: Proving a Task Is Broken Before the Agent Cheats](../../../agent-research/2610.09159-specguard/README.md)
- [VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks](../../../agent-research/2610.00972-veriharness/README.md)
- [Safety Must Survive Self-Improvement: Why Failures Persist and How Agents Recover](../../../agent-research/2610.01073-safe-self-improvement/README.md)
- [PACE: Provenance-Aware Capability Enforcement for Tool-Using LLM Agents](../../../agent-research/2610.01349-pace-capability/README.md)
- [DeFA: Dependency-Guided Failure Attribution for LLM Agents](../../../agent-research/2610.01256-defa/README.md)
- [UserProxyBench: Evaluating LLM User Simulators for Agent Benchmarks and Training](../../../agent-research/2609.38043-userproxybench/README.md)
- [Certified Selective Automation of LLM Agent Evaluation](../../../agent-research/2609.34320-certified-selective-eval/README.md)
- [An Empirical Study of Harness Design for Coding Agents](../../../agent-research/2609.20804-harness-design-study/README.md)
- [Verifiable Social Reasoning for LLM Assistants](../../../agent-research/2609.17496-fuse-evaluator/README.md)
- [SiLR: Structure-Preserving Admission and Process Reward for LLM Tool Agents](../../../agent-research/2609.04629-silr/README.md)
- [RedEvoAgent: Automatic Red-Teaming Agent with Experience-Driven Skill Evolution](../../../agent-research/2608.27439-redevoagent/README.md)
- [Grounding AI Agents in Contracts: An Empirical Evaluation of Spec-Driven Test Generation](../../../agent-research/2608.17177-spec-driven-tests/README.md)
- [HarnessOpt-Bench: Evaluating LLMs at Harness Optimization](../../../agent-research/2608.06301-harnessopt-bench/README.md)
- [OSReward / OS-Shepherd](../../../agent-research/2607.28609-osreward/README.md)
- [FinanceHarness: Autonomous Financial Deep Research Framework](../../../agent-research/2607.27853-finance-harness-protocol/README.md)
- [AgentDebugX: An Open-Source Toolkit for Failure Observability, Attribution, and Recovery in LLM Agents](../../../agent-research/2607.18754-agentdebugx/README.md)
- [LogAct: Enabling Agentic Reliability via Shared Logs](../../../agent-research/2604.07988-logact/README.md)
- [TFRBench: A Reasoning Benchmark for Evaluating Forecasting Systems](../../../agent-research/2604.05364-tfrbench/README.md)
- [ConvApparel: A Benchmark Dataset and Validation Framework for User Simulators in Conversational Recommenders](../../../agent-research/2602.16938-convapparel/README.md)
- [CausalArmor: Efficient Indirect Prompt Injection Guardrails via Causal Attribution](../../../agent-research/2602.07918-causal-armor/README.md)
- [AIRS-Bench: a Suite of Tasks for Frontier AI Research Science Agents](../../../agent-research/2602.06855-airs-bench/README.md)
- [LifeAgentBench: Benchmarking LLMs for Long-Horizon, Cross-Dimensional Lifestyle Health Reasoning](../../../agent-research/2601.13880-lifeagentbench/README.md)
- [CoReflect: A Reflective Co-Evolution Framework for Improving Conversational Evaluation](../../../agent-research/2601.12208-coreflect/README.md)
- [SOPBench: Evaluating Language Agents at Following Standard Operating Procedures and Constraints](../../../agent-research/2503.08669-sopbench-protocol/README.md)
- [GAIA](../../../agent-research/2311.12983-gaia/README.md)
- [AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics](../../../agent-research/autoformbench/README.md)
- [XStack: A Benchmark for ML Repo Migration](../../../agent-research/2611.08472-xstack/README.md)
- [ReproBridge: Building Reproducibility into ML Research Artifacts](../../../agent-research/2611.08452-reprobridge/README.md)
- [ARE-bench: Benchmarking Agents&#x27; Research Ability in Real-World Researcher Sessions and Workspaces](../../../agent-research/2611.14364-are-bench/README.md)
- [AlphaProof Code: Verifying Signal&#x27;s Security at the Machine-Code Level](../../../agent-research/alphaproof-code/README.md)
- [MT-PingEval: Evaluating Multi-Turn Collaboration with Private Information Games](../../../agent-research/2602.24188-mt-pingeval/README.md)
- [Can Programs Replace LLM Judges? Executable Program Judges for Scalable and Efficient Relevance Labeling](../../../agent-research/2611.24849-execjudges/README.md)
- [SWE-sweep: Can Agents Autonomously Find and Fix Bugs?](../../../agent-research/2611.35250-swe-sweep/README.md)
- [MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses](../../../agent-research/2611.37957-multiverse-scoring/README.md)
- [Inductive Deductive Synthesis: Co-Evolving Code-and-Proof Generation](../../../agent-research/2605.23109-ids/README.md)
- [TAME: A Unified Acceptance Model for Self-Improvement Loops with Statistical Guarantees](../../../agent-research/2611.40416-tame/README.md)
- [When the Winner&#x27;s Curse Protects: Exact Update Audits After LLM Model Selection](../../../post-training/2611.41071-hybrid-certified/README.md)
- [Accurate Scientific Dataset Curation with Gemini](../../../agent-research/google-deepmind-20261201-scientific-dataset-curation/README.md)
- [Checking Scientific Citations with Antigravity](../../../agent-research/google-deepmind-20261130-citation-antigravity/README.md)
- [Pay Once, Certify Every Round: Anytime-Valid Verdicts for Self-Improving Programs](../../../agent-research/2611.41181-branchcert/README.md)
- [RankCert: Certifying Close Comparisons in AI Leaderboards with FDR-Controlled Deployment Decisions](../../../agent-research/2612.04061-rankcert/README.md)
- [CrossIRT: From Fragmented Agent Leaderboards to Transferable Process Signals](../../../agent-research/2612.04148-crossirt/README.md)
- [CreativeTrace: Benchmarking the Provenance of Ideas in Long Multi-Party Deliberation](../../../agent-research/2612.08376-creative-trace/README.md)
- [Robust LLM Evaluation with Boundedly Bad Judges: A Constrained Maximum Likelihood Approach](../../../agent-research/2604.03257-bounded-judge-cmle/README.md)
- [DRIC-Agent: Drift-Controlled Visual Benchmark Construction from Sparse Specifications](../../../agent-research/2610.08106-dric-control/README.md)
- [Say Shibboleth: Fingerprinting the LLMs and Harnesses Behind Agentic Attacks](../../../agent-research/2611.12386-shibboleth-metrics/README.md)
- [Can the Confidence and Decisions of System 1 Models Be Trusted? An Explainability and Perturbation Audit of Jev-Style Decision Models](../../../agent-research/2611.12521-s1-logit-shap/README.md)
- [Self-Induced Livelock in LLM Agent Harnesses](../../../agent-research/2612.29384-livelock-governor/README.md)
- [Chemically Grounded Agentic Molecular Structure Elucidation from Experimental NMR Data](../../../agent-research/2612.28288-google-nmr/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/agent-research/evaluation-and-reliability.md) · [返回全部精读卡片](../index.md)
