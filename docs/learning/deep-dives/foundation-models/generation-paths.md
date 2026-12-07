---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 少做串行步骤：验证草稿与学习迭代不是同一条路

[基础模型](../index.md) · 更新 2026-12-07 · 20 篇主题资料 / 11 篇重点对照

推测解码用便宜提案换昂贵验证批次，精确校正可保持原 target 分布；扩散语言和数据空间迭代则改变生成轨迹或训练目标。比较时先问谁决定最终分布，再问每步做什么、跨步保留什么，以及 NFE 或接受长度能否转成真实时间收益。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/foundation-models/generation-paths.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：最终分布由原target验证还是由新训练目标决定 · 提案来自独立draft、多未来头或去噪状态 · 跨步骤共享的是KV、hidden carry还是固定噪声 · 成本看验证接受长度、网络前向数还是完整墙钟

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Fast Inference from Transformers via Speculative Decoding](../../../reproductions/2211.17192-speculative-decoding/README.md) · [原始来源](https://arxiv.org/abs/2211.17192)<br>章节：背景与主要改动、核心公式、复现边界 | draft 提出 token，target 批量验证，拒绝时按残差分布校正以保持 target 分布。 | 加速取决于提案成本与接受长度；本地 Markov LM 调用数不是大模型 GPU 延迟。 |
| [Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads](../../../reproductions/2401.10774-medusa/README.md) · [原始来源](https://arxiv.org/abs/2401.10774)<br>章节：背景与主要改动、核心公式、复现边界 | 在同一 backbone 上训练多个 future-token heads，构建候选树并集中验证。 | 减少独立 draft 部署负担，却需训练未来头和树验证；不能把“多头并行”本身当成任意采样规则的精确分布证明。 |
| [Windowed-MTP: Removing the Full-Context Draft-KV Tax at Million-Token Context](../../../reproductions/2607.21535-windowed-mtp/README.md) · [原始来源](https://arxiv.org/abs/2607.21535)<br>章节：背景与主要改动、核心公式、复现边界 | 只把 draft 的读取限制为 sink 与近期窗口，target 保持全历史及原验证规则。 | draft 便宜可能同时降低接受率；本地小模型一致性与 MPS 测量不代表百万上下文 B200 服务。 |
| [dQwen3.5: Adapting Hybrid Language Models into Bidirectional Diffusion Language Models](../../../foundation-models/2609.20751-dqwen35/README.md) · [原始来源](https://arxiv.org/abs/2609.20751)<br>章节：背景与主要改动、复现边界 | 把混合 attention/RNN 骨干改成双向传播，用掩码去噪训练为 diffusion LM。 | 改变条件结构与生成目标，需要重新训练；本地双向 kernel 诊断未加载原 9B 模型，不能当成无损 AR 加速。 |
| [On Trajectory-Aware Training for Masked Diffusion Language Models](../../../foundation-models/2609.37974-pumba/README.md) · [原始来源](https://arxiv.org/abs/2609.37974)<br>章节：背景与主要改动、核心公式、复现边界 | 沿自身 progressive-unmasking 轨迹展开连续步骤，carry 在窗口内传递并接受 BPTT。 | 训练窗口与截断控制计算和信用范围；本地只验 carry 梯度，不是 LLaDA-8B 少步能力复现。 |
| [Few-Step Generation via Data-Space Iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md) · [原始来源](https://arxiv.org/abs/2610.12102)<br>章节：背景与主要改动、核心公式、复现边界与 Evolve | 固定一份噪声，在数据预测空间反复精炼；仅当前 refinement 建生成器梯度，teacher/fake 给蒸馏方向。 | 步号不是 flow time，且目标不与语言模型相同；本地缩小图像模型三seed有正有负，像素特征距离不是 Inception FID。 |
| [Blurring the Block Boundaries: Overlapping Block Denoising for Efficient Diffusion Language Models](../../../foundation-models/2611.14387-b3/README.md) · [原始来源](https://arxiv.org/abs/2611.14387v1)<br>章节：核心公式、数据协议与代码映射、结果与复现边界 | 在兼容self-editing的扩散解码中重叠当前/未来两块，以块因果mask保护当前输出；用上一拍前沿左侧熵的跨块候选均值控制spawn。 | 门控不是扩散backbone，不能把AR模型直接变双向DLM；候选排除frontier、future-active阶段与EOS，并保留一拍滞后。局部注意力不变不证明整段分布不变、质量或TPS。 |
| [REAL Loss: Optimizing Real Expected Acceptance Length for Speculative Decoding](../../../foundation-models/2611.14399-real-loss/README.md) · [原始来源](https://arxiv.org/abs/2611.14399)<br>章节：核心公式、数据协议与代码映射、结果、负控与边界 | 从target采样轨迹以q/p构造真实接受分支质量，末步边缘化得到可微EAL训练目标；补充draft训练，不替代拒绝校正verifier。 | 原始投机解码关注保持target分布的推理正确性，REAL关注固定验证过程下如何训练draft；本地只测小张量期望与梯度，不训练35Btarget/完整drafter。 |
| [NarrowSpec: Draft Hidden Width Need Not Match the Target in Speculative Decoding](../../../foundation-models/2611.23835-narrow-spec/README.md) · [原始来源](https://arxiv.org/abs/2611.23835v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | 把DFlash/EAGLE-3的整个残差宽度设为目标的二分之一或四分之一，并从头训练窄草稿；边界adapter连接目标hidden和共享词表。DFlash输出adapter可与目标head相乘，EAGLE-3输入adapter可折进embedding。head数量和head维度保持不变，因此KV cache不因残差流变窄而自动缩小。 | LoopSpec改变looped模型的推测/验证流水线；NarrowSpec改变草稿网络的残差宽度，并保持目标verify不变。一个降低等待，一个减少草稿计算，不能用折叠等价证明任一方法的接受率。 |
| [Simple Endpoint Reward Finetuning](../../../foundation-models/2611.36026-serf/README.md) · [原始来源](https://arxiv.org/abs/2611.36026v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、同主题比较与边界、完整实验与成本决定 | 独立重噪当前端点，以一次端点奖励梯度加冻结reference形成velocity回归目标；CPU只验解析常速度flow与梯度隔离。 | Data-Space Iteration用固定原始噪声的数据预测精炼和teacher–fake DMD；SERF用fresh corruption与reward endpoint，不可仅因不反传前缀就互换。 |
| [Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs](../../../foundation-models/2612.06029-grid-masked-decoding/README.md) · [原始来源](https://arxiv.org/abs/2612.06029v1)<br>章节：背景与主要改动、核心公式与选位规则、论文离线与线上效果、同主题比较与边界 | GRID 对既有掩码扩散模型的 attention 图估计多跳耦合，决定哪些位置在本轮解掩，保持原模型的预测接口。 | dQwen3.5 改造双向混合骨干并重新训练。GRID 的电阻计算增加每步工作，减少步数能否抵消这一成本要在完整模型上另测。 |

</div>

## 取舍分析 {#analysis}

### 并行提案不等于改写目标分布

精确 speculative decoding 允许 draft 很不完美，因为 target 验证与残差校正负责最终分布；Windowed-MTP 因此可以只压 draft 上下文，把风险主要转为接受率与速度。Medusa 把提案放进 backbone 的多个未来头，仍要具体看验证和采样方式，不能仅凭树形并行宣称无损。核心边界是验证器的历史与规则是否保持，而非 draft 是否看到了全部信息。

对照来源：[speculative-decoding](../../../reproductions/2211.17192-speculative-decoding/README.md) · [windowed-mtp](../../../reproductions/2607.21535-windowed-mtp/README.md) · [medusa](../../../reproductions/2401.10774-medusa/README.md)

### 同样是多步，步之间的依赖不同

DQwen3.5 的步围绕掩码去噪，PUMBA 进一步让前一步 carry 对后续 loss 负责；Data-Space Iteration 的步则是在固定噪声下精炼数据预测，前缀 rollout 不建梯度。这些步骤不能按一个通用“迭代次数”直接比较，语言与图像任务的质量指标也不同。需要分别写清状态、条件与梯度跨越范围，再报告对应训练和推理成本。

对照来源：[dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md) · [pumba](../../../foundation-models/2609.37974-pumba/README.md) · [data-space-iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md)

### 改变模型的生成条件，与安排已有解码器何时工作是两层改动

dQwen3.5把混合attention/RNN骨干改成双向条件并用掩码去噪训练；B3在已有兼容扩散模型上安排两块重叠时机，不提供该模型本身。B3的块因果mask只保护当前块不读取未来草稿，不意味着未来块无需self-edit，也不是推测解码那种完整目标分布保持证明。应分别验收backbone、sampler与门控。

对照来源：[b3](../../../foundation-models/2611.14387-b3/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

### 推理接受比与训练路径比方向相反，但服务于同一接受质量

原始Speculative Decoding从draft q提出token，以min(1,p/q)接受并从[p−q]+校正，保证输出target分布。REAL的轨迹却由target p采样，用min(1,q/p)把其质量变成min(p,q)，训练更合适的draft。两者不是替代算法；错误交换比例会分别破坏推理分布或训练目标。一个loss在某点与代理值相同，也不能证明其梯度方向正确。

对照来源：[real-loss](../../../foundation-models/2611.14399-real-loss/README.md) · [speculative-decoding](../../../reproductions/2211.17192-speculative-decoding/README.md)

### NarrowSpec：缩窄整个草稿残差流，而不只是词表投影

LoopSpec改变looped模型的推测/验证流水线；NarrowSpec改变草稿网络的残差宽度，并保持目标verify不变。一个降低等待，一个减少草稿计算，不能用折叠等价证明任一方法的接受率。 两侧线性映射之间没有额外非线性或norm才能直接折叠。浮点结合顺序变化会改变舍入，不能要求bitwise一致；Q(WlmWout)一般不等于Q(Wlm)Wout，预先量化的head不能据此保证等价。

对照来源：[narrow-spec](../../../foundation-models/2611.23835-narrow-spec/README.md) · [loopspec](../../../foundation-models/2609.17184-loopspec/README.md)

### 省反传轨迹，不代表生成状态与训练信号相同

Data-Space Iteration把步号用于固定噪声下的数据预测精炼，只优化选定最后一步并用teacher–fake做DMD；SERF步内从当前ODE端点独立重噪，reference velocity加端点reward gradient构成固定target。前者学习分布匹配生成，后者做奖励后训练且用identity近似gradient transport。共享detach不会消除目标和条件分布差异。已有Data-Space A100缩比训练含负结果，不是本轮SERF的对照；SERF解析loss下降也不证明图像reward或SOC最优性，完整四GH200多臂评估高成本不复现。

对照来源：[serf](../../../foundation-models/2611.36026-serf/README.md) · [data-space-iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md)

### 模型前向与去噪位置提交分别影响生成轨迹

dQwen3.5 通过双向状态传播和掩码目标改变边缘预测的来源。GRID 利用预先给出的注意力构造掩码诱导子图，以超过阈值的多跳耦合限制低置信位置共同提交。能从三个节点的路径验证两跳冲突，但不能据此推导模型调用量、吞吐、质量或与 dQwen3.5 组合后的实际收益。

对照来源：[grid-masked-decoding](../../../foundation-models/2612.06029-grid-masked-decoding/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### Windowed-MTP 缩小 draft 窗口，为什么与直接缩小 target 窗口不是同一种质量承诺？ {#cross-draft-window-versus-target-window}

??? note "展开答案与例子"

    **答案：** 精确推测解码允许 draft 分布变化，只要 target 仍在原历史上验证并采用正确校正，最终仍由原 target 分布决定。若连 target 窗口也缩小，条件分布本身已经改变，就不能沿用同一承诺。代价上，draft 越便宜未必越快，因为接受长度可能下降，需要把两侧成本一起除以实际接受量。

    **教学例子：** 教学例：草稿忘了早期人名，target 可拒绝并纠正；若 target 也看不到该人名，验证就不再是原完整历史下的模型。

    对照来源：[windowed-mtp](../../../reproductions/2607.21535-windowed-mtp/README.md) · [speculative-decoding](../../../reproductions/2211.17192-speculative-decoding/README.md)

### Medusa 同时提议多个未来 token，与 DQwen3.5 多位置去噪，为什么不能直接视为同一种并行生成？ {#cross-future-heads-versus-denoising}

??? note "展开答案与例子"

    **答案：** Medusa 的未来头形成候选，backbone 验证决定接收哪些分支；DQwen3.5 则把混合骨干训练成双向掩码去噪模型，条件和训练目标都改变。前者主要重组原生成流程，后者学习新的生成过程。比较时需分别说明采样规则、训练投入和质量口径，不能用并行位置数推断输出分布等价。

    **教学例子：** 教学例：一次提出三个字后逐项核验，与一次填写多个空位后继续去噪，可能都有并行计算，却依赖不同上下文和接受机制。

    对照来源：[medusa](../../../reproductions/2401.10774-medusa/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

### PUMBA 与 Data-Space Iteration 都复用前一步结果，为什么训练梯度不能用同一规则处理？ {#cross-carry-gradient-versus-prefix-stopgrad}

??? note "展开答案与例子"

    **答案：** PUMBA 特意让窗口内梯度穿过 carry，使早期步骤学会为后续服务；Data-Space Iteration 对选定 refinement 的前缀 rollout 停止建图，只更新当前生成步骤，并冻结 teacher/fake 的生成器侧梯度。复用状态不自动规定可反传范围，混用会改变目标、内存成本和训练算法。

    **教学例子：** 教学例：把 PUMBA 每步 carry 全部 detach 会切断它要学的跨步信用；让数据空间前缀全部反传，也不再是已声明训练配方。

    对照来源：[pumba](../../../foundation-models/2609.37974-pumba/README.md) · [data-space-iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md)

### 给普通AR模型加B3的spawn gate，是否就得到了扩散语言模型？ {#cross-spawn-gate-not-diffusion-backbone}

??? note "展开答案与例子"

    **答案：** 没有。gate仅决定兼容扩散解码器何时开启未来块；还需要双向/块条件结构、去噪与self-editing sampler。dQwen3.5的模型改造和掩码训练属于另一层，不能由门控替代。

    **教学例子：** 教学例：CPU门控输入低熵并返回True，只是许可状态；它既没有预测下一个token，也不能把固定因果AR权重改成可以编辑未来块的模型。

    对照来源：[b3](../../../foundation-models/2611.14387-b3/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

### REAL训练用q/p，而投机解码推理用p/q，是否有一方写反了？ {#cross-cross-speculative-training-versus-serving-ratio}

??? note "展开答案与例子"

    **答案：** 没有。两者采样分布不同：训练先从p采样，推理先从q提案；各自乘截断比后都形成min(p,q)质量。不能脱离采样来源复用比值，末步边缘化与拒绝残差也分别属于训练估计和推理校正。

    **教学例子：** 教学例：p(A)=0.4、q(A)=0.8，训练p质量0.4乘1；推理q质量0.8乘0.5，均为0.4。

    对照来源：[real-loss](../../../foundation-models/2611.14399-real-loss/README.md) · [speculative-decoding](../../../reproductions/2211.17192-speculative-decoding/README.md)

### 与LoopSpec降低推理开销的方向有什么不同？ {#cross-nov19-narrow-spec}

??? note "展开答案与例子"

    **答案：** LoopSpec安排循环深度间的推测与验证；NarrowSpec减少草稿每次前向的残差宽度，不改变目标verify。

    **教学例子：** 教学例：较窄草稿仍可能因为接受长度变短而抵消每轮节省。

    对照来源：[narrow-spec](../../../foundation-models/2611.23835-narrow-spec/README.md) · [loopspec](../../../foundation-models/2609.17184-loopspec/README.md)

### SERF与Data-Space Iteration都不反传前缀，可以互换训练状态吗？ {#cross-cross-nov30-serf}

??? note "展开答案与例子"

    **答案：** 不能。Data-Space Iteration在固定原始噪声上精炼数据预测，以teacher–fake做DMD；SERF从当前端点抽新的时间/噪声，用端点奖励梯度加reference监督velocity。相同detach边界不意味着目标或状态相同。

    **教学例子：** 教学例：重复同一z改善一张预测，是data-space refinement；固定同一x1却换epsilon得到不同xt，是SERF的endpoint reuse。

    对照来源：[serf](../../../foundation-models/2611.36026-serf/README.md) · [data-space-iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md)

### 同一掩码模型只替换提交策略，哪些量需要重新测量？ {#cross-cross-dec07-grid-masked-decoding}

??? note "展开答案与例子"

    **答案：** 需要测解掩步数、模型前向次数和耗时、图计算开销与最终文本质量。每轮提交集合变化后，后续前向读到的上下文也会变化。

    **教学例子：** 教学例：一次提交两个相互依赖的填空可能省一步，却使次轮上下文包含错误词。只检查图耦合和掩码计数无法估计错误传播。

    对照来源：[grid-masked-decoding](../../../foundation-models/2612.06029-grid-masked-decoding/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-07** · 补入 GRID 的分量有效电阻与单步掩码提交诊断，区分已有扩散模型的选位规则与 dQwen3.5 的骨干转换及训练。

涉及：[grid-masked-decoding](../../../foundation-models/2612.06029-grid-masked-decoding/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

**2026-11-30** · Data-Space Iteration用固定原始噪声的数据预测精炼和teacher–fake DMD；SERF用fresh corruption与reward endpoint，不可仅因不反传前缀就互换。 本轮仅CPU L1机制核；完整实验高成本终态不复现，不作能力/Evolve证据。

涉及：[serf](../../../foundation-models/2611.36026-serf/README.md) · [data-space-iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md)

**2026-11-19** · LoopSpec改变looped模型的推测/验证流水线；NarrowSpec改变草稿网络的残差宽度，并保持目标verify不变。一个降低等待，一个减少草稿计算，不能用折叠等价证明任一方法的接受率。 本地组件合同和高成本不复现分别记录。

涉及：[narrow-spec](../../../foundation-models/2611.23835-narrow-spec/README.md) · [loopspec](../../../foundation-models/2609.17184-loopspec/README.md)

**2026-11-12** · 补入真实接受分支的EAL训练目标，将target采样q/p训练权重与draft提案p/q推理校正区分；A100三seed仅验证损失/梯度机制，完整训练成本过高不复现。

涉及：[real-loss](../../../foundation-models/2611.14399-real-loss/README.md)

**2026-11-11** · 加入B3，区分扩散backbone改造与已有解码器的重叠调度；核对前沿、一拍滞后、活动未来块及EOS保护。CPU门控不冒充DLM生成，完整16B/26B/100B吞吐矩阵不复现。

涉及：[b3](../../../foundation-models/2611.14387-b3/README.md) · [dqwen35](../../../foundation-models/2609.20751-dqwen35/README.md)

**2026-10-27** · 首版：比较精确草稿验证、多未来头、窗口draft、扩散语言与数据空间精炼，区分分布承诺、跨步状态和梯度范围。

覆盖 15 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 20 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [ASPIRE: Asynchronous Batch Self-Speculative Decoding](../../../foundation-models/2609.17943-aspire/README.md)
- [Few-Step Generation via Data-Space Iteration](../../../foundation-models/2610.12102-data-space-iteration/README.md)
- [DBLast: Dependent Block Drafting for Stochastic Speculative Decoding](../../../reproductions/2608.05448-dblast/README.md)
- [On the Design Space of Continuous Diffusion Language Models](../../../reproductions/2610.13834-doublecat-semicat/README.md)
- [dQwen3.5: Adapting Hybrid Language Models into Bidirectional Diffusion Language Models](../../../foundation-models/2609.20751-dqwen35/README.md)
- [ECHO: Early-layer Collaborative Hierarchical Orchestration with Bonus Logits in Speculative Decoding](../../../foundation-models/2609.17241-echo/README.md)
- [Designing Transformers for Continuous Diffusion Language Models](../../../foundation-models/2610.22330-langdit/README.md)
- [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](../../../foundation-models/2609.17184-loopspec/README.md)
- [Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads](../../../reproductions/2401.10774-medusa/README.md)
- [On Trajectory-Aware Training for Masked Diffusion Language Models](../../../foundation-models/2609.37974-pumba/README.md)
- [Efficient, Property-Aligned Fan-Out Retrieval via RL-Compiled Diffusion](../../../foundation-models/2603.06397-r4t/README.md)
- [Register Tokens for Bounded-State Reasoning in Diffusion Language Models](../../../foundation-models/2609.16372-register-tokens-dllm/README.md)
- [Fast Inference from Transformers via Speculative Decoding](../../../reproductions/2211.17192-speculative-decoding/README.md)
- [Time-Anchored Diffusion Language Models: Latent-Space Caching for Fast Generation](../../../foundation-models/2609.37924-tadm/README.md)
- [Windowed-MTP: Removing the Full-Context Draft-KV Tax at Million-Token Context](../../../reproductions/2607.21535-windowed-mtp/README.md)
- [Blurring the Block Boundaries: Overlapping Block Denoising for Efficient Diffusion Language Models](../../../foundation-models/2611.14387-b3/README.md)
- [REAL Loss: Optimizing Real Expected Acceptance Length for Speculative Decoding](../../../foundation-models/2611.14399-real-loss/README.md)
- [NarrowSpec: Draft Hidden Width Need Not Match the Target in Speculative Decoding](../../../foundation-models/2611.23835-narrow-spec/README.md)
- [Simple Endpoint Reward Finetuning](../../../foundation-models/2611.36026-serf/README.md)
- [Multi-Hop Attention Graph Sampling for Masked Diffusion LLMs](../../../foundation-models/2612.06029-grid-masked-decoding/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/foundation-models/generation-paths.md) · [返回全部精读卡片](../index.md)
