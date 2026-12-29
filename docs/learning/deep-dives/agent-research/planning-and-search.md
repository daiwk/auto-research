---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 规划先问何时见反馈，再问要不要展开搜索

[Agent](../index.md) · 更新 2026-12-29 · 26 篇主题资料 / 16 篇重点对照

ReAct 与 ReWOO 改变计划接收观察的时机，ToT 与 LATS 改变候选搜索组织，Jev Lookahead 把后继模拟交给代码，DRAGO 则检查形式计划是否忠实。它们处理不同的不确定性：步骤未知、路线选择、环境可达性与规格错误，不应以搜索次数或本地满分统一排名。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/agent-research/planning-and-search.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：计划在中间工具观察到来前还是之后生成 · 搜索单元是thought、环境动作还是完整计划 · 价值信号来自模型判断、真实执行还是符号探针 · 可恢复的分支与模拟状态是否有可靠隔离

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [ReAct](../../../agent-research/2210.03629-react/README.md) · [原始来源](https://arxiv.org/abs/2210.03629)<br>章节：背景与主要改动、核心公式、复现边界 | 推理、动作和真实观察交替，每轮据最新结果决定下一步。 | 适应中间变化，但历史和重复推理成本增长；本地经典mini使用确定性观察，不能当论文真实环境结果。 |
| [ReWOO](../../../agent-research/2305.18323-rewoo/README.md) · [原始来源](https://arxiv.org/abs/2305.18323)<br>章节：背景与主要改动、核心公式、复现边界 | Planner 先生成含证据变量的多步依赖，Worker 填工具结果，Solver 最后合成。 | 减少 Planner 重读观察，但异常可能使原计划不再适用；依赖变量仍限制并行，本地只验证解耦控制流。 |
| [Tree of Thoughts](../../../agent-research/2305.10601-tree-of-thoughts/README.md) · [原始来源](https://arxiv.org/abs/2305.10601)<br>章节：背景与主要改动、核心公式、复现边界 | 将可评价中间状态组成 thought tree，以 BFS/DFS 维护前沿并可回溯。 | 能撤销早期方向，却依赖中间评价；本地 workflow coherence 替代 LM value，不说明开放推理能力。 |
| [LATS](../../../agent-research/2310.04406-lats/README.md) · [原始来源](https://arxiv.org/abs/2310.04406)<br>章节：背景与主要改动、核心公式、复现边界 | 用 MCTS 组织行动、rollout 与价值回传，UCT 平衡已有回报和访问不足，失败生成反思。 | 真实 rollout 增加外部约束也消耗预算；本地以完整计划为叶，未运行原文 LM value 或 WebShop。 |
| [Code Owns the Simulation, Jev Owns the Evaluation](../../../agent-research/2610.01834-jev-lookahead/README.md) · [原始来源](https://arxiv.org/abs/2610.01834)<br>章节：背景与主要改动、核心公式、本地复现 | 逐动作克隆模拟后继，把新观察和新可用动作交给决策器比较进展。 | 依赖可信且隔离的 simulator；独立对象不保证 RNG/外部资源隔离。本地词法 provider 只是替身。 |
| [Repairing LLM-Generated Specifications with Deterministic Diagnosis](../../../agent-research/2610.22568-drago/README.md) · [原始来源](https://arxiv.org/abs/2610.22568)<br>章节：背景与主要改动、核心公式、本地复现与边界 | 以类型、契约、可达性和题意诊断定向修复形式规格，严格降低阻塞并防止删目标退化。 | 求解器只验证给定形式化，仍可能形式上可解却题意错误；本地是正前提 STRIPS 子集，完整多模型实验高成本未复现。 |
| [Budget-Aware Tool Use Enables Effective Agent Scaling](../../../agent-research/2511.17006-bats/README.md) · [原始来源](https://arxiv.org/abs/2511.17006)<br>章节：核心公式、数据协议与代码映射、结果、负控与边界 | 持续注入逐工具预算，并由外部SUCCESS/CONTINUE/PIVOT信号调节尝试；摘要清理历史但不补额度，任一工具耗尽结束。 | 统一token/工具账本是实际消耗而非预算上限；本地只有状态与费用核，没有语义规划、自验证、网页工具、答案judge或准确率结论。 |
| [DS-STAR: Data Science Agent via Iterative Planning and Verification](../../../agent-research/2509.21825-ds-star/README.md) · [原始来源](https://arxiv.org/abs/2509.21825)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、复现边界 | 以计划、代码和实际输出为条件显式检查语义充分性；不足时在追加与删除错误后缀之间路由，再生成一步。 | 比只追加步骤更能撤销错误依赖，但核心verifier/router依赖外部语义模型。本地仅验证回溯、数据流和预算，末轮未经验证的新稿不得计成功；商业完整评测未运行。 |
| [An AI system to help scientists write expert-level empirical software (ERA)](../../../agent-research/2509.06503-era-flat-puct/README.md) · [原始来源](https://arxiv.org/abs/2509.06503)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、高成本完整实验与边界 | 将所有已执行程序平铺竞争，用任务分数的归一化排名、整树均匀先验和祖先访问计数决定下一次代码变异。 | 不回传后代 rollout 均值，也不按根到叶递归选择；与 LATS 的行动轨迹、环境反馈及价值回传不是同一价值语义。外部执行、评分和数据隔离未在 CPU 算术核中实现，不能把节点数或夹具满分当成科研能力。 |
| [Analysis of Optimality of Large Language Models on Planning Problems](../../../agent-research/2604.02910-planning-optimality/README.md) · [原始来源](https://arxiv.org/abs/2604.02910v1)<br>章节：背景与主要改动、核心机制与公式、原文结果与限制、本地复现 | 只判断计划能否达到目标，会忽略大量无必要动作。论文把LLM规划评测从validity扩展到optimality，在Blocksworld和抽象P*任务中构造具有已知最优长度的课程，分析推理模型随着难度增长的计划冗余。 | LATS分配搜索与rollout预算来寻找行动轨迹；本组件不生成LLM计划，只验证外部计划及计算受限课程gap。搜索分高不能代替真实前置条件验证，合法性分也不能替代最优性。 |
| [Learning Steerable Clarification Policies with Collaborative Self-play](../../../agent-research/2512.04068-clarification-sgp/README.md) · [原始来源](https://arxiv.org/abs/2512.04068)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、复现边界 | 把猜测、澄清、多答案作为受数值成本条件化的动作，按解释均衡reward选序列后再选训练轨迹。 | ReAct据观察继续行动；SGP还问多一次沟通的收益是否抵成本。低成本时多问不等于高成本下也最优，本地选择器不具备对话语义能力。 |
| [LEAP: Supercharging LLMs for Formal Mathematics with Agentic Frameworks](../../../agent-research/2606.03303-leap-formal-math/README.md) · [原始来源](https://arxiv.org/abs/2606.03303)<br>章节：背景与主要改动、核心公式 | 用持久AND–OR DAG复用已验证lemma，交替非形式blueprint、Lean sketch、compiler反馈与语义分解review；保留v1日期并固定v3核查。 | DRAGO核查形式规格是否忠实且不退化；LEAP还要防止合法分解无进展。形式通过、有用搜索和原任务忠实是三个不同门，均不能把参考答案传给actor。 |
| [Reducing Inference Cost of Coding Agents with Timeout Cascades](../../../agent-research/2611.24324-timeout-cascades/README.md) · [原始来源](https://arxiv.org/abs/2611.24324v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验 | 小模型先做所有编程题；只有在时限内产生有效且通过测试的patch才直接结束。超时、空patch、语法错误或测试失败，都转给大模型。大模型从原始任务状态重新开始，不继承小模型的编辑、工具输出或推理。 | BATS在任务内显式维护逐工具预算并由外部verifier决定继续或换路；Timeout Cascades在模型尝试级别用完成时长与验证结果决定冷启动fallback。二者的预算、费用和能力证据不相同。 |
| [Kaer: Security-Aware Replanning for Multi-Agent Systems](../../../agent-research/2611.24839-kaer/README.md) · [原始来源](https://arxiv.org/abs/2611.24839v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验 | 不可信子Agent可把恶意指令夹在失败反馈里，诱导orchestrator授予新权限或改任务。Kaer不让自由文本失败报告进入planner，只传部署前固定的失败模板；planner用固定七种确定性算子修改尚未完成的子任务，最后重新验证任务及Agent策略。 | ReAct让自由文本推理与真实观察交替以调整下一步；Kaer针对多Agent失败反馈收窄重规划信息通道，并用静态策略约束修改。它不是把ReAct观察删掉就得到安全，也不判断成功输出真假。 |
| [RoLT: Robot Learning with Text](../../../agent-research/2612.30082-rolt-action/README.md) · [原始来源](https://arxiv.org/abs/2612.30082v1)<br>章节：背景与主要改动、本地复现 | RoLT 将未来的末端执行器轨迹编码为稀疏文本指令，沿用视觉语言模型的文本输出。LIBERO 编码把夹爪变化视为必须保留的关键帧。 | encode_actions 与 decode_actions 对 12 步带转折和夹爪变化的轨迹做往返，对照仅保留端点。解码位置线性插值、旋转球面插值。简化阈值针对舍入前的线性残差，不保证解码后误差上界。未执行视觉推理和机器人控制。 |
| [SOLAR-MA: Automated ReAct with Planning-Time Determinism and Bounded Repair](../../../agent-research/2612.41797-solar-ma/README.md) · [原始来源](https://arxiv.org/abs/2612.41797v1)<br>章节：背景与主要改动、本地复现 | 智能体刚读完一份文件，若下一步只需提取字段和拼接文本，模型还要逐步决策吗？SOLAR-MA 在需要判断时一次生成一小段有依赖关系的操作，运行器执行完这段计划，再把观察交回模型。 | 本地按拓扑顺序串行执行字符串工具、规则和合并节点。合成故障检验了超时重试、固定边上的整批替换、越界拒绝和其他分支结果保留。补丁由测试提供，未运行模型规划、工程师生成、并行资源调度或 GAIA。 |

</div>

## 取舍分析 {#analysis}

### 先规划完整依赖，还是等观察再决定

ReWOO 的变量引用说明它不是不看工具证据，而是不让 Planner 在每轮观察后重新生成整段思考；后续参数仍可由前序证据填入。ReAct 则让真实返回直接参与下一次选择，适合路径会随结果变化的任务。若工具步骤结构稳定，预规划可能减少重复输入；若异常会改变目标或可用操作，必须考虑重新决策路径。两者要按完整交付成本比较，不能只数 Planner 调用。

对照来源：[react](../../../agent-research/2210.03629-react/README.md) · [rewoo](../../../agent-research/2305.18323-rewoo/README.md)

### 搜索给机会，验证决定证据的含义

ToT 与 LATS 都扩展多个方向，但前者突出中间状态评价和前沿组织，后者还通过执行与访问统计回传反馈。Jev Lookahead 进一步要求代码模拟提供可观察后继，DRAGO 用符号探针检查规格。外部计算也不是万能 oracle：模拟器可能不隔离，求解器可能解了错误规格。比较搜索器时应先固定它能看到的证据及失败含义，再讨论树宽、深度和预算。

对照来源：[tree-of-thoughts](../../../agent-research/2305.10601-tree-of-thoughts/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md) · [jev-lookahead](../../../agent-research/2610.01834-jev-lookahead/README.md) · [drago](../../../agent-research/2610.22568-drago/README.md)

### 减少重复规划与有预算的自适应换路不是同一个轴

ReWOO把完整依赖计划交给Worker后再由Solver汇总，减少中间观察对Planner的反复打断；BATS让剩余额度持续参与模型决策，并通过语义自验证决定保留方向还是换路。因而开环分解与预算条件化是不同控制假设，可比较其成本记账和重启语义，但不能拿合成状态转换断言哪种真实任务更强。外部SUCCESS只表示该模块接受，不能读取gold把自检变成oracle。

对照来源：[bats](../../../agent-research/2511.17006-bats/README.md) · [rewoo](../../../agent-research/2305.18323-rewoo/README.md)

### 观察反馈不等于充分性证明，回溯也不等于状态重算

ReAct交替推理、工具动作与观察，适应新信息。DS-STAR额外把query、累计计划、代码与输出交给verifier判断是否足够，再决定追加还是删除错误后缀。删除计划后，原方法仍把上一输出给planner、上一代码给coder，它们是纠错上下文，不是已重算的前缀状态。完整执行和语义验证必须外置补齐；本地L1不得与ReAct已有隔离能力结果混排。

对照来源：[ds-star](../../../agent-research/2509.21825-ds-star/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### 程序质量排名与轨迹回报均值不能混为一种树价值

ERA 的节点是已执行程序，整树任意节点都可直接扩张；任务分数只转成相对排名供 PUCT 选择，访问更新不把子孙分数平均回传给祖先，最终仍按原始任务分数选优。LATS 以 MCTS 组织行动与 rollout，环境回报、价值统计及失败反思共同影响后续搜索。两者都需要外部反馈，却在搜索单元、单次成本和可见证据上不同。仓库 ERA 仅验证有限候选的选择算术，LATS 以完整计划为叶且未运行原文 LM value 或 WebShop；不应从这些局部结果宣布同预算科研能力胜负。公平比较必须先固定执行器、validation/test 隔离、失败费用和总预算。

对照来源：[era-flat-puct](../../../agent-research/2509.06503-era-flat-puct/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

### Planning Optimality：合法计划不等于最短计划：先区分干预对象和可用证据

LATS分配搜索与rollout预算来寻找行动轨迹；本组件不生成LLM计划，只验证外部计划及计算受限课程gap。搜索分高不能代替真实前置条件验证，合法性分也不能替代最优性。 `transition` 不接收gold计划；`score_plan` 只由独立evaluator调用。小于等于6块时另用独立BFS穷举四操作图，不调用公式，校验多种排列的最短距离。负控包括无法pickup非桌面块、同塔多个目标拒绝、合法但多绕两步的计划gap=1。不是LLM planner、VAL兼容实现或Agent能力成绩。

对照来源：[planning-optimality](../../../agent-research/2604.02910-planning-optimality/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

### 澄清的价值必须连同沟通成本与解释分布一起定义

ReAct让推理与工具观察交替，而SGP在存在私有意图的协作中显式训练行动形式。它先对解释均衡再选序列，避免只对好猜解释最优；数值成本还要与F1单位一致。两者都依赖真实模型产生有效观察或问题，本地满分控制检查不能相互排能力。

对照来源：[clarification-sgp](../../../agent-research/2512.04068-clarification-sgp/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### 形式验证只保证你表达的陈述，不保证表达得有用或正确

DRAGO的可解规格可能遗漏原任务目标，因此要求诊断和反退化。LEAP的Lean sketch即使类型正确，也可能将原命题换名作为子lemma，需要语义review指导进展。两个系统都将确定性检查与外部语义判断分开；本地STRIPS核或通用DAG都不能变成Lean证明与自然语言对齐的替代品。

对照来源：[leap-formal-math](../../../agent-research/2606.03303-leap-formal-math/README.md) · [drago](../../../agent-research/2610.22568-drago/README.md)

### Timeout Cascades：先试小模型，再从原始任务冷启动大模型

作者从固定mini-swe-agent的单模型运行轨迹模拟策略，不重新跑级联。500题用于模型能力图；只有466题有两模型完整匹配轨迹，供级联模拟。有效GPU小时按每题runtime乘独占GPU数，即使真实批量有并发也不摊销；它不是集群实际电表成本。边界覆盖时限恰好完成、零时限、早失败、失败测试、双模型失败及非正GPU数。负控确认不能只计大模型时长或摊销GPU数；success标签只在离线评测器，绝不作为真实Agent可见输入。

对照来源：[timeout-cascades](../../../agent-research/2611.24324-timeout-cascades/README.md) · [bats](../../../agent-research/2511.17006-bats/README.md)

### Kaer：有限失败通道与受策略约束的确定性重规划

计划每一步的能力必须同时属于执行Agent能力集和任务策略；数据依赖只能来自较早步骤，接收Agent必须被来源Agent的输出策略允许，除最终步骤外每个产物都要有后继消费者。RE-EXECUTE、REVISE-DIRECTIVE、RESCOPE、REASSIGN、INSERT、PRUNE、REWIRE按序作用在副本，已完成前缀不变。成功输出与progress报告不传planner，但可能影响执行Agent；这不是全链内容安全证明。测试拒绝模板里追加任意指令、Agent伪报no-close-out、改已完成步骤、前向/自依赖、未消费产物、违规输出流和能力升级；合法插入后必须rewire才能通过。模板仍可撒谎，只是影响范围有限；拒绝plan不证明任务能完成。

对照来源：[kaer](../../../agent-research/2611.24839-kaer/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### 稀疏动作如何保留时序？

ReAct 在动作后读取环境反馈再决策。RoLT 先提交一段带时长的动作，执行器插值恢复稠密控制。压短描述能减少指令数，无法单独说明遇到意外时多久重新规划。

对照来源：[rolt-action](../../../agent-research/2612.30082-rolt-action/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### ReAct 和 SOLAR-MA 如何决定下一次让模型介入的时机？一次文件读取失败时，哪些工作值得保留？

ReAct 通常在工具返回后重新决策，适合每条观察都会改变意图的任务。SOLAR-MA 把依赖明确的步骤交给运行器，能保留已完成的兄弟分支。若拿到文件后才知道该提取哪个字段，应在读取后结束当前计划段。

对照来源：[solar-ma](../../../agent-research/2612.41797-solar-ma/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### 第一步查到用户身份后才能查订单，ReWOO 还能预规划吗？与 ReAct 的真正差别在哪里？ {#cross-dependency-versus-adaptation}

??? note "展开答案与例子"

    **答案：** 能，ReWOO 可先写出第二步引用第一步证据变量，Worker 等真实值返回后填入参数；预规划不等于预知工具结果。差别在于 Planner 不被每次观察反复打断，而 ReAct 会据返回重新决定行动。若身份查询异常使后续流程必须换路线，预先依赖图不一定足够，仍需处理失败和重规划。

    **教学例子：** 教学例：先查 customer_id 再查订单可预写；如果返回“用户合并，需要人工确认”，就不是简单替换变量值能继续的情况。

    对照来源：[rewoo](../../../agent-research/2305.18323-rewoo/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### ToT 当前评价低的一条 thought，LATS 为什么可能仍给它一次 rollout？ {#cross-frontier-versus-rollout}

??? note "展开答案与例子"

    **答案：** 按层前沿选择可根据当前 value 剪枝，MCTS 的 UCT 则同时考虑已有 Q 和访问次数，少访问分支仍可能值得探索。外部 rollout 可能提供新回报，但不是免费纠正所有价值误判。比较应控制预算及评价器，不能把本地确定性 coherence 的搜索结果直接当成 LM value 或真实环境能力对照。

    **教学例子：** 教学例：一条路线看起来绕远，却可能打开关键资源；UCT 可因尚未尝试保留机会，固定前沿也可能已把它剪掉。

    对照来源：[tree-of-thoughts](../../../agent-research/2305.10601-tree-of-thoughts/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

### Jev 模拟显示动作能到达目标，DRAGO 求解器也说可解，为什么仍要核对用户原意？ {#cross-simulation-versus-specification}

??? note "展开答案与例子"

    **答案：** 两者验证的是已编码环境或规格中的后果。Jev Lookahead 需要模拟与真实状态一致且不泄露 reward/gold；DRAGO 需要形式规格忠实，不能通过删除目标获得可解。代码或求解器能排除某类错误，却无法自动保证自然语言需求已完整转成状态、约束和目标。

    **教学例子：** 教学例：用户要“送到A且保持低温”，规格只写“送到A”。模拟和求解都成功，仍没验证低温要求，因为它从未被编码。

    对照来源：[jev-lookahead](../../../agent-research/2610.01834-jev-lookahead/README.md) · [drago](../../../agent-research/2610.22568-drago/README.md)

### ReWOO省去多次Planner与BATS在矛盾后PIVOT，分别付出什么代价？ {#cross-cross-open-loop-versus-budget-conditioned-pivot}

??? note "展开答案与例子"

    **答案：** ReWOO的预先分解减少重复规划但要承担计划对后来证据不适配；BATS保留动态决策但要支付规划/验证开销，并在换路时保留真实已用预算。准确率与实际费用仍须完整隔离评测，不能用本地控制核决定胜者。

    **教学例子：** 教学例：ReWOO执行预排三步工具依赖；BATS用掉一次搜索后换路仍只剩两次额度，不能为了展示更好答案重置为三次。

    对照来源：[bats](../../../agent-research/2511.17006-bats/README.md) · [rewoo](../../../agent-research/2305.18323-rewoo/README.md)

### DS-STAR删掉错误步骤后，能否把上一输出当成正确前缀的执行结果？ {#cross-cross-plan-truncation-versus-execution-replay}

??? note "展开答案与例子"

    **答案：** 不能。上一输出是整份旧代码的结果，可能依赖错误后缀。原方法把它作为纠错信息继续条件化；控制核不声称已经回滚文件状态或重算数据。必须由真实coder/executor和独立verifier处理。

    **教学例子：** 教学例：错误join后的聚合值不会因删除计划文字自动消失，外部代码必须重新生成并执行。

    对照来源：[ds-star](../../../agent-research/2509.21825-ds-star/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### 给 ERA 和 LATS 都限制一百次扩张，就能公平比较哪一个更会探索吗？ {#cross-cross-flat-program-rank-versus-rollout-value}

??? note "展开答案与例子"

    **答案：** 不能。一项 ERA 扩张需要生成并执行新程序以获得任务分数；一项 LATS rollout 可能执行多步交互并更新价值及反思。计数单位不等于成本单位，整树排名也不等于轨迹回报均值。应先统一任务和可见证据，记录模型调用、执行费用及失败成本，再隔离验证选择与测试；本地机制核尚不能提供这类能力比较。

    **教学例子：** 教学例：一个程序评估训练模型两小时，另一个轨迹只执行四次廉价工具；都算一次扩张会掩盖预算差异。探索项选中的低访问候选，也不能未经独立评测就取代最高原始 validation 分数的候选。

    对照来源：[era-flat-puct](../../../agent-research/2509.06503-era-flat-puct/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

### 与LATS树搜索相比，这个组件解决了哪一层问题？ {#cross-nov13-colm-planning-optimality}

??? note "展开答案与例子"

    **答案：** LATS分配搜索与rollout预算来寻找行动轨迹；本组件不生成LLM计划，只验证外部计划及计算受限课程gap。搜索分高不能代替真实前置条件验证，合法性分也不能替代最优性。

    **教学例子：** LATS找到一个能完成任务的四步计划，而独立BFS发现两步解时，valid仍为真但gap=1。

    对照来源：[planning-optimality](../../../agent-research/2604.02910-planning-optimality/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

### ReAct执行更多推理与工具轮次，就等于SGP中更优的沟通策略吗？ {#cross-cross-colm-clarification-sgp}

??? note "展开答案与例子"

    **答案：** 不等于。ReAct根据观察继续行动；SGP还把准确性收益与澄清、篇幅的数值成本比较。只有在相同成本与解释分布下评价reward，轮次数才有可比意义。

    **教学例子：** 教学例：多问一句虽提高正确率，却可能在高提问成本的语音任务中降低reward。

    对照来源：[clarification-sgp](../../../agent-research/2512.04068-clarification-sgp/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### Lean接受sketch与DRAGO规划器找到plan，是否都可直接当作原任务完成？ {#cross-cross-nov15-leap-formal-math}

??? note "展开答案与例子"

    **答案：** 不能。前者可能仍依赖未证明且无简化的子lemma，后者可能求解了表达错误或弱化的规格。需要分别检查所有必要证明义务、有用进展和题意忠实度。

    **教学例子：** 教学例：把目标定理本身作为假设当然能推出目标，但并没有完成证明。

    对照来源：[leap-formal-math](../../../agent-research/2606.03303-leap-formal-math/README.md) · [drago](../../../agent-research/2610.22568-drago/README.md)

### 它和BATS的预算机制有什么不同？ {#cross-cross-nov19-timeout-cascades}

??? note "展开答案与例子"

    **答案：** BATS逐工具扣账并重规划；这里按模型尝试超时切换。工具额度省下不代表GPU小时下降，GPU小时下降也不保证用户等待更短。

    **教学例子：** 教学例：小模型多等一分钟可能省大模型计算，却让一个请求更慢。

    对照来源：[timeout-cascades](../../../agent-research/2611.24324-timeout-cascades/README.md) · [bats](../../../agent-research/2511.17006-bats/README.md)

### 它相对ReAct改变的是哪一层？ {#cross-cross-nov19-kaer}

??? note "展开答案与例子"

    **答案：** ReAct交替推理与动作观察；Kaer收窄多Agent失败通道并验证计划修改，目标是控制权劫持而非提升单步推理。

    **教学例子：** 教学例：能够根据新观察换路线，不代表不可信观察能授予新工具。

    对照来源：[kaer](../../../agent-research/2611.24839-kaer/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### 稀疏动作如何保留时序？ {#cross-dec26-rolt-action}

??? note "展开答案与例子"

    **答案：** ReAct 在动作后读取环境反馈再决策。RoLT 先提交一段带时长的动作，执行器插值恢复稠密控制。压短描述能减少指令数，无法单独说明遇到意外时多久重新规划。

    **教学例子：** 三帧位置依次为 0、80、100 毫米。仅留首尾会把中间帧还原为 50 毫米，偏差 30 毫米，超过 25 毫米阈值。保留中间帧才能表达先快后慢。

    对照来源：[rolt-action](../../../agent-research/2612.30082-rolt-action/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

### ReAct 和 SOLAR-MA 如何决定下一次让模型介入的时机？一次文件读取失败时，哪些工作值得保留？ {#cross-dec29-solar-ma}

??? note "展开答案与例子"

    **答案：** ReAct 通常在工具返回后重新决策，适合每条观察都会改变意图的任务。SOLAR-MA 把依赖明确的步骤交给运行器，能保留已完成的兄弟分支。若拿到文件后才知道该提取哪个字段，应在读取后结束当前计划段。

    **教学例子：** 配对中有 5 题仅自动化方案通过，0 题仅基线通过，双侧 p=0.0625。

    对照来源：[solar-ma](../../../agent-research/2612.41797-solar-ma/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-29** · ReAct 通常在工具返回后重新决策，适合每条观察都会改变意图的任务。SOLAR-MA 把依赖明确的步骤交给运行器，能保留已完成的兄弟分支。若拿到文件后才知道该提取哪个字段，应在读取后结束当前计划段。

涉及：[solar-ma](../../../agent-research/2612.41797-solar-ma/README.md)

**2026-12-26** · ReAct 在动作后读取环境反馈再决策。RoLT 先提交一段带时长的动作，执行器插值恢复稠密控制。压短描述能减少指令数，无法单独说明遇到意外时多久重新规划。

涉及：[rolt-action](../../../agent-research/2612.30082-rolt-action/README.md)

**2026-11-19** · 实现13种模板ID去重、四项计划策略检查、七种算子和INSERT/PRUNE依赖重编号；操作事务化，仅最终有效计划可返回。使用0-based位置，论文k对应本地k−1。本地严格拒绝任务策略外能力，没有实现原文单独的用户授权扩展、LLM planner、MCP gateway、重试调度或真实Cintra。 完整实验高成本不复现，不作能力证据。

涉及：[kaer](../../../agent-research/2611.24839-kaer/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

**2026-11-19** · Trace严格保存非负时长、GPU数量、有效patch与evaluator测试标签；cascade计算截断小模型费用、冷启动fallback和串行时延，evaluate仅接收完整匹配对。这里只处理合成轨迹数值，不调用模型、不运行SWE-bench、不做真实wall-clock路由，也不实现基于隐藏难度标签的oracle router。 完整实验高成本不复现，不作能力证据。

涉及：[timeout-cascades](../../../agent-research/2611.24324-timeout-cascades/README.md) · [bats](../../../agent-research/2511.17006-bats/README.md)

**2026-11-15** · 补入Google LEAP历史修订v3：区分形式有效、有用分解和题意忠实，保留6月首发与11月修订口径。

涉及：[leap-formal-math](../../../agent-research/2606.03303-leap-formal-math/README.md) · [drago](../../../agent-research/2610.22568-drago/README.md)

**2026-11-13** · 补入clarification-sgp历史遗漏，把猜测、澄清、多答案作为受数值成本条件化的动作，按解释均衡reward选序列后再选训练轨迹。 ReAct据观察继续行动；SGP还问多一次沟通的收益是否抵成本。低成本时多问不等于高成本下也最优，本地选择器不具备对话语义能力。

涉及：[clarification-sgp](../../../agent-research/2512.04068-clarification-sgp/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

**2026-11-13** · 补入固定Google COLM历史来源论文及L1组件，比较核心定义与证据边界；完整实验明确不复现，不把本地诊断当模型能力或Evolve改进。

涉及：[planning-optimality](../../../agent-research/2604.02910-planning-optimality/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

**2026-11-13** · 补入 Google ERA 历史锚点，区分全树程序排名 PUCT 与 LATS 轨迹 rollout/价值回传；保留 v1 访问初始化及最终原始分数选优。CPU 组件仅为机制证据，完整多任务科研搜索高成本不复现。

涉及：[era-flat-puct](../../../agent-research/2509.06503-era-flat-puct/README.md) · [lats](../../../agent-research/2310.04406-lats/README.md)

**2026-11-13** · 补入Google/KAIST DS-STAR历史漏项，区分语义充分性、计划回溯与真实执行状态；CPU三seed只验控制，完整商业Agent评测未复现，不能夸大为大训练。

涉及：[ds-star](../../../agent-research/2509.21825-ds-star/README.md) · [react](../../../agent-research/2210.03629-react/README.md)

**2026-11-12** · 补充预算条件化搜索与实际费用轴，区分BATS动态换路和ReWOO开环解耦；强调任一工具耗尽、换路保留用量和外部verifier非gold能力证据。

涉及：[bats](../../../agent-research/2511.17006-bats/README.md)

**2026-10-27** · 首版：比较反馈时机、thought与MCTS搜索、代码后继模拟和形式规格诊断，区分规划效率与验证证据。

覆盖 16 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 26 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [Repairing LLM-Generated Specifications with Deterministic Diagnosis](../../../agent-research/2610.22568-drago/README.md)
- [Janus: Enhancing Long-Horizon Autonomous Research with Co-Evolving World Models](../../../reproductions/2610.13194-janus/README.md)
- [Code Owns the Simulation, Jev Owns the Evaluation](../../../agent-research/2610.01834-jev-lookahead/README.md)
- [JevSpawn: Adaptive Agentic Inference through Compositional Action Spaces](../../../agent-research/2610.00437-jev-spawn/README.md)
- [Thinking Before Thinking: Scaling Agentic Inference Through Meta-Reasoning](../../../agent-research/2609.38147-meta-reasoning/README.md)
- [SAGE: Symbolic Action-Gating and Editing for LLM Task Planners](../../../agent-research/2609.34268-sage/README.md)
- [SearchAtlas: Analyzing Agentic Search Strategies via Evidential Query Graphs](../../../agent-research/2609.10901-searchatlas/README.md)
- [DeepRepro: State-Aware Subplanning for Paper-to-Code Reproduction in Evolving Repositories](../../../agent-research/2608.26557-deeprepro/README.md)
- [LoongReflect: Boosting Long-Horizon Reflection in Search Agents via Global Perspective Distillation](../../../agent-research/2608.11967-loongreflect/README.md)
- [ToolLIFT: Lifting Tool-Specific Trajectories into Function-Level Graphs for Generalizable Tool Planning](../../../agent-research/2608.03468-toollift/README.md)
- [HyperAgent: Planning and Acting over Tool-Schema Hypergraphs for Tool-Use LLM Agents](../../../agent-research/2608.02650-hyperagent/README.md)
- [Superintelligent Retrieval Agent: The Next Frontier of Agentic Retrieval](../../../agent-research/2605.06647-sira/README.md)
- [LATS](../../../agent-research/2310.04406-lats/README.md)
- [ReWOO](../../../agent-research/2305.18323-rewoo/README.md)
- [Tree of Thoughts](../../../agent-research/2305.10601-tree-of-thoughts/README.md)
- [ReAct](../../../agent-research/2210.03629-react/README.md)
- [Budget-Aware Tool Use Enables Effective Agent Scaling](../../../agent-research/2511.17006-bats/README.md)
- [DS-STAR: Data Science Agent via Iterative Planning and Verification](../../../agent-research/2509.21825-ds-star/README.md)
- [An AI system to help scientists write expert-level empirical software (ERA)](../../../agent-research/2509.06503-era-flat-puct/README.md)
- [Analysis of Optimality of Large Language Models on Planning Problems](../../../agent-research/2604.02910-planning-optimality/README.md)
- [Learning Steerable Clarification Policies with Collaborative Self-play](../../../agent-research/2512.04068-clarification-sgp/README.md)
- [LEAP: Supercharging LLMs for Formal Mathematics with Agentic Frameworks](../../../agent-research/2606.03303-leap-formal-math/README.md)
- [Reducing Inference Cost of Coding Agents with Timeout Cascades](../../../agent-research/2611.24324-timeout-cascades/README.md)
- [Kaer: Security-Aware Replanning for Multi-Agent Systems](../../../agent-research/2611.24839-kaer/README.md)
- [RoLT: Robot Learning with Text](../../../agent-research/2612.30082-rolt-action/README.md)
- [SOLAR-MA: Automated ReAct with Planning-Time Determinism and Bounded Repair](../../../agent-research/2612.41797-solar-ma/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/agent-research/planning-and-search.md) · [返回全部精读卡片](../index.md)
