# 按年月

同月论文保留在同一小节，但每篇独占一行，并附主要方法简介。

## 2026-10
- [WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search](../../recommendation-components/2611.00530-wesearch/README.md)：先检索粗粒度簇并合并其中的原子文档，再用OPQ查表粗排和特征FFN精排，避免固定SID的早期路径错误；固定簇与码本支持新文档滚动挂载。本地仅验证候选空间、量化距离恒等式与新旧快照隔离，不代表训练/生产质量复现。
- [KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](../../recommendation-components/2610.36973-kl-mopd/README.md)：先在冻结初始学生的生成前缀上按位置估计到两位教师的反向KL，以其比例固定教师权重。当前学生在自己的前缀上最小化加权反向KL；本地仅实现校准和可微损失，不运行推荐器或继承线上收入增益。
- [PailitaoMMSearch2.0 Technical Report: Scaling Generative Retrieval to Unified End-to-End Multimodal Search](../../recommendation-components/2610.36958-pailitao-mmsearch2/README.md)：以原图和自由文本直接生成商品SID集合，用组合数据工具、商品知识CPT、混合推理预算SFT和意图均衡RL扩展统一多模态搜索。Sample–Beam分离推理采样与SID束生成以对齐多结果服务；完整实验高成本不复现。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [PinGER: Token-Efficient Generative Retrieval with Semantic IDs](../../recommendation-components/2610.33435-pinger/README.md)：用训练专用SID与历史dense的非对称mask保留多级监督而压缩服务输入，再按共同前缀深度分配beam并用所有前缀DPO加NTP锚校准排序偏好。本地仅实现可核对的数值机制，不实现生产模型/稀疏kernel或复现线上收益。
- [Hierarchical GTV Estimation: Bridging the Gap between Container-Level Ranking and Item-Level Conversion](../../recommendation-components/2610.32420-hge/README.md)：先以商品自注意力编码竞争，再注入用户/门店/上下文；将门店GTV拆为转化概率乘条件商品购买概率、数量和价格之和，再用有符号残差与按样本门控融合通用回归。本地是Eqs2--11可微L1组件，不含DIN/DCN、论文完整Dice塔或生产训练，不能声称复现+1.42%线上收益。
- [Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest](../../recommendation-components/2610.33248-pinterest-rlbp/README.md)：保留高频PID，在日级从9个P/I倍率动作中选择，分别回归预算利用率与CPC相对生产基线的变化，再按生命周期融合并top-K随机选择。实际部署gamma为0；本地实现双头目标、负CPC奖励与有界策略/IPS核，不实现私有Q网络或线上出价。
- [OneLatent: Latent Reasoning for Efficient Foundation Recommendation Models](../../recommendation-components/2610.30675-onelatent/README.md)：用探索/评价/归因三视角监督、三阶段latent-token对齐和活跃度课程训练，将在线生成缩为三层SID；异步缓存避开请求关键路径。正文量化A/B与全流量部署符合工业证据门槛；完整实验成本过高，不复现（审查 DONE）。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [PAIR: Preference-Aligned Intent Retrieval for Premium People Recommendation at LinkedIn](../../recommendation-components/2610.30941-pair/README.md)：通过曝光条件偏好对比目标、可学习位置历史注意力和归一化加性融合建模职业社交互补意图。本地仅实现可独立验证的向量/损失组件；原8GPU私有数据完整实验成本过高，不复现（审查 DONE）。
- [Progressive Learning from Content to Relevance to Personalization for CTR Prediction](../../recommendation-components/2610.29138-finesid/README.md)：把多尺度视觉和字段化文本离散token送入有序融合/HiFormer，先用教师软相关性训练整个共享预测器，再保留完整状态迁移到个性化CTR微调。正文有淘宝七天量化线上A/B；64H20与私有大数据成本过高，仅收录方法和证据，不提供伪替代运行。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking](../../recommendation-components/2610.27423-baseline-incremental/README.md)：保留原始参与度预测，并为相对用户、商品或请求基线的增量项独立加权；实现logit/raw比较、sigmoid门、hinge及地板不消失的降权门。正文有全流量部署与四臂线上消融；本地仅L1评分机制，不复现私有排名系统或线上收益。
- [ECHO: Efficient Cascade with Homogeneous Operators for Distillation-Guided 100K-Sequence Modeling](../../recommendation-components/2610.28569-echo-selector-loss/README.md)：用户侧DS保存原始历史记录，再由目标感知TFR读取；候选感知教师用逐目标软分布和选择边界成对监督训练DS。本地实现温度缩放CE、detached挖掘/权重与全batch归一边界损失，A100验证梯度隔离；不实现完整TWIN、实时双图或排名能力。
- [SPAR: Stepwise Personalized Autoregressive Recommendation with Prefix-Balanced Semantic IDs](../../recommendation-components/2610.27898-spar-prefix-balance/README.md)：PATH按已生成SID前缀读取粗到细用户记忆，RQ-PIB在冻结残差码本后按历史交互负载修复兄弟分支；本地只实现含不可分商品权重上界的最小可行失真移动，不声称全局最优、不训练PATH/Qwen/DPO。
- [Don't Rewrite the SID Map: Topology Preservation for Generative Retrieval in Dynamic E-Commerce Search](../../recommendation-components/2610.26105-sid-topology/README.md)：冻结旧商品完整三层SID，只按新价值排名给新商品分配路径，允许新商品与原头部token碰撞，不通过移动旧路径强行去重。实现价值先验、HC桶、增量插入和映射漂移审计；语义前缀由调用方提供，不训练RQ-VAE或LLM，64卡生产完整实验成本过高不复现。
- [MAPS: A Multi-Agent Personalized Script-Driven Video Advertising System Enhanced by Reinforcement Learning](../../recommendation-components/2610.25748-maps-creative/README.md)：以画像、脚本、导演和反思四Agent将广告创意从静态检索转为个性化生成，脚本SFT后用结构、偏好和商品事实的混合奖励优化，再按线上反馈路由最小修改。正文有快手场景量化A/B；仅收录方法与成本，不把奖励加权器包装为完整视频广告系统。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [CASI](../2610.20293-casi/README.md)：冻结一次检索的候选快照，重组子集并以 Shapley 分配动作信用，再通过有界零和投影生成优势。本地只执行 CPU 信用组件，私有拍卖与 LLM 策略训练不复现。
- [UniSGR-V2 / TacGR](../2610.16132-unisgr-v2/README.md)：逐级预测连续商品侧信息并在解码器内交叉，同时补充语义码生成和多目标排序；锚定塔防坍塌，单向掩码隔离噪声。**成本过高，暂不复现；待验收，未注册可执行入口。**
- [WeGR](../2610.16979-wegr/README.md)：联合协同语义量化与生成检索，以码字刷新、残差保真和碰撞约束改善编码，再逐级扩大偏好奖励与策略更新的SID前缀。
- [LLM-based User-Product Relevance Evaluation for DPA](../2610.14550-snap-dpa-relevance/README.md)：用语义ID与事件分组形成带权意图，人工对齐自动发现的相关性准则并蒸馏学生judge，将候选覆盖聚合为MicroRel/MacroRel。**成本过高，暂不复现；待验收，未注册可执行入口。**
- [FORTE](../2610.13806-forte/README.md)：用类型约束的配对扰动、跨时间窗多目标门槛和真实重训选择可退役特征，再审计依赖消费者的移除顺序。
- [AgentWebRec](../2610.01705-agent-web-rec/README.md)：以语义—时间衰减检索私有记忆，并在低置信时门控协作偏好模式。
- [Neither Black nor White: Balancing Semantic and Collaborative Signals with Graph-Informed Semantic IDs (GrIS)](../2610.01533-gris/README.md)：将内容语义与协同图联合写入层级 Semantic ID；图为空时退化为内容量化。
- [Not All Is Lost: Repairing Lossy User Preference States of Personalization Encoders](../2610.01270-repair-state/README.md)：从冻结 encoder 的历史 cache 选择纠正证据，以 residual update 修复有损 preference state。
- [Optimizing Effective Training Time for Large-Scale Recommendation Systems](../2610.02057-effective-training-time/README.md)：把 wall time 拆为真正消费新数据的训练时间与初始化、编译、checkpoint、发布和恢复损耗，并按 owner 定位。
- [RPTune](../2610.00964-rptune/README.md)：联合查询—商品打分和可学习目录调整，裁剪候选后按优先级编排 LLM 上下文。

## 2026-09
- [Generative End-to-end Ad Retrieval at Douyin](../2609.39327-gear/README.md)：用正交基参数化的 BasisVQ/BasisRQ 学习层级广告 Semantic ID，并对碰撞候选执行上下文条件重排。
- [CohortMix-TS](../2609.37800-cohortmix-ts/README.md)：用历史 cohort 的混合 Beta 先验 warm-start 新用户，再以 Thompson slate 和反馈后验更新执行跨 cohort 冷启动。
- [GRP v0.1](../2609.36688-grp/README.md)：以独立 Semantic ID block、生成/排序梯度隔离和带单边召回保护的 mGRPO，渐进式把统一生成模型接入召回与排序。
- [HELIX](../2609.37183-helix/README.md)：交错扩展序列建模与候选特征交互，并以单向信息流保持用户序列状态可跨候选复用。
- [RECAP CTR](../2609.37905-recap-ctr/README.md)：在共享递归 backbone 上形成多条 estimator route，并通过 route 平均和 trajectory EMA 扩展 CTR estimator；无线上 A/B，只作为学术机制与 Evolve 算子。
- [EvoSkillRec](../2609.34552-evoskillrec/README.md)：把推荐结构拆成带类型的可执行 skill genome，只将 validation 改善的组合晋级到可复用技能库。
- [PromptShift](../2609.34229-promptshift/README.md)：比较身份提示与无身份参考列表的偏移，并按用户主流度混合相关分和逆群体流行度进行缓解。
- [FLVM](../2609.32839-flvm/README.md)：用受限时长/时段基线与三因子高斯潜变量解释长观看、点击、喜欢和讨厌；公开数据诊断未证明稳定正负语义。
- [KuaFu](../2609.31045-kuafu/README.md)：把单条行为压成可跨用户复用的低维记忆，通过双轴投影和分阶段训练控制长历史压缩后的事实损失；本地仅完成公开 MRQA 诊断。
- [X-Rec](../2609.29180-xrec/README.md)：先预测 item 的语义聚类锚点，再沿球面测地线训练条件速度场，以末层交互生成多兴趣召回向量。
- [Learned Cross-Task Relationships in Multi-Task Models](../../recommendation-components/2609.28776-cross-task-relationships/README.md)：在共享多任务网络中加入成对 cross-label 或缺失的无条件辅助头，显式估计联合概率与协方差。公开 KuaiRand 小切片对比原始边际头、真实联合标签和打乱联合标签控制；不混淆辅助训练收益与把新预测输入下游 RL 策略的生产收益。
- [OneTrans-V2](../2609.28589-onetrans-v2/README.md)：用共享因果历史编码执行决策条件三级 SID 检索、预排/精排双目标学习和精排到预排蒸馏。
- [Light Heads](../2609.25433-light-heads/README.md)：通过 stop-gradient 隔离新多任务目标，并在训练窗口重置轻头以保持跨模型预测空间一致。
- [Google Music LLM Rationales](../2609.23877-music-rationales/README.md)：把真实 LLM 艺人提名与理由生成放在异步离线阶段，在线仅用过滤后的缓存画像或 CF 回退。
- [MuSeR](../2609.23677-muser/README.md)：分层压缩长序列、学习多组兴趣查询，并按候选自适应融合兴趣与物品内容特征。
- [UNIQUE](../2609.23718-unique/README.md)：用反馈感知扁平 code、共享前缀与目标注意力联合执行生成召回和曝光排序。
- [EvoPilot](../2609.21257-evopilot/README.md)：以匹配比较协议、artifact attestation 和 fail-closed verifier 审计 Agent 自动提出的工业推荐实验。
- [ANGLE](../2609.18296-angle/README.md)：以层次文本标识、生成/判别/排序联合目标和动态约束 beam 完成一步广告检索。
- [GESE](../2609.15094-gese/README.md)：多样性/忠实度约束的标题探索与上下文选择。
- [LazFormer](../2609.14978-lazformer/README.md)：生成式预训练、排序残差适配与 hybrid sparse attention。
- [ChronicleRec](../2609.12375-chronicle-rec/README.md)：把超长历史压成有时间顺序、可缓存、覆盖多个 horizon 的 Chronicle Tokens。
- [MIMA](../2609.12842-mima/README.md)：将同请求多正例排他分配给多个兴趣，并以 activation routing 校准跨兴趣召回分数。
- [SIRF](../2609.11752-sirf/README.md)：将复杂平台规则内化为 trigger/exemption 交互表征，再在独立数据上选择满足 P95 的裁决阈值。
- [UniRec](../2609.11052-unirec/README.md)：联合预排和精排融合，以跨阶段偏好对齐和组相对正则减少级联偏差。
- [BAFF](../2609.08725-baff/README.md)：按广告排名差和出价差过滤受 RTB A/B 对侧策略污染的训练日志。
- [SequenceO1](../2609.08443-sequenceo1/README.md)：把远期超长历史压成固定预算 sketch，并与近期行为分支融合。
- [AutoLR: Automating the Path from Research to Launch Review in Industrial Recommender Systems](../2609.04871-autolr/README.md)：以多专家评审、证据加权预算和确定性晋级门串联研究、实验与上线评审。
- [Beyond Co-purchase Relation: Evolution of Complementary Recommendations at Allegro](../2609.05063-allecompanion/README.md)：用 ComCat 互补类别图、类别约束双塔和 Category Adapter 过滤共购噪声。
- [CORAL](../2609.02730-coral/README.md)：在预算与执行约束下让 LLM 连续提出推荐配置，并以最近实验记忆和生产反馈驱动下一轮优化。
- [From Language to Behavior: Scaling Sequence Transformers for Industrial Recommendation Ranking with Rec-Native Designs](../2609.01240-rest/README.md)：用双门控时序编码抑制行为噪声，并将重型用户编码与轻量候选交叉解耦，实现请求内共享计算。
- [TGR: Advancing Industrial Recommendation from Generative-Paradigm Ranking toward Unified Generation and Reasoning](../2609.00986-tgr/README.md)：统一分层语义 ID 生成、列表排序和离线 reason token 注入，在一套框架中覆盖生成与推理。
- [RecEvolve](../2609.01622-recevolve/README.md)：以知识库驱动候选提案、隔离实验、critic gate、冠军继承和回滚，形成可审计的推荐自主进化闭环。

## 2026-08
- [CAMIE: Co-Engagement-Aware Multimodal Item Embeddings for Snap Dynamic Product Ads Retrieval](../2608.30255-camie/README.md)：用共同互动商品对训练对称多模态向量，使内容表征同时保留用户旅程中的行为相似性。
- [SetMIR: Multi-Interest Retrieval as Set Prediction](../2608.30251-setmir/README.md)：把多兴趣召回改写为集合预测，以 presence gate 和 query-level NMS 动态减少重复 ANN 请求。
- [VK Friend-GNN](../2608.27413-friend-gnn/README.md)：以多哈希共享表压缩超大用户 embedding，并用时序邻接与 cutoff 避免邻居采样泄漏未来边。
- [DCEO](../2608.25635-dceo/README.md)：以直接因果效应估计长期用户价值，并学习请求级多目标排序权重。
- [TransRetrieval](../2608.25528-transretrieval/README.md)：用 target-token 压缩和多域归一化扩展 Transformer 工业召回。
- [TAGR](../2608.24034-tagr/README.md)：用稳定两级语义/协同 ID、多尺度用户兴趣和行为价值门控，在直播广告中生成兼顾相关性与商业价值的候选。
- [From a Static Multi-Level Small Semantic Codebook to a Dynamic Single-Level Large Semantic Codebook for Generative Recommendation](../2608.21012-dynamic-codebook/README.md)：用曝光加权动态大码本替代多级小码本，并保留独立碰撞码以缩短 SID 解码。
- [OneModel](../2608.18606-onemodel/README.md)：以共享长序列 backbone、场景条件门控和全局/局部分层表征统一推荐、广告与商家排序。
- [Multimedia Asset Personalization via Multimodal Embeddings at Netflix](../2608.18322-netflix-mediafm/README.md)：把冻结多模态 embedding 接入统一资产双塔，并用查询相似度增强搜索画布打分。
- [Once Generated, Ranked: End-to-End Generative Slate Recommendation with Unified Semantic-Collaborative IDs](../2608.17613-ogr/README.md)：以统一语义-协同 ID 生成整张 slate，再用列表反馈做保守策略对齐。
- [DrEM](../2608.12778-drem/README.md)：以风险修正和一致性融合提高噪声 pxtr 集成鲁棒性。
- [Sona](../2608.11015-sona/README.md)：压缩长历史并自回归生成层级 Semantic ID，再以 item ranker 统一替换音乐推荐级联。
- [ConnectionMind](../2608.10187-connectionmind/README.md)：在 user-item-tag-social 异构图上以最短正路径 SFT、规则奖励 GRPO 和路径蒸馏执行多步可解释推荐。
- [DREAM](../2608.09408-dream/README.md)：把分层用户意图翻译为可校验的推荐策略参数，并以离线模拟和线上反馈双环更新策略记忆。
- [From Prediction to Incrementality](../2608.10182-incrementality/README.md)：用因果 uplift 和不确定度执行固定预算增量优化。
- [IntHQ: Task-Interactive Hierarchical Query on Dual-Stream Representations for Generative Recommendation](../2608.09634-inthq/README.md)：让多个业务任务在长短双流的不同层级执行交互查询，而非仅共享底层编码。
- [MetaStrategy](../2608.09440-metastrategy/README.md)：根据请求生成带类型的多目标排序策略，并由确定性 compiler 校验、执行和审计。
- [Netflix GenRec](../2608.10257-genrec-netflix/README.md)：把用户历史和内容元数据文本化，以 causal LLM、全目录 ranking head、联合语言/排序目标和 reward weighting 做 prefill-only 精排。
- [PushDualGen: Enabling LLMs to Generate Semantic IDs with Interpretable Copy for Industrial Push Recommendation](../2608.07989-pushdualgen/README.md)：先生成可服务 SID，再按需生成可解释 copy，并在在线侧融合两种表示。
- [TM20K](../2608.07055-tm20k/README.md)：教师全 token、学生合并 token 的长序列蒸馏。
- [Gryphon-v2](../2608.06213-gryphon-v2/README.md)：Yandex 用共享 encoder 串联 SID 生成与 item-level ranking，并从当前 rollout 和真实曝光双路蒸馏高容量 teacher。
- [DEGR](../2608.04809-degr/README.md)：京东把 cohort 多样性约束与 reward-adaptive ORPO 加入生成式重排，再以多样性 greedy selection 输出列表。
- [Twitch Multi-Objective Ranking](../2608.04455-twitch-mor/README.md)：以 fresh/delayed 双目标、生命周期 gate 与共享专家联合优化直播推荐，兼顾即时互动和延迟价值。
- [LLM Thompson Priors](../2608.03382-llm-ts-prior/README.md)：让 LLM 为冷启动评论提供分群 Beta 先验，再由 Thompson Sampling 持续用真实反馈校正探索策略。
- [DME](../2608.02148-dme/README.md)：抖音以 typed latent evidence 与 cross-conditional reconstruction 在保持向量召回效率的同时补足细粒度多模态语义。
- [KGD](../2608.02738-kgd/README.md)：把可刷新预训练知识与下游几何结构解耦，通过 BMTP 与正交约束降低流式推荐迁移时的表示冲突。
- [SPEAR](../2608.01738-spear/README.md)：得物以双 embedding、乘法改写门和 request-specific selector 消除通用词改写捷径。
- [STEPS](../2608.01949-steps/README.md)：把推送执行与下一次唤醒规划成自触发 Agent 闭环，并用轻量 filter 控制开销和异常行为。
- [HRPO](../2608.00750-hrpo/README.md)：按 Semantic ID 层级分配残差 credit-to-go，使生成式推荐的组相对策略优化能感知前缀质量和后续回报。

## 2026-07
- [GALA: Generative Aligned Learning for Adaptive Multimodal Representation in the Taobao Shangou Recommender System](../2607.29213-gala/README.md)：通过三元组预训练、GRPO 行为对齐和 ID/多模态门控形成可部署表示。
- [RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](../2607.29241-recharness/README.md)：用 bandit 在有限预算下路由候选结构实验，并把验证反馈写回下一轮。
- [TransX](../2607.28940-transx/README.md)：行为/服务双流交叉与可缓存长序列编码。
- [CCFormer](../2607.28070-ccformer/README.md)：腾讯以字段分离的 ID/content 表征、门控融合和分层历史压缩，同时降低超长行为序列开销并增强内容泛化。
- [From Understanding to Action: Feedback-Grounded Policy Discovery for Generative Recommendation](../2607.27789-feedback-policy/README.md)：从真实反馈发现生成策略，再用双空间关系蒸馏到轻量线上排序器。
- [HA-MoE](../2607.27577-ha-moe/README.md)：Google Discover 依据 session 内容异构性动态路由多个专长 expert，统一排序开放网页内容。
- [Open Web UFM](../2607.28019-open-web-ufm/README.md)：Teads 在开放网页行为上用双裁剪对比学习与 next-item 目标预训练共享用户编码器，再迁移到广告排序。
- [ROCS](../2607.27744-rocs/README.md)：Meta 将请求侧特征只编码一次，把候选相关交互延后到批量评分阶段，以统一服务检索和排序并提升 QPS。
- [SnapLGR](../2607.28895-snaplgr/README.md)：共参与监督的 residual SID 与 LLM 生成召回。
- [ASARL](../2607.26593-asarl/README.md)：以 ReasonAgent、CriticAgent、GenAgent 闭环整理 QQ 社交搜索数据，再经 SCT、PGO 和 Social Distillation 服务在线模型。
- [ClockRoPE](../2607.26369-clockrope/README.md)：以随机 Fourier 旋转近似日/周周期注意力 prior，并与标准 RoPE 组合建模 routine。
- [DIRECTOR](../2607.26418-director/README.md)：运输优化动态索引与并行全局匹配。
- [OneShot](../2607.27475-oneshot-index/README.md)：把 ranking-shaped 层级索引、全局路径平衡和 neural scoring 统一进端到端工业检索模型。
- [PSG](../2607.26427-psg/README.md)：pair-space 半长度生成式重排。
- [RecoReward](../2607.25901-reco-reward/README.md)：用冻结推荐双塔的目标/非目标亲和力差训练内容描述，并保持线上 content-only serving。
- [Reward Guided Decoding](../2607.25344-reward-guided-decoding/README.md)：KL 正则 reward 引导解码。
- [SWAG](../2607.25233-swag-bid/README.md)：用 masked future plan、七日滑窗目标和逐步 gate 优化跨 episode 自动出价。
- [TWICE](../2607.25404-twice/README.md)：分离点击和转化时钟，以 current-status likelihood 和单调 delay CDF 学习长期 CVR。
- [CORE](../2607.24417-core-relevance/README.md)：美团把 High/Mid/Low 相关性拆成条件二分类，用逐 step GRPO 优化 reasoning，再通过 PostCoT 蒸馏到低延迟双头模型。
- [Memory Layer](../2607.25110-memory-layer/README.md)：把 cache 纳入模型训练，以 eta=1 writeback 和 always-on 属性表征消除训练服务偏差与冷启动缺口。
- [Mosaic](../2607.24015-mosaic/README.md)：Meta 将 memorization、dense、sequential 与 CoTrain 用户表征组织成 specialist fleet，并以 MRM 和 cosine redundancy loss 挖掘增量信息。
- [OxygenREC-v2](../2607.24255-oxygenrec-v2/README.md)：把目标行为写入生成 decoder prefix，并用未来交互 privileged teacher 和熵路由蒸馏内化判别能力。
- [SpecFormer](../2607.24025-specformer/README.md)：谱软化 attention 与谱残差位置编码缓解推荐 Transformer 表征坍缩。
- [UniR²](../2607.24439-unir2/README.md)：快手用 Dual-Query Prefix-Causal Attention 在同一 decoder 序列内统一层级 SID 生成和多目标排序，并以 ranking-only LoRA 隔离梯度。
- [Dual-purpose Semantic IDs](../2607.24865-dual-sid/README.md)：YouTube 用同一分层 SID 表达协同身份，并以 Semantic Decoder 恢复内容语义表示。
- [Melo](../2607.23718-melo/README.md)：以多节点音乐 Agent、实体目录 grounding 和反思重试生成可靠 playlist。
- [YouTube Freshness](../2607.23749-youtube-freshness/README.md)：组合 recency、IPS、可移除 bias tower 与不确定性探索打破新内容反馈环。
- [EGR](../2607.23038-egr/README.md)：共享 LLM 联合学习 item 索引和 user query 向量。
- [BARGE](../2607.21028-barge/README.md)：用 ICA 恢复 item token 结构、HPR 重排累计语义路径，再以 OSQ 正交双通道和 OR-fusion 补充可达候选。
- [PinEqualizer](../2607.22518-pinequalizer/README.md)：在 Pinterest 全漏斗维护 fresh exploration corpus，并以 engagement dropout、内容交叉、分 cohort calibration 和 UCB 减少旧内容偏置。
- [PinDCO](../2609.11943-pindco/README.md)：以创意组件专塔、相对广告分数的增量融合和整页像素惩罚完成动态创意选择。
- [TSGR](../2607.18796-tsgr/README.md)：把 residual semantic prefix 与并行全局/query 价值码结合，再由联合 VRM 完成价值感知生成召回。
- [RAMP](../2607.17473-ramp/README.md)：显式训练个性化和公共字段双路径，用 feature mask 与 prediction alignment 适配隐私受限流量。
- [Pin-SCALE](../sigir2026-pin-scale-pin-scale/README.md)：Pinterest 用 engagement-aware Semantic ID、级联 pooling 与多视角对比学习接入 dense retrieval。
- [UAME](../2607.17092-uame/README.md)：联合预测满意度均值和不确定性，以概率 pairwise loss 和冲突加权缓解多目标标签偏差。
- [WHALE](../2607.17017-whale/README.md)：逐层交换 Wukong 特征交互分支与 HSTU 行为序列分支，构成统一可扩展排序模型。
- [RECAP](../2607.15730-recap/README.md)：维护固定容量流式语义画像，并把历史推荐反馈训练成 GRPO reward，形成画像优化闭环。
- [RecGPT-V3](../2607.15591-recgpt-v3/README.md)：用可演化 Memory Hub、文本/SID 混合基础模型和可重建 latent reasoning 同时改进长期用户理解、商品 grounding 与推理效率。
- [LLM-Based Re-Ranking for Real Estate Search](../2607.14835-real-estate-rerank/README.md)：结合对话需求、房源属性、文本描述与候选集合统计执行 LLM 重排。
- [Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment](../2607.14418-adaptive-ad-load/README.md)：从随机现场实验学习收入—转化曲线，再按请求动态选择广告数量。
- [Downstream Rewards](../2607.14192-downstream-rewards/README.md)：筛选与未来参与度相关的 session reward，并通过模型无关 reward heads 接入多个推荐 surface。
- [Long-History User Transformers](../2607.14331-long-history-transformer/README.md)：离线编码完整历史并缓存固定状态，在线仅融合近期行为以控制广告排序延迟。
- [TMallGS](../2607.13398-tmallgs/README.md)：以 field-wise QKV、噪声门控、FiLM 和逐层误差监督统一电商搜索异构字段。
- [Causal Retrieval](../2607.14161-causal-retrieval/README.md)：Pinterest 用 doubly-robust uplift 判断是否触发 shopping candidate generator。
- [DANet](../2607.12578-danet/README.md)：融合兴趣建模、折扣时频分解与个性化折扣偏好预测 CVR。
- [MESH](../2607.12392-mesh/README.md)：用异构模块塔和 residual gated bias correction 保护 fresh 内容的缩放收益。
- [NONTP](../2607.12277-nontp/README.md)：通过 TCL 感知多步未来轨迹，并以 TDL 为跨域目标增加共享预测头的第二条梯度路径。
- [Proximity Features](../2607.12246-proximity-features/README.md)：自适应聚合地理群体行为，为匿名用户提供不依赖持久 ID 的冷启动信号。
- [SAM](../2607.12714-sam/README.md)：学习购买后兴趣退出及恢复节奏，在注意力层抑制重复推荐。
- [SlimPer](../2607.12281-slimper/README.md)：通过固定知识库的 Select–Match–Refine 循环替代全序列逐层传播，降低长历史排序的计算和中间状态。
- [Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](../2607.26073-guess-where-you-go/README.md)：把时空历史编码为 SID，并以课程训练和长期反馈优化下一 POI 生成。
- [Prompt Generation](../2607.11326-prompt-generation/README.md)：把异构特征组织成配置驱动的生成提示，通过 token 压缩和多种合并策略服务搜索与推荐召回。
- [ZoRRO](../2607.10910-zorro/README.md)：零权重新闻推荐融合 recency、语义和类别关系。
- [Apple Music ELISE](../2607.10239-elise/README.md)：多语言 dense retrieval 与词法索引的分位数校准融合。
- [Cluster GOOBS](../2607.00448-cluster-goobs/README.md)：在线聚类用户或物品表征，并以 cluster-aware sampler 改善训练样本覆盖和头部集中。

## 2026-06
- [GenPage: Towards End-to-End Generative Homepage Construction at Netflix](../2606.31031-genpage/README.md)：用一个模型直接生成整页，并以长期用户奖励和业务约束进行后训练。
- [POEM](../2606.29946-poem/README.md)：由实时多目标排序信号动态构造偏序兴趣序列。
- [NEXT](../2607.24789-next-vlm/README.md)：以 VLM 推理 next intent、检索并验证 directed video edges，再通过离线 NKG 支持低延迟在线注入。
- [CMSL](../2606.28533-cmsl/README.md)：用可学习兴趣 lenses 拆分多兴趣序列，并结合 HSTU 建模不同语义 strand。
- [NOVA](../2606.27243-nova/README.md)：以 architecture gradient 汇总验证和指标反馈，并通过四级级联阻断静默错误架构。
- [UniFormer](../2606.27058-uniformer/README.md)：统一扩展特征 token、行为序列与多任务交互。
- [Recommendation as Generation](../2606.25496-rag-generation/README.md)：用解耦语义 ID 连接生成式推荐和个性化视频生成。
- [TokenMinds](../2606.25147-tokenminds/README.md)：共享序列 encoder，同时输出稠密用户向量和分层 SID 用户 token，再以可学习 token embedding 注入生产排序模型。
- [G2Rec](../2606.20554-g2rec/README.md)：构建可微 soft graph，并联合图结构与生成式双目标学习用户—物品关系。
- [JourneyFormer: Encoding Airbnb Guest Journey with Sequence Modeling](../2606.19108-journeyformer/README.md)：统一编码长短 guest journey 与事件时间，在生产搜索中替代手工序列特征。
- [RankGraph-2](../2606.18379-rankgraph2/README.md)：对图边去热门偏置，离线预计算多跳 PPR，再以 cluster index 服务召回。
- [EvoRec](../2606.28368-evorec/README.md)：让 Research/Code Agent 迭代模型，Skill Evolver 从持久 Memory 中提炼优化方法。
- [OneRank](../2606.16838-onerank/README.md)：原生统一 Transformer 多任务排序与任务私有通道。
- [PIANO](../2606.16641-piano/README.md)：查询驱动兴趣精炼和信息聚合节点的音乐 listwise 重排。
- [Atomic Intent Reasoning](../2606.10357-atomic-intent/README.md)：将跨域行为拆成层级原子意图，离线缓存后按目标候选检索并聚合意图链。
- [ToolRec](../2606.08466-toolrec/README.md)：联合工具相关性、置信度校准和调用代价，减少大模型助手的无效工具推荐。
- [SSRLive](../2606.06970-ssrlive/README.md)：静态/动态 Semantic ID 配合用户—直播间交叉模块，统一内容身份与实时状态。
- [Taiji](../2606.03866-taiji/README.md)：在语义匹配与协同信号之间自适应选择 Pareto 工作点。

## 2026-05
- [SCALR](../2606.00282-scalr/README.md)：学习跨域条件分布并概率采样合成训练事件，替代覆盖度较低的确定性 top-k 翻译。
- [Rec-Distill](../2605.29755-rec-distill/README.md)：结合 batch 与 streaming teacher，把大模型知识蒸馏到轻量推荐 student，并优化跨任务可迁移性。
- [Pinterest Ads LLM](../2605.27856-pinterest-ads-llm/README.md)：对广告主列表进行 SFT/GRPO，让 LLM 作为传统广告召回与排序的补充预测器。
- [Causal Representation Learning for Generalisable Recommendation](../2605.27043-causal-representation/README.md)：残差化环境混杂因素，保留跨环境稳定的因果偏好。
- [L2Rec: Towards Dual-View Understanding of LLMs for Personalized Recommendation](../2605.26717-l2rec/README.md)：用个性化双视图 LoRA-MoE 分别适配语义和行为，再自适应融合。
- [MuChator](../2605.27103-muchator/README.md)：从多轮对话发现显式和潜在意图，并结合会话反馈选择候选。
- [Stochastic Primal-Dual Decoding](../2607.19357-primal-dual-decoding/README.md)：解码时逐步更新约束乘子，在相关性与用户满意度约束之间校正。
- [DeGRe](../2605.25749-degre/README.md)：将离线 lookahead evaluator 的列表价值蒸馏成在线 dense 生成监督。
- [From Item-Only to Query-Item: Query-Conditioned Generative Search with QGS in Quark](../2605.25514-qgs/README.md)：把 query-item 联合序列交给 Linear HSTU，并融合稀疏交叉特征做生成式搜索。
- [AKT-Rec](../2605.23310-akt-rec/README.md)：用 LLM Semantic ID 构造语义簇，以非对称对比学习和活动度门控把头部知识迁移到长尾。
- [HARNESS-LM](../2605.23572-harness-lm/README.md)：以 teacher、L2 对齐和对比精修三阶段训练轻量非对称检索器。
- [Memento](../2605.24051-memento/README.md)：采用 query-conditioned MMR 在相关性与多样性之间动态权衡，进行候选重排。
- [TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery](../2605.23702-tubifm/README.md)：以统一 user story 和任务提示让同一模型完成 item、carousel 与 search 排序。
- [LLM Retrieval](../2605.21969-llm-ad-retrieval/README.md)：通过 domain SFT 生成层级广告属性，构建语义图并约束召回结果对属性扰动的稳定性。
- [FLUID](../2605.21832-fluid/README.md)：将直播多模态切片离散为 slice/room LUCID，以独立 prefix token 晚融合并逐阶段退掉候选 item ID。
- [PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](../2605.21752-pearl-percentile/README.md)：通过多样本对比估计低方差行为 percentile，并扩展到多个直播目标。
- [MDCNS](../2605.19651-mdcns/README.md)：从多种负样本分布协同采样，并通过双模型更新降低单一采样偏差。
- [DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](../2605.17863-dadf/README.md)：冻结成熟 watch-time 模型，学习分布感知乘性残差且保持服务接口不变。
- [GrowthGR](../2605.17994-growthgr/README.md)：用 ItemLTV 与多价值 MoPO 引导生成式召回发现高潜新品。
- [Policy-Grounded Dynamic Facet Suggestions](../2605.16479-policy-facet/README.md)：以离线 taxonomy、在线召回和策略约束排序生成动态搜索 facet。
- [CQ-SID](../2605.14434-cq-sid/README.md)：用类目约束残差 Semantic ID 与 expert-guided GRPO 优化天猫搜索生成式检索。
- [MM-LLM](../2605.09338-mm-llm/README.md)：把多模态内容转成 caption/token 特征，再注入推荐模型增强内容理解。
- [UxSID](../2605.09040-uxsid/README.md)：用兴趣锚点压缩全历史，再以目标语义 ID 做两级探针和全局门控，让语义相近候选共享可缓存的用户兴趣记忆；v1 为 5 月 9 日，本轮依据 10 月 v4 更新实现。
- [A Production-Ready RL Framework for Personalized Utility Tuning with Pareto Sweeping in Pinterest Recommender Systems](../2605.16344-prl-puts/README.md)：以双头 Q 网络和 Pareto 扫描选择可治理的个性化多目标 utility 策略。
- [Effective Knowledge Transfer for Multi-Task Recommendation Models](../2605.05730-ektm/README.md)：按任务相似度把 CTR 知识迁移到多个 CVR 塔，并抑制难例负迁移。
- [PA-Bridge](../2605.05855-pa-bridge/README.md)：对齐主动搜索和被动推荐的表征分布，桥接两类用户表达信号。
- [UniVA](../2605.05803-univa/README.md)：用 Commercial SID 和 generation-as-ranking 统一广告生成，并通过价值对齐 RL 与 trie beam 优化收益。
- [RecGPT-Mobile](../2605.04726-recgpt-mobile/README.md)：将 LoRA+INT8 小模型部署到端侧，通过预算约束 prompt 和 entropy/Jaccard/JS 漂移分数按需生成用户意图。
- [Semantic-Native Long Sequence Modeling](../2606.07546-semantic-native-longseq/README.md)：以层级语义 ID、bigram、时间折叠和 global-local pooling 扩展视频长历史。
- [LWGR](../2605.18771-lwgr/README.md)：把个性化 soft instruction 注入 LLM 世界知识，并用交叉注意力和拉格朗日约束与推荐分数融合。

## 2026-04
- [GloRank](../2604.25291-glorank/README.md)：在全局 SID 空间用 listwise SFT 与 RL 优化全库生成重排。
- [Beyond Static Collision Handling: Adaptive Semantic ID Learning for Multimodal Recommendation at Industrial Scale](../2604.23522-adasid/README.md)：依据碰撞负载、语义相容性和训练阶段动态调节 SID 重叠约束。
- [AgenticRecTune](../2604.26969-agentic-rec-tune/README.md)：Google Discover 以多 Agent 和自进化 SkillHub 自动提出、审查、执行并沉淀推荐配置实验。
- [CS3](../2604.19269-cs3/README.md)：以循环自修正、跨塔同步和级联教师增强可在线部署的双塔召回。
- [Modular Representation Compression: Adapting LLMs for Efficient and Effective Recommendations](../2604.18146-marc/README.md)：从中间层抽取任务相关表征，显式解耦推荐适配与低维压缩。
- [RankUp: Towards High-rank Representations for Large Scale Advertising Recommender Systems](../2604.17878-rankup/README.md)：随机置换多 embedding、全局 token 和任务解耦共同提升表征有效秩。
- [GenRec](../2604.14878-genrec/README.md)：用 page-wise NTP、非对称 Token Merger 和带 NLL 正则的 GRPO-SR 优化整页结果。
- [HILL](../2604.12965-hill-index/README.md)：用跨层 residual quantization 学习 coarse-to-fine 检索索引，减少候选打分量。
- [UniRec: Bridging the Expressive Gap between Generative and Discriminative Recommendation via Chain-of-Attribute](../2604.12234-unirec-coa/README.md)：先生成属性链再生成容量受限 SID，并以 RFT/DPO 对齐业务目标。
- [SOLARIS](../2604.12110-solaris/README.md)：预测未来 user-item pair，异步预计算并缓存 foundation-model latent，在线命中直接消费。
- [SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](../2604.10471-sid-coord/README.md)：以层级 SID、目标感知 HID–SID 门控和兴趣对齐增强长尾泛化。
- [Dual-Rerank](../2604.07420-dual-rerank/README.md)：蒸馏 AR 顺序知识到 NAR 并行重排器并显式优化效用/延迟。
- [MBGR](../2604.02684-mbgr/README.md)：以 business-aware SID、共享专家和动态标签路由统一多个业务域的生成式推荐。

## 2026-03
- [Cross-domain KD](../2603.28994-cross-domain-kd/README.md)：把 YouTube 等源域 teacher 的知识蒸馏到目标域，实现面向音乐发现的零样本迁移。
- [RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](../2603.28124-rclrec/README.md)：把转化相关行为逆序组成短课程，为稀疏转化增加中间监督。
- [UniScale: Synergistic Entire Space Data and Model Scaling for Search Ranking](../2603.24226-uniscale/README.md)：以 Entire-Space 数据和分层异构融合协同扩展搜索排序模型。
- [GateSID: Adaptive Gating for Semantic-Collaborative Alignment in Cold-Start Recommendation](../2603.22916-gatesid/README.md)：用冷启动感知门控动态融合语义 SID 与协同行为信号。
- [TagLLM: A Fine-Grained Tag Generation Approach for Note Recommendation](../2603.21481-tagllm/README.md)：用用户兴趣手册约束细粒度多模态标签，并把生成能力蒸馏到小模型。
- [AIGQ: An End-to-End Hybrid Generative Architecture for E-commerce Query Recommendation](../2603.19710-aigq/README.md)：组合 Direct/Reasoning query 生成、IL-GRPO 与混合在线服务。
- [GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](../2603.19665-genfacet/README.md)：联合生成搜索分面和改写 query，再以检索满意度执行偏好对齐。
- [SaFRO: Satisfaction-Aware Fusion via Dual-Relative Policy Optimization for Short-Video Search](../2603.19585-safro/README.md)：用满意度奖励和双重相对优势优化短视频搜索多任务融合。
- [GLIDE](../2603.17540-glide/README.md)：用 residual Semantic ID 自回归生成候选，并同时注入近期历史和长期用户 prompt。
- [Constraint-Aware Generative Re-ranking for Multi-Objective Optimization in Advertising Feeds](../2603.04227-cgr/README.md)：在自回归重排中直接执行约束感知奖励剪枝。
- [HAP](../2603.03770-hap/README.md)：按候选异质性动态路由不同计算量的预排模型。
- [SORT: A Systematically Optimized Ranking Transformer for Industrial-scale Recommenders](../2603.03988-sort-ranking/README.md)：系统优化 token 化、注意力和 FFN，统一替代工业 DLRM 排序。
- [OneRanker](../2603.02999-oneranker/README.md)：用统一 token 空间联合生成和 value-aware 广告排序。
- [PinCLIP](../2603.03544-pinclip/README.md)：把 VLM 图文对齐与 Pin-Board 共现邻居目标结合，改善 fresh 内容表征。
- [IDProxy](../2603.01590-idproxy/README.md)：把多模态内容表征先对齐到 item-ID 协同空间，再经多层 proxy 与 gate 接入排序。
- [Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](../2603.00980-hpgr/README.md)：以 session 层级预训练和偏好引导稀疏注意力建模长行为序列。

## 2026-02
- [Stop Treating Collisions Equally: Qualification-Aware Semantic ID Learning for Recommendation at Industrial Scale](../2603.00632-quasid/README.md)：按业务资格信号设定碰撞 margin，提升冷启动 SID 可辨识度。
- [GRC](../2602.23639-grc/README.md)：让生成式推荐器结构化地反思首错位置和语义属性，再纠正 SID 轨迹。
- [GR4AD](../2602.22732-gr4ad/README.md)：构造用户感知 Semantic ID，结合 LazyAR、可变长度生成和 RSPO 完成生成式广告召回。
- [SIGMA](../2602.22913-sigma/README.md)：用 LLM 对物品做多视角语义 grounding，以混合 SID/ID token 和多任务 SFT 训练生成式推荐器。
- [Vectorizing the Trie: Efficient Constrained Decoding for LLM-based Generative Retrieval on Accelerators](../../recommendation-components/2602.22647-static-constraint-decoding/README.md)：将合法 item-token 前缀树离线转换为 CSR 状态迁移，解码时用向量化候选抽取与早层 dense lookup 在设备内更新 beam。实现保留 log-softmax 后掩码和父 beam 状态重排；只验证有限公开 ID 约束，不把确定性 ID 编码称为学得的语义 ID，也不宣称线上收益。
- [Generative Pseudo-Labeling for Pre-Ranking with LLMs](../2602.20995-gpl-prerank/README.md)：LLM 为未曝光候选生成伪标签，线上预排序器不增加 LLM 时延。
- [HiSAC](../2602.21009-hisac/README.md)：用层级投票把超长历史压缩为少量兴趣 agent，再做 query-conditioned soft routing。
- [A Long-term Value Prediction Framework In Video Ranking](../2602.17058-ltv-video-ranking/README.md)：组合位置去偏、会话归因与作者周期任务建模长期价值。
- [ULTRA-HSTU](../2602.16986-ultra-hstu/README.md)：Meta 用 semi-local attention、LBSL 和 Mixture of Transducers 提升超长历史的训练与推理 scaling efficiency。
- [MFLI](../2602.16124-mfli/README.md)：Meta 将多切面 index 与 item 表示联合学习，并按请求动态分配 facet 召回预算。
- [MixFormer](../2602.14110-mixformer/README.md)：在统一 Transformer 中平衡 dense 特征交互与序列建模，并按预算选择可训练模块。
- [Climber-Pilot: A Non-Myopic Generative Recommendation Model Towards Better Instruction-Following](../2602.13581-climber-pilot/README.md)：将多步消费前瞻蒸馏到单步召回，并在注意力内注入业务指令。
- [Awakening Dormant Users: Generative Recommendation with Counterfactual Functional Role Reasoning](../2602.13134-rolegen/README.md)：通过功能角色和反事实转化路径寻找能激活休眠用户的桥接物品。
- [CAPTS: Channel-Aware, Preference-Aligned Trigger Selection for Multi-Channel Item-to-Item Retrieval](../2602.12564-capts/README.md)：以价值感知匹配和跨渠道自适应路由选择 I2I 召回 trigger。
- [Jointly Optimizing Debiased CTR and Uplift for Coupons Marketing: A Unified Causal Framework](../2602.12972-unimvt/README.md)：联合学习去偏 CTR 与因果 uplift，并显式估计 treatment 和 counterfactual 响应。
- [RGAlign-Rec: Ranking-Guided Alignment for Latent Query Reasoning in Recommendation Systems](../2602.12968-rgalign-rec/README.md)：用真实排序模型偏好指导潜在 query 的 SFT 与 DPO 对齐。
- [RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](../2602.12593-rq-gmm/README.md)：以残差高斯混合量化替代硬聚类，用概率语义 ID 增强多模态 CTR。
- [An Industrial-Scale Sequential Recommender for LinkedIn Feed Ranking](../2602.12354-linkedin-feed-sr/README.md)：用工业长序列推荐器重写 LinkedIn Feed 排序与服务链路。
- [Compress, Cross and Scale: Multi-Level Compression Cross Networks for Efficient Scaling in Recommender Systems](../2602.12041-mlcc/README.md)：分层压缩并交叉低维特征，在受控计算量下扩大推荐网络容量。
- [Online Advertising with Spatial Interactions](../../recommendation-components/2602.12481-spatial-ads/README.md)：实现分组伪圆盘真实LP松弛、x/3独立采样和原式二次稀释，核验组互斥及中心不被覆盖。不包含全广告匹配约化、支付或PTAS，不冒称18近似端到端复现；理论论文没有完整训练实验，不伪造高成本理由。
- [CADET: Context-Conditioned Ads CTR Prediction With a Decoder-Only Transformer](../2602.11410-cadet/README.md)：以候选后上下文条件化的 Decoder-only Transformer 统一广告 CTR。
- [Compute Only Once: UG-Separation for Efficient Large Recommendation Models](../2602.10455-ug-sep/README.md)：拆分用户侧与通用计算，使大规模推荐模型复用只需计算一次的表示。
- [S-GRec](../2602.10606-s-grec/README.md)：以 LLM 个性化语义 judge 产生偏好监督，再用 A2PO 蒸馏到轻量 SID 生成器。
- [DiffuReason: Bridging Latent Reasoning and Generative Refinement for Sequential Recommendation](../2602.09744-diffureason/README.md)：将 Thinking Tokens、扩散去噪和 GRPO 组成端到端序列推荐。
- [Kunlun](../2602.10016-kunlun/README.md)：Meta 在逐层 Transformer/Interaction 双 block 中组合 GDPA、HSP、全局交互与 CompSkip。
- [SARM: LLM-Augmented Semantic Anchor for End-to-End Live-Streaming Ranking](../2602.09401-sarm/README.md)：离线 MLLM 生成语义 anchor，轻量非对称模块注入直播排序。
- [Self-Evolving RecSys](../2602.10226-self-evolving-rec/README.md)：让 LLM Agent 根据历史实验提出、评估和迭代推荐策略，形成自动改进闭环。
- [SMES: Towards Scalable Multi-Task Recommendation via Expert Sparsity](../2602.09386-smes/README.md)：用渐进式稀疏路由和去重执行，为不同任务动态分配专家容量。
- [ML-DCN: Masked Low-Rank Deep Crossing Network Towards Scalable Ads Click-through Rate Prediction at Pinterest](../2602.09194-ml-dcn/README.md)：用可学习 mask 与低秩交叉扩大 DCN 容量并保持线上成本中性。
- [PIT: A Dynamic Personalized Item Tokenizer for End-to-End Generative Recommendation](../2602.08530-pit/README.md)：按用户动态组合 item token，使生成式推荐的语义 ID 同时表达个体偏好。
- [MDL](../2602.07520-mdl/README.md)：把 feature、scenario 和 task 统一 token 化，以 domain-feature attention 支持多分布推荐。
- [MSN](../2602.07526-msn/README.md)：用 Product-Key Memory 增加容量，只读取 top-k 槽位并门控融合 dense 主干。
- [Statistical Learning from Attribution Sets](../../recommendation-components/2602.06276-attribution-sets/README.md)：逐式实现归因集合风险估计、位置先验平方加权与固定分母ERM；有限样本常数函数校验发现v1印刷式不一致并保留反例，未宣称无偏性或推荐效果已验证。完整约7800次训练网格成本过高，不复现（审查DONE）。
- [TokenMixer-Large](../2602.06563-tokenmixer-large/README.md)：以 token mixing/reverting、head/token SwiGLU、间隔残差和辅助监督扩展排序模型。
- [DOS](../2602.04460-dos/README.md)：用协同/语义双流和正交 residual quantization 训练生成推荐 Semantic ID。
- [Unifying Ranking and Generation in Query Auto-Completion via Retrieval-Augmented Generation and Multi-Objective Alignment](../2602.01023-rag-qac/README.md)：以 RAG、SFT 和 DPO 同时优化补全相关性、安全与 groundedness。

## 2026-01
- [OneMall](../2601.21770-onemall/README.md)：以场景 prompt、层级 Semantic ID 和跨行为融合统一多个电商推荐场景。
- [Zenith: Scaling up Ranking Models for Billion-scale Livestreaming Recommendation](../2601.21285-zenith/README.md)：以 Prime Token Fusion 和 Boost 扩展直播排序模型的深度与宽度。
- [Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](../2601.20215-easq/README.md)：用独立 LoRA 与多任务路径把稀疏问卷满意度接入持续在线学习。
- [LLaTTE](../2601.20083-llatte/README.md)：把 LLM 语义特征与推荐表征结合，并面向大规模排序设计特征交互结构。
- [S2GR: Stepwise Semantic-Guided Reasoning in Latent Space for Generative Recommendation](../2601.18664-s2gr/README.md)：把语义引导逐步写入潜空间推理，增强生成式推荐的中间决策。
- [Unleashing the Potential of Sparse Attention on Long-term Behaviors for CTR Prediction](../2601.17836-sparsectr/README.md)：组合全局、转移和局部稀疏注意力，建模千级长期行为序列。
- [Hierarchical Contextual Uplift Bandits for Catalog Personalization](../2601.14333-hcub/README.md)：用层级上下文 uplift bandit 在目录个性化中学习增量收益。
- [HyFormer](../2601.12681-hyformer/README.md)：联合编码用户序列与搜索 query，通过 query decoding 和 boosting 强化搜索推荐信号。
- [Applying Embedding-Based Retrieval to Airbnb Search](../2601.06873-airbnb-ebr/README.md)：用旅程级检索和多阶段排序统一 Airbnb 的体验推荐链路。
- [PROMISE: Process Reward Models Unlock Test-Time Scaling Laws in Generative Recommendations](../2601.04674-promise/README.md)：以过程奖励监督生成式推荐的中间推理，而非只依赖最终命中。
- [Rethinking Multi-objective Ranking Ensemble in Recommender System: From Score Fusion to Rank Consistency](../2601.02955-harmonrank/README.md)：用关系感知注意力和一致性约束协调多阶段工业排序。
- [Podcast MTL](../2601.02306-podcast-mtl/README.md)：共享广告、推广与 organic stream 表征，改善 podcast 冷启动。

## 2025-12
- [HiGR](../2512.24787-higr/README.md)：联合 residual Semantic ID、粗到细 slate decoder 与 ORPO 列表偏好对齐。
- [HiGR](../2512.24787-higr/README.md)：先生成层级 Semantic ID 簇再解码物品 slate，并以 ORPO 做列表偏好对齐。
- [RecGPT-V2](../2512.14503-recgpt-v2/README.md)：把用户意图推理组织成层级 multi-agent 协作，并以 meta-prompt、压缩表示和约束偏好 RL 优化标签与解释。
- [RecGPT-V2](../2512.14503-recgpt-v2/README.md)：以层级意图 agents、混合压缩表示、meta-prompt 和约束偏好 RL 升级淘宝意图推理。

## 2025-11
- [ELBO_TDS: Temporal Distribution Shift Generalization for Industry-Scale Recommender Systems](../../recommendation-components/2511.21032-elbo-tds/README.md)：ELBO-TDS假设短期变化围绕相对稳定的用户/商品因素发生。它不只对齐增广表示：固定单位方差的encoder后验经重参数采样，decoder保留个体特征，跨视图prior约束抑制暂态噪声；任务预测只用原始观测的确定性均值。统计特征做分桶邻域扰动，序列随机mask，类别embedding dropout，再用全局特征选择限制增广强度。 本地L1只实现Eq3–7/Algorithm1的小型双encoder/decoder与dot-product预测器、单位高斯重参数采样和slot级增广。输入为调用者给定的分桶ID或已嵌入浮点slot：不读取生产特征或学习真实稳定因素。slot选择、各slot独立mask、MSE的元素均值是显式本地配置；没有完整字段embedding/dropout分组、时序增量trainer、MMoE、私有排序链路或公开benchmark效果比较。
- [TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design](../../recommendation-components/2511.21095-tesr/README.md)：保留生产双塔，按action的author-ID EIM与候选到共享历史的HSTU-derived交互互补；历史请求级复用，fusedkernel与Inductor降低中间流量/重复工作。Basic真实生产A/B提升已核，Advanced结果仅属于混合launchpackage；本地仅文献审查。 **私有资产缺失，不复现（审查 DONE）；成本未知，无可执行入口。**
- [DualGR](../2511.12518-dualgr/README.md)：长短兴趣双路由、约束 SID 和曝光感知生成召回。

## 2025-10
- [OneTrans](../2510.26104-onetrans/README.md)：用统一因果 Transformer 覆盖多场景排序，并复用 KV cache 降低线上推理成本。
- [CRSD](../2510.11056-crsd/README.md)：用领域 reasoning teacher 和普通/推理双视图对比自蒸馏训练轻量在线学生。
- [PLUM](../2510.07784-plum/README.md)：对 LLM 进行推荐语料 CPT 与 SFT，并以 Semantic ID 生成物品序列。

## 2025-09
- [IntSR](../2509.21179-intsr/README.md)：显式/隐式意图和时间词表统一搜索与推荐生成。
- [OnePiece](../2509.18091-onepiece/README.md)：上下文工程、块级 latent reasoning 和级联多任务排序。
- [DRL-PUT](../2509.05292-drl-put/README.md)：从 logged ads behavior 学习相关性、新颖性和收益等排序 utility 的动态权重策略。

## 2025-08
- [MPFormer](../2508.20400-mpformer/README.md)：任务条件化序列检索和资源自适应共享。
- [OneRec-V2](../2508.20900-onerec-v2/README.md)：使用 lazy decoder 降低生成延迟，并用真实反馈强化学习和 GBPO 优化推荐序列。
- [SaviorRec](../2508.01375-saviorrec/README.md)：用行为监督训练内容编码器，生成 RQ Semantic ID，并通过多行为适配模块改善冷启动。

## 2025-07
- [ARGUS](../2507.15994-argus/README.md)：分解用户反馈与物品表示，在大规模 Transformer 中联合建模音乐序列。
- [RankMixer](../2507.15551-rankmixer/README.md)：交替进行 token mixing 与逐 token FFN，并探索稀疏 MoE 以扩展工业排序网络。
- [Click A, Buy B](../2507.15113-click-a-buy-b/README.md)：显式区分点击 A 后购买 A/B 的归因路径，并用 taxonomy-aware weighting 共享跨物品信号。
- [Click A, Buy B](../2507.15113-click-a-buy-b/README.md)：拆分同物品 CABA 与跨物品 CABB 转化归因，并用商品 taxonomy 建立协同权重。
- [PinFM](../2507.12704-pinfm/README.md)：以 DCAT 等序列模块构建推荐 foundation model，并通过预训练—微调适配多个流量场景。

## 2025-06
- [MGOE](../2506.10520-mgoe/README.md)：从任务统计构建 Macro Task Merging Graph，在 graph experts 中传播关系后分别预测各目标。
- [MGOE](../2506.10520-mgoe/README.md)：构建宏观任务合并图，让 graph experts 显式传播多任务关系后进入独立预测塔。
- [RADAR](../2506.07261-radar/README.md)：延迟异步全库排序结果回流下一请求召回。
- [TransAct V2](../2506.02267-transact-v2/README.md)：用候选感知的终身行为序列和 next-action 多任务目标增强 Homefeed 排序。

## 2025-05
- [SORT-Gen](../2505.07197-sort-gen/README.md)：用 ordered-regression Transformer 预测多目标前缀价值，再以多目标队列、mask-driven selection 和 MMR 生成 slate。
- [GenRank](../2505.04180-genrank/README.md)：把多种用户动作编码为生成目标，通过 action-oriented generation 完成端到端排序。
- [LONGER](../2505.04421-longer/README.md)：结合混合注意力、InnerTrans、token merge 与 KV cache，扩展超长用户行为序列建模。

## 2025-04
- [PinRec](../2504.10507-pinrec/README.md)：根据目标 outcome 生成多 token 物品表示，以条件生成方式完成召回。

## 2025-03
- [COBRA](../2503.02453-cobra/README.md)：先用稀疏生成缩小候选空间，再用稠密生成细排，形成级联式生成召回。

## 2025-02
- [OneRec](../2502.18965-onerec/README.md)：把 session 推荐建模为 Semantic ID 序列生成，并结合 MoE 与偏好优化对齐真实反馈。
- [FilterLLM](../2502.16924-filterllm/README.md)：将新品文本直接生成为用户分布，并用行为信号校准十亿级冷启动召回。
- [FilterLLM](../2502.16924-filterllm/README.md)：把新品文本映射到用户词表分布，并用历史行为约束冷启动召回。
- [SERAL](../2502.13539-seral/README.md)：构建用户认知画像，用 IPO 对齐惊喜度偏好，并通过 nearline 链路注入推荐排序。
- [SessionRec](../2502.10157-sessionrec/README.md)：按真实 session 生成候选，并利用曝光负例和 hard negative 改善会话级召回。
- [LUM](../2502.08309-lum/README.md)：通过 next-condition-item 预训练和 group query 压缩用户知识，再把生成表征注入判别式排序器。
- [FuXi-α](../2502.03036-fuxi-alpha/README.md)：以自适应多通道注意力和分阶段 FFN 扩展推荐特征交互容量。
- [FuXi-α](../2502.03036-fuxi-alpha/README.md)：用多通道注意力和 multi-stage FFN 扩展特征交互模型容量。
- [MIM](../2502.00321-mim/README.md)：以多模态遮盖预训练、内容兴趣 SFT 与 CiUBM 把内容语义注入用户行为建模。
- [MIM](../2502.00321-mim/README.md)：以遮盖多模态预训练和内容兴趣 SFT 对齐内容/协同空间，再由 CiUBM 融合排序。

## 2025-01
- [AdaF²M²](../2501.15816-adaf2m2/README.md)：通过 feature-mask 多次前向学习完整表征，再按用户/物品状态动态调节 adapter。

## 2025-01
- [AdaF²M²](../2501.15816-adaf2m2/README.md)：用 feature-mask multi-forward 学习全面特征，再由 state-aware adapter 响应不同用户/物品状态。

## 2024-12
- [MSD](../2412.06860-msd/README.md)：把 teacher 的用户知识自回归蒸馏到小模型，再通过 LoRA 和缓存表征对齐 CTR 任务。
- [PRECISE](../2412.06308-precise/README.md)：联合 LLM 语义 token 与协同 ID，使用 top-k MoE 和通用/目标训练建模序列推荐。

## 2024-11
- [LEADRE](../2411.13789-leadre/README.md)：生成意图感知 Semantic ID，并通过 DPO 对齐广告展示与转化偏好。

## 2024-07
- [TWIN-V2](../2407.16357-twin-v2/README.md)：离线压缩生命周期行为，在线以 GSU/ESU 完成候选相关粗搜与精确建模。

## 2024-06
- [CDM](../2406.09021-cdm/README.md)：将上下文多样性教师蒸馏到低延迟混排学生。
- [CWM](../2406.07932-cwm/README.md)：以反事实 watch time 消除视频时长偏置。

## 2024-05
- [LEARN](../2405.03988-learn/README.md)：冻结 LLM 生成内容增强表征，再通过协同域适配改善冷启动和长尾推荐。

## 2024-03
- [BAHE](../2403.19347-bahe/README.md)：缓存每个原子行为的浅层语言表示，只在线聚合高层序列，从而降低长文本 CTR 建模成本。
- [LSVCR](../2403.13574-lsvcr/README.md)：用 LoRA 学习 LLM 偏好，通过 SSC/VCC 双序列目标对齐评论语义和用户行为。
- [NoteLLM](../2403.01744-notellm/README.md)：把内容压缩到特殊 token，以 GCL 注入协同信号，并用 CSFT 保持生成能力。

## 2024-02
- [HSTU](../2402.17152-hstu/README.md)：以分层顺序转导单元建模超长行为历史，用生成式目标统一大规模推荐排序。

## 2023-11
- [BEQUE](../2311.03758-beque/README.md)：生成用户相关的搜索改写，并结合离线检索反馈、自采样与偏好排序优化改写质量。

## 2023-06
- [KAR](../2306.10933-kar/README.md)：让 LLM 生成用户偏好与物品事实知识，再由 hybrid-expert adapter 融合进传统推荐模型。

## 2023-05
- [TIGER](../2305.05065-tiger/README.md)：用 RQ-VAE 把物品量化为层级 Semantic ID，再通过自回归模型直接生成召回结果。

## 2022-05
- [M6-Rec](../2205.08084-m6rec/README.md)：把推荐任务统一改写为自然语言任务，在预训练语言模型上使用轻量 option-adapter 完成多场景适配。

## 2020-09
- [PLE](../recsys2020-ple-ple/README.md)：把专家拆成共享组与任务专属组，并由 CGC gate 渐进抽取共性和个性信息。

## 2020-08
- [DCN-V2](../2008.13535-dcn-v2/README.md)：用低秩 cross experts 和 gate 显式学习高阶特征交互。

## 2020-06
- [SIM](../2006.05639-sim/README.md)：先按候选搜索超长历史中的相关行为，再以精确搜索单元汇聚兴趣。

## 2019-05
- [BST](../1905.06874-bst/README.md)：用候选参与的 Transformer 建模电商用户行为序列。

## 2018-09
- [DIEN](../1809.03672-dien/README.md)：以辅助监督 GRU 抽取兴趣，再让候选相关门控控制兴趣演化。

## 2018-08
- [SASRec](../1808.09781-sasrec/README.md)：用因果自注意力编码用户行为序列，并预测下一物品，作为经典序列推荐基线。
- [MMoE](../kdd2018-mmoe-mmoe/README.md)：让每个任务用独立 gate 组合共享 experts，缓解任务相关性变化造成的负迁移。

## 2018-04
- [ESMM](../1804.07931-esmm/README.md)：在全曝光空间联合学习 CTR 与 CTCVR，并用概率乘积分解缓解 CVR 样本选择偏差。

## 2017-06
- [DIN](../1706.06978-din/README.md)：用候选物品感知的局部激活单元，从用户历史中动态提取相关兴趣，并以 Dice 激活训练 CTR 排序模型。

## 2017-03
- [DeepFM](../1703.04247-deepfm/README.md)：让 FM 二阶交互与深层网络共享 field embedding，端到端学习低阶和高阶组合。

## 2016-09
- [YouTube DNN](../recsys2016-youtube-dnn-youtube-dnn/README.md)：聚合观看历史并用非线性用户塔生成向量，再通过 item embedding 近邻召回候选。

## 2016-06
- [Wide & Deep](../1606.07792-wide-deep/README.md)：联合记忆型 wide 交叉和泛化型 deep tower，是工业深度推荐的经典起点。

## 2026-11
- [Approximate Reverse Indexing for Ephemeral Content Retrieval](../../recommendation-components/2612.00284-ari-reverse/README.md)：CPU 只输入小型固定嵌入、列表和显式结束/已看身份；精确 cosine 代替 ScaNN。实际测试核对扇出、去重、乘积、过滤、VCD/CCD；不模拟 TTL 服务或用户流量。
- [CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking](../../recommendation-components/2611.40710-cc-rankmixer/README.md)：每个view的FFN权重分解为中心乘相对offset，训练时共享中心以耦合view更新，服务前精确折叠为独立FFN；本地实现GELU前向、有限SGD恒等式与Adagrad后折叠。
- [OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking](../../recommendation-components/2611.40289-omniprerank/README.md)：以共享早期计算和完整隐藏状态交接，把粗排浅层与截断后的精排深层接成渐进计算；本地只实现状态续算、缓存失效与整包回退，不是生产粗精排服务。
- [MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services](../../recommendation-components/2611.36946-mt-star/README.md)：生成式本地生活检索用路径/首分叉两级偏好信用，结合clipped PPO、正样本NLL与地理有效性约束；本地只做BGPO旧策略信用和真实CPU loss反向。
- [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](../../recommendation-components/2611.35395-duoformer/README.md)：DuoFormer让共享特征与任务hub/facet从早期并行交互，角色掩码限制信息流，低秩K/V增量按任务解释特征，CDGR用上一步梯度分歧协调共享与适配更新。本地仅CPU掩码/显式增量/EMA与真实stop-gradient核，不是完整推荐训练。
- [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](../../recommendation-components/2611.35508-rem/README.md)：REM用行为监督teacher蒸馏内容student，检索schema约束查询VLM，并以AVF-IPF属性匹配和意图policy控制视觉/属性分级顺序，最后仅在同tier内按个性化打平。本地只执行CPU属性计分与显式tier词典序，不生成属性、policy或模型预测。
- [Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](../../recommendation-components/2611.33628-camar/README.md)：CAMAR先用共享跨域RQ-VAE语义ID、独立域序列encoder形成偏好，再用有向域对的两层ReLU PCN对缺失域补全。每域线性拆出invariant/specific两部分；平方内积约束二者，GRL分类器去除invariant的域信息，仅invariant参与active-domain self-attention，最后按域gate融合共享向量与本域specific。该结构约束不是仅靠一个正则项声称发现真实因果因素。 只实现给定per-domain state/candidate张量上的Eq5–7、9–15：真实两层PCN、双线性factor、单层active-only MHA、域gate/classifier、GRL、正交和sampled-softmax。没有多模态encoder、RQ-VAE/语义码本、item/history backbone、Eq8 task-level冷启动Lcf、完整LTN或三阶段训练器；因此不宣称完整CAMAR。bias-free factor、MHA细节/MLP隐藏宽度等原文未唯一给出，显式采用本地参考配置。
- [OneQuery: Unified Sequence-to-Structure Generation for Multilingual E-commerce Query Understanding](../../recommendation-components/2611.33653-onequery/README.md)：OneQuery把语言识别、纠错、英语翻译和查询标注作为同一次schema引导JSON生成，而不是四个独立模型逐级传错。Stage1混合四类单任务SFT；Stage2从部分标注中保留真值、用Stage1补齐缺字段，清洗后混合3.6M伪标注与310K人工样本；Stage3用任务特定reward做GRPO。生产端14B离线缓存头部查询，蒸馏0.3B学生实时处理尾部。 本地只执行Eq5–13的reward、优势和clipping算术。QT输入为显式tuple列表，不发明私有标注串的parser；无效schema直接拒绝，不猜造格式reward。空串对空串编辑相似度取1、sigma采用总体标准差、delta=1e-8是显式边界约定。没有语言模型、schema约束解码、部分标注补齐、SFT、GRPO参数训练、蒸馏或服务；gold只作为reward计算输入，不存在读取gold的Agent。
- [LARF: Learning-aligned Reasoning Framework for Search Relevance](../../recommendation-components/2611.32125-larf/README.md)：三阶段相关性学习：label-conditioned多agent CoT只构造SFT训练target；DGRPO结合五维ordinal奖励、query内排序一致性、外部规则一致性和terminal六digit margin；双head联合分类/生成目标后仅分类路径服务。
- [LazUnirec: Unifying Retrieval and Ranking in Multi-scenario Industrial Recommendation](../../recommendation-components/2611.32590-lazunirec/README.md)：LazUnirec把历史、trigger、多兴趣检索query和同请求候选组织到同一Transformer，但不要求召回与排序完全共用全部参数。召回/排序各有Q/K/V低秩残差与private FFN expert，另由条件router选择top-2 shared experts。按scenario/task观察共享参数的归一化梯度历史，以EMA方向方差估计可靠性，停止梯度后重加权任务损失；排序还向召回做请求内候选分布蒸馏。 执行Eq7低秩任务投影、Eq10/11 sparse shared/private输出组合、Eq12–14 EMA evidence/相对权重/停止梯度及Eq15–17请求内MaxSim/KL，并用真实autograd验证参数路径。输入router scores/expert outputs/已探测gradient与interest probabilities是显式张量，不虚构未给细节的条件router或概率头。未实现完整Transformer/RMSNorm/attention mask、embedding、场景数据管线、expert网络、MoE z-loss、训练调度与部署；因此不是完整模型、正式benchmark或Evolve算子。
- [Weight Coding: Evolving Web-Scale Recommenders through Direct Weight Edits with LLM Agents](../../recommendation-components/2611.29613-weight-coding/README.md)：Weight Coding把已训练权重本身变成可执行编辑对象，固定架构、特征和服务逻辑。LLM Agent先扫描单模块编辑，按独立filter日期排除方向翻转，再直接改值、搜索或重新搜索组合后的参数。编辑原语包括缩放、重置、移除分支、压缩、快照插值、概念方向平移；编辑支持大小不等于独立自由度。原论文的GPU缓存引擎只重算被影响模块及下游，搜索阶段不反传目标模型。 本地CPU参考只实现Table1的缩放、显式reference重置、投影置零、插值、方向平移，以及§3.4反向配对Gaussian ES、centered rank、Adam上升和validation选步。没有compression、LLM假设生成、缓存生产引擎、TorchScript编辑、真实检索模型或线上A/B。原文未公布Adam细节和ties规则，本地显式采用(.9,.999)、epsilon=1e-8和平均并列rank；不能声称恢复私有实现。每seed20步×16对，synthetic quadratic仅查机制；不接Evolve晋级。
- [Deep Cross-Division Network for Product-and-Ratio Feature Interactions in Industrial Ranking](../../recommendation-components/2611.27514-dcdn-cross/README.md)：NumPy 双支路按给定权重执行 Eq. 3，负控覆盖正负分母、零、近零、分母掩码与残差。没有训练 ranker、上线或 fused Triton 性能验证。
- [Antom 3-in-1 Transformer: A Payment Foundation Model](../../recommendation-components/2611.25403-antom-3-in-1/README.md)：Antom把用户/卡/设备历史、当前交易字段和滚动用户图分开编码，再用任务query、共享注意力与稀疏专家做多任务融合。序列先做prefix-future对比，图先做视图对比及关系计数重建；下游图encoder冻结，图表示离线生成并按交易时间查询，其余主要模块在线打分。 只收录经核对的生产证据、方法边界、原图和成本；没有本地模型、训练/推理代码、metrics、GPU回执或Evolve operator。公开IBM/图benchmark的存在不补全缺失配置和私有训练链路；不以小型拼接/MLP冒充7B支付基础模型。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Cost-Aware Agentic Feature Optimization System for Fleet-Scale Ranking Models](../../recommendation-components/2611.26531-fleet-feature-optimization/README.md)：Meta把特征创建、FI估计、跨任务Pareto分层、多来源混合和有约束搜索连成fleet级流程。LLM提出假设，确定性工具验证；每个模型同时面对自身serving限制和跨模型共享的上游pipeline预算。另一个模型已经使用某特征时，新增使用不一定新增pipeline成本。 仅实现Pareto层、显式quota混合、集合依赖pipeline差值、删除/同类别补回原语和已完成validation trial准入。FI、成本oracle、删除顺序、训练与资源测量都为外部输入。不运行LLM feature proposer、FI估计、异步研究搜索或生产发布；这是CPU机制合同，不是完整Agent优化系统。
- [DNA: Unlocking Depth Scaling in CTR Models](../../recommendation-components/2611.25659-dna/README.md)：DNA把请求U与历史S组成候选无关的双流：每层请求和候选F分别读取同一组历史K/V，随后历史token再反向读取刚更新的U。这样下一层看到的是受当前请求塑形的历史，而不是每层重投影同一S0。请求与历史状态可在同一请求的所有候选间共享。 实际执行小型可微attention、组特异投影、token特异SwiGLU、composite请求投影及D-1次update；比较同缓存逐候选/批量结果，检查padding不影响分数、请求确实改变S、history/request梯度与backward有限性。score返回logits而不是点击概率，Eq13的sigmoid用BCEWithLogits稳定合并；本地QKNorm为逐head L2归一化乘可学习缩放。维度和层数缩小，输入是显式生成token，不含HHFT tokenizer、私有CTR训练、512维生产模型、线上服务或吞吐测量。fixture BCE只表示数值链路，不表示CTR能力。
- [From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation](../../recommendation-components/2611.26096-lser-serving/README.md)：LSER在双塔召回的用户侧融合会话、较长期历史、请求特征与可选LLM语义向量。较重encoder异步nearline计算，在线请求只读取已完成向量并融合/ANN检索。LLM路径并不替代BERT4Rec式encoder，而提供同一时间窗口的补充语义视角。 只实现显式事件的point-in-time切分与已完成缓存向量选择。调用方必须先将events/records隔离为同一user并完成资格过滤与catalog映射；本接口没有user_id权限隔离，不是完整生产防泄漏系统。缺必需向量时显式要求外部cold-start；LLM缺失或关闭时需外部兼容baseline fusion，不能自动改变治疗模型的输入维度。按最大as_of选择和丢弃不完整LLM pair是本地handoff保护约定，不是论文规定的TTL或具体fallback算法。没有BGE/Qwen encoder、16层decoder、InfoNCE训练、私有label receipt、真实embedding store、ANN或模型冷启动。绝不生成假向量，encoder_calls始终为0；这是L0接口而非召回能力。
- [MARS Technical Report](../../recommendation-components/2611.24006-mars-fapo/README.md)：MARS让近线0.6B策略为用户产生跨召回、粗排、精排和重排的七维配置，经校验后缓存，在线始终不等待LLM。SFT建立合法格式，FAPO把偏好比较集中到实际不同的动作值token，最后GRPO在沙箱回放和冻结奖励模型上继续优化。正文版权行为Taobao，贡献者按名字母排序，不虚构个人一作机构。 本地边界：本地只实现posterior启发式权重、弱证据翻转规则与FAPO张量损失；没有0.6B生成、字段tokenizer、SFT/GRPO、Sandbox、奖励模型、iGraph缓存或实时推荐。结构token仍有生成梯度，rejected非动作token没有偏好梯度。
- [MLE Agents: Autonomous ML Engineering in Large-scale Recommendation Systems](../../recommendation-components/2611.23910-mle-agents/README.md)：Meta把提假设、改代码、训练和读指标组成有人监督的模型研发循环。2.0每轮名义上并行七个候选和一个方差探针，使用与线上影响校准过的加权NE，而不是只追逐点击AUPRC。失败块名单、结构化输出和只回传近期未采纳赢家控制上下文陈旧；最终模型仍由工程师审核并独立做线上实验。 本地边界：本地只执行目标与完成/准入接口。没有运行Claude研究调用、候选代码生成、私有数据分布式训练或线上A/B，也没有新增可执行Evolve搜索策略。合成输入不代表Meta模型指标。
- [X-split Argus: Learning Reusable History Tokens for Efficient CTR Prediction](../../recommendation-components/2611.24283-xsplit-argus/README.md)：将候选无关的旧历史压成因果编码器末K个状态，在线只编码最近M个事件；候选token再对两段记忆做cross-attention。离线缓存是服务时的执行安排，不是训练时detach压缩器。点击监督头与原始logit的L1蒸馏头共享历史表示，但上线只使用监督头。 本地边界：输入是显式小型事件/候选特征；未训练teacher或复现词表、每日缓存、RTB数据和生产服务。负控改目标/未来反馈保持预测不变；KD反传到compressor，但不能据此推断NE或ACV收益。
- [COTTI: Contrastive Training and Time-Aware Inference for Robust Industrial Recommendation under Promotional Drift](../../recommendation-components/2611.22597-cotti/README.md)：COTTI把训练时历史偏好连续性和上线时促销概率修正分开。CPC比较同一用户常态/促销双视图并用可微门控调节一致性；RW按相对历史距离重加权但截断其梯度；ABA在冻结预测器的logit上添加事件强度与预测头方差决定的有界修正。 本地边界：本地只运行CPC/RW/ABA张量；没有历史构造、缺失常态视图回退或服务融合策略。保留paid-item新类目召回下降的作者负结果，不能拿整体AUC覆盖探索代价。
- [CutAgent: Creative-Gene-Driven Planning and Experience-Guided Self-Refinement for High-CTR E-commerce Advertising Video Creation](../../recommendation-components/2611.22418-cutagent/README.md)：CutAgent把多模态商品理解与可靠视频制作拆为GeneAgent和VideoAgent，以结构化creative gene连接。Gene规定narrative units和配音／音乐／脚本规则；前者经高CTR SFT和CTR-level GRPO学习规划，后者展开分镜并检索商品素材、做TTS/BGM和渲染，再只修复带时间证据的缺陷。 本地边界：本篇review-only，完整实验成本过高，不复现（审查DONE）。70K商品每件90–120clips、多模态teacher、8B训练／检索、TTS与渲染、397Bjudge及真实流量均未运行；不下载资源，不编造creative-gene规划器、素材检索或本地CTR。固定v1没有核实本篇作者仓库，FireRed等第三方baseline代码不算CutAgent开源。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [From Relevance to Utility: Rubric Alignment in Yuanbao Search](../../recommendation-components/2611.22503-yuanbao-rubric/README.md)：传统逐文档相关性不等于给下游推理提供有用证据。元宝先生成查询特定的加权正向标准和扣分标准，用蒸馏标签统一训练召回与四头排序，再用集合奖励训练选择器。低于组均值的轨迹并不接受负优势惩罚，而是按奖励差蒸馏组内最佳轨迹。 本地边界：没有运行 rubric 生成、DeepSeek judge、Qwen 编码器或真实搜索。诊断检查最佳轨迹有蒸馏梯度、失败轨迹没有模仿梯度、奖励不反传、padding 梯度为零；它们不是答案准确率。
- [IntentFlow: An Intent-Driven Real-Time Multimodal Search System with Image-Text Queries at Xiaohongshu](../../recommendation-components/2611.20448-intentflow/README.md)：相同图片上的找同款、找搭配和问使用信息需要不同证据，纯视觉相似性不足。IntentFlow将意图层级、可验证三档相关性、agentic数据构造、多模态检索和意图条件重排统一起来。索引固定后只在查询侧进行高层LoRA与六专家残差投影，避免全库重算。 本地边界：输入仅为外部融合特征和候选分数；没有用规则假装0.8B意图识别器，也未实现完整LoRA/VLM、agentic核验或NDCG权重训练链。文档输入在诊断中保持不变，不意味着语义召回已提升。
- [KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation](../../recommendation-components/2611.16795-kuairec-v2-protocol/README.md)：明确按用户逐日leave-one-out为validation，FullMonth按每日验证实例数加权，并用每请求一份召回列表评价所有行为子集。本地只有有限协议接口，无官方数据、模型或多样性benchmark结果。
- [ReSID: Rethinking Long-Tail Retrieval in Generative Recommendation through item Reachability](../../recommendation-components/2611.16404-resid/README.md)：用独立子空间长parallel SID避免残差链误差，完整词表log-prior校准配合prefix log-mean-exp势能引导beam，再按Hamming partial matching排序。本地只实现冻结输入上的有限CPU核，不训练推荐器。
- [TriGen: A Generative Paradigm for Trigger-Induced Recommendation](../../recommendation-components/2611.16395-trigen/README.md)：固定窗口尾部重复trigger，双条件路径直接读取pristine history，分别pool后逐level路由并用独立PFFN持续调制BOS/已观察prefix。本地无完整encoder-decoder推荐训练，MLP内部两层GELU为明示选择。
- [Beyond Independent Predictions: Learning the Browsing Journey for Sequence-Level Re-ranking](../../recommendation-components/2611.07591-ice/README.md)：将展示到点击拆成达到曝光与条件点击；浏览深度尾和约束曝光，停止梯度门控抑制未曝光上下文，列表 KL 建模点击竞争。本地只验证张量组件。
- [From Waste to Discovery: Recycling High-Scored Unexposed Candidates in Taobao Feed Recommendation](../../recommendation-components/2611.05997-ured/README.md)：从排序器已打分但未展示的候选中按会话保留高分项，聚合后按时间去重，再按近期曝光类目和商品去重筛选。本地仅验证时间、截断与过滤顺序。
- [OneTrans-GSR: A Generative Slate Ranking Paradigm Unifying Reranking and Mix-Ranking with One Autoregressive Transformer](../../recommendation-components/2611.04720-onetrans-gsr/README.md)：统一自回归policy生成商品/视频/直播/广告的整页序列；离线RM集成、正值几何多目标奖励与SeparateStandardization指导后训练，在线保留硬mask和软业务偏置。本地仅核局部约束/去重和奖励公式，既不声称局部规则保证全局可行，也不把RM代理分数当真实GMV。
- [ReuseGR: Offline–Online Decoupled Generative Retrieval via Adaptive Prefix Reuse](../../recommendation-components/2611.04259-reusegr/README.md)：7B离线模型按query规划SID前缀，0.5B在当前用户历史下补全后缀；ReuseCut以历史覆盖选择复用深度，BudgetCut再学习集合相关的分支准入。本地只核深度标签/冷miss与准备好depth0的区别及分数接口，不把固定规则冒充学习的BudgetCut。
- [SPADE: Spatiotemporal Preference Alignment and Diversity Enhancement for Local Search](../../recommendation-components/2611.04662-spade-local-search/README.md)：OA-BPE用业务价值加权token-pair计数，STAR以软门控编码时空位置，MARS-DPO对齐生产偏好，SDBS按父beam排序给予有界sigmoid奖励。本地只实现分词/解码算子；首beam自身零奖励不意味着任意参数下top1永不被其他beam超过。

