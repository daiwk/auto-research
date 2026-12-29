---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 教师更强仍可能教错：信息、兼容性与成功行为保护

[LLM 后训练](../index.md) · 更新 2026-12-29 · 65 篇主题资料 / 24 篇重点对照

教师的价值不只取决于总分。OPSD改变训练期可见信息，MOPD与逐token路由组织多教师，CSD先统一概率事件，SPOD保护学生已成功选择，VAD筛出可归于视觉证据的修正；这些约束要在模仿之前分别成立。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/post-training/teacher-and-context.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：教师来源：同参数特权视图或独立领域专家 · 组合粒度：按域、逐token路由、成功action保护 · 可比接口：同词表坐标或共同文本事件 · 信息归因：额外证据、语言先验与学生已会行为

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [OPSD](../../../post-training/2601.18734-opsd/README.md) · [原始来源](https://arxiv.org/abs/2601.18734)<br>章节：背景与主要改动、核心公式、复现边界 | 同一模型以两种条件分布充当师生，教师额外看已验证答案，学生自行生成无答案前缀。 | 额外信息仅限训练教师；本地候选双视图未复刻Qwen参数级训练。 |
| [MOPD](../../../post-training/2606.30406-mopd/README.md) · [原始来源](https://arxiv.org/abs/2606.30406)<br>章节：背景与主要改动、核心公式、复现边界 | 各域先独立训练RL教师，再在同一学生rollout上混合领域分布信号。 | 复用专家但共享学生仍可能出现域间干扰；本地确定性mini-suite不代表大模型能力融合。 |
| [Compatibility Matters: A Framework for Token-Level Teacher Selection in On-Policy Distillation](../../../post-training/2610.21234-token-teacher-selection/README.md) · [原始来源](https://arxiv.org/abs/2610.21234v1)<br>章节：背景与主要改动、核心公式、结果、代码映射与边界 | 每个学生前缀按置信、Hellinger距离或对齐特征距离选教师，软路由算术混合概率。 | 合适程度不等于教师更自信；异维特征不可直接相减。完整训练未复现，当前随机策略L1组件。 |
| [Beyond the Teacher: Understanding and Preserving Distillation Overshoot in Agentic On-Policy Distillation](../../../post-training/2610.25034-spod/README.md) · [原始来源](https://arxiv.org/abs/2610.25034v1)<br>章节：背景与主要改动、核心公式、结果、代码映射与边界 | 仅保护成功episode中教师原始完整action概率更低的decision，取消该处蒸馏并加软floor。 | 其余decision继续学，soft floor不保证共享参数下永不退化；完整Agent实验因成本未复现。 |
| [CSD: Common-Support Distillation for Cross-Tokenizer Knowledge Transfer](../../../post-training/2610.28895-csd/README.md) · [原始来源](https://arxiv.org/abs/2610.28895v1)<br>章节：背景与主要改动、核心公式、结果、代码映射与边界 | 先按字符区间与解码文本构造共同chunk事件，用链式概率及REST保留未匹配质量。 | 跨tokenizer不再假装同ID同含义，但事件覆盖受限；本地是不同小词表的对齐与梯度诊断。 |
| [VAD](../../../post-training/2607.28590-vad/README.md) · [原始来源](https://arxiv.org/abs/2607.28590)<br>章节：背景与主要改动、核心公式、复现边界 | 对比同一教师证据存在/移除视图，将原修正单侧投影到视觉方向后重建学生锚定目标。 | 操作性对比不证明所有修正皆真视觉因果；本地过程证据轴替代真实crop，未运行原视觉模型。 |
| [P²-MOPD: Accelerating Multi-Teacher On-Policy Distillation via Parameter Priors](../../../post-training/2611.03953-p2-mopd/README.md) · [原始来源](https://arxiv.org/abs/2611.03953v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 把冻结专家任务向量保留为可学习优化方向；自由学生权重与系数由同一更新前梯度共同推进，推理仍使用一个物化学生模型。 | 不只改变教师logit或合并初始点；未裁剪系数梯度、独立全局clip和零decay决定多步等价。完整MOPD模型/轨迹未复现，本地只验参数更新L1。 |
| [Stabilizing On-Policy Targeted Guidance in Agentic Reinforcement Learning](../../../post-training/2611.05266-targeted-guidance/README.md) · [原始来源](https://arxiv.org/abs/2611.05266v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 在失败Agent turn前加入文本反馈，以同权重反馈条件教师做完整词表reverse KL，并保留criterion的普通RL奖励。 | 只在失败处蒸馏，按整条响应token数归一；全部满足后恢复原RL。组件不提供实际judge、反馈有效性筛选或Agent轨迹，不能凭loss下降声称代码能力提高。 |
| [RAGCompass: Generalizable Retriever Routing via Reranking](../../../post-training/2611.05596-ragcompass/README.md) · [原始来源](https://arxiv.org/abs/2611.05596v1)<br>章节：核心公式、数据协议与代码映射 | RAGCompass 把每组检索证据交给同一个 reranker；将固定 reader 的离线答案 F1 软化为整组候选的监督分布，优化候选集 KL。 | 不需要检索器 ID 或相互不可比的置信度，但训练标签依赖固定 reader 与有参考答案的离线数据。推理只比较分数，不用真实 F1 或筛选 gap。 |
| [Bootstrapped On-Policy Distillation](../../../post-training/2611.13680-bopd/README.md) · [原始来源](https://arxiv.org/abs/2611.13680v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 先由reference-conditioned冻结M0构造中间M1，再冻结M1并移除reference，向从M0精确恢复、使用新optimizer的学生做teacher→student FKL。 | 不同于持续特权视图OPSD，reset的是学生与optimizer，教师则保留已学参数；本地仅真实FKL/handoff，不含LM rollout或原文未可审核的pointwise clipping。空作者仓库不记为已开源实现。 |
| [Which Successes Make Good References? Action-Sequence Alignment for Multi-Turn On-Policy Distillation](../../../post-training/2611.13135-lcs-reference-opd/README.md) · [原始来源](https://arxiv.org/abs/2611.13135v1)<br>章节：核心公式、数据协议与代码映射、结果、负控与边界 | 按同任务完整动作LCS选最兼容成功reference，free-target OT独立argmax且允许复用；只更新失败episode，无引用时reference-free，ALFWorld/tau3分别使用不同归一化。 | 不同于SPOD只在成功episode内保护teacher较不支持的action，这里整条成功轨迹不更新。LCS状态解释需要可恢复绕行，不是潜状态等价；本地没有Agent/OPD trainer，4500A100小时完整矩阵不复现。 |
| [Learning to Learn from Language Feedback with Social Meta-Learning](../../../post-training/2602.16488-social-meta-learning/README.md) · [原始来源](https://arxiv.org/abs/2602.16488)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、复现边界 | 把teacher反馈放进公开多轮历史，以成功轨迹student-only SFT或在线RL训练反馈利用，并另用Qpriming教提问。 | OPSD用特权教师分布监督学生前缀，SML让教师通过对话转移信息；两者的额外知识都不能泄漏给评测student。本地只实现SML离线目标。 |
| [Behavioral Canaries: Auditing Private Retrieved Context Usage in RL Fine-Tuning](../../../post-training/2604.22191-behavioral-canaries/README.md) · [原始来源](https://arxiv.org/abs/2604.22191v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射 | 用held-out clean/trigger文档对的canary序列logprob差测条件行为影响，再按独立训练策略统计。 | RAGCompass的答案F1只作离线路由蒸馏监督，运行时scorer不读gold；Canaries的配对目标属于审计测量，不能据此给actor答案，也不把有用证据或单次风格变化判作违规。 |
| [LEAF-OPD: Learning to Forget from Privileged Contexts via On-Policy Distillation](../../../post-training/2611.20674-leaf-opd/README.md) · [原始来源](https://arxiv.org/abs/2611.20674v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | SS1/SS0.5教师持续监督诊断、teacher-only privileged-context边界、forget/retain分离forward-KL。 | 二者都隔离额外教师上下文，但LCS提供任务兼容成功轨迹纠正失败；LEAF用非披露上下文让teacher压低目标事实概率，并用retain支路保留效用。 |
| [HINT-WAM: Hindsight-Informed Training for World Action Models](../../../post-training/2611.24789-hint-wam/README.md) · [原始来源](https://arxiv.org/abs/2611.24789v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 只收录同源hindsight teacher、学生ODE状态上的energy-score与BC anchor、成本和限制。无本地模型/算子/指标，不用静态动作样本替代真实WAM蒸馏。 | Video-OPSD用人工证据帧为文本token提供特权自教师监督；HINT-WAM的特权是示范未来，目标是动作chunk分布而非文本token，且teacher必须与学生同一backbone。旧Video-OPSD的证据视图checkpoint审计不等于HINT-WAM训练。 |
| [VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation](../../../post-training/2611.25069-visalloc/README.md) · [原始来源](https://arxiv.org/abs/2611.25069v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 训练用sample verdict过滤、显式logits上的同support top100+tail JSD、冻结prior与模板构建、有效位置分位数、完整OR/shared gates、定预算逆频率bonus、positive-only JSD和detached importance/correction。fp16/bf16在log-softmax、差值与分位数统计前升为fp32，float64保持精度；随机及有限±60000极值负控检查有限输出、冻结教师与有效学生梯度。没有全图VLM、几何裁剪器、教师答案判分、EMA模型更新、rollout或trainer；提供张量不等于执行这些核心网络。 | 已有VAG以视觉对比和教师修正的同号门控，给verifier的GRPO advantage加有界项；VisAlloc不以这个同号规则调制verifier，而是给正教师JSD分配连续base和守恒bonus。不能只因都使用双视图EMA教师就复用其loss或把VAG资料条目改成已实现。 |
| [Collect for Coverage, Replay with Evidence: Adaptive and Efficient On-Policy Distillation for Long-Horizon Agents](../../../post-training/2611.34756-care-opd/README.md) · [原始来源](https://arxiv.org/abs/2611.34756v1)<br>章节：核心公式、与已有方法的关系、结果、负控与边界 | 学生roll-in扩历史，teacher continuation验证、后见证据选turn与新响应confidence gate联合决定prefix replay；仍采用教师token reverse KL。仅review-only。 | TreeOPSD将共享树信用映射为冻结有界Bernoulli target以限制重复更新；CARE-OPD改变历史支持、回放turn和更新资格，不规定相同有限target。完成轨迹可用于训练selector，但未来结果不得暴露给学生。 |
| [The Teacher Is Already Inside: Self-Distilling Looped Language Models Beyond Their Last Loop](../../../post-training/2611.32452-elpsd/README.md) · [原始来源](https://arxiv.org/abs/2611.32452v1)<br>章节：核心公式、与已有方法的关系、结果、负控与边界 | 冻结原生looped模型初始第一/最后轮分布并外推，直接以标准最后轮为学生，精确全词表reverse KL，不用参考答案/外部teacher；本地只给定logits数学核。 | LoOPSD在普通模型中搜索重复层route，经validation挑teacher并交替刷新；ELPSD无route搜索，外推teacher不刷新。论文另名LoopOPD不能与已有LoOPSD混同；共同KL形式不代表teacher机制和采样路径相同。 |
| [When Teachers Follow Student Errors: Restoring Action-Level Self-Distillation](../../../post-training/2612.07712-react-opsd/README.md) · [原始来源](https://arxiv.org/abs/2612.07712v1)<br>章节：背景与主要改动、核心公式与数据隔离、结果、负控与边界、同主题比较与边界 | ReActOPSD 保留已经收集的响应，只有自主标记且检查通过时才给教师添加局部提示，Eq.7 按有效 token 的分差固定门权重。 | CARE-OPD 让后见教师选回放轮次并对新采样响应蒸馏。ReActOPSD 留住在线交互成本，但通过原轨迹中的标记有条件地改变教师取分。 |
| [Match While Alive: A Survival View of On-Policy Trajectory Distillation](../../../post-training/2612.12553-cox-opd/README.md) · [原始来源](https://arxiv.org/abs/2612.12553v2)<br>章节：同主题比较与边界 | Cox-OPD 按此前分差累计风险，缩放已采样轨迹的后续词元优势。 | ReActOPSD 的提示影响教师取分，依赖标记和校验层。Cox-OPD 重用缓存分差，依赖实际长度和显式风险模型。 |
| [Thanks for Failing: Better Test-Time Search from Wrong Attempts](../../../post-training/2612.21487-flex-failure/README.md) · [原始来源](https://arxiv.org/abs/2612.21487v1)<br>章节：同主题比较与边界 | React-OPSD 在反思标记下恢复动作级教师监督；FLEx 在测试时改变下一 token 预测，由之前失败提供对比。 | 失败 token 不要求更新 FLEx 权重。 |
| [CS-OPD: On-Policy Distillation with Calibrated Set Supervision](../../../post-training/2612.36722-cs-opd/README.md) · [原始来源](https://arxiv.org/abs/2612.36722v1)<br>章节：背景与主要改动、本地复现 | 负反馈只能告诉学生削弱哪个词。CS-OPD 先按照原始教师与采样学生的对数概率差分流，再让当前学生为一组支持不足的候选共同补足概率。正反馈仍走截断重要性比率。 | token_loss 以双精度分别计算事件与补集的对数质量。32 维合成 logits 检查一步下降和梯度一范数等于两倍绝对质量差。response_mean 保留有效的零贡献位置。没有采集模型轨迹。 |
| [A Few Advantage Signs Can Make or Break On-Policy Distillation](../../../post-training/2612.44503-opd-signs/README.md) · [原始来源](https://arxiv.org/abs/2612.44503v1)<br>章节：背景与主要改动、本地复现 | 学生在自己生成的轨迹上学习时，两位教师可能对同一 token 给出相反的更新方向。Signs 用参考教师与学生的对数概率差定位关键位置，再检验改动这些位置的符号会产生什么影响。 | 本地实现四种探针、两类随机对照、单位或裁剪权重、停止梯度和按有效 token 平均。CPU 小型二元语法学生重新采样并更新两次，未训练原模型。论文列出 https://github.com/NJUNLP/Signs ，2026-12-29 核验时 GitHub API 与项目页均返回 404，未能固定源码版本。 |
| [LiveOPD: Advantage Freshness Governs Stability in Asynchronous On-Policy Distillation](../../../post-training/2612.42984-live-opd/README.md) · [原始来源](https://arxiv.org/abs/2612.42984v1)<br>章节：背景与主要改动、本地复现 | 异步蒸馏时，采样模型和更新中的学生可能已不同。LiveOPD 只记录被采样 token 的旧概率和教师分数，用训练时的当前概率重算优势。 | CPU 对有效 token 求平均损失，用小词表枚举检验梯度分解。截断比只检查教师与学生一致时的零梯度。未实现异步服务或测量吞吐。 |

</div>

## 取舍分析 {#analysis}

### 先确认教师信号说的是同一件事

MOPD和token路由都可能混合多个教师，但域级组合与逐位置选择并不相同。若师生tokenizer不同，CSD还要求先构建解码文本等价事件，不能直接混合同坐标概率。OPSD则未必换更大模型，它利用额外条件提高教师信息量；这与增加独立专家是另一轴。

对照来源：[mopd](../../../post-training/2606.30406-mopd/README.md) · [token-teacher-selection](../../../post-training/2610.21234-token-teacher-selection/README.md) · [csd](../../../post-training/2610.28895-csd/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 教师修正应被审查，而不是自动全部接纳

SPOD指出学生成功动作也可能不符合教师偏好，保护粒度是具体action而不是整段成功episode。VAD进一步区分特权教师的修正来自视觉证据还是共享语言偏差。这两种约束分别审查“学生已有成功”与“教师证据来源”，不能只看teacher总分更高就跳过。

对照来源：[spod](../../../post-training/2610.25034-spod/README.md) · [vad](../../../post-training/2607.28590-vad/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 教师既给logit，也能给参数方向，但两条证据不能互换

MOPD组织领域教师在学生轨迹上的监督；P²-MOPD进一步把专家bank的任务向量保留为连续可学习方向。教师选择回答谁给token反馈，参数先验则还改变权重空间怎样走。自由B允许离开任务向量空间，系数学习低维方向，导出仍是单学生。原文采用的支持受限MOPD surrogate、同一未裁剪梯度和双通道optimizer时序都有独立合同，旧候选混合接口不能直接冒充该完整训练。

对照来源：[p2-mopd](../../../post-training/2611.03953-p2-mopd/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md)

### 特权上下文应作用在哪里，与有没有teacher同样重要

OPSD区分学生可见问题与teacher私有参考；Targeted Guidance把特权信息换成失败turn前的文本反馈，并只在这些轮次施加辅助reverse KL，同时保留普通criterion RL。稀疏门控选择梯度位置，整条response-token归一控制每条rollout的总体尺度，两者不能混成删token后重算均值。无失败时严格退化原RL是数值合同，不代表反馈已经通过有效性筛选或代码任务真的提升。

对照来源：[targeted-guidance](../../../post-training/2611.05266-targeted-guidance/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 额外信息进入教师条件，还是只定义训练标签？

OPSD 把验证解交给同权重教师，在学生前缀上给词表分布；Targeted Guidance 只在失败轮次插入判定反馈，再加上普通 RL 奖励。RAGCompass 的参考答案只在候选证据产生答案后计算离线 F1 标签，监督轴是整个候选集合，不是 token。三者都要防止把训练期可见的额外信息带到推理。

对照来源：[ragcompass](../../../post-training/2611.05596-ragcompass/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md) · [targeted-guidance](../../../post-training/2611.05266-targeted-guidance/README.md)

### 先构造可无参考使用的教师，与始终依赖特权视图是不同路径

OPSD让教师额外读取验证解，学生只见自身前缀；BOPD先把这种监督写入中间参数，再让无参考中间教师指导从初始checkpoint恢复的新学生。它不是把Stage I末尾学生继续训练，也不能把Stage I特权分数缓存成Stage II无参考监督。权重冻结不意味着在新学生前缀上预测恒定，必须保留阶段、上下文与参数状态三条来源。

对照来源：[bopd](../../../post-training/2611.13680-bopd/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 保护成功episode与保护成功里的特定action，更新集合不一样

LCS reference方法先排除全部成功学生episode，再为失败者选同任务引用并校正；SPOD仍可训练成功episode，只对teacher完整action概率低于student的decision取消KL并加软floor。前者还改变reference信息来源，后者改变action级监督。不能把二者统称success mask后混用分母、概率条件和更新门控，且训练用成功reference都不应暴露给被评估学生。

对照来源：[lcs-reference-opd](../../../post-training/2611.13135-lcs-reference-opd/README.md) · [spod](../../../post-training/2610.25034-spod/README.md)

### 特权知识经分布蒸馏还是经语言反馈，会改变训练与泄漏边界

OPSD的教师额外看验证答案，并在学生到达的前缀提供稠密分布。SML的student看teacher公开回复，外层才优化未来的互动方式；Qpriming合成训练问题时可用私有知识，不代表测试可读gold。成功student token屏蔽只是训练算子正确性，缺失完整对话与backbone时不能声称已学会问问题。

对照来源：[social-meta-learning](../../../post-training/2602.16488-social-meta-learning/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 检索证据有助回答，与证据是否进入后训练，是不同问题

RAGCompass从各检索器证据组带来的答案效用构造候选分布，训练可泛化的路由scorer；真实推理只用其分数选组，不能继续看参考答案。Behavioral Canaries则控制文档trigger、问题和答案前缀，观察已训练策略的目标风格概率变化，回答的是训练条件影响而非路由优劣。效用、数据使用权限和可测影响不能互相替代：许可取决于真实约定，弱行为信号也不是某份文档违规的证明。两者都必须保存离线标签与运行/审计接口的界线，并防止把重复题目当独立策略。

对照来源：[behavioral-canaries](../../../post-training/2604.22191-behavioral-canaries/README.md) · [ragcompass](../../../post-training/2611.05596-ragcompass/README.md)

### privileged context能不能也交给student？

不能。forget teacher读取非披露指令，student始终只读原问题和自身生成prefix；retain teacher不带该指令。将指令给学生会改变所研究的参数遗忘问题。 二者都隔离额外教师上下文，但LCS提供任务兼容成功轨迹纠正失败；LEAF用非披露上下文让teacher压低目标事实概率，并用retain支路保留效用。 本轮边界：SS1/SS0.5教师持续监督诊断、teacher-only privileged-context边界、forget/retain分离forward-KL。

对照来源：[leaf-opd](../../../post-training/2611.20674-leaf-opd/README.md) · [lcs-reference-opd](../../../post-training/2611.13135-lcs-reference-opd/README.md)

### 它与Video-OPSD的特权信息和输出相同吗？

Video-OPSD用人工证据帧为文本token提供特权自教师监督；HINT-WAM的特权是示范未来，目标是动作chunk分布而非文本token，且teacher必须与学生同一backbone。旧Video-OPSD的证据视图checkpoint审计不等于HINT-WAM训练。 完整方法需要真实backbone、未来teacher训练和学生ODE轨迹。原文测得8GPU×71.6小时；静态随机动作的energy-score公式不等于该训练链。因此只收录并审查DONE，无待验收GPU或自动重试。

对照来源：[hint-wam](../../../post-training/2611.24789-hint-wam/README.md) · [video-opsd](../../../post-training/2608.27065-video-opsd/README.md)

### VisAlloc与VAG都双视图，loss可以通用吗？

已有VAG以视觉对比和教师修正的同号门控，给verifier的GRPO advantage加有界项；VisAlloc不以这个同号规则调制verifier，而是给正教师JSD分配连续base和守恒bonus。不能只因都使用双视图EMA教师就复用其loss或把VAG资料条目改成已实现。 分位数和频率重分配只看有效且有负视图的位置；缺负视图的有效响应仍以weight1做基线蒸馏，padding损失与梯度为0。教师与权重构造必须冻结。半精度需在log-softmax和差值前升fp32，不能等溢出后再cast；float64保持精度。

对照来源：[visalloc](../../../post-training/2611.25069-visalloc/README.md) · [visually-attributable-opd](../../../post-training/2610.26856-vag/README.md)

### 后见选择样本不是构造有界蒸馏目标

实际重读TreeOPSD README，树共享要求完整历史、叶奖励使用sample std，冻结Bernoulli目标在达到和越过目标时分别零梯度与反向。CARE-OPD的定义性变化发生在collection/replay allocation/response acceptance；后见teacher看完整执行记录，学生只看原prefix，临时标识与未来证据必须剥离。用固定前40%或仅confidence gate会删掉关键selector，不能称忠实核心。原文32H200、128K/150turn和大规模SWE执行超预算，review-only终态，不建本地指标或evolve。

对照来源：[care-opd](../../../post-training/2611.34756-care-opd/README.md) · [treeopsd](../../../post-training/2610.23181-treeopsd/README.md)

### 额外计算视角要区分路由搜索、loop读数与外推目标

实际重读LoOPSD当前README，其教师来自重复连续层区间的搜索与验证，蒸馏学生仍用标准路径；不能把它等同ELPSD文中另一个LoopOPD。ELPSD在原生4loop模型的同一次冻结forward读第一/最后轮，外推分布后训练最后轮。w0与初始化同分布会使KL/梯度退化；理想化刷新且固定第一轮会按1+w复合log-odds，因而不能照搬LoOPSD的teacher刷新。局部response-balanced梯度与移动target负控不执行任何循环模型、路由选择或on-policy采样，也不将旧高成本条目重新放回队列。

对照来源：[elpsd](../../../post-training/2611.32452-elpsd/README.md) · [loopsd](../../../reproductions/2610.18162-loopsd/README.md)

### 后见反馈可以作用于样本选择或教师条件

CARE-OPD 用后见执行证据挑哪些历史 turn 应重新交给当前学生，未来证据不能出现在回放前缀。ReActOPSD 的后见证据用于改教师评分条件，学生必须已经独立产生待评分响应；合法提示不替换该动作，未触发决策仍保留静态指导。两者都维持学生视角隔离，但保留不同的互动成本和数值目标。

对照来源：[react-opsd](../../../post-training/2612.07712-react-opsd/README.md) · [care-opd](../../../post-training/2611.34756-care-opd/README.md)

### 教师上下文与轨迹信用的改动位置

ReActOPSD 有条件地重取带局部提示的教师分数。Cox-OPD 保留取分协议，从给定分差和实际长度计算每个更新位置的生存权重。即使同一位置原始分差相同，也可能因前缀不同获得不同信用。对照应该控制教师上下文、采样和训练预算，才能定位具体改动。

对照来源：[cox-opd](../../../post-training/2612.12553-cox-opd/README.md) · [react-opsd](../../../post-training/2612.07712-react-opsd/README.md)

### FLEx：从失败上下文反向外推 logits

FLEx 当前推理使用失败；React-OPSD 将反思成教师信号用于训练。 clean logits。使用失败路门槛会允许原本极不可信 token。 clean=-20、failed=100 的 token 仍可能被屏蔽。

对照来源：[flex-failure](../../../post-training/2612.21487-flex-failure/README.md) · [react-opsd](../../../post-training/2612.07712-react-opsd/README.md)

### 换教师与换监督粒度有什么区别？

MOPD 在学生前缀上混合多个领域教师的分布。CS-OPD 固定教师后把监督压到一个事件上，组内概率比例仍由学生决定。判断两者差异时要分别固定教师和前缀。

对照来源：[cs-opd](../../../post-training/2612.36722-cs-opd/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md)

### 当被测教师压低一个已采样 token 的概率时，Signs 和 CS-OPD 分别依据什么决定下一步更新？

Signs 比较参考与被测教师各自相对学生的优势方向，在关键冲突位置控制符号或权重。CS-OPD 观察教师候选集合的概率缺口，通过集合概率的二元散度处理负反馈。两者需要的教师信息粒度不同。

对照来源：[opd-signs](../../../post-training/2612.44503-opd-signs/README.md) · [cs-opd](../../../post-training/2612.36722-cs-opd/README.md)

### LiveOPD 和 CS-OPD 都修改蒸馏信号，分别需要保留什么信息？

LiveOPD 需要同一个已采样 token 的三个概率，解决基线滞后。CS-OPD 补充候选集合的概率质量，用于解释负反馈应该流向哪里。单个教师标量不足以重建集合。

对照来源：[live-opd](../../../post-training/2612.42984-live-opd/README.md) · [cs-opd](../../../post-training/2612.36722-cs-opd/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### OPSD师生权重相同，为什么不是让学生直接抄标准答案？ {#cross-same-weights-privileged-view}

??? note "展开答案与例子"

    **答案：** 两者条件不同：学生只读问题并生成自己的前缀，教师在训练时额外读已验证答案，再评分同一前缀。监督的是无特权条件下的学生分布。MOPD主要换独立领域教师，而非必须给学生额外上下文；无论哪种路径，都不能将训练参考答案接入正式学生预测输入。

    **教学例子：** 教学例子：教师知道解法来判断学生下一步，但学生生成时不能看到解法；给学生也加答案会变成另一种任务。

    对照来源：[opsd](../../../post-training/2601.18734-opsd/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md)

### 逐token教师路由能否直接平均不同tokenizer的同编号logits？ {#cross-mixture-events-before-probabilities}

??? note "展开答案与例子"

    **答案：** 不能。路由软混合的是相同事件上的概率，平均logits或logp通常是另一种组合；不同tokenizer还可能让同ID对应不同文本。CSD先做文本事件对齐，并保留REST质量，再比较分布。教师选择发生得再细，也不能代替概率事件具有共同含义。

    **教学例子：** 教学例子：编号17在一位教师是完整词，在学生是词片段，二者不能因编号相同就被相加当作一个候选。

    对照来源：[token-teacher-selection](../../../post-training/2610.21234-token-teacher-selection/README.md) · [csd](../../../post-training/2610.28895-csd/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md)

### 学生episode成功但教师不喜欢其中一个action，SPOD会停掉整段学习吗？ {#cross-success-not-whole-episode-freeze}

??? note "展开答案与例子"

    **答案：** 不会。SPOD依据成功位和完整action原始概率比较，只在符合条件的decision取消蒸馏并施加软floor，其他decision继续正常学。普通MOPD或OPSD并不自动拥有这一保护；教师偏好与已验证成功不一致时，需要明确决定如何保留已有行为。

    **教学例子：** 教学例子：三步任务里第二步虽不常见却有效，只保护第二步不代表第一、三步的教师修正也要全部丢弃。

    对照来源：[spod](../../../post-training/2610.25034-spod/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 给OPSD教师更多视觉证据，就能确定它的全部修正都来自看图吗？ {#cross-privilege-not-visual-attribution}

??? note "展开答案与例子"

    **答案：** 不能。教师还可能改变语言先验、风格或继承错误前缀。VAD用同教师、同学生前缀的证据存在/移除对比构造视觉方向，并投影原修正；这是额外的归因设计，不是增加特权输入自动带来的性质，本地代理也不能冒充真实视觉归因能力。

    **教学例子：** 教学例子：换成证据crop后教师更爱简短措辞，简短偏好不必来自图像；需要对照视图区分共享变化。

    对照来源：[opsd](../../../post-training/2601.18734-opsd/README.md) · [vad](../../../post-training/2607.28590-vad/README.md)

### P²-MOPD学到一个更大的专家系数，是否等于MOPD提高了该教师的token混合权重？ {#cross-parameter-prior-not-teacher-mixture}

??? note "展开答案与例子"

    **答案：** 不等同。参数先验系数乘的是固定权重任务向量，改变学生参数空间的更新方向；教师路由或混合系数作用于输出监督分布。P²-MOPD仍要由领域教师给学生轨迹评分，不能用一个方向系数替代反馈分布，也不能把两类系数拿来直接解释同一种置信度。

    **教学例子：** 教学例：沿医疗专家参数方向把alpha从0.25改为0.3，不等于每个token的医疗教师概率都从25%混到30%；神经网络的参数到输出映射并不线性。

    对照来源：[p2-mopd](../../../post-training/2611.03953-p2-mopd/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md)

### OPSD和Targeted Guidance都有额外教师上下文，能统一为整条轨迹的teacher KL吗？ {#cross-feedback-mask-not-global-privilege}

??? note "展开答案与例子"

    **答案：** 不能抹掉门控与归约。Targeted Guidance只在criterion失败的Agent turn施加student到冻结teacher的完整词表KL，分母仍是整条响应有效token，并保留普通RL奖励；普通OPSD的特权参考不自动包含这些局部失败合同。额外信息只允许进入训练教师，不能交给正式学生作为未来错误提示。

    **教学例子：** 教学例：100个响应token中只有1个失败token且KL为2，辅助量按2/100计算；把其余99个token删掉后平均会变成2，也不再是原门控强度。

    对照来源：[targeted-guidance](../../../post-training/2611.05266-targeted-guidance/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 两个检索候选的离线 F1 很接近，能否在 RAGCompass 推理时沿用 0.05 门槛？它和 OPSD 的特权信息有什么不同？ {#cross-ragcompass-offline-gap}

??? note "展开答案与例子"

    **答案：** 不能。门槛只用于筛选有参考答案的离线样本；推理用 reranker 或比较头的得分。OPSD 的特权解进入教师输入，改变词表预测；RAGCompass 的参考答案只定义候选标签，不输入候选 scorer。

    **教学例子：** 离线 F1 是 0.50 和 0.48 时，该样本不满足筛选门槛。部署时如果两个 scorer 分数是 0.2 和 0.7，仍选第二个；不能查真值 F1 重新筛选。

    对照来源：[ragcompass](../../../post-training/2611.05596-ragcompass/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### 把OPSD的teacher去掉reference，再继续原学生，等于BOPD吗？ {#cross-cross-bootstrap-teacher-versus-privileged-view}

??? note "展开答案与例子"

    **答案：** 不等于。BOPD的Stage II教师来自Stage I学得的中间模型，而学生精确恢复初始模型并新建optimizer；去reference只是其中一条条件变化。继续原学生或换回初始teacher都改变了方法。

    **教学例子：** 教学例：Stage I把权重1学到1.2。Stage II teacher用1.2、student用1、optimizer空状态；两者都用1.2只是继续训练，不是该handoff。

    对照来源：[bopd](../../../post-training/2611.13680-bopd/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### LCS failure-only和SPOD都保护成功，为什么不能复用同一个success mask？ {#cross-cross-whole-success-versus-action-protection}

??? note "展开答案与例子"

    **答案：** LCS跳过整个成功episode；SPOD还比较teacher/student的完整action概率，只保护满足条件的decision，其他位置继续蒸馏。因此mask粒度、归约和保留的loss都不同。

    **教学例子：** 教学例：一条成功episode中teacher对某动作比student更支持，SPOD可继续该动作KL；LCS方法仍跳过整条成功轨迹。

    对照来源：[lcs-reference-opd](../../../post-training/2611.13135-lcs-reference-opd/README.md) · [spod](../../../post-training/2610.25034-spod/README.md)

### OPSD和SML都让teacher有额外知识，就能把这些知识直接交给被评student吗？ {#cross-cross-colm-social-meta-learning}

??? note "展开答案与例子"

    **答案：** 不能。OPSD训练时以特权教师分布监督学生前缀；SML通过公开teacher回复提供反馈。两者都必须保留student观测边界，训练教师持有答案不意味着测试student可读gold。

    **教学例子：** 教学例：用答案生成训练提示，与在测试请求里放隐藏解题字段，是不同的数据流。

    对照来源：[social-meta-learning](../../../post-training/2602.16488-social-meta-learning/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

### RAGCompass找到更有用的检索证据，能否说明这些文档被允许用于RL训练，或已经被用于训练？ {#cross-cross-behavior-audit-versus-rm-memorization}

??? note "展开答案与例子"

    **答案：** 不能。它的离线F1监督衡量回答效用，运行时路由不读gold；使用权限来自真实约定，训练影响还需要独立审计。Behavioral Canaries测同策略的clean/trigger条件差，也不凭一项变化证明单文档违规。

    **教学例子：** 教学例：两组证据答案F1为0.8和0.5可形成路由监督，却不给文档使用许可；另一项canary logprob差0.1是条件影响观测，不是“该路由更好”或“该文件已被训练”的判决。

    对照来源：[behavioral-canaries](../../../post-training/2604.22191-behavioral-canaries/README.md) · [ragcompass](../../../post-training/2611.05596-ragcompass/README.md)

### 它与LCS的teacher-only reference相同吗？ {#cross-nov18-leaf-opd}

??? note "展开答案与例子"

    **答案：** 二者都隔离额外教师上下文，但LCS提供任务兼容成功轨迹纠正失败；LEAF用非披露上下文让teacher压低目标事实概率，并用retain支路保留效用。

    **教学例子：** 教学例：一个reference帮助正确完成任务；一个forget context要求不披露事实，目标方向并不相同。

    对照来源：[leaf-opd](../../../post-training/2611.20674-leaf-opd/README.md) · [lcs-reference-opd](../../../post-training/2611.13135-lcs-reference-opd/README.md)

### 它与Video-OPSD的特权信息和输出相同吗？ {#cross-nov19-hint-wam}

??? note "展开答案与例子"

    **答案：** 不同。Video-OPSD选择证据帧并蒸馏文本token；HINT-WAM读取示范未来并对动作chunk分布蒸馏，同backbone与teacher-only未来隔离是定义条件。

    **教学例子：** 教学例：对文本token加evidence权重不能训练6.02B WAM的动作ODE，也不会提供机器人成功率。

    对照来源：[hint-wam](../../../post-training/2611.24789-hint-wam/README.md) · [video-opsd](../../../post-training/2608.27065-video-opsd/README.md)

### VisAlloc与VAG都双视图，loss可以通用吗？ {#cross-nov20-visalloc}

??? note "展开答案与例子"

    **答案：** 不能。VAG保留verifier advantage并同号门控有界修正；VisAlloc对positive-teacher JSD做base/bonus权重，且bonus同时受prior、template、JSD门控制。

    **教学例子：** 教学例：在VisAlloc里teacher分布不变而bonus重分配会改JSD梯度份额；这不是在VAG的verifier优势上加奖励。

    对照来源：[visalloc](../../../post-training/2611.25069-visalloc/README.md) · [visually-attributable-opd](../../../post-training/2610.26856-vag/README.md)

### 后见选择了一个teacher turn，是否就给学生设定了有限更新终点？ {#cross-nov26-care-opd-boundary}

??? note "展开答案与例子"

    **答案：** 没有。CARE-OPD只是决定从哪个prefix生成新响应并是否蒸馏，其教师token reverse KL与TreeOPSD的冻结Bernoulli目标不同；选择本身既不等于目标半径，也不保证overshoot控制。

    **教学例子：** 教学例：把第60轮修复选进replay只规定采样位置；TreeOPSD则还给相对旧策略的turn分数一个明确target，达到后梯度归零。

    对照来源：[care-opd](../../../post-training/2611.34756-care-opd/README.md) · [treeopsd](../../../post-training/2610.23181-treeopsd/README.md)

### LoOPSD可交替刷新teacher，为什么不能直接给ELPSD也加相同刷新？ {#cross-nov27-elpsd-refresh}

??? note "展开答案与例子"

    **答案：** 两者teacher构造不同。LoOPSD重新搜索/验证重复层路径；ELPSD若由当前最后轮继续向外推，在论文固定第一轮的理想化精确拟合中会反复放大同一方向，失去固定target。

    **教学例子：** 教学例：w0.5的理想刷新三次将相对第一轮log-odds放大3.375倍；这不是另一次独立validation找到的重复层route。

    对照来源：[elpsd](../../../post-training/2611.32452-elpsd/README.md) · [loopsd](../../../reproductions/2610.18162-loopsd/README.md)

### 把教师的后见提示交给学生用来回放同一轮，会保留这两种方法的因果顺序吗？ {#cross-cross-dec08-react-opsd}

??? note "展开答案与例子"

    **答案：** 会破坏两种隔离。CARE-OPD 的学生只有保留的原前缀；ReActOPSD 的学生先独立收集轨迹，后见提示只用于教师重打分。

    **教学例子：** 教学例：一次开门失败后才获知备用路径。训练时可用失败信息选回放轮次或给教师评分参考，不能把备用路径作为当时学生的观察。

    对照来源：[react-opsd](../../../post-training/2612.07712-react-opsd/README.md) · [care-opd](../../../post-training/2611.34756-care-opd/README.md)

### 当前分差相同的两个轨迹，在哪种方法下可因之前分差不同而出现不同信用？ {#cross-dec11-cox-opd-credit-timing}

??? note "展开答案与例子"

    **答案：** Cox-OPD 的当前权重包含此前的风险。ReActOPSD 的条件提示由标记与校验的协议决定。

    **教学例子：** 两条长度 4 的轨迹在第三个词元分差相同，提高其中一条第二词元的偏差即可降低其第三词元权重。

    对照来源：[cox-opd](../../../post-training/2612.12553-cox-opd/README.md) · [react-opsd](../../../post-training/2612.07712-react-opsd/README.md)

### FLEx 与 React-OPSD 的更新时间？ 如何用固定输入核对该差异？ {#cross-cross-closure-flex-failure}

??? note "展开答案与例子"

    **答案：** FLEx 当前推理使用失败；React-OPSD 将反思成教师信号用于训练。 clean logits。使用失败路门槛会允许原本极不可信 token。

    **教学例子：** 失败 token 不要求更新 FLEx 权重。 clean=-20、failed=100 的 token 仍可能被屏蔽。

    对照来源：[flex-failure](../../../post-training/2612.21487-flex-failure/README.md) · [react-opsd](../../../post-training/2612.07712-react-opsd/README.md)

### 换教师与换监督粒度有什么区别？ {#cross-dec26-cs-opd}

??? note "展开答案与例子"

    **答案：** MOPD 在学生前缀上混合多个领域教师的分布。CS-OPD 固定教师后把监督压到一个事件上，组内概率比例仍由学生决定。判断两者差异时要分别固定教师和前缀。

    **教学例子：** 目标为 0.6，当前为 0.8 时，继续增大概率会提高 KL。

    对照来源：[cs-opd](../../../post-training/2612.36722-cs-opd/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md)

### 当被测教师压低一个已采样 token 的概率时，Signs 和 CS-OPD 分别依据什么决定下一步更新？ {#cross-dec29-opd-signs}

??? note "展开答案与例子"

    **答案：** Signs 比较参考与被测教师各自相对学生的优势方向，在关键冲突位置控制符号或权重。CS-OPD 观察教师候选集合的概率缺口，通过集合概率的二元散度处理负反馈。两者需要的教师信息粒度不同。

    **教学例子：** 关键冲突中两正一负，就从所有冲突中无放回抽两正一负。

    对照来源：[opd-signs](../../../post-training/2612.44503-opd-signs/README.md) · [cs-opd](../../../post-training/2612.36722-cs-opd/README.md)

### LiveOPD 和 CS-OPD 都修改蒸馏信号，分别需要保留什么信息？ {#cross-dec29-live-opd}

??? note "展开答案与例子"

    **答案：** LiveOPD 需要同一个已采样 token 的三个概率，解决基线滞后。CS-OPD 补充候选集合的概率质量，用于解释负反馈应该流向哪里。单个教师标量不足以重建集合。

    **教学例子：** 同为 0.3 的目标概率可能对应完全不同的长尾。

    对照来源：[live-opd](../../../post-training/2612.42984-live-opd/README.md) · [cs-opd](../../../post-training/2612.36722-cs-opd/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-29** · LiveOPD 需要同一个已采样 token 的三个概率，解决基线滞后。CS-OPD 补充候选集合的概率质量，用于解释负反馈应该流向哪里。单个教师标量不足以重建集合。

涉及：[live-opd](../../../post-training/2612.42984-live-opd/README.md)

**2026-12-29** · Signs 比较参考与被测教师各自相对学生的优势方向，在关键冲突位置控制符号或权重。CS-OPD 观察教师候选集合的概率缺口，通过集合概率的二元散度处理负反馈。两者需要的教师信息粒度不同。

涉及：[opd-signs](../../../post-training/2612.44503-opd-signs/README.md)

**2026-12-26** · MOPD 在学生前缀上混合多个领域教师的分布。CS-OPD 固定教师后把监督压到一个事件上，组内概率比例仍由学生决定。判断两者差异时要分别固定教师和前缀。

涉及：[cs-opd](../../../post-training/2612.36722-cs-opd/README.md)

**2026-12-18** · React-OPSD 在反思标记下恢复动作级教师监督；FLEx 在测试时改变下一 token 预测，由之前失败提供对比。

涉及：[flex-failure](../../../post-training/2612.21487-flex-failure/README.md) · [react-opsd](../../../post-training/2612.07712-react-opsd/README.md)

**2026-12-11** · 补入已有教师分数的前缀风险加权，对照提示介入教师取分。

涉及：[cox-opd](../../../post-training/2612.12553-cox-opd/README.md) · [react-opsd](../../../post-training/2612.07712-react-opsd/README.md)

**2026-12-08** · 补入 ReActOPSD 的反思标记提示路由与 Eq.7 数值诊断，对照 CARE-OPD 的后见回放与当前学生重采样。

涉及：[react-opsd](../../../post-training/2612.07712-react-opsd/README.md) · [care-opd](../../../post-training/2611.34756-care-opd/README.md)

**2026-11-27** · 实际重读LoOPSD README并对照ELPSD固定v1 Section3/AppendixA，新增路由搜索与固定loop外推teacher的界线，明确LoOPSD/LoopOPD名称差异、w0退化、理想化刷新负控及response-balanced归约。只实现CPU logits核，完整8GPU训练成本DONE；不重开旧高成本计划。

涉及：[elpsd](../../../post-training/2611.32452-elpsd/README.md) · [loopsd](../../../reproductions/2610.18162-loopsd/README.md)

**2026-11-26** · 实际重读TreeOPSD README与CARE-OPD固定v1 Section3/AppendixB，增加有界目标与后见样本分配的区分、未来证据隔离要求及不可用固定selector代替的界线。CARE-OPD完整32H200流程成本过高不复现，review DONE；无本地代码/指标/GPU/evolve。

涉及：[care-opd](../../../post-training/2611.34756-care-opd/README.md) · [treeopsd](../../../post-training/2610.23181-treeopsd/README.md)

**2026-11-20** · 训练用sample verdict过滤、显式logits上的同support top100+tail JSD、冻结prior与模板构建、有效位置分位数、完整OR/shared gates、定预算逆频率bonus、positive-only JSD和detached importance/correction。fp16/bf16在log-softmax、差值与分位数统计前升为fp32，float64保持精度；随机及有限±60000极值负控检查有限输出、冻结教师与有效学生梯度。没有全图VLM、几何裁剪器、教师答案判分、EMA模型更新、rollout或trainer；提供张量不等于执行这些核心网络。 完整实验成本过高不复现；组件不构成能力晋级。

涉及：[visalloc](../../../post-training/2611.25069-visalloc/README.md) · [visually-attributable-opd](../../../post-training/2610.26856-vag/README.md)

**2026-11-19** · 只收录同源hindsight teacher、学生ODE状态上的energy-score与BC anchor、成本和限制。无本地模型/算子/指标，不用静态动作样本替代真实WAM蒸馏。 完整实验高成本不复现；组件或资料不构成能力晋级。

涉及：[hint-wam](../../../post-training/2611.24789-hint-wam/README.md) · [video-opsd](../../../post-training/2608.27065-video-opsd/README.md)

**2026-11-18** · SS1/SS0.5教师持续监督诊断、teacher-only privileged-context边界、forget/retain分离forward-KL。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[leaf-opd](../../../post-training/2611.20674-leaf-opd/README.md) · [lcs-reference-opd](../../../post-training/2611.13135-lcs-reference-opd/README.md)

**2026-11-13** · 改为同卡片RAGCompass的离线效用监督与条件行为审计对照，明确gold只用于离线目标、文档许可与单文档证明边界。

涉及：[behavioral-canaries](../../../post-training/2604.22191-behavioral-canaries/README.md) · [ragcompass](../../../post-training/2611.05596-ragcompass/README.md)

**2026-11-13** · 补入social-meta-learning历史遗漏，把teacher反馈放进公开多轮历史，以成功轨迹student-only SFT或在线RL训练反馈利用，并另用Qpriming教提问。 OPSD用特权教师分布监督学生前缀，SML让教师通过对话转移信息；两者的额外知识都不能泄漏给评测student。本地只实现SML离线目标。

涉及：[social-meta-learning](../../../post-training/2602.16488-social-meta-learning/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

**2026-11-12** · 补审LCS同任务引用选择，区分整episode失败过滤与SPOD完整action保护；保留free-target独立选择、双normalizer和teacher-only reference。仅CPU选择核，不用fixture冒充多轮Agent训练。

涉及：[lcs-reference-opd](../../../post-training/2611.13135-lcs-reference-opd/README.md)

**2026-11-12** · 补审BOPD，区分持续特权视图与两阶段无参考教师迁移，保留学生/optimizer重置及逐轨迹FKL；本地A100只验收loss/handoff，完整多GPU与长生成实验不复现。

涉及：[bopd](../../../post-training/2611.13680-bopd/README.md)

**2026-11-06** · 加入 RAGCompass 候选证据效用蒸馏，与 OPSD 和 Targeted Guidance 对读监督轴、反馈入口及离线筛选与部署分界。

涉及：[ragcompass](../../../post-training/2611.05596-ragcompass/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md) · [targeted-guidance](../../../post-training/2611.05266-targeted-guidance/README.md)

**2026-11-05** · 补入P²-MOPD参数先验双通道和Targeted Guidance失败turn反馈；对照MOPD教师监督与OPSD特权上下文，保留独立更新方向、原分母及完整实验高成本未复现边界。

涉及：[p2-mopd](../../../post-training/2611.03953-p2-mopd/README.md) · [targeted-guidance](../../../post-training/2611.05266-targeted-guidance/README.md) · [mopd](../../../post-training/2606.30406-mopd/README.md) · [opsd](../../../post-training/2601.18734-opsd/README.md)

**2026-10-27** · 首版：比较特权自教师、多领域与逐token路由、CSD文本事件对齐、SPOD成功保护和VAD视觉归因；已阅47篇摘要，精读6篇。

覆盖 47 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 65 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [P²-MOPD: Accelerating Multi-Teacher On-Policy Distillation via Parameter Priors](../../../post-training/2611.03953-p2-mopd/README.md)
- [Stabilizing On-Policy Targeted Guidance in Agentic Reinforcement Learning](../../../post-training/2611.05266-targeted-guidance/README.md)
- [When to Follow the Teacher: Advantage-Based On-Policy Distillation](../../../post-training/2610.31563-aopd/README.md)
- [Edit, Don&#x27;t Imitate: Minimal-Edit On-Policy Distillation for Multimodal Reasoning](../../../post-training/2610.30231-minimal-edit-opd/README.md)
- [CSD: Common-Support Distillation for Cross-Tokenizer Knowledge Transfer](../../../post-training/2610.28895-csd/README.md)
- [Reinforcement Learning with Visually Attributable On-Policy Self-Distillation](../../../post-training/2610.26856-vag/README.md)
- [Correctness-Dependent Asymmetric Target Distributions for Self-Distillation Policy Optimization](../../../post-training/2610.25973-apsd/README.md)
- [Beyond the Teacher: Understanding and Preserving Distillation Overshoot in Agentic On-Policy Distillation](../../../post-training/2610.25034-spod/README.md)
- [Tree-Aware Posterior Distillation for Long-Horizon Agentic Reinforcement Learning](../../../post-training/2610.23181-treeopsd/README.md)
- [MultiAgent-OPD: End-to-End Training of Hierarchical Multi-Agent Systems with On-Policy Distillation](../../../post-training/2610.23234-multiagent-opd/README.md)
- [Waypoint-OPD: Transferring RL-Induced Policy Shifts via Gated On-Policy Distillation](../../../post-training/2610.21601-waypoint-opd/README.md)
- [Compatibility Matters: A Framework for Token-Level Teacher Selection in On-Policy Distillation](../../../post-training/2610.21234-token-teacher-selection/README.md)
- [Training-Free On-Policy Distillation](../../../post-training/2610.22236-tf-opd/README.md)
- [Learning from Unverified Peers via Shared Residual Distillation](../../../post-training/2610.22080-shared-residual-distillation/README.md)
- [OPRD: On-Policy Reminder Distillation for Long-Horizon Coding Agents](../../../post-training/2610.21496-oprd-reminder/README.md)
- [EliteReplay: Preserving Diverse Solutions in RL Post-Training via Quality-Diversity Search](../../../post-training/2610.22290-elite-replay/README.md)
- [Condition-Contrastive Extrapolation for On-Policy Distillation of Language Models](../../../post-training/2610.21195-cce-opd/README.md)
- [Failure Is the Mother of Success: Recovering Supervision with Grounding Hindsight](../../../post-training/2610.21018-rshd/README.md)
- [LoOPSD: On-Policy Self-Distillation with Looped Teachers](../../../reproductions/2610.18162-loopsd/README.md)
- [Beyond Domain-Routed Supervision: Cross-Teacher Guarding for Multi-Teacher On-Policy Distillation](../../../reproductions/2610.13521-road-mopd/README.md)
- [CAST: Credit Alignment for Cross-Tokenizer On-Policy Distillation](../../../reproductions/2610.13257-cast-opd/README.md)
- [Which Skill to Distill? SGUID: Selecting a Compact Skill Bank for Model–Skill Co-Evolution](../../../post-training/2610.12367-sguid/README.md)
- [MetaOPD: Meta-Learned Token Weighting for On-Policy Distillation](../../../post-training/2610.11989-meta-opd/README.md)
- [Where-OPD: Spatially Guided On-Policy Self-Distillation of MLLMs with Synthetic Scenes](../../../post-training/2610.02117-where-opd/README.md)
- [The Weakest Link: Distilling LLM Reasoning with Worst-Case Constrained Reinforcement Learning](../../../post-training/2610.00332-weakest-link/README.md)
- [PR-OPD: Privileged Representation On-policy Self-Distillation for Agentic Reinforcement Learning](../../../post-training/2609.36642-pr-opd/README.md)
- [From Dissonance to Orchestration: Teacher Intervention in On-Policy Distillation](../../../post-training/2609.37510-maestro/README.md)
- [LEGO-OPD: Factorized Teacher Composition for Multimodal On-Policy Distillation](../../../post-training/2610.00333-lego-opd/README.md)
- [AdviSD: Learning to Advise Frontier LLMs via Targeted Multi-Turn Self-Distillation](../../../post-training/2609.38142-advisd/README.md)
- [Learning from Teacher Continuations at Student States](../../../post-training/2609.36246-olive/README.md)
- [MAS-OPD: On-Policy Distillation for Multi-Agent Systems](../../../post-training/2609.34234-mas-opd/README.md)
- [OPD-Aha: From Linguistic Momentum to Visual Reflection in Multimodal On-Policy Distillation](../../../post-training/2609.16459-opd-aha/README.md)
- [Negative Self-Distillation: Learning to Reason by Avoiding Flaws](../../../post-training/2609.11699-nsd/README.md)
- [CompassOPD: Cross-Family On-Policy Distillation via Within-Family Likelihood Shifts](../../../post-training/2609.10154-compass-opd/README.md)
- [Eliciting Weak-to-Strong Generalization with On-Policy Reverse Distillation](../../../post-training/2609.08798-oprd/README.md)
- [Boosting LLM Exploration via Weak-Model Guidance in RLVR](../../../post-training/2608.27420-weak-guide-rlvr/README.md)
- [Video-OPSD: Exploiting Privileged Visual Evidence for On-Policy Self-Distillation in Video Large Language Models](../../../post-training/2608.27065-video-opsd/README.md)
- [Preserving General Capabilities during Domain Specialization with Uncertainty-Calibrated MOPD](../../../post-training/2608.26735-uc-mopd/README.md)
- [Where to Look Matters: On-Policy Self-Distillation for Long-Video Understanding](../../../post-training/2608.25356-clue-opsd/README.md)
- [SMOPD: Multi-Reward Reinforcement Learning via Specialize-and-Merge Online Policy Distillation](../../../post-training/2608.03092-smopd/README.md)
- [Distill Where You Fail: Recovering Learning Signals of Negative RL-Groups from Adaptive Teacher Guidance](../../../post-training/2608.00782-rstg/README.md)
- [VAD](../../../post-training/2607.28590-vad/README.md)
- [Contrastive Reinforced Policy Optimization via Privileged Self-Distillation](../../../post-training/2607.28026-crpo/README.md)
- [Distilled RL](../../../post-training/2607.17247-distilled-rl/README.md)
- [ARMOR](../../../post-training/2607.10481-armor/README.md)
- [MOPD](../../../post-training/2606.30406-mopd/README.md)
- [POLARIS: Guiding Small Models to Write Long Stories](../../../post-training/2606.04095-polaris-hri/README.md)
- [OPCD](../../../post-training/2602.12275-opcd/README.md)
- [OPSD](../../../post-training/2601.18734-opsd/README.md)
- [RAGCompass: Generalizable Retriever Routing via Reranking](../../../post-training/2611.05596-ragcompass/README.md)
- [Bootstrapped On-Policy Distillation](../../../post-training/2611.13680-bopd/README.md)
- [Which Successes Make Good References? Action-Sequence Alignment for Multi-Turn On-Policy Distillation](../../../post-training/2611.13135-lcs-reference-opd/README.md)
- [Learning to Learn from Language Feedback with Social Meta-Learning](../../../post-training/2602.16488-social-meta-learning/README.md)
- [Behavioral Canaries: Auditing Private Retrieved Context Usage in RL Fine-Tuning](../../../post-training/2604.22191-behavioral-canaries/README.md)
- [LEAF-OPD: Learning to Forget from Privileged Contexts via On-Policy Distillation](../../../post-training/2611.20674-leaf-opd/README.md)
- [HINT-WAM: Hindsight-Informed Training for World Action Models](../../../post-training/2611.24789-hint-wam/README.md)
- [VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation](../../../post-training/2611.25069-visalloc/README.md)
- [Collect for Coverage, Replay with Evidence: Adaptive and Efficient On-Policy Distillation for Long-Horizon Agents](../../../post-training/2611.34756-care-opd/README.md)
- [The Teacher Is Already Inside: Self-Distilling Looped Language Models Beyond Their Last Loop](../../../post-training/2611.32452-elpsd/README.md)
- [When Teachers Follow Student Errors: Restoring Action-Level Self-Distillation](../../../post-training/2612.07712-react-opsd/README.md)
- [Match While Alive: A Survival View of On-Policy Trajectory Distillation](../../../post-training/2612.12553-cox-opd/README.md)
- [Thanks for Failing: Better Test-Time Search from Wrong Attempts](../../../post-training/2612.21487-flex-failure/README.md)
- [CS-OPD: On-Policy Distillation with Calibrated Set Supervision](../../../post-training/2612.36722-cs-opd/README.md)
- [A Few Advantage Signs Can Make or Break On-Policy Distillation](../../../post-training/2612.44503-opd-signs/README.md)
- [LiveOPD: Advantage Freshness Governs Stability in Asynchronous On-Policy Distillation](../../../post-training/2612.42984-live-opd/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/post-training/teacher-and-context.md) · [返回全部精读卡片](../index.md)
