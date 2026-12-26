---
hide:
  - toc
---

<!-- Generated topic deep dive; edit docs/learning/deep-dives/*.json. -->

# DIN、HSTU、LONGER、SlimPer、RankMixer：究竟让谁与谁交互？

[搜广推](../index.md) · 更新 2026-12-26 · 85 篇主题资料 / 17 篇重点对照

比较排序骨干前先画三条边：历史到历史、候选到历史、字段到字段。DIN按候选激活历史，HSTU在输入窗口内逐层改写历史状态，LONGER先合并再以短查询读长KV，SlimPer反复读取用户池但只传播小知识库，RankMixer则更换异构字段交互。它们可处于同一流水线的不同位置，不能按一个长度变量或一张本地结果表排总名次。

[机制对照](#comparison) · [取舍分析](#analysis) · [跨论文问答](#questions) · [更新记录](#updates) · [本主题逐篇问答](../../paths/recommendation/history-ranking-backbones.md)

!!! note "怎么读这张卡片"

    重点比较下表代表论文；完整主题目录保留在文末。机制与假设的对照不等于统一 benchmark 的性能排名；教学例子不是论文实测。

## 机制对照 {#comparison}

比较维度：交互对象：历史内部、目标读取还是字段混合 · 每层传播的状态及原始历史是否持续可读 · 候选依赖如何限制用户缓存共享 · 复杂度变量与本地/生产证据的适用范围

<div class="ar-deep-comparison" markdown="1">

| 论文与来源 | 机制定位 | 得到了什么，付出什么 |
| --- | --- | --- |
| [Deep Interest Network for Click-Through Rate Prediction](../../../reproductions/1706.06978-din/README.md) · [原始来源](https://arxiv.org/abs/1706.06978)<br>章节：背景与主要改动、核心公式 | 候选q与每条历史行为计算local activation，再池化出目标相关兴趣；不是先构造一个对全部候选相同的最终用户兴趣。 | 目标相关性直接，但每个候选需要自己的激活/聚合；当前所述主路径不建立HSTU式逐层历史—历史交互。 |
| [Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations](../../../reproductions/2402.17152-hstu/README.md) · [原始来源](https://arxiv.org/abs/2402.17152)<br>章节：背景与主要改动、核心公式、本地复现 | 输入窗口内历史token经因果pointwise聚合、post-pooling normalization和U gate逐层更新，保留历史内部依赖。 | 去softmax不使全配对交互自动变线性。原论文M-FALCON可复用候选无关历史KV，但目标侧查询/输出仍相关；本地尚未实现M-FALCON，不能把这种复用当作已实测能力。 |
| [LONGER: Scaling Up Long Sequence Modeling in Industrial Recommenders](../../../reproductions/2505.04421-longer/README.md) · [原始来源](https://arxiv.org/abs/2505.04421)<br>章节：背景与主要改动、核心公式、本地复现 | 相邻行为先Token Merge；首层少量global/recent queries读长KV，输出长度跟随query，后续只在短输出上继续self-attention。 | 合并与短query压缩是两步，可能牺牲细粒度地址；合并还增加宽度/投影成本，收益有条件。本地当前仅实现InnerTrans/聚合后的普通self-attention，未实现论文首层短Q/长KV cross-causal attention及causal mask；旧指标不能验证该核心路径或缓存吞吐。 |
| [SlimPer: Make Personalization Model Slim and Smart](../../../reproductions/2607.12281-slimper/README.md) · [原始来源](https://arxiv.org/abs/2607.12281)<br>章节：背景与主要改动、核心公式、复现边界 | 候选相关的固定槽位知识库逐层Select–Match–Refine，每层重新读取共享用户token池，层间传播小KB而非全历史隐状态。 | 用户池仍随历史长度增长，初始编码可有局部上下文交互；共享的是候选无关用户编码，不是不同候选的最终KB。本地短历史没有验证生产长序列QPS。 |
| [RankMixer: Scaling Up Ranking Models in Industrial Recommenders](../../../reproductions/2507.15551-rankmixer/README.md) · [原始来源](https://arxiv.org/abs/2507.15551)<br>章节：背景与主要改动、核心公式、本地复现 | 异构feature tokens按head/token做固定重排，输出位置各有独立FFN；用不同分量相遇后学习组合，替代字段交互中的attention。 | token数与head/宽度约束必须匹配；这不禁止上游历史模块使用attention，也不自动处理超长行为压缩。Sparse路由和本地实现状态需另看，不能泛化全模型无attention。 |
| [X-split Argus: Learning Reusable History Tokens for Efficient CTR Prediction](../../../recommendation-components/2611.24283-xsplit-argus/README.md) · [原始来源](https://arxiv.org/abs/2611.24283v1)<br>章节：背景与主要改动、核心公式、同主题对照 | 将候选无关的旧历史压成因果编码器末K个状态，在线只编码最近M个事件；候选token再对两段记忆做cross-attention。离线缓存是服务时的执行安排，不是训练时detach压缩器。点击监督头与原始logit的L1蒸馏头共享历史表示，但上线只使用监督头。 | ARGUS前作按反馈→物品分解下一事件分布；X-split重点是候选无关历史缓存和候选特定点击logit蒸馏，目标排列与预测头不能照搬。二者的本地负结果/诊断也不能互相当作能力对照。 |
| [DNA: Unlocking Depth Scaling in CTR Models](../../../recommendation-components/2611.25659-dna/README.md) · [原始来源](https://arxiv.org/abs/2611.25659v1)<br>章节：背景与主要改动、核心公式、同主题比较与边界 | DNA把请求U与历史S组成候选无关的双流：每层请求和候选F分别读取同一组历史K/V，随后历史token再反向读取刚更新的U。这样下一层看到的是受当前请求塑形的历史，而不是每层重投影同一S0。请求与历史状态可在同一请求的所有候选间共享。 | LONGER先用少量query读取长历史，后续主要在压缩token上计算；DNA不靠删掉历史token，而让每个历史token从少量请求token吸收上下文，下一层继续读更新后的完整S。两者都关注候选共享，但共享的对象和更新时机不同；本地诊断不提供二者推荐指标胜负。 |
| [LazUnirec: Unifying Retrieval and Ranking in Multi-scenario Industrial Recommendation](../../../recommendation-components/2611.32590-lazunirec/README.md) · [原始来源](https://arxiv.org/abs/2611.32590v1)<br>章节：与已有方法的关系、结果、负控与边界 | 执行Eq7低秩任务投影、Eq10/11 sparse shared/private输出组合、Eq12–14 EMA evidence/相对权重/停止梯度及Eq15–17请求内MaxSim/KL，并用真实autograd验证参数路径。输入router scores/expert outputs/已探测gradient与interest probabilities是显式张量，不虚构未给细节的条件router或概率头。未实现完整Transformer/RMSNorm/attention mask、embedding、场景数据管线、expert网络、MoE z-loss、训练调度与部署；因此不是完整模型、正式benchmark或Evolve算子。 | OneTrans-V2用阶段隔离token共享因果用户上下文，精排向预排传递中心化logits/sigmoid信号；LazUnirec关注召回与排序的梯度冲突，用task-private LoRA/expert及方向可靠性区分更新，并向检索蒸馏请求内softmax分布。共享上下文不等于所有参数完全共用，独立任务参数也不自动保证梯度正交。旧OneTrans-V2公开MovieLens链路是concept demo，本批则只验局部算子，不能比较二者的代理能力分数。 |
| [Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](../../../recommendation-components/2611.33628-camar/README.md) · [原始来源](https://arxiv.org/abs/2611.33628v1)<br>章节：与已有方法的关系、结果、负控与边界 | 只实现给定per-domain state/candidate张量上的Eq5–7、9–15：真实两层PCN、双线性factor、单层active-only MHA、域gate/classifier、GRL、正交和sampled-softmax。没有多模态encoder、RQ-VAE/语义码本、item/history backbone、Eq8 task-level冷启动Lcf、完整LTN或三阶段训练器；因此不宣称完整CAMAR。bias-free factor、MHA细节/MLP隐藏宽度等原文未唯一给出，显式采用本地参考配置。 | LazUnirec对召回/排序任务用private LoRA/expert及梯度方向可靠性调权；CAMAR对song/playlist/podcast域显式拆invariant/specific，并只让invariant跨域。前者主要控制共享参数更新冲突，后者同时限制表示流动和域可辨识性。梯度稳定不等于域不变，内积正交也不等于统计独立；两者的私有数据与本地合成诊断都不能支持直接胜负比较。 |
| [TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design](../../../recommendation-components/2511.21095-tesr/README.md) · [原始来源](https://arxiv.org/abs/2511.21095v3)<br>章节：背景与主要改动、核心公式、论文离线与线上效果、审查范围与代码映射、同主题比较与边界、完整实验与资源决定 | 保留生产双塔，按action精确ID与候选到共享history的HSTU交互互补，以请求级复用/fusedkernel/AOT实现ESR服务；本地只读审查。 | SIM先搜索相关子历史减少精建模输入；TESR复用候选无关history编码并优化候选相关执行。共享K/V不消除NLd算术，模型核QPS下降与服务QPS上升可同时发生。 |
| [OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking](../../../recommendation-components/2611.40289-omniprerank/README.md) · [原始来源](https://arxiv.org/abs/2611.40289v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果与负控 | 以共享早期计算和完整隐藏状态交接，把粗排浅层与截断后的精排深层接成渐进计算；本地只实现状态续算、缓存失效与整包回退，不是生产粗精排服务。 | 仅CPU机制边界；完整实验高成本不复现，不以不同协议数字排名能力。 |
| [CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking](../../../recommendation-components/2611.40710-cc-rankmixer/README.md) · [原始来源](https://arxiv.org/abs/2611.40710v1)<br>章节：背景与主要改动、核心公式、数据协议与代码映射、结果与负控 | 每个view的FFN权重分解为中心乘相对offset，训练时共享中心以耦合view更新，服务前精确折叠为独立FFN；本地实现GELU前向、有限SGD恒等式与Adagrad后折叠。 | 仅CPU机制边界；完整实验高成本不复现，不以不同协议数字排名能力。 |
| [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](../../../recommendation-components/2612.00834-moira/README.md) · [原始来源](https://arxiv.org/abs/2612.00834v1)<br>章节：核心公式、论文离线与线上效果、数据协议与代码映射、同主题比较与边界 | 用场景gate、每token独立投影、初始化固定元素采样和每层专用prefix保留场景信号；Moira额外按历史广告位R/Q分层full/lite服务。本地仅Eq2–6及价值/容量算术L1核。 | RankMixer的head/token重排与ReLU专家稀疏化不同于固定元素采样；Moira的价值路由又是服务层机制。架构、省算力和商业增益须分开验证，既有RankMixer训练结果不能替代本篇完整模型或12天AB。 |
| [RecFormer: Unified Feature Interaction and Sequence Modeling from Co-Scaling to Industrial Serving](../../../recommendation-components/2612.26106-recformer-kd/README.md) · [原始来源](https://arxiv.org/abs/2612.26106v1)<br>章节：同主题比较与边界 | CC-RankMixer 在训练阶段共享 FFN 中心并在服务折叠；RecFormer 蒸馏通过训练专用 hidden 支路向主骨干传信号。 | 上线不执行教师 query decoder。 |
| [FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search](../../../recommendation-components/2612.22932-figen-cvae/README.md) · [原始来源](https://arxiv.org/abs/2612.22932v1)<br>章节：同主题比较与边界 | OmniPreRank 在粗排与精排权重/状态之间复用计算；FiGen 在塔间用条件生成并做轻量目标交互。 | 两者减少在线开销的机制不同。 |
| [Deep Cross-Division Network for Product-and-Ratio Feature Interactions in Industrial Ranking](../../../recommendation-components/2611.27514-dcdn-cross/README.md) · [原始来源](https://arxiv.org/abs/2611.27514v1)<br>章节：同主题比较与边界 | DCN-V2 通过低秩专家显式交叉产生普通多项式项；DCDN 增加原始锚点的受控负幂，能直接产生 x_a/x_b。 | 两者都能产生 x_a x_b，DCDN 还可产生 x_a/x_b。 |
| [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](../../../recommendation-components/2612.34300-unimixer-v2/README.md) · [原始来源](https://arxiv.org/abs/2612.34300v3)<br>章节：背景与主要改动、本地复现 | §4–6 先用各 token 独立的局部矩阵在通道间混合，再为每个通道配置独立的全局矩阵跨 token 混合。nUniMixer-Seq 在每一层将隐状态间的固定混合与查询原始历史的交叉注意力结合。UI 变体让用户侧仅读用户信息，候选侧同时读两侧，从而在同一请求中复用用户计算。 | §7.1 pp13–14 公开4个数据集用16 GPU，工业训练40 GPU，广告一年超过7亿条，推送120天超过8亿条。私有日志和线上流量不可得，原始训练规模超出单卡。 |

</div>

## 取舍分析 {#analysis}

### 先比层间状态，再比算量

HSTU沿输入窗口逐层更新历史，LONGER首层之后沿短query输出继续，SlimPer则让原始用户池一直可读但只传递小KB。三者节省或保留的对象不同：没有全长层间状态不代表没有全历史读取，没有softmax也不代表没有历史两两配对。DIN的目标聚合和RankMixer的字段混合更不应直接塞进同一张N²对N表。

对照来源：[hstu](../../../reproductions/2402.17152-hstu/README.md) · [longer](../../../reproductions/2505.04421-longer/README.md) · [slimper](../../../reproductions/2607.12281-slimper/README.md) · [din](../../../reproductions/1706.06978-din/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

### “用户侧”这个名字不能保证跨候选复用

DIN的兴趣池化已读取候选；SlimPer的KB从item/cross信息出发，不能把候选A精炼后的KB交给B。HSTU的M-FALCON和LONGER的用户KV复用则要求共享路径尚未混入目标依赖。RankMixer常在后段混合候选、序列摘要和字段，其最终状态同样不是天然可复用的用户缓存。依赖方向比模块命名更可靠。

对照来源：[din](../../../reproductions/1706.06978-din/README.md) · [slimper](../../../reproductions/2607.12281-slimper/README.md) · [hstu](../../../reproductions/2402.17152-hstu/README.md) · [longer](../../../reproductions/2505.04421-longer/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

### X-split ARGUS：可复用历史token与双头蒸馏：机制和证据边界

Eq1–11：历史编码因果且候选无关；训练memory只选目标之前状态。默认b(t)=max(0,t−1−M)，服务缓存cutoff允许与最近事件重叠或留缺口。训练runtime共享全序列因果局部attention，服务只重算最近M条，左边界/有效感受野并不相同。KD是原始logit的L1，不是BCE或KL；仅负标签抬到epsilon，教师完全detach。小网络缩小层数/维度，保留真实attention、双头与梯度。 ARGUS前作按反馈→物品分解下一事件分布；X-split重点是候选无关历史缓存和候选特定点击logit蒸馏，目标排列与预测头不能照搬。二者的本地负结果/诊断也不能互相当作能力对照。

对照来源：[xsplit-argus](../../../recommendation-components/2611.24283-xsplit-argus/README.md) · [argus](../../../reproductions/2507.15994-argus/README.md)

### DNA: Unlocking Depth Scaling in CTR Models

LONGER先用少量query读取长历史，后续主要在压缩token上计算；DNA不靠删掉历史token，而让每个历史token从少量请求token吸收上下文，下一层继续读更新后的完整S。两者都关注候选共享，但共享的对象和更新时机不同；本地诊断不提供二者推荐指标胜负。 共有D次请求read、D次候选read，却只有D-1次历史update，最后一层不再更新无人读取的S。read中各行为组使用不同K/V投影，各非序列token使用独立SwiGLU；update对全部请求token的拼接做composite K/V投影，行为组共享各自FFN，padding置零。QKNorm及head缩放保留。

对照来源：[dna](../../../recommendation-components/2611.25659-dna/README.md) · [longer](../../../reproductions/2505.04421-longer/README.md)

### LazUnirec蒸馏与OneTrans-V2的精排→预排信号相同吗？

OneTrans-V2用阶段隔离token共享因果用户上下文，精排向预排传递中心化logits/sigmoid信号；LazUnirec关注召回与排序的梯度冲突，用task-private LoRA/expert及方向可靠性区分更新，并向检索蒸馏请求内softmax分布。共享上下文不等于所有参数完全共用，独立任务参数也不自动保证梯度正交。旧OneTrans-V2公开MovieLens链路是concept demo，本批则只验局部算子，不能比较二者的代理能力分数。

对照来源：[lazunirec](../../../recommendation-components/2611.32590-lazunirec/README.md) · [onetrans-v2](../../../reproductions/2609.28589-onetrans-v2/README.md)

### CAMAR与LazUnirec都在解决同一种共享问题吗？

LazUnirec对召回/排序任务用private LoRA/expert及梯度方向可靠性调权；CAMAR对song/playlist/podcast域显式拆invariant/specific，并只让invariant跨域。前者主要控制共享参数更新冲突，后者同时限制表示流动和域可辨识性。梯度稳定不等于域不变，内积正交也不等于统计独立；两者的私有数据与本地合成诊断都不能支持直接胜负比较。

对照来源：[camar](../../../recommendation-components/2611.33628-camar/README.md) · [lazunirec](../../../recommendation-components/2611.32590-lazunirec/README.md)

### 省历史长度与省重复执行，不是同一个复杂度结论

SIM先以候选检索终身历史子集，再做精确兴趣读取；TESR在ESR大量候选下保留双塔，新增action级author-ID精确匹配与候选到固定history的HSTU-derived注意力。它共享history编码和K/V，候选仍各有query，算术仍NLd；融合tile避免NL中间矩阵落盘。不能把它改成softmax或廉价标量打分再声称生产co-design复现。v3Basic模型推理QPS下降36%但端到端replay请求QPS升3.1%，不同协议不能硬比；真实BasicA/B与AdvancedlaunchpackageA/B必须分开归因。完整链路私有logs/weights与服务资产不可得，计算卡数/小时未知；reviewDONE/privateassets并非硬标高成本，也没有本地scorer或GPU结果。

对照来源：[tesr](../../../recommendation-components/2511.21095-tesr/README.md) · [sim](../../../reproductions/2006.05639-sim/README.md)

### 结构统一不自动带来跨阶段续算

OneTransV2统一输入和主干建模，OmniPreRank解决粗精排截断后的前缀重算。前者是模型结构，后者还包含完整状态交接与缓存协议：请求/版本错配、TTL和部分命中都会破坏跨阶段语义。只传浅分会丢掉后续token交互输入，局部命中混排又引入浅深分校准问题。因此本地整包回退和状态等价是机制负控，不是生产吞吐或CTR验证；两篇原文服务数字不能与CPU计费式直接比较。

对照来源：[omniprerank](../../../recommendation-components/2611.40289-omniprerank/README.md) · [onetrans-v2](../../../reproductions/2609.28589-onetrans-v2/README.md)

### 前向独立与训练耦合可以同时成立

RankMixer用per-token FFN保留特征异构性；CC-RankMixer在训练时共享center、通过offset保留差异，最后折叠回同一类独立FFN。因此前向等价不表示训练等价：view梯度会经center影响其他view，而且有限SGD展开有二阶交叉项。Adagrad的状态又不同，不能挪用SGD公式冒称准确更新。局部GELU与折叠测试只证明算子约束；作者线上p<.20业务门槛、非p<.05及Taobao-UB回退必须保留，不能从形式耦合推断能力必胜。

对照来源：[cc-rankmixer](../../../recommendation-components/2611.40710-cc-rankmixer/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

### 区分表征稀疏性、服务容量与商业价值

RankMixer通过无参数head/token重排与独立PFFN提高特征交互效率，Sparse版本另有ReLU专家激活和dense-training/sparse-inference。MoMixer的稀疏性则来自初始化固定、行内无放回的元素索引，不同行可共享元素；场景gate和独立ep prefix表为稀疏场景保留路径。Moira再按过去30天广告位R/Q和请求量分层，把100M full只用于20%请求，35M lite服务其余请求；两分支仍都训练全样本。资源+11.7%来自请求加权QPS倒数，不能用参数加权或流量加权GMV代替。overall+1.96%还含未分层GD且无公开p值。本地只有算子/容量核，不证明已训练完整MoMixer、真实服务收益或GPU性能。

对照来源：[moira](../../../recommendation-components/2612.00834-moira/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

### RecFormer：缓存教师的多通道蒸馏

CC-RankMixer 精确折叠权重；RecFormer 去掉蒸馏支路，仅保留主塔。 无有效标签的任务对 logit KL 不贡献；其他位置仍按裁剪概率计算。 改动 mask=false 的学生预测不改变 loss。

对照来源：[recformer-kd](../../../recommendation-components/2612.26106-recformer-kd/README.md) · [cc-rankmixer](../../../recommendation-components/2611.40710-cc-rankmixer/README.md)

### FiGen：双向条件生成与目标感知聚合

OmniPreRank 复用阶段间计算；FiGen 生成塔间交互信号。 每个请求的目标决定候选混合权重，不能沿 batch 混合。 query 与第 1 个 key 接近时，第 1 个 value 权重更大。

对照来源：[figen-cvae](../../../recommendation-components/2612.22932-figen-cvae/README.md) · [omniprerank](../../../recommendation-components/2611.40289-omniprerank/README.md)

### DCDN：同时学习乘积与比值交叉

DCN-V2 的标准交叉只递增非负幂，DCDN 可递减某坐标指数。 固定当前/原始向量及矩阵，逐项核对两支路和残差，测试禁用倒数。 禁用所有分母时只应得到乘积交叉和残差。

对照来源：[dcdn-cross](../../../recommendation-components/2611.27514-dcdn-cross/README.md) · [dcn-v2](../../../reproductions/2008.13535-dcn-v2/README.md)

### 混合矩阵与行为读取如何分工？

与 HSTU 逐点因果聚合相比，UniMixer-V2 的局部和全局矩阵分别绑定 token 与通道，序列版另读原始历史。评估用户侧复用还要单独检查信息流方向。

对照来源：[unimixer-v2](../../../recommendation-components/2612.34300-unimixer-v2/README.md) · [hstu](../../../reproductions/2402.17152-hstu/README.md)

## 跨论文问答 {#questions}

先想自己的答案，再展开；每个问题至少联系两篇论文。

### LONGER和SlimPer都压缩状态，为什么“压完一次后再也不看长历史”只符合其中部分路径？ {#cross-which-history-remains-readable}

??? note "展开答案与例子"

    **答案：** LONGER首层用短query读长KV，之后主要沿该短输出继续；SlimPer每层的小KB都重新查询用户token池，原始证据并未在第一层后退出。HSTU则逐层更新窗口内历史。比较应问各层还能访问什么，而不是把三者都叫短序列压缩。

    **教学例子：** 示意：第一层没注意到三年前的园艺行为，SlimPer后层仍可再次查询用户池；LONGER后续短序列里若没保留这条证据，就不能把它当全长历史重新读取。

    对照来源：[longer](../../../reproductions/2505.04421-longer/README.md) · [slimper](../../../reproductions/2607.12281-slimper/README.md) · [hstu](../../../reproductions/2402.17152-hstu/README.md)

### 同一个用户评分100个候选时，DIN的兴趣、SlimPer的KB和HSTU历史KV能否一起缓存一次？ {#cross-candidate-dependent-cache}

??? note "展开答案与例子"

    **答案：** 不能一概而论。DIN兴趣依赖候选，SlimPer最终KB也依赖候选；可共享的是它们尚未读目标的基础编码。HSTU在M-FALCON约束下能复用候选无关历史KV，但每个目标仍需自身查询与输出。缓存条件是依赖不变，不能用同一用户作充分条件。

    **教学例子：** 示意：猫粮候选使KB聚焦养猫记录，园艺工具候选应读种花记录；把猫粮KB原样复用给园艺工具，会把一次目标选择当成用户的通用状态。

    对照来源：[din](../../../reproductions/1706.06978-din/README.md) · [slimper](../../../reproductions/2607.12281-slimper/README.md) · [hstu](../../../reproductions/2402.17152-hstu/README.md)

### RankMixer不用attention做交互，为什么仍能和LONGER或HSTU放在同一模型里？ {#cross-field-mixing-not-history-replacement}

??? note "展开答案与例子"

    **答案：** RankMixer处理的是异构字段token之间的交互；LONGER和HSTU重点处理行为历史及其状态。历史模块可以先产出摘要/状态，再作为字段交给TokenMix与PFFN。字段数T和历史长度N不是同一变量，替换字段attention不能直接推出全模型成本或长序列能力。

    **教学例子：** 示意：历史模块输出近期兴趣和长期兴趣两个向量，再与价格、设备、候选类别一起组成五个字段token；后段TokenMix不会倒过来替代前面的历史检索与编码。

    对照来源：[rankmixer](../../../reproductions/2507.15551-rankmixer/README.md) · [longer](../../../reproductions/2505.04421-longer/README.md) · [hstu](../../../reproductions/2402.17152-hstu/README.md)

### 为什么不能直接把ARGUS的物品头用到X-split？ {#cross-cross-nov19-xsplit-argus}

??? note "展开答案与例子"

    **答案：** ARGUS分解反馈和next-item；X-split用候选特征预测点击，另用辅助头匹配teacher原始logit，任务和头不同。

    **教学例子：** 教学例：把L1 logit误差替成物品softmax CE会改变监督信号。

    对照来源：[xsplit-argus](../../../recommendation-components/2611.24283-xsplit-argus/README.md) · [argus](../../../reproductions/2507.15994-argus/README.md)

### 与LONGER减少后续长序列计算的方式有何不同？ {#cross-nov20-dna}

??? note "展开答案与例子"

    **答案：** LONGER把信息压到较小query/token路径；DNA保留历史token，让它们从少量请求token更新，并把更新开销在请求内候选间共享。

    **教学例子：** 教学例：两者都可共享K/V，但这不意味着都在每层删除历史token。

    对照来源：[dna](../../../recommendation-components/2611.25659-dna/README.md) · [longer](../../../reproductions/2505.04421-longer/README.md)

### LazUnirec蒸馏与OneTrans-V2的精排→预排信号相同吗？ {#cross-nov25-lazunirec}

??? note "展开答案与例子"

    **答案：** OneTrans-V2用阶段隔离token共享因果用户上下文，精排向预排传递中心化logits/sigmoid信号；LazUnirec关注召回与排序的梯度冲突，用task-private LoRA/expert及方向可靠性区分更新，并向检索蒸馏请求内softmax分布。共享上下文不等于所有参数完全共用，独立任务参数也不自动保证梯度正交。旧OneTrans-V2公开MovieLens链路是concept demo，本批则只验局部算子，不能比较二者的代理能力分数。

    **教学例子：** 教学例：LazUnirec两候选分数同时加同一常量不改变请求内softmax教师；不能因此认为任意独立sigmoid蒸馏目标也有相同不变性。

    对照来源：[lazunirec](../../../recommendation-components/2611.32590-lazunirec/README.md) · [onetrans-v2](../../../reproductions/2609.28589-onetrans-v2/README.md)

### CAMAR与LazUnirec都在解决同一种共享问题吗？ {#cross-nov26-camar}

??? note "展开答案与例子"

    **答案：** LazUnirec对召回/排序任务用private LoRA/expert及梯度方向可靠性调权；CAMAR对song/playlist/podcast域显式拆invariant/specific，并只让invariant跨域。前者主要控制共享参数更新冲突，后者同时限制表示流动和域可辨识性。梯度稳定不等于域不变，内积正交也不等于统计独立；两者的私有数据与本地合成诊断都不能支持直接胜负比较。

    **教学例子：** 教学例：某域invariant每步梯度很稳定，仍可能编码domain ID；高可靠权重不能代替GRL域分类对抗。

    对照来源：[camar](../../../recommendation-components/2611.33628-camar/README.md) · [lazunirec](../../../recommendation-components/2611.32590-lazunirec/README.md)

### TESR与SIM都读target-aware历史，省成本的方法有什么不同？ {#cross-cross-nov30-tesr}

??? note "展开答案与例子"

    **答案：** SIM先用候选检索相关子序列，再精确建模；TESR面对ESR候选池，保留双塔并共享候选无关历史编码，融合反复执行的EIM和HSTU交互。缩减历史与复用执行频率不同。

    **教学例子：** 教学例：SIM可从54000条检索少量相关记录；TESR的给定1024历史由多个候选共用，但每个候选仍需自己的interaction，不能缓存已被候选A改变的状态供B直接使用。

    对照来源：[tesr](../../../recommendation-components/2511.21095-tesr/README.md) · [sim](../../../reproductions/2006.05639-sim/README.md)

### OmniPreRank和OneTransV2都强调统一，区别在哪里？ {#cross-cross-dec01-omniprerank}

??? note "展开答案与例子"

    **答案：** OneTransV2统一推荐输入和主干交互；OmniPreRank在粗排截断与后续精排之间复用前缀计算和完整状态。两者可以在不同层次组合，但一个统一backbone不会自动提供请求版本、TTL及整包回退协议。

    **教学例子：** 教学例：同一个Transformer被两个独立进程从头调用两次，结构统一但没有续算复用。

    对照来源：[omniprerank](../../../recommendation-components/2611.40289-omniprerank/README.md) · [onetrans-v2](../../../reproductions/2609.28589-onetrans-v2/README.md)

### 与RankMixer相比，新意在前向token mixing还是优化耦合？ {#cross-cross-dec01-cc-rankmixer}

??? note "展开答案与例子"

    **答案：** 主要在独立FFN的训练参数化及有效更新耦合，不是把无参数token mixing换成attention。折叠后的FFN与普通独立FFN可前向等价，但训练轨迹受跨view中心梯度影响。

    **教学例子：** 教学例：view0的梯度通过center影响view1的有效权重；普通独立FFN不具有这条参数更新路径。

    对照来源：[cc-rankmixer](../../../recommendation-components/2611.40710-cc-rankmixer/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

### 固定稀疏token采样、稀疏专家和价值分层路由都叫省算力，能否共用同一个收益结论？ {#cross-cross-dec04-moira-sparsity-routing}

??? note "展开答案与例子"

    **答案：** 不能。它们改变的分别是输入元素连接、激活专家集合和请求选择的服务分支。Moira的QPS容量算术与作者12天GMV来自完整系统，不能由任何单个L1采样或门控检查推导；RankMixer本地训练消融也不是同预算下的Moira实验。

    **教学例子：** 教学例：固定索引使两个token都读取源元素0仍合法；路由只把高价值请求交full也不意味着内部用了ReLU experts。即便两者都减少某种计算，服务QPS与GMV仍需独立测量。

    对照来源：[moira](../../../recommendation-components/2612.00834-moira/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

### 与 CC-RankMixer 服务边界？ 如何用固定输入核对该差异？ {#cross-cross-closure-recformer-kd}

??? note "展开答案与例子"

    **答案：** CC-RankMixer 精确折叠权重；RecFormer 去掉蒸馏支路，仅保留主塔。 无有效标签的任务对 logit KL 不贡献；其他位置仍按裁剪概率计算。

    **教学例子：** 上线不执行教师 query decoder。 改动 mask=false 的学生预测不改变 loss。

    对照来源：[recformer-kd](../../../recommendation-components/2612.26106-recformer-kd/README.md) · [cc-rankmixer](../../../recommendation-components/2611.40710-cc-rankmixer/README.md)

### 与 OmniPreRank 的区别？ 如何用固定输入核对该差异？ {#cross-cross-closure-figen-cvae}

??? note "展开答案与例子"

    **答案：** OmniPreRank 复用阶段间计算；FiGen 生成塔间交互信号。 每个请求的目标决定候选混合权重，不能沿 batch 混合。

    **教学例子：** 两者减少在线开销的机制不同。 query 与第 1 个 key 接近时，第 1 个 value 权重更大。

    对照来源：[figen-cvae](../../../recommendation-components/2612.22932-figen-cvae/README.md) · [omniprerank](../../../recommendation-components/2611.40289-omniprerank/README.md)

### 与 DCN-V2 的交叉族差异是什么？ 如何用固定输入核对该差异？ {#cross-cross-closure-dcdn-cross}

??? note "展开答案与例子"

    **答案：** DCN-V2 的标准交叉只递增非负幂，DCDN 可递减某坐标指数。 固定当前/原始向量及矩阵，逐项核对两支路和残差，测试禁用倒数。

    **教学例子：** 两者都能产生 x_a x_b，DCDN 还可产生 x_a/x_b。 禁用所有分母时只应得到乘积交叉和残差。

    对照来源：[dcdn-cross](../../../recommendation-components/2611.27514-dcdn-cross/README.md) · [dcn-v2](../../../reproductions/2008.13535-dcn-v2/README.md)

### 混合矩阵与行为读取如何分工？ {#cross-dec26-unimixer-v2}

??? note "展开答案与例子"

    **答案：** 与 HSTU 逐点因果聚合相比，UniMixer-V2 的局部和全局矩阵分别绑定 token 与通道，序列版另读原始历史。评估用户侧复用还要单独检查信息流方向。

    **教学例子：** 列向量 [0.3, 0.4] 的范数为 0.5，BallNorm 保持原值，单位归一化会将其变为 [0.6, 0.8]。对 [3, 4] 两者都会给出 [0.6, 0.8]。

    对照来源：[unimixer-v2](../../../recommendation-components/2612.34300-unimixer-v2/README.md) · [hstu](../../../reproductions/2402.17152-hstu/README.md)

## 更新记录 {#updates}

新论文带来新路线、改变取舍，或补充现有路线时，都在这里说明。

**2026-12-26** · 与 HSTU 逐点因果聚合相比，UniMixer-V2 的局部和全局矩阵分别绑定 token 与通道，序列版另读原始历史。评估用户侧复用还要单独检查信息流方向。

涉及：[unimixer-v2](../../../recommendation-components/2612.34300-unimixer-v2/README.md)

**2026-12-18** · DCN-V2 通过低秩专家显式交叉产生普通多项式项；DCDN 增加原始锚点的受控负幂，能直接产生 x_a/x_b。

涉及：[dcdn-cross](../../../recommendation-components/2611.27514-dcdn-cross/README.md) · [dcn-v2](../../../reproductions/2008.13535-dcn-v2/README.md)

**2026-12-18** · OmniPreRank 在粗排与精排权重/状态之间复用计算；FiGen 在塔间用条件生成并做轻量目标交互。

涉及：[figen-cvae](../../../recommendation-components/2612.22932-figen-cvae/README.md) · [omniprerank](../../../recommendation-components/2611.40289-omniprerank/README.md)

**2026-12-18** · CC-RankMixer 在训练阶段共享 FFN 中心并在服务折叠；RecFormer 蒸馏通过训练专用 hidden 支路向主骨干传信号。

涉及：[recformer-kd](../../../recommendation-components/2612.26106-recformer-kd/README.md) · [cc-rankmixer](../../../recommendation-components/2611.40710-cc-rankmixer/README.md)

**2026-12-04** · 新增腾讯Moira，将场景显式路径/固定稀疏元素混合与RankMixer专家稀疏及价值分层服务区分；保留20/80是请求路由、overall含GD、QPS倒数资源计算和未报p值等边界。只交CPU L1组件，完整私有分布式训练/生产矩阵成本过高不复现（审查DONE），不晋级模型或Evolve能力。

涉及：[moira](../../../recommendation-components/2612.00834-moira/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

**2026-12-01** · 补入cc-rankmixer原文、CPU边界与成本终态，明确同主题方法的操作层次与不可比口径。

涉及：[cc-rankmixer](../../../recommendation-components/2611.40710-cc-rankmixer/README.md) · [rankmixer](../../../reproductions/2507.15551-rankmixer/README.md)

**2026-12-01** · 补入omniprerank原文、CPU边界与成本终态，明确同主题方法的操作层次与不可比口径。

涉及：[omniprerank](../../../recommendation-components/2611.40289-omniprerank/README.md) · [onetrans-v2](../../../reproductions/2609.28589-onetrans-v2/README.md)

**2026-11-30** · 保护补录Meta2025原始首发的TESRv3修订，核真实两组生产A/B并限制Advanced包归因；区分SIM检索压缩与TESR执行复用、模型/服务QPS。私有资产不可得终态未复现，成本未知，无本地代码/指标。

涉及：[tesr](../../../recommendation-components/2511.21095-tesr/README.md) · [sim](../../../reproductions/2006.05639-sim/README.md)

**2026-11-26** · 只实现给定per-domain state/candidate张量上的Eq5–7、9–15：真实两层PCN、双线性factor、单层active-only MHA、域gate/classifier、GRL、正交和sampled-softmax。没有多模态encoder、RQ-VAE/语义码本、item/history backbone、Eq8 task-level冷启动Lcf、完整LTN或三阶段训练器；因此不宣称完整CAMAR。bias-free factor、MHA细节/MLP隐藏宽度等原文未唯一给出，显式采用本地参考配置。

涉及：[camar](../../../recommendation-components/2611.33628-camar/README.md) · [lazunirec](../../../recommendation-components/2611.32590-lazunirec/README.md)

**2026-11-25** · 执行Eq7低秩任务投影、Eq10/11 sparse shared/private输出组合、Eq12–14 EMA evidence/相对权重/停止梯度及Eq15–17请求内MaxSim/KL，并用真实autograd验证参数路径。输入router scores/expert outputs/已探测gradient与interest probabilities是显式张量，不虚构未给细节的条件router或概率头。未实现完整Transformer/RMSNorm/attention mask、embedding、场景数据管线、expert网络、MoE z-loss、训练调度与部署；因此不是完整模型、正式benchmark或Evolve算子。

涉及：[lazunirec](../../../recommendation-components/2611.32590-lazunirec/README.md) · [onetrans-v2](../../../reproductions/2609.28589-onetrans-v2/README.md)

**2026-11-24** · 按 ECHO v3 §4.6 更新线上证据：快手和快手极速版的 App 总使用时长分别提升 0.240% 和 0.373%。v3 未给出人均提升；此更新不改变长历史机制对比，也不是本地选择器损失的实测结果。

涉及：[echo-selector-loss](../../../recommendation-components/2610.28569-echo-selector-loss/README.md)

**2026-11-20** · LONGER先用少量query读取长历史，后续主要在压缩token上计算；DNA不靠删掉历史token，而让每个历史token从少量请求token吸收上下文，下一层继续读更新后的完整S。两者都关注候选共享，但共享的对象和更新时机不同；本地诊断不提供二者推荐指标胜负。 原文线上证据与本地合同分开记录。

涉及：[dna](../../../recommendation-components/2611.25659-dna/README.md) · [longer](../../../reproductions/2505.04421-longer/README.md)

**2026-11-19** · 输入是显式小型事件/候选特征；未训练teacher或复现词表、每日缓存、RTB数据和生产服务。负控改目标/未来反馈保持预测不变；KD反传到compressor，但不能据此推断NE或ACV收益。 完整高成本实验不复现，审查DONE。

涉及：[xsplit-argus](../../../recommendation-components/2611.24283-xsplit-argus/README.md) · [argus](../../../reproductions/2507.15994-argus/README.md)

**2026-10-27** · 首版：比较din、hstu、longer、slimper、rankmixer，围绕交互对象：历史内部、目标读取还是字段混合与每层传播的状态及原始历史是否持续可读建立分析和跨论文问答。

覆盖 73 篇主题资料；目录见下。

<details class="ar-deep-catalog" markdown="1"><summary>本主题全部 85 篇资料</summary>

目录归类覆盖本主题全部资料；重点对照范围以上表为准。

- [AdaF²M²: Comprehensive Learning and Responsive Leveraging Features in Recommendation System](../../../reproductions/2501.15816-adaf2m2/README.md)
- [Scaling Recommender Transformers to One Billion Parameters](../../../reproductions/2507.15994-argus/README.md)
- [Behavior Sequence Transformer for E-commerce Recommendation in Alibaba](../../../reproductions/1905.06874-bst/README.md)
- [CADET: Context-Conditioned Ads CTR Prediction With a Decoder-Only Transformer](../../../reproductions/2602.11410-cadet/README.md)
- [CCFormer: Efficient Cross-Field Interaction and Hierarchical Sequence Compression for Industrial Recommendation at Tencent](../../../reproductions/2607.28070-ccformer/README.md)
- [ChronicleRec: Pre-training Temporally Anchored Tokens for Lifelong User Modeling](../../../reproductions/2609.12375-chronicle-rec/README.md)
- [ClockRoPE: Random Fourier Rotations for Temporal Routine Modeling](../../../reproductions/2607.26369-clockrope/README.md)
- [CMSL: Constructive Multi-Sequence Learning for Recommendation Systems](../../../reproductions/2606.28533-cmsl/README.md)
- [DCN V2: Improved Deep &amp; Cross Network and Practical Lessons for Web-scale Learning to Rank Systems](../../../reproductions/2008.13535-dcn-v2/README.md)
- [DeepFM: A Factorization-Machine based Neural Network for CTR Prediction](../../../reproductions/1703.04247-deepfm/README.md)
- [Deep Interest Evolution Network for Click-Through Rate Prediction](../../../reproductions/1809.03672-dien/README.md)
- [Deep Interest Network for Click-Through Rate Prediction](../../../reproductions/1706.06978-din/README.md)
- [ECHO: Efficient Cascade with Homogeneous Operators for Distillation-Guided 100K-Sequence Modeling](../../../recommendation-components/2610.28569-echo-selector-loss/README.md)
- [FuXi-α: Scaling Recommendation Model with Feature Interaction Enhanced Transformer](../../../reproductions/2502.03036-fuxi-alpha/README.md)
- [Towards Large-scale Generative Ranking](../../../reproductions/2505.04180-genrank/README.md)
- [GenRec: An LLM-Backed Recommendation Ranker at Netflix](../../../reproductions/2608.10257-genrec-netflix/README.md)
- [Heterogeneous Ranking in Industrial-Scale Recommender Systems: A Case Study](../../../reproductions/2607.27577-ha-moe/README.md)
- [HELIX: Purified and Unified - Rethinking Feature Interaction and Sequence Modeling for Large-Scale Recommendation](../../../reproductions/2609.37183-helix/README.md)
- [HiSAC: Hierarchical Sparse Activation Compression for Ultra-long Sequence Modeling in Recommenders](../../../reproductions/2602.21009-hisac/README.md)
- [Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](../../../reproductions/2603.00980-hpgr/README.md)
- [Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations](../../../reproductions/2402.17152-hstu/README.md)
- [HyFormer: Revisiting the Roles of Sequence Modeling and Feature Interaction in CTR Prediction](../../../reproductions/2601.12681-hyformer/README.md)
- [IntHQ: Task-Interactive Hierarchical Query on Dual-Stream Representations for Generative Recommendation](../../../reproductions/2608.09634-inthq/README.md)
- [JourneyFormer: Encoding Airbnb Guest Journey with Sequence Modeling](../../../reproductions/2606.19108-journeyformer/README.md)
- [Kunlun: Establishing Scaling Laws for Massive-Scale Recommendation Systems through Unified Architecture Design](../../../reproductions/2602.10016-kunlun/README.md)
- [LazFormer: Scaling Transformers for Industrial Recommendation via Transferable Generative Pre-training](../../../reproductions/2609.14978-lazformer/README.md)
- [An Industrial-Scale Sequential Recommender for LinkedIn Feed Ranking](../../../reproductions/2602.12354-linkedin-feed-sr/README.md)
- [LLaTTE: Scaling Laws for Multi-Stage Sequence Modeling in Large-Scale Ads Recommendation](../../../reproductions/2601.20083-llatte/README.md)
- [Long-History User Transformers for Real-Time Ad Ranking](../../../reproductions/2607.14331-long-history-transformer/README.md)
- [LONGER: Scaling Up Long Sequence Modeling in Industrial Recommenders](../../../reproductions/2505.04421-longer/README.md)
- [MDL: A Unified Multi-Distribution Learner in Large-scale Industrial Recommendation through Tokenization](../../../reproductions/2602.07520-mdl/README.md)
- [Memento: Personalized RAG-Style Long-Retention Data Scaling for Online Ads Recommendation](../../../reproductions/2605.24051-memento/README.md)
- [MixFormer: Co-Scaling Up Dense and Sequence in Industrial Recommenders](../../../reproductions/2602.14110-mixformer/README.md)
- [ML-DCN: Masked Low-Rank Deep Crossing Network Towards Scalable Ads Click-through Rate Prediction at Pinterest](../../../reproductions/2602.09194-ml-dcn/README.md)
- [Compress, Cross and Scale: Multi-Level Compression Cross Networks for Efficient Scaling in Recommender Systems](../../../reproductions/2602.12041-mlcc/README.md)
- [MSN: A Memory-based Sparse Activation Scaling Framework for Large-scale Industrial Recommendation](../../../reproductions/2602.07526-msn/README.md)
- [Not Only NTP: Extending Training Signal Coverage for Generative Recommendation](../../../reproductions/2607.12277-nontp/README.md)
- [OneModel: A Unified Foundation for Platform-Scale Multi-Scenario Ranking](../../../reproductions/2608.18606-onemodel/README.md)
- [OnePiece: Bringing Context Engineering and Reasoning to Industrial Cascade Ranking](../../../reproductions/2509.18091-onepiece/README.md)
- [OneRank: Unified Transformer-Native Ranking Architecture for Multi-Task Recommendation](../../../reproductions/2606.16838-onerank/README.md)
- [OneTrans: Unified Feature Interaction and Sequence Modeling with One Transformer in Industrial Recommender](../../../reproductions/2510.26104-onetrans/README.md)
- [OneTrans-V2: Unifying Retrieval, Pre-rank, and Fine-rank with One Transformer in Industrial Recommender](../../../reproductions/2609.28589-onetrans-v2/README.md)
- [PinFM: Foundation Model for User Activity Sequences at a Billion-scale Visual Discovery Platform](../../../reproductions/2507.12704-pinfm/README.md)
- [POEM: Partial-Order Enhanced Real-Time Sequential Modeling for Recommendation](../../../reproductions/2606.29946-poem/README.md)
- [RankMixer: Scaling Up Ranking Models in Industrial Recommenders](../../../reproductions/2507.15551-rankmixer/README.md)
- [RankUp: Towards High-rank Representations for Large Scale Advertising Recommender Systems](../../../reproductions/2604.17878-rankup/README.md)
- [Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction](../../../reproductions/2609.37905-recap-ctr/README.md)
- [Not All Is Lost: Repairing Lossy User Preference States of Personalization Encoders](../../../reproductions/2610.01270-repair-state/README.md)
- [From Language to Behavior: Scaling Sequence Transformers for Industrial Recommendation Ranking with Rec-Native Designs](../../../reproductions/2609.01240-rest/README.md)
- [Learning to Forget: Satiation-Aware Long-Sequence Transducers for Mitigating Post-Purchase Redundancy](../../../reproductions/2607.12714-sam/README.md)
- [Self-Attentive Sequential Recommendation](../../../reproductions/1808.09781-sasrec/README.md)
- [Beyond Item IDs: Scaling Short-Form-Video Recommendation via Semantic-Native Long Sequence Modeling](../../../reproductions/2606.07546-semantic-native-longseq/README.md)
- [SequenceO1: End-to-End Ultra-Long (100K) Sequence Modeling in Recommendation with Low-Rank Caching](../../../reproductions/2609.08443-sequenceo1/README.md)
- [Search-based User Interest Modeling with Lifelong Sequential Behavior Data for CTR Prediction](../../../reproductions/2006.05639-sim/README.md)
- [SlimPer: Make Personalization Model Slim and Smart](../../../reproductions/2607.12281-slimper/README.md)
- [SORT: A Systematically Optimized Ranking Transformer for Industrial-scale Recommenders](../../../reproductions/2603.03988-sort-ranking/README.md)
- [Unleashing the Potential of Sparse Attention on Long-term Behaviors for CTR Prediction](../../../reproductions/2601.17836-sparsectr/README.md)
- [SpecFormer: Mitigating Embedding and Attention Collapse via Spectral-Aware Transformer for Recommendation](../../../reproductions/2607.24025-specformer/README.md)
- [Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation](../../../reproductions/2608.07055-tm20k/README.md)
- [TMallGS: Scaling Unified Feature and Sequence Modeling for Generative E-commerce Search](../../../reproductions/2607.13398-tmallgs/README.md)
- [TokenMixer-Large: Scaling Up Large Ranking Models in Industrial Recommenders](../../../reproductions/2602.06563-tokenmixer-large/README.md)
- [TransAct V2: Lifelong User Action Sequence Modeling on Pinterest Recommendation](../../../reproductions/2506.02267-transact-v2/README.md)
- [TransX: Scaling Transformer-based Recommendation via Behavioral and Serving Stream Crossings](../../../reproductions/2607.28940-transx/README.md)
- [TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery](../../../reproductions/2605.23702-tubifm/README.md)
- [TWIN V2: Scaling Ultra-Long User Behavior Sequence Modeling for Enhanced CTR Prediction at Kuaishou](../../../reproductions/2407.16357-twin-v2/README.md)
- [Bending the Scaling Law Curve in Large-Scale Recommendation Systems](../../../reproductions/2602.16986-ultra-hstu/README.md)
- [UniFormer: Efficient and Unified Model-Centric Scaling for Industrial Recommendation](../../../reproductions/2606.27058-uniformer/README.md)
- [UniRec: Cross-Stage Multi-Task Fusion with Preference Optimization for Cascaded Recommender Systems](../../../reproductions/2609.11052-unirec/README.md)
- [UniScale: Synergistic Entire Space Data and Model Scaling for Search Ranking](../../../reproductions/2603.24226-uniscale/README.md)
- [UxSID: Semantic-Aware User Interests Modeling for Ultra-Long Sequence](../../../reproductions/2605.09040-uxsid/README.md)
- [WHALE: A Scalable Unified Model for Recommendation with Wukong-HSTU Architecture](../../../reproductions/2607.17017-whale/README.md)
- [Wide &amp; Deep Learning for Recommender Systems](../../../reproductions/1606.07792-wide-deep/README.md)
- [Zenith: Scaling up Ranking Models for Billion-scale Livestreaming Recommendation](../../../reproductions/2601.21285-zenith/README.md)
- [X-split Argus: Learning Reusable History Tokens for Efficient CTR Prediction](../../../recommendation-components/2611.24283-xsplit-argus/README.md)
- [DNA: Unlocking Depth Scaling in CTR Models](../../../recommendation-components/2611.25659-dna/README.md)
- [LazUnirec: Unifying Retrieval and Ranking in Multi-scenario Industrial Recommendation](../../../recommendation-components/2611.32590-lazunirec/README.md)
- [Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](../../../recommendation-components/2611.33628-camar/README.md)
- [TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design](../../../recommendation-components/2511.21095-tesr/README.md)
- [OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking](../../../recommendation-components/2611.40289-omniprerank/README.md)
- [CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking](../../../recommendation-components/2611.40710-cc-rankmixer/README.md)
- [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](../../../recommendation-components/2612.00834-moira/README.md)
- [RecFormer: Unified Feature Interaction and Sequence Modeling from Co-Scaling to Industrial Serving](../../../recommendation-components/2612.26106-recformer-kd/README.md)
- [FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search](../../../recommendation-components/2612.22932-figen-cvae/README.md)
- [Deep Cross-Division Network for Product-and-Ratio Feature Interactions in Industrial Ranking](../../../recommendation-components/2611.27514-dcdn-cross/README.md)
- [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](../../../recommendation-components/2612.34300-unimixer-v2/README.md)

</details>

[进入本主题逐篇四层问答](../../paths/recommendation/history-ranking-backbones.md) · [返回全部精读卡片](../index.md)