## 2026-12
- [Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter](../../recommendation-components/2612.44087-burst-push/README.md)：连续推送会争夺同一次点击。Meta 利用实际过滤器在打分后独立随机扣留推送的日志，估计少发一条时，后续候选能接回多少点击。做决策时只看上一条候选的间隔和类型。
- [SGBC: A Stackelberg Game for Bidding and Charge Correction](../../recommendation-components/2612.44833-sgbc/README.md)：广告主先出价，结算模块观察分配和基础收费后才能调整价格。调整会影响后续可用预算，两种策略须结合整条投放轨迹评估。
- [The Company You Keep: Modeling Product Context for Search Advertising Image Generation](../../recommendation-components/2612.44931-product-context/README.md)：同一件商品有哪些值得突出的卖点，取决于旁边出现的商品。作者将历史同屏商品汇总到目标商品层面，用共享的竞争信息生成广告图并比较多张候选。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation](../../recommendation-components/2612.44930-codia/README.md)：标题和主图分别优化时容易重复卖点，甚至传达矛盾信息。CoDiA 先规划标题和视觉内容，再按图文组合的预期点击表现调整两个生成模块。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search](../../recommendation-components/2612.40698-scalpel-edit/README.md)：垂直搜索需要扩大同一查询下高低等级文档的分差，还要限制通用查询的相对分数变化。冻结末端特征后，独立打分头的变化可以直接用线性方程求解。
- [Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction](../../recommendation-components/2612.33820-ceos/README.md)：用户没点本次曝光也可能在别处下单。CEOS 在转化骨干上并列训练点击与未点击两类订单头，使跨入口订单也能更新共享表示，线上仍沿用点击路径。
- [From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation](../../recommendation-components/2612.35210-s2t-po/README.md)：§3.2–3.5 用自助采样训练的评论家集成对同一请求的候选整页估值，扣除分歧惩罚后在组内标准化。固定其他商品，将一个商品的语义 ID 从全 PAD 依次恢复。各步价值差提供局部贡献，页内中心化后叠加到等分的页面优势。训练用逐 token 裁剪目标与前向 KL，线上无需评论家。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling](../../recommendation-components/2612.35836-etsy-mint/README.md)：§2–3 用近三个月是否与该类目交互区分活跃与新购物任务。点击、收藏、搜索、加购和购买各自建塔，使用候选类目、历史类目和时间间隔桶多头加权。训练只打开匹配的点击损失，收藏、加购、购买始终学习。推理时融合各任务分数。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](../../recommendation-components/2612.34300-unimixer-v2/README.md)：§4–6 先用各 token 独立的局部矩阵在通道间混合，再为每个通道配置独立的全局矩阵跨 token 混合。nUniMixer-Seq 在每一层将隐状态间的固定混合与查询原始历史的交叉注意力结合。UI 变体让用户侧仅读用户信息，候选侧同时读两侧，从而在同一请求中复用用户计算。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Fast, Cheap, and Faithful: A Regional Sandbox for Autonomous RecSys Research](../../recommendation-components/2612.30146-regional-sandbox/README.md)：保留一个相对封闭地区的所有观看记录，可以在缩小数据规模时保住同一视频的共同观众。论文保留生产架构与特征，线上消费流式数据，离线复用预处理快照。
- [Consensus-Anchored Expansion for Noise-Resilient Re-ranking](../../recommendation-components/2612.27849-agre-rank/README.md)：论文先用稀疏与稠密检索结果的一致性选出锚点，再按加权质心扩展查询，最后用原查询方向的几何门控过滤候选。
- [From Relevance to Utility: Yuanbao Search for LLM Agents](../../recommendation-components/2612.29115-yuanbao-utility/README.md)：实现新稿文档与集合效用 Eq. (1)–(9) 的确定性运算，沿用调用者提供的合格证据状态。
- [RecFormer: Unified Feature Interaction and Sequence Modeling from Co-Scaling to Industrial Serving](../../recommendation-components/2612.26106-recformer-kd/README.md)：CPU 输入任务 mask、缓存概率、已经投影的两路 hidden 和 teacher 向量，按论文 loss 运算；不模拟 Transformer、query decoder 训练或 GPU 服务。
- [Where Taste Meets Intent: Relevance-Gated Personalization for Apple Music Search](../../recommendation-components/2612.26242-apple-music-gated/README.md)：按近期历史均值与给定基础相关性信号实现 Eq. (1)–(3) 的四区门控、发现项及历史匹配饱和。
- [CaVE: Comparable-Value Mixture-of-Experts for Ranking Heterogeneous Conversions](../../recommendation-components/2612.25649-cave-value/README.md)：实现标签 log1p 压缩、候选条件专家软混合和 CaVE-M/CaVE-V 两种推理计分的合同。
- [Generative Contextual Ranking: Request-Level Global Optimization of Recommendation Slates](../../recommendation-components/2612.25623-gcr-slate/README.md)：CPU 函数接收固定候选集与 prefix→分数回调，检查动态顺序、去重、硬约束和无可行项时停止；不声称重现学习式 predictor 或 compiled serving。
- [Hook First, Play Real: Balancing Personalization and Gameplay Fidelity in Game Video Advertising](../../recommendation-components/2612.23903-gamehook-reward/README.md)：只接受两个概率及外部布尔有效性，计算奖励和组优势。没有生成广告、训练 URM 或把固定验收当作可运行 Agent。
- [FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search](../../recommendation-components/2612.22932-figen-cvae/README.md)：本地逐方向计算给定重建向量和高斯参数的 loss，另计算给定投影上的目标注意力。没有训练 CVAE 或生产双塔；两方向调用该公式后由实际训练器求和。
- [TopoSID: Topological Pairwise Alignment for Semantic ID in Generative Recommendation](../../recommendation-components/2612.20909-toposid/README.md)：对训练交互/属性图的多重 walk 端点先差后扩得到纯阶相似，拼接所选码本向量并执行 margin 回归。
- [Debate, Distill, Deploy: LLM-Generated Product Titles in Web-Scale E-Commerce Advertising](../../recommendation-components/2612.19625-aira-retail-ads/README.md)：实现外部胜率三轮停滞熔断与 Table 5 三种公开标题计分，保留库存随机实验条件及最终部署规则的披露限制。
- [CEMA: Cross-Entity Multimodal Alignment for Local-Life Note Retrieval at AMAP](../../recommendation-components/2612.18101-cema/README.md)：按正例的同类型与 POI 排除规则选出四负例，然后按事件权重、独立分母和组数计算对比目标。
- [One Model, Two Query Worlds: Unifying Keyword and Natural-Language Query Understanding at NetEase Cloud Music](../../recommendation-components/2612.16518-music-onemodel/README.md)：按前五条扩展路径的去重检索并集、真实消费权重和字段护栏给奖励，组优势按有效轨迹求解，裁剪与 KL 只读扩展掩码。
- [RoLGaL: Robust Learning for CVR Prediction via Guardrail-Guided Labeling](../../recommendation-components/2612.15876-rolgal-cvr/README.md)：本地输入已给定观测、先验、guardrail 和方差/阈值，稳定计算 posterior 与风险门；未训练广告模型或估计这些输入。
- [GRAM-RR: Generative Rationale Alignment for Multi-Intent Retrieval and Ranking in E-commerce Search](../../recommendation-components/2612.12974-gram-rr/README.md)：固定 v1 按请求排除全部点击的负例并集，逐保留商品计算对比对齐和无温度 RPA；作者生产 A/B 单列。
- [BAD: Backtracking Autoregressive Decoding in Generative Recommendation](../../recommendation-components/2612.07775-bad-backtrack/README.md)：输入合法子节点上归一化的 p 与严格正 q；检查平稳方程、质量守恒及反例排序。没有学习回退头、构造语义 ID 或运行 beam search。
- [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](../../recommendation-components/2612.04785-cure-coupled/README.md)：本地仅对调用者提供的单一用户两组数值奖励做校准/优势计算。没有构造伪用户、训练跨域推荐器或对线上效果作归因。
- [Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation](../../recommendation-components/2612.04447-shopee-odt/README.md)：为工业重排保留显式逐项分数、在线业务控制与可行性掩码。深层 ODT 只查询共享历史 K/V，选中项的 K/V 才进入下一轮。
- [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](../../recommendation-components/2612.04106-job-person-multitask/README.md)：共享4B加LoRA、三独立任务样本、六教师标签融合后SFT/GSPO课程；仅review-only，保留globalAB不显著与posthoc限制。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance](../../recommendation-components/2612.03806-real-labeling/README.md)：真实REAL含KB/独立Query-Item分析、低置信度替代标签复核、人工错误驱动rubric演化；本地仅Eq6行业混淆格与Algorithm1外部validated-subset簿记。生产11天teacher新标签/蒸馏student干预收入+1.11%、top8badcase下降3pp，扩量与质量不能隔离归因。
- [RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval](../../recommendation-components/2612.03359-rlef-retrieval/README.md)：CPU 输入完整固定排序、目标权重和外部格式计数，执行 DR-DCG、固定 z 归一化、格式罚项及中心化；不加载生产 encoder、私有日志或策略。
- [RADA: Residual-Aware Dual Adaptation for Online Traffic Allocation in E-Commerce](../../recommendation-components/2612.01571-rada/README.md)：外部pCTCVR与机会成本上的折扣guardrail/影子调分、postbatch逐坐标AMSGrad和raw履约欠账/time-to-go校正；不是完整流量系统。
- [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](../../recommendation-components/2612.00834-moira/README.md)：MoMixer以场景gate、逐token投影、固定无放回元素采样和每层prefix保留场景信号；Moira联合训练full/lite共享embedding并按过去广告位R/Q路由请求。
