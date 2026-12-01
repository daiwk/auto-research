---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# 轨迹蒸馏：采样者、提案与散度方向分开看

[LLM 后训练](../index.md) · 更新 2026-12-01 · 51 篇主题资料 / 17 篇重点对照

“on-policy”描述监督发生在哪些状态，FKL/RKL/JSD描述在这些状态怎样比较分布。GKD和MiniLLM建立这两个轴，DrOPD、AP-OPD再调整纠错位置或强度，Semi-OPD与学习信号诊断则提醒：离线复用和残余损失各有不同含义。 MPOPD再把采样者变成可学习proposal：几何混合是提案target，学生仍向教师做RKL，二者不能混成同一个蒸馏分布。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/post-training/student-trajectory-distillation.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：状态来源：教师示范、当前学生、初始学生固定轨迹 · 比较几何：FKL覆盖、RKL寻模态、JSD路由 · 局部处理：增加纠正方向或缩放原监督 · 证据类型：训练目标、缓存合同、学习信号诊断

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [SpecOPD: Branch-Parallel On-Policy Distillation for Speculative Decoding](../../../post-training/2611.02846-specopd/README.md) · [原始来源](https://arxiv.org/abs/2611.02846v1)<br>章节：背景与主要改动、核心公式、结果、负控与边界 | 在固定reference anchors重新采当前draft私有历史，以共享trunk并行收集teacher分布，按overlap的prefix乘积优化接受长度surrogate。 | 改的是监督采集依赖与draft目标，不是普通学生RKL的同义写法；teacher全词表质量与predecessor readout必须保留。完整混合target训练/serving未复现，局部张量不证明加速。 |
| [GKD](../../../post-training/2306.13649-gkd/README.md) · [原始来源](https://arxiv.org/abs/2306.13649)<br>章节：背景与主要改动、核心公式、复现边界 | 让教师在学生实际生成的前缀上给分布监督，用student data fraction混合固定数据与on-policy状态。 | 改善状态覆盖并不指定唯一散度；本地候选支撑集未训练原文T5序列模型。 |
| [MiniLLM](../../../post-training/2306.08543-minillm/README.md) · [原始来源](https://arxiv.org/abs/2306.08543)<br>章节：背景与主要改动、核心公式、复现边界 | 在学生生成分布上优化RKL，并用teacher-mixed sampling、baseline和长度处理稳定估计。 | 偏向学生可承载的教师模态，可能弱化欠覆盖方向；本地为候选采样与梯度方向验证。 |
| [Divergence-Routed On-Policy Distillation for Language Models](../../../post-training/2610.19572-divergence-routed-opd/README.md) · [原始来源](https://arxiv.org/abs/2610.19572v1)<br>章节：背景与主要改动、核心公式、结果与验收 | 所有位置保留RKL，仅在高JS分歧位置增加FKL，以候选并集的PPO surrogate实施纠正。 | 路由支持教师高概率但学生少采到的候选，不等于全局改用FKL；完整训练未复现，微型在线更新为L1诊断。 |
| [Adaptive Pullback: Reweighting Supervision at Penalty Jumps in On-Policy Distillation](../../../post-training/2610.28194-ap-opd/README.md) · [原始来源](https://arxiv.org/abs/2610.28194v1)<br>章节：背景与主要改动、核心公式、结果、代码映射与边界 | 比较相邻块的原始惩罚统计，对突增后整块有符号监督统一回拉。 | 不增加教师前向，也不换符号；阈值并非校准显著性检验。完整实验成本过高未复现。 |
| [When Do We Need On-Policy Distillation? Distilling on Offline Student Rollouts Is Often Better](../../../post-training/2610.11291-semi-opd/README.md) · [原始来源](https://arxiv.org/abs/2610.11291)<br>章节：背景与主要改动、核心公式、代码映射与复现边界 | 固定初始学生轨迹与教师评分，但每步重算当前学生logp及优势。 | 省去重复采集，却不会自动覆盖新学生访问的全部状态；短预算checkpoint只验训练链路。 |
| [Why On-Policy Distillation Sometimes Fails: Vanishing Learning Signals](../../../post-training/2610.11247-opd-learning-signals/README.md) · [原始来源](https://arxiv.org/abs/2610.11247)<br>章节：背景与主要改动、核心公式、代码映射与复现边界 | 同时观察残余loss、截断前梯度、两折occupancy、参数位移与CKA，区分损失和可用学习信号。 | 这是相关性诊断设施，不是新优化算法；本地三步运行不复现长平台期，也不能证明失败原因。 |
| [Proposing Better Rollouts for On-Policy Distillation](../../../post-training/2610.36477-mpopd/README.md) · [原始来源](https://arxiv.org/abs/2610.36477v2)<br>章节：背景与主要改动、核心公式、高成本完整实验 | 用独立proposal拟合更新后师生的归一化几何混合，学生沿proposal轨迹以滞后一token的冻结单步ratio加权RKL。 | ratio不是累积乘积；每轮proposal从更新后学生重置。完整采样、LM复制和优化器编排未实现，小张量loss不能证明真实on-policy。 |
| [Shuffled OPSD: When Semantic Consistency Hurts On-Policy Self-Distillation?](../../../post-training/2611.04958-shuffled-opsd/README.md) · [原始来源](https://arxiv.org/abs/2611.04958v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射 | 同时改变学生采样和教师评分的共享问题词序，保留固定111偏移的完整其他题示例为教师私有上下文，使用逐词表有符号上截断监督。 | 变的是共享输入与访问状态，不是重排已采轨迹；词multiset不保证token预算不变。负项与response等权归约不能被普通KL替代，完整数学评测仍用原始题。 |
| [CoRD: Coupled Rollouts Fill the Blind Spot of On-Policy Distillation](../../../post-training/2611.07959-cord/README.md) · [原始来源](https://arxiv.org/abs/2611.07959)<br>章节：核心公式、数据协议与代码映射 | CoRD 直接在每个共享前缀上构造几何混合 q；先从学生提议，再最大耦合地保留或替换，发出边缘恰为 q。蒸馏仍向教师做反向 KL。 | 相对 MPOPD，不用另外拟合提案，也没有冻结的滞后一 token ratio；代价是在每个采样前缀同时得到师生概率，且中间权重只保留两者支持集的交集。 |
| [DRD-MOPD: Domain-Routed Delta Optimization for Multi-Teacher On-Policy Distillation](../../../post-training/2611.13249-drd-mopd/README.md) · [原始来源](https://arxiv.org/abs/2611.13249v1)<br>章节：核心公式、数据协议与代码映射、结果、负控与边界 | 冻结base加全部全参数delta形成唯一学生，域标签只路由更新；Own/Other/Alternate/SingleComponent使用独立AdamW状态，所有域先在同一W计算梯度。 | 参数更新路由不同于DrOPD的token散度门，也不等于推理MoE；未选delta不能执行动量/计数/weight decay。作者未发布本篇训练实现与checkpoint，本地不实现教师或OPD rollout。 |
| [Streaming On-Policy Distillation: Decoupling Three Clocks for Stage-Wise Supervision Consumption](../../../post-training/2611.22298-streaming-opd/README.md) · [原始来源](https://arxiv.org/abs/2611.22298v1)<br>章节：背景与主要改动、核心公式、论文离线与线上效果 | 保留完整因果prefix的新片段loss mask/version记录、teacher top-k不重归一化截断clip损失、按监督权重归约。 | OPDLM把AR教师与双向扩散学生的状态/目标对齐；Streaming OPD仍沿因果prefix计分，只改变交付和消费时序。旧OPDLM候选诊断不是实际扩散decoder，当前prefix/损失核也不是异步服务性能证据。 |
| [Replay, Don&#x27;t Resample: Off-Policy Consolidation of Long-Horizon RL Experts](../../../post-training/2611.24059-mrpd-replay/README.md) · [原始来源](https://arxiv.org/abs/2611.24059v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 显式chronological log schedule检查、teacher-top-k加tail的reverse KL、日志策略ratio与0.2/0.28非对称clip、response-mean损失和冻结teacher/logging policy梯度。无真实专家日志/训练器/环境集成。 | Streaming OPD在新学生生成prefix上拆开生成、交付、更新时钟，top-k部分KL不补tail且作截断；MRPD不生成新轨迹，按专家日志顺序重放，top-k和tail合成完整粗粒化分布，并使用reverse KL。二者不能仅因都写top-k而共用损失。 |
| [Distillation with Errors: Sparse Unbiased Backpropagation for Knowledge Distillation](../../../post-training/2611.27131-dwe/README.md) · [原始来源](https://arxiv.org/abs/2611.27131v1)<br>章节：背景与主要改动、与已有方法的关系、结果、负控与边界 | 纯stdlib CPU实现完整正负配对、centered PCA固定顺序、共享分层quantile、forward/reverse KL logit梯度、仅选中行的hidden/weight梯度。小矩阵以多坐标起点的power iteration估计首主成分，与上游随机PCA实现不同但保留论文定义的几何顺序机制。精确积分所有CDF区间检验无偏性，有限差分独立核对KL梯度；top-coordinate丢弃是有偏负控。没有Transformer、CUDA kernel、真实teacher cache、学生生成、能力benchmark或吞吐测量。 | SimOPD在各自表示空间匹配回答间的相似度分布，改变监督目标；DWE保持既定KL目标，只改变反向梯度估计和输出行计算。二者可在设计上组合，但SimOPD的关系分布不是DWE已经支持的真实LLM路径；本轮也未验证联合训练。 |
| [Verifiable On-Policy Distillation](../../../post-training/2611.30325-vopd/README.md) · [原始来源](https://arxiv.org/abs/2611.30325v1)<br>章节：背景与主要改动、核心公式、与已有方法的关系、结果、负控与边界 | 纯CPU执行masked累计log-ratio之和、population Pearson系数、zero-verifier-variance固定0.25外推fallback、full-vocabulary KL目标/解析logit梯度及条件新token期望。teacher方差为0但verifier变化时原文未规定，显式拒绝。没有teacher/student模型、rollout、verifier读取gold、训练器或benchmark；不猜测未发布top16实现。 | GKD区分监督状态来自学生还是固定轨迹，以及采用哪种散度；VOPD在学生访问状态上再用verifier与teacher/reference奖励相关性改变蒸馏目标。不是把GKD的on-policy比例λ换个名字：这里λ控制外推强度，另有冻结reference和组统计。现有GKD候选协议及本轮有限核都不能证明大模型能力收益。 |
| [AbstentionOPSD: One Example Is Enough to Change When a Reasoning Model Abstains](../../../post-training/2611.36016-abstention-opsd/README.md) · [原始来源](https://arxiv.org/abs/2611.36016v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、同主题比较与边界、完整实验与成本决定 | 在学生访问prefix上用冻结提示自身教师的完整reverse KL，把缺前提识别导向commitment边界；四条初始化闭合轨迹的长度归一KL选冲突样本。 | GKD解决访问状态与散度的独立选择，本篇再固定教师提示与单例集中；full-vocab核不能认证on-policy来源，也不等于弃答能力。 |
| [Decoupled Visual On-Policy Self-Distillation](../../../post-training/2611.40583-add-opd/README.md) · [原始来源](https://arxiv.org/abs/2611.40583v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界、完整实验与成本决定 | student topK与tail按teacher/student概率差分区，保留区域质量reverse KL，用stop-gradient最大区域质量加权conditional KL，阻断降权捷径。 | 不是。原RKL可按student质量精确拆分，但ADD换成lambda乘sg(max质量)，改变梯度与目标；还用student topK+tail。AbstentionOPSD使用完整词表、提示教师和逐completion等权。 |

</div>

## 取舍分析 {#analysis}

### 同在学生轨迹上，也可能学到不同方向

GKD说明监督应覆盖学生会走到的前缀，但允许多种散度。MiniLLM选择学生到教师的RKL；当学生几乎不支持某教师候选时，该方向的纠正可能较弱。DrOPD保留RKL底座，只在高分歧处加入FKL，并从师生候选并集实施更新。采样状态、散度方向与被更新候选因此是三个可分别检查的部件。

对照来源：[gkd](../../../post-training/2306.13649-gkd/README.md) · [minillm](../../../post-training/2306.08543-minillm/README.md) · [divergence-routed-opd](../../../post-training/2610.19572-divergence-routed-opd/README.md)

### loss大、梯度弱、局部尖峰，不是同一个故障

OPD Learning Signals要求同时记录损失与梯度，避免把残余差异当作仍有强学习动力。AP-OPD处理的是相邻块惩罚突然上升，缩放整块而保留方向；它不构成对平台期原因的通用解释。Semi-OPD则改变状态复用方式，教师标签固定也不允许把学生相关优势固定下来。

对照来源：[opd-learning-signals](../../../post-training/2610.11247-opd-learning-signals/README.md) · [ap-opd](../../../post-training/2610.28194-ap-opd/README.md) · [semi-opd](../../../post-training/2610.11291-semi-opd/README.md)

### 改采样者，不等于把学生target改成几何混合

GKD让教师在学生访问的前缀上监督，MiniLLM进一步选定学生到教师的RKL并稳定估计。MPOPD保留学生向教师学习，却训练另一个proposal来改善轨迹可达性；师生几何混合供proposal拟合，不直接替代教师成为学生的target。采样差距以冻结old-student/old-proposal的前一token单步ratio处理，不是把整条路径ratio累乘。真实实现还须保证proposal每轮从更新后学生重置；只有外部logits接口不能证明这些轨迹来源。

对照来源：[mpopd](../../../post-training/2610.36477-mpopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md) · [minillm](../../../post-training/2306.08543-minillm/README.md)

### 固定外层reference仍可有当前策略内层分支

GKD/MiniLLM让teacher在学生访问状态上监督，MPOPD再训练独立proposal改变可达性；SpecOPD则针对推测draft，把固定reference作为外层锚点，每步重采内层draft分支以打破整响应验证依赖。reference固定不等于分支off-policy；但这也不是完全自由的学生轨迹。其E2E-TV优化前缀存活，需要完整teacher质量，且teacher query必须读私有前驱历史；loss通过不能证明混合注意力target已经正确共享状态或真实serving更快。

对照来源：[specopd](../../../post-training/2611.02846-specopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md) · [mpopd](../../../post-training/2610.36477-mpopd/README.md)

### 同为学生轨迹，题目条件本身也会改变访问状态

GKD强调教师应在学生实际访问的前缀上监督，但不固定唯一散度。Shuffled OPSD把共享题目也作为设计变量：相同T(x)同时决定学生采样与教师评分，固定其他题参考只在teacher中出现。只打乱教师输入或生成完再打乱续写，都不是该条件结构。其signed pointwise cap保留负项，与普通KL不同；负总损失可以来自定义而非错误。状态来源、共享输入、教师私有信息和数值目标仍需分别检查，局部loss通过不能证明数学能力提升。

对照来源：[shuffled-opsd](../../../post-training/2611.04958-shuffled-opsd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### 同一几何目标，两条生成路线

MPOPD 拟合并使用独立 proposal 生成，学生训练用冻结旧策略的滞后一 token 单步 ratio；CoRD 在同一前缀直接计算 q，并通过正残差替换把发出分布精确移到 q。两者都保留面向教师的反向 KL。做对照时要区分 proposal 近似误差、教师逐步调用预算和损失加权，不能把差异都归为几何混合。

对照来源：[cord-rollout](../../../post-training/2611.07959-cord/README.md) · [mpopd](../../../post-training/2610.36477-mpopd/README.md)

### 都叫routing，token监督门与参数更新路由不在同一坐标系

Divergence-Routed OPD用师生分歧决定哪些token位置增加FKL，改变监督分布；DRD-MOPD保留一个全delta合成学生，用域标签决定哪些参数增量接受loss梯度。后者的Other不能默认除以K-1，SingleComponent也不意味着前向只激活一个delta。两者组合需另定义共享loss与优化器合同，现有两个独立组件并不自动形成多教师Evolve算子。

对照来源：[drd-mopd](../../../post-training/2611.13249-drd-mopd/README.md) · [divergence-routed-opd](../../../post-training/2610.19572-divergence-routed-opd/README.md)

### top-k损失为什么可能为负再clip到0？

实现只在teacher选的top-k上求和，保留完整词表概率不重新归一化；这不是完整KL，部分和可为负，原文用log floor和[0,C]截断。 OPDLM把AR教师与双向扩散学生的状态/目标对齐；Streaming OPD仍沿因果prefix计分，只改变交付和消费时序。旧OPDLM候选诊断不是实际扩散decoder，当前prefix/损失核也不是异步服务性能证据。 本轮边界：保留完整因果prefix的新片段loss mask/version记录、teacher top-k不重归一化截断clip损失、按监督权重归约。

对照来源：[streaming-opd](../../../post-training/2611.22298-streaming-opd/README.md) · [opd-lm](../../../post-training/2606.06712-opd-lm/README.md)

### MRPD的top-k损失能替换Streaming OPD损失吗？

Streaming OPD在新学生生成prefix上拆开生成、交付、更新时钟，top-k部分KL不补tail且作截断；MRPD不生成新轨迹，按专家日志顺序重放，top-k和tail合成完整粗粒化分布，并使用reverse KL。二者不能仅因都写top-k而共用损失。 只证明小张量算子、teacher/logging detach、工具观察零梯度和归约在CUDA可运行；没有训练Qwen3、多专家合并或验证论文能力。原作者仓库链接本轮404，不能称已取得其训练源码。

对照来源：[mrpd-replay](../../../post-training/2611.24059-mrpd-replay/README.md) · [streaming-opd](../../../post-training/2611.22298-streaming-opd/README.md)

### DWE与SimOPD都叫蒸馏改进，改变的是同一轴吗？

SimOPD在各自表示空间匹配回答间的相似度分布，改变监督目标；DWE保持既定KL目标，只改变反向梯度估计和输出行计算。二者可在设计上组合，但SimOPD的关系分布不是DWE已经支持的真实LLM路径；本轮也未验证联合训练。 来源：§2 Eq.2–3；§3 Eq.4–15。U_k独立均匀分布于((k−1)/K,k/K)，正负CDF共用U_k。反传实际计算Wᵀĝ与ĝhᵀ；不能先做完整稠密反传再屏蔽。reverse KL的logit梯度为p_i[log(p_i/q_i)−KL(p‖q)]，同样和为零。固定顺序可近似几何，但不是每步重排或把教师/学生词表ID混用。

对照来源：[dwe](../../../post-training/2611.27131-dwe/README.md) · [simopd](../../../post-training/2610.23306-simopd/README.md)

### VOPD的λ是不是GKD里的学生数据比例？

GKD区分监督状态来自学生还是固定轨迹，以及采用哪种散度；VOPD在学生访问状态上再用verifier与teacher/reference奖励相关性改变蒸馏目标。不是把GKD的on-policy比例λ换个名字：这里λ控制外推强度，另有冻结reference和组统计。现有GKD候选协议及本轮有限核都不能证明大模型能力收益。 来源：§4 Eq.6–18。A^V和A^D都用population方差，因而(1/n)Σ(A^D)²=1。c_x与prefix在本地反传中固定；Rao–Blackwellization只消去新token抽样方差，不消去组和轨迹方差，也不撤销immediate-token近似。等价target为q∝p_T^(1+λc)p_ref^(−λc)。verifier组内无方差时原文用固定0.25外推，不是把c置0退回普通OPD；teacher D无方差但V变化的情况未规定，本组件显式拒绝，不擅自补fallback。

对照来源：[vopd](../../../post-training/2611.30325-vopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### on-policy状态、完整散度与弃答承诺不是同一证据

GKD允许教师在学生访问的prefix上用多种散度监督；AbstentionOPSD保留学生prefix，改用冻结的提示自身教师并集中于一条高冲突无标签问题。每条completion等权可防长链主宰，四rollout初始化KL是选择准则而非缺前提真值。改变散度方向、用采样token代替全词表或把token池平均，都改变目标。两篇现有本地路径都不能单凭数学/候选指标证明真实模型改进；本轮不执行长链Qwen训练与27Bjudge。

对照来源：[abstention-opsd](../../../post-training/2611.36016-abstention-opsd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### 相同reverse KL名字不代表相同梯度

AbstentionOPSD用完整词表reverse KL和completion等权，改变提示教师与commitment信号；ADD在外部同prefix的student topK+tail中按概率差分区，保留质量校准却以sg(max质量)改变条件项梯度。student小质量的监督屏蔽与直接降权捷径是不同机制，max与detach分别针对它们。丢tail、反转KL或把全部区域detach都会改变算法。CPU核只验证公式和梯度，完整视觉自蒸馏高成本终态不运行。

对照来源：[add-opd](../../../post-training/2611.40583-add-opd/README.md) · [abstention-opsd](../../../post-training/2611.36016-abstention-opsd/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### SpecOPD的reference anchor后分支已偏离原文，教师仍应按原reference后缀来打分吗？ {#cross-branch-prefix-is-not-reference-label}

??? note "展开答案与例子"

    **答案：** 不应。当前分支token的教师条件由reference前缀和该分支已采样token组成，不能用reference后缀替换，也不能看到未来或兄弟。第一token读anchor，后续读前驱行。否则改变监督历史，甚至从自身行泄漏答案；不再是原方法的分支监督。

    **教学例子：** 教学例：reference是a quiet，draft采short evening；预测evening必须以a short为条件，而不能回到a quiet，也不能把evening先喂入再打自己的分。

    对照来源：[specopd](../../../post-training/2611.02846-specopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### GKD与MiniLLM都沿学生轨迹学习，为什么DrOPD还会额外加入FKL？ {#cross-on-policy-not-one-kl}

??? note "展开答案与例子"

    **答案：** 沿学生轨迹只确定前缀分布。MiniLLM的RKL倾向学生已支持的教师模态；学生给某教师候选极低概率时，纠正可能弱。DrOPD用高JS位置路由额外FKL，并保留教师候选支持。它没有更换采样者，也不是说所有位置都应无限增加FKL。

    **教学例子：** 教学例子：学生在同一错误前缀上总只考虑甲，教师偏好乙；访问该前缀并不自动保证乙获得足够纠正梯度。

    对照来源：[gkd](../../../post-training/2306.13649-gkd/README.md) · [minillm](../../../post-training/2306.08543-minillm/README.md) · [divergence-routed-opd](../../../post-training/2610.19572-divergence-routed-opd/README.md)

### Semi-OPD把教师评分缓存后，为什么不能连教师减学生的优势也永久缓存？ {#cross-frozen-teacher-versus-student-score}

??? note "展开答案与例子"

    **答案：** 教师配置固定时，其评分可复用；学生参数每步改变，学生logp及二者差值必须重算。否则更新仍响应旧学生的错误程度。与GKD持续采新前缀相比，Semi-OPD另外固定了初始轨迹，这两个“固定”不能混成训练中所有概率都不再变化。

    **教学例子：** 教学例子：某token已被学生学会，旧缓存还保留很大教师优势，会继续施加过时的监督压力。

    对照来源：[semi-opd](../../../post-training/2610.11291-semi-opd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md) · [minillm](../../../post-training/2306.08543-minillm/README.md)

### AP-OPD回拉惩罚尖峰，与DrOPD在高分歧处加FKL，是相反的处理吗？ {#cross-spike-versus-direction-repair}

??? note "展开答案与例子"

    **答案：** 它们检测的对象不同。AP-OPD看相邻块原始惩罚是否突增，再缩放该块全部有符号系数；DrOPD看师生分布的JS与欠覆盖，增加指定纠正方向。一个改变局部强度，一个改变监督组成。不能只因都用“分歧”一词，就认定应对相同token作同样或相反操作。

    **教学例子：** 教学例子：持续高分歧却无块间跳升，可触发DrOPD路由而不触发AP回拉；两种门控不是同一阈值的反面。

    对照来源：[ap-opd](../../../post-training/2610.28194-ap-opd/README.md) · [divergence-routed-opd](../../../post-training/2610.19572-divergence-routed-opd/README.md) · [opd-learning-signals](../../../post-training/2610.11247-opd-learning-signals/README.md)

### MPOPD把提案拟合到师生几何混合后，学生也应直接蒸馏这个混合target吗？ {#cross-mpopd-proposal-target-versus-student-target}

??? note "展开答案与例子"

    **答案：** 不应这样替换。几何混合决定proposal应从哪里采样，学生目标仍是向教师的RKL；加权学生loss还用冻结旧学生与旧proposal的单步ratio，并滞后一token。GKD/MiniLLM提示的“采样状态”和“散度方向”在这里又增加了独立提案轴。

    **教学例子：** 教学示意：proposal更容易提出教师支持的新前缀，不表示学生应只学一个折中教师；把采样分布直接当监督target，会同时改掉原方法的两个目标。

    对照来源：[mpopd](../../../post-training/2610.36477-mpopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md) · [minillm](../../../post-training/2306.08543-minillm/README.md)

### GKD要求沿学生轨迹监督，Shuffled OPSD把题目打乱后是不是就变成了off-policy？ {#cross-shared-input-shuffle-not-offpolicy}

??? note "展开答案与例子"

    **答案：** 不因此变成off-policy。若学生确实在变换后的共享问题上采样，教师评分同一问题和同一已采前缀，监督仍来自学生实际访问状态。需要另外区分训练输入发生变化、teacher私有示例和截断损失；把原题轨迹缓存后仅改教师题目才改变了条件对齐。

    **教学例子：** 教学例：学生在“coins red five contains box”上生成y，教师也评分T(x),y的同一前缀；若学生实际读的是原题，教师却读打乱题，已不是同一条件实验。

    对照来源：[shuffled-opsd](../../../post-training/2611.04958-shuffled-opsd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### 用 MPOPD 的拟合提案替代 CoRD 的最大耦合，还能保证精确发出 q、最少改动学生提议吗？ {#cross-cord-rollout-vs-mpopd}

??? note "展开答案与例子"

    **答案：** 不能。MPOPD 的 proposal 近似 q，但不是与学生提议的最大耦合。CoRD 的保留质量为 min(pS, q)，替换只填正残差，因此既得到目标边缘，替换概率也达到总变差距离。

    **教学例子：** 若学生概率为 (0.8, 0.2)、q 为 (0.5, 0.5)，CoRD 仅把 0.3 的总质量从第一项移到第二项；提案即使边缘等于 q，独立抽取它仍会以 0.5 的概率和学生提议不同。

    对照来源：[cord-rollout](../../../post-training/2611.07959-cord/README.md) · [mpopd](../../../post-training/2610.36477-mpopd/README.md)

### DRD-MOPD和Divergence-Routed OPD可以共用一个routing布尔开关吗？ {#cross-two-routing-coordinates}

??? note "展开答案与例子"

    **答案：** 不可以。前者路由域梯度到参数增量，后者按token分歧路由额外FKL监督。二者的输入、被选对象、归一化和优化器状态不同；合并必须显式定义组合，不能只共用名字。

    **教学例子：** 教学例：一个高JS数学token可在DrOPD获额外监督；DRD的Other却会把这个域loss更新到其他delta，且这些delta一直参与前向。

    对照来源：[drd-mopd](../../../post-training/2611.13249-drd-mopd/README.md) · [divergence-routed-opd](../../../post-training/2610.19572-divergence-routed-opd/README.md)

### Streaming OPD与OPDLM都改变蒸馏，为什么不是同一种状态/效率优化？ {#cross-nov18-streaming-opd}

??? note "展开答案与例子"

    **答案：** OPDLM把AR教师与双向扩散学生的状态/目标对齐；Streaming OPD仍沿因果prefix计分，只改变交付和消费时序。旧OPDLM候选诊断不是实际扩散decoder，当前prefix/损失核也不是异步服务性能证据。

    **教学例子：** 教学例：一个保留因果prefix改变消费时钟，另一个需双向去噪状态；两种小组件都不直接给出系统吞吐或扩散生成能力。

    对照来源：[streaming-opd](../../../post-training/2611.22298-streaming-opd/README.md) · [opd-lm](../../../post-training/2606.06712-opd-lm/README.md)

### MRPD的top-k损失能替换Streaming OPD损失吗？ {#cross-nov19-mrpd-replay}

??? note "展开答案与例子"

    **答案：** 不能。MRPD计算student到teacher的粗粒化reverse KL，dense项不经ratio和clip；Streaming OPD对teacher top-k求部分forward样式和、无tail且另作非负截断，还面向新生成片段。

    **教学例子：** 教学例：相同top1 token下，MRPD的tail mismatch可使KL大于0，而Streaming的被截断部分和可能为0。

    对照来源：[mrpd-replay](../../../post-training/2611.24059-mrpd-replay/README.md) · [streaming-opd](../../../post-training/2611.22298-streaming-opd/README.md)

### DWE与SimOPD都叫蒸馏改进，改变的是同一轴吗？ {#cross-nov23-dwe}

??? note "展开答案与例子"

    **答案：** 不是。SimOPD匹配回答关系分布，改变监督内容；DWE保持已有KL目标，只用无偏稀疏估计替换输出头反传。两者理论上可组合，但组件通过不证明联合LLM训练或能力收益。

    **教学例子：** 教学例：换成相似度bank的KL是换目标；同一token KL用8对坐标估计其梯度是换估计器。

    对照来源：[dwe](../../../post-training/2611.27131-dwe/README.md) · [simopd](../../../post-training/2610.23306-simopd/README.md)

### VOPD的λ是不是GKD里的学生数据比例？ {#cross-nov24-vopd}

??? note "展开答案与例子"

    **答案：** 不是。GKD的混合比例改变训练prefix来源；VOPD的λ控制teacher/reference方向外推强度，另由c按组调节。verifier全同还使用固定0.25外推fallback，不能把c默认0并称忠实。

    **教学例子：** 教学例：λ=0.25、c=−0.8给强度−0.2，目标向reference方向退；GKD数据比例不能取这个负值来表达同一操作。

    对照来源：[vopd](../../../post-training/2611.30325-vopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### AbstentionOPSD与GKD的区别只是数据从很多条变一条吗？ {#cross-cross-nov30-abstention-opsd}

??? note "展开答案与例子"

    **答案：** 不只。GKD区分学生访问状态和散度方向；本篇另指定冻结提示自身教师、完整reverse KL与以初始化分歧集中的单样本冲突。一个可用KL组件不能证明prefix真为on-policy，也不能直接比较两篇本地候选/数学指标。

    **教学例子：** 教学例：同一组logits可输入两种KL函数，但若其prefix来自教师轨迹，就不能因loss叫OPSD而称学生on-policy训练。

    对照来源：[abstention-opsd](../../../post-training/2611.36016-abstention-opsd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

### ADD是否只是AbstentionOPSD完整reverse KL的等价拆分？ {#cross-cross-dec01-add-opd}

??? note "展开答案与例子"

    **答案：** 不是。原RKL可按student质量精确拆分，但ADD换成lambda乘sg(max质量)，改变梯度与目标；还用student topK+tail。AbstentionOPSD使用完整词表、提示教师和逐completion等权。

    **教学例子：** 教学例：同一position的原RKL数值与ADD可不同；把topK重新归一并丢tail，又会变成第三个目标。

    对照来源：[add-opd](../../../post-training/2611.40583-add-opd/README.md) · [abstention-opsd](../../../post-training/2611.36016-abstention-opsd/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-01** · 相同reverse KL名字不代表相同梯度。 CPU机制/统计重放不作模型能力证据。

涉及：[add-opd](../../../post-training/2611.40583-add-opd/README.md) · [abstention-opsd](../../../post-training/2611.36016-abstention-opsd/README.md)

**2026-11-30** · GKD解决访问状态与散度的独立选择，本篇再固定教师提示与单例集中；full-vocab核不能认证on-policy来源，也不等于弃答能力。 本轮仅CPU L1机制核；完整实验高成本终态不复现，不作能力/Evolve证据。

涉及：[abstention-opsd](../../../post-training/2611.36016-abstention-opsd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

**2026-11-24** · GKD区分监督状态来自学生还是固定轨迹，以及采用哪种散度；VOPD在学生访问状态上再用verifier与teacher/reference奖励相关性改变蒸馏目标。不是把GKD的on-policy比例λ换个名字：这里λ控制外推强度，另有冻结reference和组统计。现有GKD候选协议及本轮有限核都不能证明大模型能力收益。 L1核心机制组件，diagnostic only；不是完整LLM训练或能力验证。纯CPU，无CUDA宣传路径，不接Evolve晋级。 完整实验成本过高不复现，审查DONE。

涉及：[vopd](../../../post-training/2611.30325-vopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

**2026-11-23** · SimOPD在各自表示空间匹配回答间的相似度分布，改变监督目标；DWE保持既定KL目标，只改变反向梯度估计和输出行计算。二者可在设计上组合，但SimOPD的关系分布不是DWE已经支持的真实LLM路径；本轮也未验证联合训练。 L1核心机制组件，diagnostic only；不是LLM能力或完整论文复现。纯CPU、无CUDA路径，不作为Evolve晋级证据。 完整实验成本过高不复现，审查DONE。

涉及：[dwe](../../../post-training/2611.27131-dwe/README.md) · [simopd](../../../post-training/2610.23306-simopd/README.md)

**2026-11-19** · 显式chronological log schedule检查、teacher-top-k加tail的reverse KL、日志策略ratio与0.2/0.28非对称clip、response-mean损失和冻结teacher/logging policy梯度。无真实专家日志/训练器/环境集成。 完整实验高成本不复现；组件或资料不构成能力晋级。

涉及：[mrpd-replay](../../../post-training/2611.24059-mrpd-replay/README.md) · [streaming-opd](../../../post-training/2611.22298-streaming-opd/README.md)

**2026-11-18** · 保留完整因果prefix的新片段loss mask/version记录、teacher top-k不重归一化截断clip损失、按监督权重归约。 完整实验高成本不复现；组件诊断不等于能力比较。

涉及：[streaming-opd](../../../post-training/2611.22298-streaming-opd/README.md) · [opd-lm](../../../post-training/2606.06712-opd-lm/README.md)

**2026-11-11** · 加入 DRD-MOPD，区分token监督路由、域到参数更新路由与推理激活路由；本地保真实现同快照梯度与selected-only AdamW，不把上游Open-MOPD或局部参数检查当完整蒸馏结果。

涉及：[drd-mopd](../../../post-training/2611.13249-drd-mopd/README.md)

**2026-11-06** · 加入 CoRD 轨迹采样，与 MPOPD 对读几何目标、最大耦合与独立提案；本地只验证分布机制，不运行学生训练。

涉及：[cord-rollout](../../../post-training/2611.07959-cord/README.md) · [mpopd](../../../post-training/2610.36477-mpopd/README.md)

**2026-11-05** · 补入Shuffled OPSD的共享题目变换，对照GKD的学生访问前缀原则；明确固定参考配对、有符号上截断及原题评测，未把输入扰动或L1梯度检查当作能力复现。

涉及：[shuffled-opsd](../../../post-training/2611.04958-shuffled-opsd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md)

**2026-11-04** · 精读SpecOPD，分开固定reference外层、当前draft内层分支及E2E-TV目标；相对GKD/MPOPD补充采集依赖这一轴，保留teacher完整质量、祖先隔离与predecessor读出，不把L1张量通过写成serving加速。

涉及：[specopd](../../../post-training/2611.02846-specopd/README.md)

**2026-10-30** · 精读MPOPD v2，把独立proposal、学生RKL、教师top-k支持与滞后一token的冻结单步ratio分开；相对GKD/MiniLLM补充采样者可学习这一轴，保留proposal重置等外部前提。

涉及：[mpopd](../../../post-training/2610.36477-mpopd/README.md) · [gkd](../../../post-training/2306.13649-gkd/README.md) · [minillm](../../../post-training/2306.08543-minillm/README.md)

**2026-10-27** · 首版：分开学生状态分布与散度方向，比较GKD/MiniLLM、DrOPD/AP-OPD、Semi-OPD和学习信号诊断；已阅40篇摘要，精读6篇。

覆盖 40 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 51 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [Shuffled OPSD: When Semantic Consistency Hurts On-Policy Self-Distillation?](../../../post-training/2611.04958-shuffled-opsd/README.md)
- [SpecOPD: Branch-Parallel On-Policy Distillation for Speculative Decoding](../../../post-training/2611.02846-specopd/README.md)
- [On-Policy Self-Training: Data-Free Self-Improvement in Large Language Models](../../../post-training/2610.32770-opst/README.md)
- [UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents](../../../post-training/2610.30932-userarena-optd/README.md)
- [GIFT: Gradient Informed Filtering for Distillation Augmented Reasoning RL](../../../post-training/2610.30796-gift/README.md)
- [Projected Distillation: On Learning to Solve Hard Problems from Close, Correct Targets](../../../post-training/2610.27467-projected-distillation/README.md)
- [On-Policy Transition Distillation](../../../post-training/2610.28048-optd/README.md)
- [Adaptive Pullback: Reweighting Supervision at Penalty Jumps in On-Policy Distillation](../../../post-training/2610.28194-ap-opd/README.md)
- [SimOPD: Relational Knowledge Transfer for On-Policy Distillation](../../../post-training/2610.23306-simopd/README.md)
- [GR-OPD: Group-Relative Sequence Credit for On-Policy Distillation](../../../post-training/2610.23042-gr-opd/README.md)
- [Information-Gain Calibrated On-Policy Distillation for Deep Search Agents](../../../post-training/2610.20664-ig-opd/README.md)
- [Divergence-Routed On-Policy Distillation for Language Models](../../../post-training/2610.19572-divergence-routed-opd/README.md)
- [State-OPD: State-Grounded On-Policy Distillation for Multi-Turn Agents](../../../reproductions/2610.13238-state-opd/README.md)
- [When Do We Need On-Policy Distillation? Distilling on Offline Student Rollouts Is Often Better](../../../post-training/2610.11291-semi-opd/README.md)
- [Why On-Policy Distillation Sometimes Fails: Vanishing Learning Signals](../../../post-training/2610.11247-opd-learning-signals/README.md)
- [SIPO: Unifying Reinforcement Learning with On-Policy Self-Distillation](../../../post-training/2609.36742-sipo/README.md)
- [The Teacher Is a Direction, Not a Destination: Extrapolating RL-Induced Representation Residuals in On-Policy Distillation](../../../post-training/2609.36484-ride/README.md)
- [Overcoming Scaling Limits in On-Policy Self-Distillation for LLM Reasoning](../../../post-training/2609.37915-oasis/README.md)
- [Interpolated Policy Distillation: A Controllable Continuum Between Off-Policy and On-Policy Distillation](../../../post-training/2609.37170-ipd/README.md)
- [FlowMap-OPD: Rollout-Kernel Separation for On-Policy Distillation of Few-Step Flow-Map Generators](../../../post-training/2609.37851-flowmap-opd/README.md)
- [DriftOPD: Sequence-Level Reverse-KL Distillation for One-Step VLA Policies](../../../post-training/2610.00317-drift-opd/README.md)
- [Dr. OPD: Learning What to Follow for Optimal On-Policy Distillation of Large Language Models](../../../post-training/2609.38025-dr-opd/README.md)
- [An RL View of OPD: Least Square Policy Distillation for Sample-Efficient LLM Reasoning](../../../post-training/2609.35505-lspd/README.md)
- [Recursive Self-Improvement via On-Policy Distillation for Reasoning](../../../reproductions/2609.30652-recursive-opsd/README.md)
- [Beyond Token-Local Imitation: Reward-Compatible Temporal Credit Assignment for On-Policy Distillation](../../../post-training/2609.16937-gamma-opd/README.md)
- [Distillation as Probability Transport: Routed On-Policy Distillation](../../../post-training/2609.08337-route-opd/README.md)
- [OPDVR: On-Policy Distillation with Verifiable Rewards](../../../post-training/2608.24696-opdvr/README.md)
- [OPDSearch+: Search-Enhanced On-Policy Distillation with Reinforcement Learning](../../../post-training/2608.24310-opd-search-plus/README.md)
- [Beyond Imitation: Filtering On-Policy Distillation by Reasoning Progress](../../../post-training/2608.19408-r2-opd/README.md)
- [SR-OPSD: Self-Referenced On-Policy Self-Distillation](../../../post-training/2608.09745-sr-opsd/README.md)
- [U-OPSD](../../../post-training/2608.06296-u-opsd/README.md)
- [RP-OPSD](../../../post-training/2608.06347-rp-opsd/README.md)
- [On-Policy Delta Distillation for Multilingual Math Reasoning](../../../post-training/2608.05802-opd2/README.md)
- [DASH](../../../post-training/2608.06243-dash/README.md)
- [CausalOPD: First-Wrong-Step Supervision for Distilling Causal Chain Reasoning](../../../post-training/2608.03673-causal-opd/README.md)
- [PCSD](../../../post-training/2608.01837-pcsd/README.md)
- [Flux-OPD](../../../post-training/2607.28022-flux-opd/README.md)
- [β-OPSD](../../../post-training/2607.28582-beta-opsd/README.md)
- [Relay-OPD](../../../post-training/2607.26057-relay-opd/README.md)
- [OPDLM](../../../post-training/2606.06712-opd-lm/README.md)
- [GKD](../../../post-training/2306.13649-gkd/README.md)
- [MiniLLM](../../../post-training/2306.08543-minillm/README.md)
- [Proposing Better Rollouts for On-Policy Distillation](../../../post-training/2610.36477-mpopd/README.md)
- [CoRD: Coupled Rollouts Fill the Blind Spot of On-Policy Distillation](../../../post-training/2611.07959-cord/README.md)
- [DRD-MOPD: Domain-Routed Delta Optimization for Multi-Teacher On-Policy Distillation](../../../post-training/2611.13249-drd-mopd/README.md)
- [Streaming On-Policy Distillation: Decoupling Three Clocks for Stage-Wise Supervision Consumption](../../../post-training/2611.22298-streaming-opd/README.md)
- [Replay, Don&#x27;t Resample: Off-Policy Consolidation of Long-Horizon RL Experts](../../../post-training/2611.24059-mrpd-replay/README.md)
- [Distillation with Errors: Sparse Unbiased Backpropagation for Knowledge Distillation](../../../post-training/2611.27131-dwe/README.md)
- [Verifiable On-Policy Distillation](../../../post-training/2611.30325-vopd/README.md)
- [AbstentionOPSD: One Example Is Enough to Change When a Reasoning Model Abstains](../../../post-training/2611.36016-abstention-opsd/README.md)
- [Decoupled Visual On-Policy Self-Distillation](../../../post-training/2611.40583-add-opd/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/post-training/student-trajectory-distillation.md) · [返回全部精读卡片](../index.md)
