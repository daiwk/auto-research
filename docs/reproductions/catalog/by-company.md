# 按公司

每篇论文独占一行；简介只概括主要方法，实验效果与复现边界请进入单篇文档查看。

## DFKI / RPTU Kaiserslautern-Landau
- 2026-09 · [CohortMix-TS](../2609.37800-cohortmix-ts/README.md)：从历史 cohort 构造固定强度混合 Beta 先验，为新用户 warm-start slate bandit，再按反馈更新后验。

## Georgia Institute of Technology / Google Research
- 2026-09 · [RECAP CTR](../2609.37905-recap-ctr/README.md)：共享参数递归产生多条 estimator route，并用 route 平均和 trajectory EMA 扩展 CTR estimator；无线上 A/B，只作为诊断与 Evolve 算子。

## City University of Hong Kong
- 2026-09 · [EvoSkillRec](../2609.34552-evoskillrec/README.md)：把推荐结构拆成带类型的可执行 skill genome，只将 validation 改善的组合晋级到可复用技能库。

## University of Electronic Science and Technology of China
- [SPAR: Stepwise Personalized Autoregressive Recommendation with Prefix-Balanced Semantic IDs](../../recommendation-components/2610.27898-spar-prefix-balance/README.md)：PATH按已生成SID前缀读取粗到细用户记忆，RQ-PIB在冻结残差码本后按历史交互负载修复兄弟分支；本地只实现含不可分商品权重上界的最小可行失真移动，不声称全局最优、不训练PATH/Qwen/DPO。
- 2026-09 · [PromptShift](../2609.34229-promptshift/README.md)：比较身份提示与无身份参考列表的偏移，并按用户主流度混合相关分和逆群体流行度进行缓解。

## Baidu
- 2026-09 · [MuSeR](../2609.23677-muser/README.md)：对长期行为分层汇聚，再用多查询兴趣与候选相关路由进行检索；本地公开标签实验不复刻私有多模态链路。
- 2026-09 · [GESE](../2609.15094-gese/README.md)：先生成多样且忠实的标题候选，再依据当前用户上下文选择展示标题。

## Alibaba International Digital Commerce Group
- 2026-10 · [UniSGR-V2 / TacGR](../2610.16132-unisgr-v2/README.md)：每级语义码之前预测连续商品侧信息，以解码器内交叉同时条件化生成和排序；辅助锚定塔防坍塌，单向掩码隔离预测噪声。**成本过高，暂不复现；待验收，未注册可执行入口。**
- 2026-09 · [LazFormer](../2609.14978-lazformer/README.md)：以生成式预训练迁移序列知识，再用 residual adapter 与近密远疏注意力适配工业排序。

## Yandex
- 2026-08 · [Sona](../2608.11015-sona/README.md)：压缩长历史并自回归生成层级 Semantic ID，再以 item ranker 统一替换音乐推荐级联。
- 2026-08 · [Gryphon-v2](../2608.06213-gryphon-v2/README.md)：以共享历史编码器统一 SID 生成和 item-level 排序，用 rollout 与 logged impression 双来源蒸馏训练期 teacher。

## Dable
- 2026-09 · [BAFF](../2609.08725-baff/README.md)：用广告排名差与出价差的双轴过滤，降低 RTB A/B 共享训练日志的相互干扰。

## AI VK
- 2026-08 · [VK Friend-GNN](../2608.27413-friend-gnn/README.md)：以多哈希共享表压缩超大用户 embedding，并用时序邻接与 cutoff 避免邻居采样泄漏未来边。

## Netflix
- 2026-08 · [Multimedia Asset Personalization via Multimodal Embeddings at Netflix](../2608.18322-netflix-mediafm/README.md)：把冻结多模态 embedding 接入统一资产双塔，并用查询相似度增强搜索画布打分。
- 2026-08 · [Netflix GenRec](../2608.10257-genrec-netflix/README.md)：用文本化上下文和 causal LLM 产生用户表示，catalog-aware head 一次打分全目录，并以联合语言/排序与长期 reward 目标后训练。
- 2026-06 · [GenPage: Towards End-to-End Generative Homepage Construction at Netflix](../2606.31031-genpage/README.md)：用一个模型直接生成整页，并以长期用户奖励和业务约束进行后训练。

## JD.com
- [SGBC: A Stackelberg Game for Bidding and Charge Correction](../../recommendation-components/2612.44833-sgbc/README.md)：广告主先出价，结算模块观察分配和基础收费后才能调整价格。调整会影响后续可用预算，两种策略须结合整条投放轨迹评估。
- [The Company You Keep: Modeling Product Context for Search Advertising Image Generation](../../recommendation-components/2612.44931-product-context/README.md)：同一件商品有哪些值得突出的卖点，取决于旁边出现的商品。作者将历史同屏商品汇总到目标商品层面，用共享的竞争信息生成广告图并比较多张候选。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation](../../recommendation-components/2612.44930-codia/README.md)：标题和主图分别优化时容易重复卖点，甚至传达矛盾信息。CoDiA 先规划标题和视觉内容，再按图文组合的预期点击表现调整两个生成模块。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- 2026-08 · [DEGR](../2608.04809-degr/README.md)：联合 next-item CE、cohort 多样性与 reward-adaptive ORPO，并在推理时执行多样性感知重排。
- 2026-03 · [GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](../2603.19665-genfacet/README.md)：联合生成搜索分面和改写 query，再以检索满意度执行偏好对齐。

## Alibaba International Digital Commerce Group
- 2026-09 · [MIMA](../2609.12842-mima/README.md)：将同请求物品组成多正例集合，以排他匹配监督互补兴趣，并用 activation routing 校准多通道分数。

## Alibaba
- [OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking](../../recommendation-components/2611.40289-omniprerank/README.md)：以共享早期计算和完整隐藏状态交接，把粗排浅层与截断后的精排深层接成渐进计算；本地只实现状态续算、缓存失效与整包回退，不是生产粗精排服务。
- [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](../../recommendation-components/2611.35395-duoformer/README.md)：DuoFormer让共享特征与任务hub/facet从早期并行交互，角色掩码限制信息流，低秩K/V增量按任务解释特征，CDGR用上一步梯度分歧协调共享与适配更新。本地仅CPU掩码/显式增量/EMA与真实stop-gradient核，不是完整推荐训练。
- [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](../../recommendation-components/2611.35508-rem/README.md)：REM用行为监督teacher蒸馏内容student，检索schema约束查询VLM，并以AVF-IPF属性匹配和意图policy控制视觉/属性分级顺序，最后仅在同tier内按个性化打平。本地只执行CPU属性计分与显式tier词典序，不生成属性、policy或模型预测。
- [OneQuery: Unified Sequence-to-Structure Generation for Multilingual E-commerce Query Understanding](../../recommendation-components/2611.33653-onequery/README.md)：OneQuery把语言识别、纠错、英语翻译和查询标注作为同一次schema引导JSON生成，而不是四个独立模型逐级传错。Stage1混合四类单任务SFT；Stage2从部分标注中保留真值、用Stage1补齐缺字段，清洗后混合3.6M伪标注与310K人工样本；Stage3用任务特定reward做GRPO。生产端14B离线缓存头部查询，蒸馏0.3B学生实时处理尾部。 本地只执行Eq5–13的reward、优势和clipping算术。QT输入为显式tuple列表，不发明私有标注串的parser；无效schema直接拒绝，不猜造格式reward。空串对空串编辑相似度取1、sigma采用总体标准差、delta=1e-8是显式边界约定。没有语言模型、schema约束解码、部分标注补齐、SFT、GRPO参数训练、蒸馏或服务；gold只作为reward计算输入，不存在读取gold的Agent。
- [LazUnirec: Unifying Retrieval and Ranking in Multi-scenario Industrial Recommendation](../../recommendation-components/2611.32590-lazunirec/README.md)：LazUnirec把历史、trigger、多兴趣检索query和同请求候选组织到同一Transformer，但不要求召回与排序完全共用全部参数。召回/排序各有Q/K/V低秩残差与private FFN expert，另由条件router选择top-2 shared experts。按scenario/task观察共享参数的归一化梯度历史，以EMA方向方差估计可靠性，停止梯度后重加权任务损失；排序还向召回做请求内候选分布蒸馏。 执行Eq7低秩任务投影、Eq10/11 sparse shared/private输出组合、Eq12–14 EMA evidence/相对权重/停止梯度及Eq15–17请求内MaxSim/KL，并用真实autograd验证参数路径。输入router scores/expert outputs/已探测gradient与interest probabilities是显式张量，不虚构未给细节的条件router或概率头。未实现完整Transformer/RMSNorm/attention mask、embedding、场景数据管线、expert网络、MoE z-loss、训练调度与部署；因此不是完整模型、正式benchmark或Evolve算子。
- [ReSID: Rethinking Long-Tail Retrieval in Generative Recommendation through item Reachability](../../recommendation-components/2611.16404-resid/README.md)：用独立子空间长parallel SID避免残差链误差，完整词表log-prior校准配合prefix log-mean-exp势能引导beam，再按Hamming partial matching排序。本地只实现冻结输入上的有限CPU核，不训练推荐器。
- [TriGen: A Generative Paradigm for Trigger-Induced Recommendation](../../recommendation-components/2611.16395-trigen/README.md)：固定窗口尾部重复trigger，双条件路径直接读取pristine history，分别pool后逐level路由并用独立PFFN持续调制BOS/已观察prefix。本地无完整encoder-decoder推荐训练，MLP内部两层GELU为明示选择。
- [Beyond Independent Predictions: Learning the Browsing Journey for Sequence-Level Re-ranking](../../recommendation-components/2611.07591-ice/README.md)：将展示到点击拆成达到曝光与条件点击；浏览深度尾和约束曝光，停止梯度门控抑制未曝光上下文，列表 KL 建模点击竞争。本地只验证张量组件。
- [From Waste to Discovery: Recycling High-Scored Unexposed Candidates in Taobao Feed Recommendation](../../recommendation-components/2611.05997-ured/README.md)：从排序器已打分但未展示的候选中按会话保留高分项，聚合后按时间去重，再按近期曝光类目和商品去重筛选。本地仅验证时间、截断与过滤顺序。
- [ReuseGR: Offline–Online Decoupled Generative Retrieval via Adaptive Prefix Reuse](../../recommendation-components/2611.04259-reusegr/README.md)：7B离线模型按query规划SID前缀，0.5B在当前用户历史下补全后缀；ReuseCut以历史覆盖选择复用深度，BudgetCut再学习集合相关的分支准入。本地只核深度标签/冷miss与准备好depth0的区别及分数接口，不把固定规则冒充学习的BudgetCut。
- [KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](../../recommendation-components/2610.36973-kl-mopd/README.md)：先在冻结初始学生的生成前缀上按位置估计到两位教师的反向KL，以其比例固定教师权重。当前学生在自己的前缀上最小化加权反向KL；本地仅实现校准和可微损失，不运行推荐器或继承线上收入增益。
- [PailitaoMMSearch2.0 Technical Report: Scaling Generative Retrieval to Unified End-to-End Multimodal Search](../../recommendation-components/2610.36958-pailitao-mmsearch2/README.md)：以原图和自由文本直接生成商品SID集合，用组合数据工具、商品知识CPT、混合推理预算SFT和意图均衡RL扩展统一多模态搜索。Sample–Beam分离推理采样与SID束生成以对齐多结果服务；完整实验高成本不复现。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Progressive Learning from Content to Relevance to Personalization for CTR Prediction](../../recommendation-components/2610.29138-finesid/README.md)：把多尺度视觉和字段化文本离散token送入有序融合/HiFormer，先用教师软相关性训练整个共享预测器，再保留完整状态迁移到个性化CTR微调。正文有淘宝七天量化线上A/B；64H20与私有大数据成本过高，仅收录方法和证据，不提供伪替代运行。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Don't Rewrite the SID Map: Topology Preservation for Generative Retrieval in Dynamic E-Commerce Search](../../recommendation-components/2610.26105-sid-topology/README.md)：冻结旧商品完整三层SID，只按新价值排名给新商品分配路径，允许新商品与原头部token碰撞，不通过移动旧路径强行去重。实现价值先验、HC桶、增量插入和映射漂移审计；语义前缀由调用方提供，不训练RQ-VAE或LLM，64卡生产完整实验成本过高不复现。
- 2026-08 · [DCEO](../2608.25635-dceo/README.md)：以直接因果效应分离短期点击与长期用户价值，并用多目标策略权重优化电商搜索排序。
- 2026-08 · [TransRetrieval](../2608.25528-transretrieval/README.md)：把 target token 压缩、多域归一化与大规模 Transformer 检索结合，在受控 serving 预算下扩展召回模型。
- 2026-08 · [DREAM](../2608.09408-dream/README.md)：以 L0/L1/L2 意图、策略记忆和有界 typed compiler 控制现有推荐链路，再用离线探索与线上结论回流持续更新策略。
- 2026-08 · [MetaStrategy](../2608.09440-metastrategy/README.md)：根据请求生成带类型的多目标排序策略，并由确定性 compiler 校验、执行和审计。
- 2026-07 · [SWAG](../2607.25233-swag-bid/README.md)：以 masked future plan 和滑动窗口目标进行长周期生成式自动出价。
- 2026-07 · [SpecFormer](../2607.24025-specformer/README.md)：以谱软化 attention 与谱残差位置编码缓解推荐 Transformer 的表征坍缩。
- 2026-07 · [TSGR](../2607.18796-tsgr/README.md)：用 residual semantic prefix 加并行全局/query 价值码生成候选，再以联合 VRM 把相关性与商业价值统一排序。
- 2026-07 · [RecGPT-V3](../2607.15591-recgpt-v3/README.md)：以可增量 Memory Hub 压缩长期行为，把文本与商品 Semantic ID 统一进基础模型，再将显式 CoT 蒸馏为可重建 latent intent token。
- 2026-07 · [TMallGS](../2607.13398-tmallgs/README.md)：通过 field-wise QKV、噪声门控、FiLM 与 progressive supervision 统一 query、行为和商品字段。
- 2026-07 · [DANet](../2607.12578-danet/README.md)：对折扣率时间序列做高低频分解，并用用户折扣偏好和促销上下文修正 CVR 预测。
- 2026-07 · [SAM](../2607.12714-sam/README.md)：学习购买后的兴趣退出与个性化恢复周期，通过 ASGU 在注意力 logit 上动态压制重复意图。
- 2026-07 · [Prompt Generation](../2607.11326-prompt-generation/README.md)：把异构特征组织成配置驱动的生成提示，通过 token 压缩和多种合并策略服务搜索与推荐召回。
- 2026-06 · [EvoRec](../2606.28368-evorec/README.md)：让模型候选和优化方法双轨进化，并从持久实验记忆中提炼下一代可复用技能。
- 2026-06 · [SSRLive](../2606.06970-ssrlive/README.md)：以静态/动态 Semantic ID、用户侧 decoder 和 User–Live Cross Module 联合建模直播内容身份与实时状态。
- 2026-05 · [DeGRe](../2605.25749-degre/README.md)：离线用累计价值评估器做前瞻 beam 搜索，把逐前缀 dense 价值分布蒸馏到在线单次生成器。
- 2026-05 · [AKT-Rec](../2605.23310-akt-rec/README.md)：用 LLM 对齐内容与协同信号并生成层级 Semantic ID，通过非对称 head-to-tail 迁移改善长尾 CTR 排序。
- 2026-05 · [GrowthGR](../2605.17994-growthgr/README.md)：用 ItemLTV 估计新品点击的长期增量，并以多价值 MoPO 对 Semantic ID 生成策略做偏好对齐。
- 2026-05 · [CQ-SID](../2605.14434-cq-sid/README.md)：用类目约束残差 Semantic ID 表示商品，再以多专家奖励和 EG-GRPO 优化生成检索。
- 2026-05 · [RecGPT-Mobile](../2605.04726-recgpt-mobile/README.md)：在端侧用量化 LoRA LLM 把异构行为翻译成下一意图 query，并以 adaptive prompt 和漂移触发控制资源消耗。
- 2026-05 · [LWGR](../2605.18771-lwgr/README.md)：把个性化 soft instruction 注入 LLM 世界知识，并用交叉注意力和拉格朗日约束与推荐分数融合。
- 2026-02 · [GRC](../2602.23639-grc/README.md)：把生成、首错位置/属性反思和纠正串成结构化轨迹，再以 GRPO 与熵调度优化有限纠错预算。
- 2026-02 · [SIGMA](../2602.22913-sigma/README.md)：用 LLM 对物品做多视角语义 grounding，以混合 SID/ID token 和多任务 SFT 训练生成式推荐器。
- 2026-02 · [HiSAC](../2602.21009-hisac/README.md)：用层级投票生成少量兴趣 agent，再对超长历史做 query-conditioned soft routing。
- 2025-12 · [RecGPT-V2](../2512.14503-recgpt-v2/README.md)：以层级意图 agents、混合压缩表示、meta-prompt 和约束偏好 RL 升级淘宝意图推理。
- 2025-09 · [IntSR](../2509.21179-intsr/README.md)：把显式 query、隐式会话意图、时间信息和 POI 词表统一为搜索推荐生成框架。
- 2025-08 · [SaviorRec](../2508.01375-saviorrec/README.md)：用行为监督训练内容编码器，生成 RQ Semantic ID，并通过多行为适配模块改善冷启动。
- 2025-06 · [MGOE](../2506.10520-mgoe/README.md)：构建宏观任务合并图，让 graph experts 显式传播多任务关系后进入独立预测塔。
- 2025-05 · [SORT-Gen](../2505.07197-sort-gen/README.md)：用 causal Transformer ordered regression 估计列表前缀多目标价值，再以目标队列、mask 和 MMR 单次批量生成 slate。
- 2025-02 · [FilterLLM](../2502.16924-filterllm/README.md)：把新品文本一次性映射到用户词表分布，并用历史行为约束冷启动召回。
- 2025-02 · [SERAL](../2502.13539-seral/README.md)：构建用户认知画像，用 IPO 对齐惊喜度偏好，并通过 nearline 链路注入推荐排序。
- 2025-02 · [LUM](../2502.08309-lum/README.md)：通过 next-condition-item 预训练和 group query 压缩用户知识，再把生成表征注入判别式排序器。
- 2025-02 · [MIM](../2502.00321-mim/README.md)：以遮盖多模态预训练和内容兴趣感知 SFT 对齐内容/协同空间，再由 CiUBM 融合排序。
- 2023-11 · [BEQUE](../2311.03758-beque/README.md)：生成用户相关的搜索改写，并结合离线检索反馈、自采样与偏好排序优化改写质量。
- 2022-05 · [M6-Rec](../2205.08084-m6rec/README.md)：把推荐任务统一改写为自然语言任务，在预训练语言模型上使用轻量 option-adapter 完成多场景适配。
- 2020-06 · [SIM](../2006.05639-sim/README.md)：以候选 item 为 query，先从超长历史检索相关行为，再由精确搜索单元做候选相关注意力聚合。
- 2019-05 · [BST](../1905.06874-bst/README.md)：把候选商品作为 token 与用户行为共同送入 Transformer，显式建模序列内依赖。
- 2018-09 · [DIEN](../1809.03672-dien/README.md)：用 GRU 抽取逐步兴趣，以下一行为辅助监督并由候选相关门控控制兴趣演化。
- 2018-04 · [ESMM](../1804.07931-esmm/README.md)：在全曝光空间联合训练 CTR 与 CTCVR，并用 pCTR×pCVR 缓解点击后转化的选择偏差。
- 2017-06 · [DIN](../1706.06978-din/README.md)：用候选物品感知的局部激活单元，从用户历史中动态提取相关兴趣，并以 Dice 激活训练 CTR 排序模型。

## Ant Group
- 2024-03 · [BAHE](../2403.19347-bahe/README.md)：缓存每个原子行为的浅层语言表示，只在线聚合高层序列，从而降低长文本 CTR 建模成本。

## Baidu
- 2025-03 · [COBRA](../2503.02453-cobra/README.md)：先用稀疏生成缩小候选空间，再用稠密生成细排，形成级联式生成召回。

## ByteDance / Douyin / TikTok
- 2026-09 · [Generative End-to-end Ad Retrieval at Douyin](../2609.39327-gear/README.md)：用正交基参数化的 BasisVQ/BasisRQ 学习层级广告 Semantic ID，并对碰撞候选执行上下文条件重排。
- 2026-09 · [HELIX](../2609.37183-helix/README.md)：交错扩展序列建模与候选特征交互，并以单向信息流保持用户序列状态可跨候选复用。
- 2026-09 · [OneTrans-V2](../2609.28589-onetrans-v2/README.md)：以共享因果用户骨干统一检索、预排与精排，三级 SID 决策生成和精排到预排蒸馏在公开代理标签上运行。
- 2026-09 · [SequenceO1](../2609.08443-sequenceo1/README.md)：把远期超长历史压成固定预算 prototype sketch，并与近期行为分支共同建模。
- 2026-09 · [From Language to Behavior: Scaling Sequence Transformers for Industrial Recommendation Ranking with Rec-Native Designs](../2609.01240-rest/README.md)：用双门控时序编码抑制行为噪声，并将重型用户编码与轻量候选交叉解耦，实现请求内共享计算。
- 2026-08 · [TM20K](../2608.07055-tm20k/README.md)：教师保留完整行为 token，学生用连续合并和蒸馏压缩超长序列。
- 2026-08 · [DME](../2608.02148-dme/README.md)：先做多模态对比预训练，再以 typed latent evidence 和 cross-conditional reconstruction 保留细粒度对侧语义。
- 2026-08 · [STEPS](../2608.01949-steps/README.md)：用 ordinal planning、trajectory execution 与 filtering agent 闭合“是否推送—何时再唤醒”，并已在抖音全量部署。
- 2026-05 · [Rec-Distill](../2605.29755-rec-distill/README.md)：结合 batch 与 streaming teacher，把大模型知识蒸馏到轻量推荐 student，并优化跨任务可迁移性。
- 2026-05 · [MuChator](../2605.27103-muchator/README.md)：从多轮对话中发现显式与潜在意图，并结合会话反馈选择后续推荐候选。
- 2026-05 · [FLUID](../2605.21832-fluid/README.md)：把直播多模态切片量化成 slice/room 两级 LUCID，以 prefix n-gram late fusion 完全替代短生命周期候选 ID。
- 2026-05 · [PA-Bridge](../2605.05855-pa-bridge/README.md)：对齐主动搜索与被动推荐的表征分布，使两种用户表达方式互相补充。
- 2026-03 · [HAP](../2603.03770-hap/README.md)：按候选异质难度路由轻量/强预排分支，并以 harmonization 对齐不同计算预算。
- 2026-02 · [MixFormer](../2602.14110-mixformer/README.md)：在统一 Transformer 中平衡 dense 特征交互与序列建模，并按预算选择可训练模块。
- 2026-02 · [MDL](../2602.07520-mdl/README.md)：把 feature、scenario、task 全部 token 化，并以 domain-feature attention 深层共享。
- 2026-02 · [MSN](../2602.07526-msn/README.md)：用两轴 Product-Key Memory 扩大参数容量，每次只激活 top-k 槽位并与 dense 主干门控融合。
- 2026-02 · [TokenMixer-Large](../2602.06563-tokenmixer-large/README.md)：交替执行无参数 token mixing、head-wise/token-wise SwiGLU，并以间隔残差和辅助头稳定深层扩容。
- 2026-01 · [HyFormer](../2601.12681-hyformer/README.md)：联合编码用户序列与搜索 query，通过 query decoding 和 boosting 强化搜索推荐信号。
- 2025-10 · [OneTrans](../2510.26104-onetrans/README.md)：用统一因果 Transformer 覆盖多场景排序，并复用 KV cache 降低线上推理成本。
- 2025-07 · [RankMixer](../2507.15551-rankmixer/README.md)：交替进行 token mixing 与逐 token FFN，并探索稀疏 MoE 以扩展工业排序网络。
- 2025-05 · [LONGER](../2505.04421-longer/README.md)：结合混合注意力、InnerTrans、token merge 与 KV cache，扩展超长用户行为序列建模。
- 2025-01 · [AdaF²M²](../2501.15816-adaf2m2/README.md)：通过 feature-mask 多次前向学习完整表征，再按用户/物品状态动态调节 adapter。

## Dewu
- 2026-08 · [SPEAR](../2608.01738-spear/README.md)：用双 embedding、confidence×relevance 乘法门和动态 selector 联合优化个性化改写与检索。

## Google / YouTube
- 2026-10 · [RPTune](../2610.00964-rptune/README.md)：用查询—商品联合打分裁剪目录，并把高优条目靠近提示词末端；没有量化线上 A/B，只作为学术/Evolve 机制诊断。
- 2026-09 · [FLVM](../2609.32839-flvm/README.md)：将观看、参与和正负反馈分为三种潜在因子，以仅见混杂特征的基线隔离时长偏置，再用稀疏路由学习行为残差。
- [Learned Cross-Task Relationships in Multi-Task Models](../../recommendation-components/2609.28776-cross-task-relationships/README.md)：在共享多任务网络中加入成对 cross-label 或缺失的无条件辅助头，显式估计联合概率与协方差。公开 KuaiRand 小切片对比原始边际头、真实联合标签和打乱联合标签控制；不混淆辅助训练收益与把新预测输入下游 RL 策略的生产收益。
- 2026-09 · [Light Heads](../2609.25433-light-heads/README.md)：在共享排序塔上配置化注入无梯度浅头，并比较窗口重置和负迁移消融。
- 2026-09 · [Google Music LLM Rationales](../2609.23877-music-rationales/README.md)：异步生成新艺人及理由，经公开目录和标签证据校验后在线从缓存读取；本地不具备原论文的私有评审和 A/B。
- 2026-07 · [HA-MoE](../2607.27577-ha-moe/README.md)：依据内容异构性动态路由领域、转移、内容与新鲜度专家，在单一模型中统一开放网页排序。
- 2026-07 · [ClockRoPE](../2607.26369-clockrope/README.md)：从日/周周期 kernel 的 Fourier 频谱采样旋转频率，为生成式召回显式建模用户 routine。
- 2026-07 · [Dual-purpose Semantic IDs](../2607.24865-dual-sid/README.md)：让分层 SID 同时承载协同身份并通过 Semantic Decoder 重建内容 embedding。
- 2026-07 · [YouTube Freshness](../2607.23749-youtube-freshness/README.md)：比较 recency、IPS、bias tower 与不确定性探索对新内容反馈环的影响。
- 2026-07 · [RecEvolve](../2609.01622-recevolve/README.md)：以知识库驱动候选提案、隔离实验、critic gate、冠军继承和回滚，形成可审计的推荐自主进化闭环。
- 2026-06 · [TokenMinds](../2606.25147-tokenminds/README.md)：让共享 encoder 同时产生稠密用户向量，并由 decoder 生成可落到内容语义空间的 SID 用户 token，再共同服务下游排序。
- 2026-05 · [Semantic-Native Long Sequence Modeling](../2606.07546-semantic-native-longseq/README.md)：以层级语义 ID、bigram、时间折叠和 global-local pooling 扩展视频长历史。
- 2026-04 · [AgenticRecTune](../2604.26969-agentic-rec-tune/README.md)：以 Actor、Critic、Insight、Skill 和 Online agent 闭合推荐配置的多轮实验反馈。
- 2026-03 · [Cross-domain KD](../2603.28994-cross-domain-kd/README.md)：把 YouTube 等源域 teacher 的知识蒸馏到目标域，实现面向音乐发现的零样本迁移。
- [Vectorizing the Trie: Efficient Constrained Decoding for LLM-based Generative Retrieval on Accelerators](../../recommendation-components/2602.22647-static-constraint-decoding/README.md)：将合法 item-token 前缀树离线转换为 CSR 状态迁移，解码时用向量化候选抽取与早层 dense lookup 在设备内更新 beam。实现保留 log-softmax 后掩码和父 beam 状态重排；只验证有限公开 ID 约束，不把确定性 ID 编码称为学得的语义 ID，也不宣称线上收益。
- 2026-02 · [Self-Evolving RecSys](../2602.10226-self-evolving-rec/README.md)：让 LLM Agent 根据历史实验提出、评估和迭代推荐策略，形成自动改进闭环。
- 2025-10 · [PLUM](../2510.07784-plum/README.md)：对 LLM 进行推荐语料 CPT 与 SFT，并以 Semantic ID 生成物品序列。
- 2023-05 · [TIGER](../2305.05065-tiger/README.md)：用 RQ-VAE 把物品量化为层级 Semantic ID，再通过自回归模型直接生成召回结果。
- 2020-08 · [DCN-V2](../2008.13535-dcn-v2/README.md)：用低秩 cross experts 与输入相关 gate 高效学习有界阶数特征交互。
- 2018-08 · [MMoE](../kdd2018-mmoe-mmoe/README.md)：为 CTR、转化等任务学习独立 gates，以不同权重组合同一组共享 experts。
- 2016-09 · [YouTube DNN](../recsys2016-youtube-dnn-youtube-dnn/README.md)：用观看历史聚合与深层用户塔学习候选召回向量，再做大规模 item 近邻检索。
- 2016-06 · [Wide & Deep](../1606.07792-wide-deep/README.md)：联合显式 wide 特征交叉与 deep tower，兼顾共现记忆和未见组合泛化。

## Huawei
- 2026-07 · [RAMP](../2607.17473-ramp/README.md)：用个性化/公共双路径、可用性 mask 和 prediction-alignment 蒸馏提升缺失用户字段时的广告排序鲁棒性。
- 2025-02 · [FuXi-α](../2502.03036-fuxi-alpha/README.md)：用时间、语义等自适应多通道注意力和 multi-stage FFN 扩展推荐特征交互模型。
- 2023-06 · [KAR](../2306.10933-kar/README.md)：让 LLM 生成用户偏好与物品事实知识，再由 hybrid-expert adapter 融合进传统推荐模型。
- 2017-03 · [DeepFM](../1703.04247-deepfm/README.md)：用共享 embedding 联合 FM 二阶交互和 deep 高阶交互，减少手工特征交叉。

## Kuaishou
- [From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation](../../recommendation-components/2612.35210-s2t-po/README.md)：§3.2–3.5 用自助采样训练的评论家集成对同一请求的候选整页估值，扣除分歧惩罚后在组内标准化。固定其他商品，将一个商品的语义 ID 从全 PAD 依次恢复。各步价值差提供局部贡献，页内中心化后叠加到等分的页面优势。训练用逐 token 裁剪目标与前向 KL，线上无需评论家。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](../../recommendation-components/2612.34300-unimixer-v2/README.md)：§4–6 先用各 token 独立的局部矩阵在通道间混合，再为每个通道配置独立的全局矩阵跨 token 混合。nUniMixer-Seq 在每一层将隐状态间的固定混合与查询原始历史的交叉注意力结合。UI 变体让用户侧仅读用户信息，候选侧同时读两侧，从而在同一请求中复用用户计算。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [ECHO: Efficient Cascade with Homogeneous Operators for Distillation-Guided 100K-Sequence Modeling](../../recommendation-components/2610.28569-echo-selector-loss/README.md)：用户侧DS保存原始历史记录，再由目标感知TFR读取；候选感知教师用逐目标软分布和选择边界成对监督训练DS。本地实现温度缩放CE、detached挖掘/权重与全batch归一边界损失，A100验证梯度隔离；不实现完整TWIN、实时双图或排名能力。
- [MAPS: A Multi-Agent Personalized Script-Driven Video Advertising System Enhanced by Reinforcement Learning](../../recommendation-components/2610.25748-maps-creative/README.md)：以画像、脚本、导演和反思四Agent将广告创意从静态检索转为个性化生成，脚本SFT后用结构、偏好和商品事实的混合奖励优化，再按线上反馈路由最小修改。正文有快手场景量化A/B；仅收录方法与成本，不把奖励加权器包装为完整视频广告系统。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- 2026-09 · [UniRec](../2609.11052-unirec/README.md)：联合预排和精排融合，以纵向偏好对齐、紧凑 pairwise 聚合和组相对正则协调级联阶段。
- 2026-08 · [HRPO](../2608.00750-hrpo/README.md)：按层级 Semantic ID 前缀构造 residual credit-to-go，让生成式推荐的策略更新同时优化局部 token 与整条推荐轨迹。
- 2026-07 · [RecoReward](../2607.25901-reco-reward/README.md)：以目标/非目标推荐亲和力差作为多模态描述的训练奖励。
- 2026-07 · [TWICE](../2607.25404-twice/README.md)：用双时钟和双窗口校正在线广告长期延迟转化。
- 2026-07 · [UniR²](../2607.24439-unir2/README.md)：用统一 decoder 和 Dual-Query Prefix-Causal Attention 同时学习层级 SID 生成与多目标排序，并以 ranking-only LoRA 避免梯度冲突。
- 2026-07 · [UAME](../2607.17092-uame/README.md)：把满意度分数建模为均值—方差 Gaussian 变量，用多目标冲突产生的不确定性加权 pairwise 排序训练。
- 2026-07 · [RECAP](../2607.15730-recap/README.md)：把流式用户画像维护为固定容量语义状态，并用推荐反馈评价器和 GRPO 闭环优化画像更新策略。
- 2026-06 · [POEM](../2606.29946-poem/README.md)：将实时多目标排序信号转成偏序，动态构造兴趣序列。
- 2026-06 · [UniFormer](../2606.27058-uniformer/README.md)：拆分 feature/task token 空间并统一交互，支持模型中心协同扩展。
- 2026-06 · [Recommendation as Generation](../2606.25496-rag-generation/README.md)：以解耦语义 ID 连接生成式推荐和兴趣条件内容生成。
- 2026-06 · [Taiji](../2606.03866-taiji/README.md)：在语义匹配与协同信号之间自适应选择 Pareto 工作点，兼顾冷启动与成熟内容。
- 2026-05 · [UxSID](../2605.09040-uxsid/README.md)：用兴趣锚点压缩全历史，再以目标语义 ID 做两级探针和全局门控，让语义相近候选共享可缓存的用户兴趣记忆；本轮依据 10 月 v4 更新实现。
- 2026-04 · [GloRank](../2604.25291-glorank/README.md)：在全局 Semantic ID action space 上做 listwise SFT 与组相对奖励优化，避免局部候选池限制。
- 2026-04 · [CS3](../2604.19269-cs3/README.md)：通过循环自修正、跨塔同步和级联教师信号增强仍可 ANN 服务的双塔模型。
- 2026-04 · [Dual-Rerank](../2604.07420-dual-rerank/README.md)：以 AR 顺序教师蒸馏 NAR 并行名次学生，并把列表效用与延迟共同纳入目标。
- 2026-02 · [GR4AD](../2602.22732-gr4ad/README.md)：构造用户感知 Semantic ID，结合 LazyAR、可变长度生成和 RSPO 完成生成式广告召回。
- 2026-01 · [OneMall](../2601.21770-onemall/README.md)：以统一 Semantic ID、场景 prompt 和跨行为融合覆盖商品卡、短视频与直播生成推荐。
- 2025-11 · [DualGR](../2511.12518-dualgr/README.md)：融合长短期兴趣路由、受约束 SID 前缀和曝光感知损失完成生成召回。
- 2025-08 · [MPFormer](../2508.20400-mpformer/README.md)：以任务 token 驱动共享序列检索器，并按难度动态分配容量与 serving 配额。
- 2025-08 · [OneRec-V2](../2508.20900-onerec-v2/README.md)：使用 lazy decoder 降低生成延迟，并用真实反馈强化学习和 GBPO 优化推荐序列。
- 2025-02 · [OneRec](../2502.18965-onerec/README.md)：把 session 推荐建模为 Semantic ID 序列生成，并结合 MoE 与偏好优化对齐真实反馈。
- 2024-07 · [TWIN-V2](../2407.16357-twin-v2/README.md)：离线层次压缩生命周期行为，在线通过候选相关 GSU 检索兴趣簇，再以 ESU 精确建模原始行为。
- 2024-06 · [CDM](../2406.09021-cdm/README.md)：将可控 MMR 教师的上下文多样性边际收益蒸馏到低延迟学生。
- 2024-06 · [CWM](../2406.07932-cwm/README.md)：以统一视频时长干预下的反事实观看收益抵消 duration bias。
- 2024-05 · [LEARN](../2405.03988-learn/README.md)：冻结 LLM 生成内容增强表征，再通过协同域适配改善冷启动和长尾推荐。
- 2024-03 · [LSVCR](../2403.13574-lsvcr/README.md)：用 LoRA 学习 LLM 偏好，通过 SSC/VCC 双序列目标对齐评论语义和用户行为。

## Meituan
- [Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction](../../recommendation-components/2612.33820-ceos/README.md)：用户没点本次曝光也可能在别处下单。CEOS 在转化骨干上并列训练点击与未点击两类订单头，使跨入口订单也能更新共享表示，线上仍沿用点击路径。
- [MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services](../../recommendation-components/2611.36946-mt-star/README.md)：生成式本地生活检索用路径/首分叉两级偏好信用，结合clipped PPO、正样本NLL与地理有效性约束；本地只做BGPO旧策略信用和真实CPU loss反向。
- [SPADE: Spatiotemporal Preference Alignment and Diversity Enhancement for Local Search](../../recommendation-components/2611.04662-spade-local-search/README.md)：OA-BPE用业务价值加权token-pair计数，STAR以软门控编码时空位置，MARS-DPO对齐生产偏好，SDBS按父beam排序给予有界sigmoid奖励。本地只实现分词/解码算子；首beam自身零奖励不意味着任意参数下top1永不被其他beam超过。
- [Hierarchical GTV Estimation: Bridging the Gap between Container-Level Ranking and Item-Level Conversion](../../recommendation-components/2610.32420-hge/README.md)：先以商品自注意力编码竞争，再注入用户/门店/上下文；将门店GTV拆为转化概率乘条件商品购买概率、数量和价格之和，再用有符号残差与按样本门控融合通用回归。本地是Eqs2--11可微L1组件，不含DIN/DCN、论文完整Dice塔或生产训练，不能声称复现+1.42%线上收益。
- 2026-07 · [CORE](../2607.24417-core-relevance/README.md)：把三级电商相关性拆成两道条件边界，以 step-GRPO 提供细粒度 credit，再将 PostCoT LLM 蒸馏到在线双头模型。
- 2026-07 · [NONTP](../2607.12277-nontp/README.md)：在 NTP 上加入未来状态对比学习和跨域 hidden-state pooling，扩大生成式推荐的训练监督覆盖。
- 2026-04 · [MBGR](../2604.02684-mbgr/README.md)：通过 business-aware SID、共享 MoE 和最近未来标签路由，同时学习多个业务域的生成目标。
- 2026-02 · [DOS](../2602.04460-dos/README.md)：用协同/语义双流和正交 residual quantization 对齐 SID codebook 与生成空间。
- 2025-10 · [CRSD](../2510.11056-crsd/README.md)：用领域 reasoning teacher 构造增强视图，再让同一轻量学生执行普通/推理双视图对比自蒸馏，线上无需生成推理链。
- 2025-02 · [SessionRec](../2502.10157-sessionrec/README.md)：按真实 session 生成候选，并利用曝光负例和 hard negative 改善会话级召回。
- 2024-12 · [MSD](../2412.06860-msd/README.md)：把 teacher 的用户知识自回归蒸馏到小模型，再通过 LoRA 和缓存表征对齐 CTR 任务。

## Meta
- [Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter](../../recommendation-components/2612.44087-burst-push/README.md)：连续推送会争夺同一次点击。Meta 利用实际过滤器在打分后独立随机扣留推送的日志，估计少发一条时，后续候选能接回多少点击。做决策时只看上一条候选的间隔和类型。
- [Generative Contextual Ranking: Request-Level Global Optimization of Recommendation Slates](../../recommendation-components/2612.25623-gcr-slate/README.md)：CPU 函数接收固定候选集与 prefix→分数回调，检查动态顺序、去重、硬约束和无可行项时停止；不声称重现学习式 predictor 或 compiled serving。
- [RoLGaL: Robust Learning for CVR Prediction via Guardrail-Guided Labeling](../../recommendation-components/2612.15876-rolgal-cvr/README.md)：本地输入已给定观测、先验、guardrail 和方差/阈值，稳定计算 posterior 与风险门；未训练广告模型或估计这些输入。
- [RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval](../../recommendation-components/2612.03359-rlef-retrieval/README.md)：CPU 输入完整固定排序、目标权重和外部格式计数，执行 DR-DCG、固定 z 归一化、格式罚项及中心化；不加载生产 encoder、私有日志或策略。
- [Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking](../../recommendation-components/2610.27423-baseline-incremental/README.md)：保留原始参与度预测，并为相对用户、商品或请求基线的增量项独立加权；实现logit/raw比较、sigmoid门、hinge及地板不消失的降权门。正文有全流量部署与四臂线上消融；本地仅L1评分机制，不复现私有排名系统或线上收益。
- 2026-10 · [Optimizing Effective Training Time for Large-Scale Recommendation Systems](../2610.02057-effective-training-time/README.md)：把 wall time 拆为真正消费新数据的训练时间与初始化、编译、checkpoint、发布和恢复损耗，并按 owner 定位。
- 2026-09 · [EvoPilot](../2609.21257-evopilot/README.md)：把匹配的 control/treatment 产物作为证据单元，以 fail-closed 校验和人工审核阻止不公平比较进入下一轮自动研究。
- 2026-09 · [CORAL](../2609.02730-coral/README.md)：在预算与执行约束下让 LLM 连续提出推荐配置，并以最近实验记忆和生产反馈驱动下一轮优化。
- 2026-07 · [ROCS](../2607.27744-rocs/README.md)：复用单次 request encoding，并在候选端执行轻量 late interaction，统一覆盖广告/自然流量的检索和排序 serving。
- 2026-07 · [OneShot](../2607.27475-oneshot-index/README.md)：将层级索引纳入 ranking objective 共同训练，并以 neural interaction scoring 突破纯点积检索。
- 2026-07 · [Memory Layer](../2607.25110-memory-layer/README.md)：把 cache 纳入模型训练，以 eta=1 writeback 和 always-on 属性表征消除训练服务偏差与冷启动缺口。
- 2026-07 · [Mosaic](../2607.24015-mosaic/README.md)：将多类用户 embedding 组织为 specialist fleet，并通过 MRM 联合标签与 cosine redundancy loss 保持新增表征的独特信息。
- 2026-07 · [WHALE](../2607.17017-whale/README.md)：逐层耦合 Wukong 高阶特征交互和门控 HSTU 序列建模，形成共同扩展的统一排序模型。
- 2026-07 · [SlimPer](../2607.12281-slimper/README.md)：用固定容量 user-item knowledge base 逐层查询完整历史，并通过 Select–Match–Refine 把计算集中到候选相关证据。
- 2026-07 · [Cluster GOOBS](../2607.00448-cluster-goobs/README.md)：在线聚类用户或物品表征，并以 cluster-aware sampler 改善训练样本覆盖和头部集中。
- 2026-06 · [NEXT](../2607.24789-next-vlm/README.md)：用 VLM 生成并验证 item→intent→item directed edges，离线构图后在正反馈时在线注入。
- 2026-06 · [CMSL](../2606.28533-cmsl/README.md)：用可学习兴趣 lenses 拆分多兴趣序列，并结合 HSTU 建模不同语义 strand。
- 2026-06 · [G2Rec](../2606.20554-g2rec/README.md)：构建可微 soft graph，并联合图结构与生成式双目标学习用户—物品关系。
- 2026-06 · [RankGraph-2](../2606.18379-rankgraph2/README.md)：用流行度校正边、离线多跳 PPR 和 residual cluster index 降低工业图召回的在线成本。
- 2026-05 · [SCALR](../2606.00282-scalr/README.md)：学习跨域条件分布并概率采样合成训练事件，替代覆盖度较低的确定性 top-k 翻译。
- 2026-05 · [Memento](../2605.24051-memento/README.md)：采用 query-conditioned MMR 在相关性与多样性之间动态权衡，进行候选重排。
- 2026-05 · [LLM Retrieval](../2605.21969-llm-ad-retrieval/README.md)：通过 domain SFT 生成层级广告属性，构建语义图并约束召回结果对属性扰动的稳定性。
- 2026-05 · [MM-LLM](../2605.09338-mm-llm/README.md)：把多模态内容转成 caption/token 特征，再注入推荐模型增强内容理解。
- 2026-04 · [HILL](../2604.12965-hill-index/README.md)：用跨层 residual quantization 学习 coarse-to-fine 检索索引，减少候选打分量。
- 2026-04 · [SOLARIS](../2604.12110-solaris/README.md)：预测未来 user-item 请求，异步预计算 foundation-model latent，并通过 cache/fallback 服务线上排序。
- 2026-02 · [ULTRA-HSTU](../2602.16986-ultra-hstu/README.md)：组合半局部注意力、逐层扩窗 LBSL 与 Mixture of Transducers 扩展超长历史。
- 2026-02 · [MFLI](../2602.16124-mfli/README.md)：联合学习语义、流行度与新鲜度等多个 facet 索引，替代静态单空间 ANN。
- 2026-02 · [Kunlun](../2602.10016-kunlun/README.md)：用 GDPA、分层 seed pooling、全局交互与 CompSkip 统一深层广告排序架构。
- 2026-01 · [LLaTTE](../2601.20083-llatte/README.md)：把 LLM 语义特征与推荐表征结合，并面向大规模排序设计特征交互结构。
- 2025-06 · [RADAR](../2506.07261-radar/README.md)：在请求后异步运行完整排序器，把高价值结果缓存为下一请求的召回补充。
- 2024-02 · [HSTU](../2402.17152-hstu/README.md)：以分层顺序转导单元建模超长行为历史，用生成式目标统一大规模推荐排序。

## Pinterest
- [Weight Coding: Evolving Web-Scale Recommenders through Direct Weight Edits with LLM Agents](../../recommendation-components/2611.29613-weight-coding/README.md)：Weight Coding把已训练权重本身变成可执行编辑对象，固定架构、特征和服务逻辑。LLM Agent先扫描单模块编辑，按独立filter日期排除方向翻转，再直接改值、搜索或重新搜索组合后的参数。编辑原语包括缩放、重置、移除分支、压缩、快照插值、概念方向平移；编辑支持大小不等于独立自由度。原论文的GPU缓存引擎只重算被影响模块及下游，搜索阶段不反传目标模型。 本地CPU参考只实现Table1的缩放、显式reference重置、投影置零、插值、方向平移，以及§3.4反向配对Gaussian ES、centered rank、Adam上升和validation选步。没有compression、LLM假设生成、缓存生产引擎、TorchScript编辑、真实检索模型或线上A/B。原文未公布Adam细节和ties规则，本地显式采用(.9,.999)、epsilon=1e-8和平均并列rank；不能声称恢复私有实现。每seed20步×16对，synthetic quadratic仅查机制；不接Evolve晋级。
- [PinGER: Token-Efficient Generative Retrieval with Semantic IDs](../../recommendation-components/2610.33435-pinger/README.md)：用训练专用SID与历史dense的非对称mask保留多级监督而压缩服务输入，再按共同前缀深度分配beam并用所有前缀DPO加NTP锚校准排序偏好。本地仅实现可核对的数值机制，不实现生产模型/稀疏kernel或复现线上收益。
- [Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest](../../recommendation-components/2610.33248-pinterest-rlbp/README.md)：保留高频PID，在日级从9个P/I倍率动作中选择，分别回归预算利用率与CPC相对生产基线的变化，再按生命周期融合并top-K随机选择。实际部署gamma为0；本地实现双头目标、负CPC奖励与有界策略/IPS核，不实现私有Q网络或线上出价。
- 2026-10 · [FORTE](../2610.13806-forte/README.md)：用类型约束的配对扰动、跨时间窗多目标门槛和真实重训选择可退役特征，再审计依赖消费者的移除顺序。
- 2026-07 · [PinEqualizer](../2607.22518-pinequalizer/README.md)：贯通探索 corpus、召回、排序与 utility，通过 engagement dropout、内容交叉、分 cohort calibration 和 UCB 缓解 fresh 内容反馈回路。
- 2026-07 · [PinDCO](../2609.11943-pindco/README.md)：以组件专塔学习相对广告基线的创意增量分数，再用 PAM 协调整页像素收益并以预筛控制成本。
- 2026-07 · [Pin-SCALE](../sigir2026-pin-scale-pin-scale/README.md)：用 engagement-aware SID、级联 pooling 和多视角对比对齐接入 dense retrieval。
- 2026-07 · [Downstream Rewards](../2607.14192-downstream-rewards/README.md)：离线筛选能预测未来参与度的长期 reward，再以模型无关附加头接入多个推荐 surface。
- 2026-07 · [Causal Retrieval](../2607.14161-causal-retrieval/README.md)：用 doubly-robust uplift 决定是否触发 shopping candidate generator。
- 2026-07 · [MESH](../2607.12392-mesh/README.md)：把 user/item/context 特征放入独立放大塔，再用 residual gated bias correction 保护 fresh 内容信号。
- 2026-05 · [Complementary LLM Ads Predictor](../2605.27856-pinterest-ads-llm/README.md)：对广告主列表进行 SFT/GRPO，让 LLM 作为传统广告召回与排序的补充预测器。
- 2026-05 · [A Production-Ready RL Framework for Personalized Utility Tuning with Pareto Sweeping in Pinterest Recommender Systems](../2605.16344-prl-puts/README.md)：以双头 Q 网络和 Pareto 扫描选择可治理的个性化多目标 utility 策略。
- 2026-03 · [PinCLIP](../2603.03544-pinclip/README.md)：以 VLM 图文对齐加 Pin-Board 邻居目标改善 fresh 内容表征。
- 2026-02 · [ML-DCN: Masked Low-Rank Deep Crossing Network Towards Scalable Ads Click-through Rate Prediction at Pinterest](../2602.09194-ml-dcn/README.md)：用可学习 mask 与低秩交叉扩大 DCN 容量并保持线上成本中性。
- 2025-09 · [DRL-PUT](../2509.05292-drl-put/README.md)：从 logged ads behavior 学习相关性、新颖性和收益等排序 utility 的动态权重策略。
- 2025-07 · [Click A, Buy B](../2507.15113-click-a-buy-b/README.md)：拆分同物品 CABA 与跨物品 CABB 转化归因，并用商品 taxonomy 建立协同权重。
- 2025-07 · [PinFM](../2507.12704-pinfm/README.md)：以 DCAT 等序列模块构建推荐 foundation model，并通过预训练—微调适配多个流量场景。
- 2025-06 · [TransAct V2](../2506.02267-transact-v2/README.md)：用候选感知的终身行为序列和 next-action 多任务目标增强 Homefeed 排序。
- 2025-04 · [PinRec](../2504.10507-pinrec/README.md)：根据目标 outcome 生成多 token 物品表示，以条件生成方式完成召回。

## Tencent / WeChat
- 2026-10 · [WeGR](../2610.16979-wegr/README.md)：协同对比信号、低使用率码字刷新与残差保真训练语义ID，再以逐级扩大的前缀奖励和策略更新范围执行动态偏好优化。
- 2026-07 · [CCFormer](../2607.28070-ccformer/README.md)：分离 ID 与内容字段后门控融合，并以分层压缩保留近期细节和远期兴趣，服务腾讯视频推荐。
- 2026-07 · [ASARL](../2607.26593-asarl/README.md)：用 Reason/Critic/Gen 多 Agent 闭环整理社交搜索数据，再经 SCT、偏好优化和蒸馏得到在线相关性模型。
- 2026-07 · [BARGE](../2607.21028-barge/README.md)：用 item-level ICA 恢复多 token Semantic ID 边界，通过逐层 HPR 与正交双路径 DPD 抑制生成漂移。
- 2026-06 · [NOVA](../2606.27243-nova/README.md)：以 architecture gradient 驱动候选修改，并用四级验证级联阻断可运行但语义错误的架构。
- 2026-05 · [UniVA](../2605.05803-univa/README.md)：用 Commercial SID 和 generation-as-ranking 统一广告生成，并通过价值对齐 RL 与 trie beam 优化收益。
- 2026-03 · [OneRanker](../2603.02999-oneranker/README.md)：用 fake item token 统一生成、价值预测和工业广告排序，并约束两种分布一致。
- 2026-02 · [S-GRec](../2602.10606-s-grec/README.md)：以 LLM 个性化语义 judge 产生偏好监督，再用 A2PO 蒸馏到轻量 SID 生成器。
- 2025-12 · [HiGR](../2512.24787-higr/README.md)：先生成层级 Semantic ID 簇再解码物品 slate，并以 ORPO 做列表偏好对齐。
- 2024-12 · [PRECISE](../2412.06308-precise/README.md)：联合 LLM 语义 token 与协同 ID，使用 top-k MoE 和通用/目标训练建模序列推荐。
- 2024-11 · [LEADRE](../2411.13789-leadre/README.md)：生成意图感知 Semantic ID，并通过 DPO 对齐广告展示与转化偏好。
- 2020-09 · [PLE](../recsys2020-ple-ple/README.md)：把共享 experts 与任务专属 experts 分组，通过 CGC gates 逐层分离共性和任务特性。

## Xiaohongshu
- [IntentFlow: An Intent-Driven Real-Time Multimodal Search System with Image-Text Queries at Xiaohongshu](../../recommendation-components/2611.20448-intentflow/README.md)：相同图片上的找同款、找搭配和问使用信息需要不同证据，纯视觉相似性不足。IntentFlow将意图层级、可验证三档相关性、agentic数据构造、多模态检索和意图条件重排统一起来。索引固定后只在查询侧进行高层LoRA与六专家残差投影，避免全库重算。 本地边界：输入仅为外部融合特征和候选分数；没有用规则假装0.8B意图识别器，也未实现完整LoRA/VLM、agentic核验或NDCG权重训练链。文档输入在诊断中保持不变，不意味着语义召回已提升。
- 2026-10 · [CASI](../2610.20293-casi/README.md)：冻结一次检索的候选快照，重组子集并以 Shapley 分配动作信用，再通过有界零和投影生成优势。本地只执行 CPU 信用组件，私有拍卖与 LLM 策略训练不复现。
- 2026-09 · [SIRF](../2609.11752-sirf/README.md)：把 trigger、exemption 与账户级规则关系合成为持续预训练数据，并以单次 verdict 和 P95 阈值服务工业内容风控。
- 2026-08 · [OneModel](../2608.18606-onemodel/README.md)：以共享长序列 backbone、场景条件门控和全局/局部分层表征统一推荐、广告与商家排序。
- 2026-03 · [IDProxy](../2603.01590-idproxy/README.md)：先把多模态 LLM 表征对齐到协同 ID 空间，再通过多层 proxy adapter 和残差门控注入排序器。
- 2025-05 · [GenRank](../2505.04180-genrank/README.md)：把多种用户动作编码为生成目标，通过 action-oriented generation 完成端到端排序。
- 2024-03 · [NoteLLM](../2403.01744-notellm/README.md)：把内容压缩到特殊 token，以 GCL 注入协同信号，并用 CSFT 保持生成能力。

## Yandex
- 2026-07 · [Long-History User Transformers](../2607.14331-long-history-transformer/README.md)：用异步全历史 Transformer 生成固定缓存，线上只编码近期事件，在不重算长序列的情况下增强广告排序。
- 2025-07 · [ARGUS](../2507.15994-argus/README.md)：分解用户反馈与物品表示，在大规模 Transformer 中联合建模音乐序列。

## Microsoft / Bing Ads
- 2026-05 · [HARNESS-LM](../2605.23572-harness-lm/README.md)：先训练强检索 teacher，再以 L2 对齐和冻结文档塔对比精修压缩在线 query encoder。

## Airbnb
- 2026-07 · [Proximity Features](../2607.12246-proximity-features/README.md)：用自适应地理桶聚合群体行为，为无持久 user ID 的匿名用户提供隐私合规冷启动特征。
- 2026-06 · [JourneyFormer: Encoding Airbnb Guest Journey with Sequence Modeling](../2606.19108-journeyformer/README.md)：统一编码长短 guest journey 与事件时间，在生产搜索中替代手工序列特征。
- 2026-01 · [Applying Embedding-Based Retrieval to Airbnb Search](../2601.06873-airbnb-ebr/README.md)：用旅程级检索和多阶段排序统一 Airbnb 的体验推荐链路。

## Teads
- 2026-07 · [Open Web UFM](../2607.28019-open-web-ufm/README.md)：以开放网页用户行为做双裁剪对比预训练和 next-item 监督，再把共享 user encoder 迁移到广告 CTR 与访问预测。

## Spotify
- 2026-05 · [Stochastic Primal-Dual Decoding](../2607.19357-primal-dual-decoding/README.md)：解码时逐步更新约束乘子，在推荐相关性与用户满意度约束之间做序列级校正。
- 2026-03 · [GLIDE](../2603.17540-glide/README.md)：用 residual Semantic ID 自回归检索，并联合近期历史与长期用户 soft prompt 扩大探索。
- 2026-01 · [Podcast MTL](../2601.02306-podcast-mtl/README.md)：共享广告、推广与 organic stream 表征，将高资源任务知识迁移给冷启动 podcast。

## NetEase
- [Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](../../recommendation-components/2611.33628-camar/README.md)：CAMAR先用共享跨域RQ-VAE语义ID、独立域序列encoder形成偏好，再用有向域对的两层ReLU PCN对缺失域补全。每域线性拆出invariant/specific两部分；平方内积约束二者，GRL分类器去除invariant的域信息，仅invariant参与active-domain self-attention，最后按域gate融合共享向量与本域specific。该结构约束不是仅靠一个正则项声称发现真实因果因素。 只实现给定per-domain state/candidate张量上的Eq5–7、9–15：真实两层PCN、双线性factor、单层active-only MHA、域gate/classifier、GRL、正交和sampled-softmax。没有多模态encoder、RQ-VAE/语义码本、item/history backbone、Eq8 task-level冷启动Lcf、完整LTN或三阶段训练器；因此不宣称完整CAMAR。bias-free factor、MHA细节/MLP隐藏宽度等原文未唯一给出，显式采用本地参考配置。
- 2026-09 · [AutoLR: Automating the Path from Research to Launch Review in Industrial Recommender Systems](../2609.04871-autolr/README.md)：以多专家评审、证据加权预算和确定性晋级门串联研究、实验与上线评审。
- 2026-07 · [Melo](../2607.23718-melo/README.md)：用多节点音乐 Agent、实体目录 grounding 和反思重试生成可靠 playlist。
- 2026-06 · [PIANO](../2606.16641-piano/README.md)：用查询驱动兴趣精炼和信息聚合节点执行个性化 listwise 音乐重排。

## Shopee
- 2026-08 · [KGD](../2608.02738-kgd/README.md)：以 BMTP、冻结知识迁移和正交 ACR 解耦预训练知识与推荐几何，使流式模型可以低成本刷新外部知识。
- 2026-06 · [OneRank](../2606.16838-onerank/README.md)：用原生统一 Transformer、任务私有通道和梯度隔离执行多任务排序。
- [ELBO_TDS: Temporal Distribution Shift Generalization for Industry-Scale Recommender Systems](../../recommendation-components/2511.21032-elbo-tds/README.md)：ELBO-TDS假设短期变化围绕相对稳定的用户/商品因素发生。它不只对齐增广表示：固定单位方差的encoder后验经重参数采样，decoder保留个体特征，跨视图prior约束抑制暂态噪声；任务预测只用原始观测的确定性均值。统计特征做分桶邻域扰动，序列随机mask，类别embedding dropout，再用全局特征选择限制增广强度。 本地L1只实现Eq3–7/Algorithm1的小型双encoder/decoder与dot-product预测器、单位高斯重参数采样和slot级增广。输入为调用者给定的分桶ID或已嵌入浮点slot：不读取生产特征或学习真实稳定因素。slot选择、各slot独立mask、MSE的元素均值是显式本地配置；没有完整字段embedding/dropout分组、时序增量trainer、MMoE、私有排序链路或公开benchmark效果比较。
- 2025-09 · [OnePiece](../2509.18091-onepiece/README.md)：用上下文 token、块级 latent reasoning 和递进多任务训练统一级联排序。

## Twitch
- 2026-08 · [Twitch Multi-Objective Ranking](../2608.04455-twitch-mor/README.md)：联合即时与延迟直播反馈，并以生命周期分群 gate 调节共享专家，避免单一短期目标主导排序。

## NAVER WEBTOON
- 2026-08 · [LLM Thompson Priors](../2608.03382-llm-ts-prior/README.md)：用 LLM 语义判断初始化评论冷启动先验，再通过分群 Thompson Sampling 在探索与点击收益之间自适应取舍。

## JD.com
- 2026-07 · [OxygenREC-v2](../2607.24255-oxygenrec-v2/README.md)：把 click/cart/order instruction 内化到 SID 生成，并用未来交互特权教师与熵路由蒸馏联合后训练。
- 2026-04 · [GenRec](../2604.14878-genrec/README.md)：把下一页作为联合生成目标，通过非对称 Token Merger 和带 NLL 约束的 GRPO-SR 优化整页。

## 学术与经典基线
- 2026-05 · [MDCNS](../2605.19651-mdcns/README.md)：从多种负样本分布协同采样，并通过双模型更新降低单一采样偏差。
- 2018-08 · [SASRec](../1808.09781-sasrec/README.md)：用因果自注意力编码用户行为序列，并预测下一物品，作为经典序列推荐基线。

## 原文未列一作机构
- 2026-10 · [Not All Is Lost: Repairing Lossy User Preference States of Personalization Encoders](../2610.01270-repair-state/README.md)：从冻结 encoder 的历史 cache 选择纠正证据，以 residual update 修复有损 preference state。

## Michigan State University
- 2026-08 · [ConnectionMind](../2608.10187-connectionmind/README.md)：在时序异构社交图上用最短正路径 SFT 和规则奖励 GRPO 学习多步探索，再把路径教师蒸馏给 GNN student。

## Kuaishou Technology
- [Hook First, Play Real: Balancing Personalization and Gameplay Fidelity in Game Video Advertising](../../recommendation-components/2612.23903-gamehook-reward/README.md)：只接受两个概率及外部布尔有效性，计算奖励和组优势。没有生成广告、训练 URM 或把固定验收当作可运行 Agent。
- [FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search](../../recommendation-components/2612.22932-figen-cvae/README.md)：本地逐方向计算给定重建向量和高斯参数的 loss，另计算给定投影上的目标注意力。没有训练 CVAE 或生产双塔；两方向调用该公式后由实际训练器求和。
- [OneLatent: Latent Reasoning for Efficient Foundation Recommendation Models](../../recommendation-components/2610.30675-onelatent/README.md)：用探索/评价/归因三视角监督、三阶段latent-token对齐和活跃度课程训练，将在线生成缩为三层SID；异步缓存避开请求关键路径。正文量化A/B与全流量部署符合工业证据门槛；完整实验成本过高，不复现（审查 DONE）。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- 2026-08 · [TAGR](../2608.24034-tagr/README.md)：用稳定两级语义/协同 ID、多尺度用户兴趣和行为价值门控，在直播广告中生成兼顾相关性与商业价值的候选。
- 2026-08 · [From a Static Multi-Level Small Semantic Codebook to a Dynamic Single-Level Large Semantic Codebook for Generative Recommendation](../2608.21012-dynamic-codebook/README.md)：用曝光加权动态大码本替代多级小码本，并保留独立碰撞码以缩短 SID 解码。
- 2026-08 · [Once Generated, Ranked: End-to-End Generative Slate Recommendation with Unified Semantic-Collaborative IDs](../2608.17613-ogr/README.md)：以统一语义-协同 ID 生成整张 slate，再用列表反馈做保守策略对齐。
- 2026-08 · [PushDualGen: Enabling LLMs to Generate Semantic IDs with Interpretable Copy for Industrial Push Recommendation](../2608.07989-pushdualgen/README.md)：先生成可服务 SID，再按需生成可解释 copy，并在在线侧融合两种表示。
- 2026-07 · [PSG](../2607.26427-psg/README.md)：在 ordered pair 空间生成半长度序列，再无重复展开为 item slate。
- 2026-05 · [DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](../2605.17863-dadf/README.md)：冻结成熟 watch-time 模型，学习分布感知乘性残差且保持服务接口不变。
- 2026-04 · [SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](../2604.10471-sid-coord/README.md)：以层级 SID、目标感知 HID–SID 门控和兴趣对齐增强长尾泛化。
- 2026-03 · [SaFRO: Satisfaction-Aware Fusion via Dual-Relative Policy Optimization for Short-Video Search](../2603.19585-safro/README.md)：用满意度奖励和双重相对优势优化短视频搜索多任务融合。
- 2026-02 · [CAPTS: Channel-Aware, Preference-Aligned Trigger Selection for Multi-Channel Item-to-Item Retrieval](../2602.12564-capts/README.md)：以价值感知匹配和跨渠道自适应路由选择 I2I 召回 trigger。
- 2026-02 · [Jointly Optimizing Debiased CTR and Uplift for Coupons Marketing: A Unified Causal Framework](../2602.12972-unimvt/README.md)：联合学习去偏 CTR 与因果 uplift，并显式估计 treatment 和 counterfactual 响应。
- 2026-02 · [SMES: Towards Scalable Multi-Task Recommendation via Expert Sparsity](../2602.09386-smes/README.md)：用渐进式稀疏路由和去重执行，为不同任务动态分配专家容量。
- 2026-01 · [Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](../2601.20215-easq/README.md)：用独立 LoRA 与多任务路径把稀疏问卷满意度接入持续在线学习。
- 2026-01 · [S2GR: Stepwise Semantic-Guided Reasoning in Latent Space for Generative Recommendation](../2601.18664-s2gr/README.md)：把语义引导逐步写入潜空间推理，增强生成式推荐的中间决策。
- 2026-01 · [PROMISE: Process Reward Models Unlock Test-Time Scaling Laws in Generative Recommendations](../2601.04674-promise/README.md)：以过程奖励监督生成式推荐的中间推理，而非只依赖最终命中。
- 2026-01 · [Rethinking Multi-objective Ranking Ensemble in Recommender System: From Score Fusion to Rank Consistency](../2601.02955-harmonrank/README.md)：用关系感知注意力和一致性约束协调多阶段工业排序。

## Amap / Alibaba
- 2026-08 · [IntHQ: Task-Interactive Hierarchical Query on Dual-Stream Representations for Generative Recommendation](../2608.09634-inthq/README.md)：让多个业务任务在长短双流的不同层级执行交互查询，而非仅共享底层编码。
- 2026-07 · [Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](../2607.26073-guess-where-you-go/README.md)：把时空历史编码为 SID，并以课程训练和长期反馈优化下一 POI 生成。

## Huazhong Agricultural University (Kuaishou internship)
- 2026-07 · [RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](../2607.29241-recharness/README.md)：用 bandit 在有限预算下路由候选结构实验，并把验证反馈写回下一轮。
- 2026-07 · [From Understanding to Action: Feedback-Grounded Policy Discovery for Generative Recommendation](../2607.27789-feedback-policy/README.md)：从真实反馈发现生成策略，再用双空间关系蒸馏到轻量线上排序器。

## Rajax Network Technology / Taobao Shangou / Alibaba
- 2026-07 · [GALA: Generative Aligned Learning for Adaptive Multimodal Representation in the Taobao Shangou Recommender System](../2607.29213-gala/README.md)：通过三元组预训练、GRPO 行为对齐和 ID/多模态门控形成可部署表示。

## QuintoAndar
- 2026-07 · [LLM-Based Re-Ranking for Real Estate Search](../2607.14835-real-estate-rerank/README.md)：结合对话需求、房源属性、文本描述与候选集合统计执行 LLM 重排。

## University of Washington
- 2026-07 · [Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment](../2607.14418-adaptive-ad-load/README.md)：从随机现场实验学习收入—转化曲线，再按请求动态选择广告数量。

## NetEase Cloud Music
- [One Model, Two Query Worlds: Unifying Keyword and Natural-Language Query Understanding at NetEase Cloud Music](../../recommendation-components/2612.16518-music-onemodel/README.md)：按前五条扩展路径的去重检索并集、真实消费权重和字段护栏给奖励，组优势按有效轨迹求解，裁剪与 KL 只读扩展掩码。
- 2026-05 · [L2Rec: Towards Dual-View Understanding of LLMs for Personalized Recommendation](../2605.26717-l2rec/README.md)：用个性化双视图 LoRA-MoE 分别适配语义和行为，再自适应融合。
- 2026-02 · [Climber-Pilot: A Non-Myopic Generative Recommendation Model Towards Better Instruction-Following](../2602.13581-climber-pilot/README.md)：将多步消费前瞻蒸馏到单步召回，并在注意力内注入业务指令。

## University of Science and Technology of China / Alibaba
- 2026-05 · [From Item-Only to Query-Item: Query-Conditioned Generative Search with QGS in Quark](../2605.25514-qgs/README.md)：把 query-item 联合序列交给 Linear HSTU，并融合稀疏交叉特征做生成式搜索。

## Tubi
- 2026-05 · [TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery](../2605.23702-tubifm/README.md)：以统一 user story 和任务提示让同一模型完成 item、carousel 与 search 排序。

## TikTok
- 2026-09 · [X-Rec](../2609.29180-xrec/README.md)：以锚点预测定位兴趣区域，再用球面流匹配和仅末层重复的去噪交互生成多个召回触发向量。
- 2026-05 · [PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](../2605.21752-pearl-percentile/README.md)：通过多样本对比估计低方差行为 percentile，并扩展到多个直播目标。

## Huawei Technologies
- 2026-10 · [Neither Black nor White: Balancing Semantic and Collaborative Signals with Graph-Informed Semantic IDs (GrIS)](../2610.01533-gris/README.md)：将内容语义与协同图联合写入层级 Semantic ID；图为空时退化为内容量化。
- 2026-05 · [Effective Knowledge Transfer for Multi-Task Recommendation Models](../2605.05730-ektm/README.md)：按任务相似度把 CTR 知识迁移到多个 CVR 塔，并抑制难例负迁移。

## University of Electronic Science and Technology of China / Kuaishou
- 2026-04 · [Beyond Static Collision Handling: Adaptive Semantic ID Learning for Multimodal Recommendation at Industrial Scale](../2604.23522-adasid/README.md)：依据碰撞负载、语义相容性和训练阶段动态调节 SID 重叠约束。
- 2026-02 · [Stop Treating Collisions Equally: Qualification-Aware Semantic ID Learning for Recommendation at Industrial Scale](../2603.00632-quasid/README.md)：按业务资格信号设定碰撞 margin，提升冷启动 SID 可辨识度。

## Authors did not disclose affiliation / large-scale e-commerce platform
- 2026-04 · [UniRec: Bridging the Expressive Gap between Generative and Discriminative Recommendation via Chain-of-Attribute](../2604.12234-unirec-coa/README.md)：先生成属性链再生成容量受限 SID，并以 RFT/DPO 对齐业务目标。

## Taobao & Tmall Group / Alibaba
- 2026-03 · [UniScale: Synergistic Entire Space Data and Model Scaling for Search Ranking](../2603.24226-uniscale/README.md)：以 Entire-Space 数据和分层异构融合协同扩展搜索排序模型。
- 2026-03 · [AIGQ: An End-to-End Hybrid Generative Architecture for E-commerce Query Recommendation](../2603.19710-aigq/README.md)：组合 Direct/Reasoning query 生成、IL-GRPO 与混合在线服务。

## Alibaba International Digital Commerce
- 2026-03 · [GateSID: Adaptive Gating for Semantic-Collaborative Alignment in Cold-Start Recommendation](../2603.22916-gatesid/README.md)：用冷启动感知门控动态融合语义 SID 与协同行为信号。
- 2026-03 · [SORT: A Systematically Optimized Ranking Transformer for Industrial-scale Recommenders](../2603.03988-sort-ranking/README.md)：系统优化 token 化、注意力和 FFN，统一替代工业 DLRM 排序。

## Alibaba Group / Renmin University
- 2026-02 · [Generative Pseudo-Labeling for Pre-Ranking with LLMs](../2602.20995-gpl-prerank/README.md)：LLM 为未曝光候选生成伪标签，线上预排序器不增加 LLM 时延。

## Alibaba Group / Tsinghua University
- 2026-02 · [A Long-term Value Prediction Framework In Video Ranking](../2602.17058-ltv-video-ranking/README.md)：组合位置去偏、会话归因与作者周期任务建模长期价值。

## Forth AI / Shopee / Singapore University of Technology and Design
- 2026-02 · [RGAlign-Rec: Ranking-Guided Alignment for Latent Query Reasoning in Recommendation Systems](../2602.12968-rgalign-rec/README.md)：用真实排序模型偏好指导潜在 query 的 SFT 与 DPO 对齐。

## LinkedIn
- [PAIR: Preference-Aligned Intent Retrieval for Premium People Recommendation at LinkedIn](../../recommendation-components/2610.30941-pair/README.md)：通过曝光条件偏好对比目标、可学习位置历史注意力和归一化加性融合建模职业社交互补意图。本地仅实现可独立验证的向量/损失组件；原8GPU私有数据完整实验成本过高，不复现（审查 DONE）。
- 2026-08 · [From Prediction to Incrementality](../2608.10182-incrementality/README.md)：估计处理增量而非 treated outcome，并在不确定度约束下执行固定预算 targeting。
- 2026-07 · [TransX](../2607.28940-transx/README.md)：分离可缓存行为流与在线服务流，以 cross-attention 避免逐请求重算长历史。
- 2026-05 · [Policy-Grounded Dynamic Facet Suggestions](../2605.16479-policy-facet/README.md)：以离线 LLM taxonomy、在线关键词召回和策略约束排序生成动态职位搜索 facet。
- 2026-02 · [An Industrial-Scale Sequential Recommender for LinkedIn Feed Ranking](../2602.12354-linkedin-feed-sr/README.md)：用工业长序列推荐器重写 LinkedIn Feed 排序与服务链路。
- 2026-02 · [CADET: Context-Conditioned Ads CTR Prediction With a Decoder-Only Transformer](../2602.11410-cadet/README.md)：以候选后上下文条件化的 Decoder-only Transformer 统一广告 CTR。

## Tencent
- [The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search](../../recommendation-components/2612.40698-scalpel-edit/README.md)：垂直搜索需要扩大同一查询下高低等级文档的分差，还要限制通用查询的相对分数变化。冻结末端特征后，独立打分头的变化可以直接用线性方程求解。
- [From Relevance to Utility: Yuanbao Search for LLM Agents](../../recommendation-components/2612.29115-yuanbao-utility/README.md)：实现新稿文档与集合效用 Eq. (1)–(9) 的确定性运算，沿用调用者提供的合格证据状态。
- [RecFormer: Unified Feature Interaction and Sequence Modeling from Co-Scaling to Industrial Serving](../../recommendation-components/2612.26106-recformer-kd/README.md)：CPU 输入任务 mask、缓存概率、已经投影的两路 hidden 和 teacher 向量，按论文 loss 运算；不模拟 Transformer、query decoder 训练或 GPU 服务。
- [LARF: Learning-aligned Reasoning Framework for Search Relevance](../../recommendation-components/2611.32125-larf/README.md)：三阶段相关性学习：label-conditioned多agent CoT只构造SFT训练target；DGRPO结合五维ordinal奖励、query内排序一致性、外部规则一致性和terminal六digit margin；双head联合分类/生成目标后仅分类路径服务。
- [From Relevance to Utility: Rubric Alignment in Yuanbao Search](../../recommendation-components/2611.22503-yuanbao-rubric/README.md)：传统逐文档相关性不等于给下游推理提供有用证据。元宝先生成查询特定的加权正向标准和扣分标准，用蒸馏标签统一训练召回与四头排序，再用集合奖励训练选择器。低于组均值的轨迹并不接受负优势惩罚，而是按奖励差蒸馏组内最佳轨迹。 本地边界：没有运行 rubric 生成、DeepSeek judge、Qwen 编码器或真实搜索。诊断检查最佳轨迹有蒸馏梯度、失败轨迹没有模仿梯度、奖励不反传、padding 梯度为零；它们不是答案准确率。
- [WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search](../../recommendation-components/2611.00530-wesearch/README.md)：先检索粗粒度簇并合并其中的原子文档，再用OPQ查表粗排和特征FFN精排，避免固定SID的早期路径错误；固定簇与码本支持新文档滚动挂载。本地仅验证候选空间、量化距离恒等式与新旧快照隔离，不代表训练/生产质量复现。
- 2026-09 · [KuaFu](../2609.31045-kuafu/README.md)：独立压缩每条行为并以双轴投影缓存低维记忆，按时间拼接供任务解码；本地公开 MRQA 仅验证小规模机制，未复现论文收益。
- 2026-09 · [ANGLE](../2609.18296-angle/README.md)：以意图×摘要层次文本标识、三目标联合训练和动态约束 beam 实现一步广告检索。
- 2026-09 · [ChronicleRec](../2609.12375-chronicle-rec/README.md)：用近密远疏合并、因果时间锚点和多 horizon alignment 把终身历史压成可缓存用户 token。
- 2026-09 · [TGR: Advancing Industrial Recommendation from Generative-Paradigm Ranking toward Unified Generation and Reasoning](../2609.00986-tgr/README.md)：统一分层语义 ID 生成、列表排序和离线 reason token 注入，在一套框架中覆盖生成与推理。
- 2026-04 · [RankUp: Towards High-rank Representations for Large Scale Advertising Recommender Systems](../2604.17878-rankup/README.md)：随机置换多 embedding、全局 token 和任务解耦共同提升表征有效秩。
- 2026-02 · [RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](../2602.12593-rq-gmm/README.md)：以残差高斯混合量化替代硬聚类，用概率语义 ID 增强多模态 CTR。
- 2026-02 · [DiffuReason: Bridging Latent Reasoning and Generative Refinement for Sequential Recommendation](../2602.09744-diffureason/README.md)：将 Thinking Tokens、扩散去噪和 GRPO 组成端到端序列推荐。

## The Hong Kong Polytechnic University
- 2026-06 · [Atomic Intent Reasoning](../2606.10357-atomic-intent/README.md)：把跨域行为离线拆成可缓存的层级原子意图，再按目标商品检索并聚合意图链。

## Huazhong University of Science and Technology
- 2026-06 · [ToolRec](../2606.08466-toolrec/README.md)：联合工具相关性、置信度校准和调用代价，减少大模型助手的无效工具推荐。

## University of Warwick
- 2026-05 · [Causal Representation Learning for Generalisable Recommendation](../2605.27043-causal-representation/README.md)：残差化环境混杂因素，学习跨环境更稳定的因果偏好表示。

## Institute of Information Engineering, CAS / Kuaishou
- 2026-07 · [Reward Guided Decoding](../2607.25344-reward-guided-decoding/README.md)：以 KL 正则闭式策略在不重训生成器时注入业务 reward。
- 2026-02 · [SARM: LLM-Augmented Semantic Anchor for End-to-End Live-Streaming Ranking](../2602.09401-sarm/README.md)：离线 MLLM 生成语义 anchor，轻量非对称模块注入直播排序。

## Apple
- [Where Taste Meets Intent: Relevance-Gated Personalization for Apple Music Search](../../recommendation-components/2612.26242-apple-music-gated/README.md)：按近期历史均值与给定基础相关性信号实现 Eq. (1)–(3) 的四区门控、发现项及历史匹配饱和。
- 2026-07 · [Apple Music ELISE](../2607.10239-elise/README.md)：以多语言双塔、分位数校准和 dense/lexical 混合检索减少无结果查询。
- 2026-02 · [Unifying Ranking and Generation in Query Auto-Completion via Retrieval-Augmented Generation and Multi-Objective Alignment](../2602.01023-rag-qac/README.md)：以 RAG、SFT 和 DPO 同时优化补全相关性、安全与 groundedness。

## Shenzhen University
- 2026-08 · [DrEM](../2608.12778-drem/README.md)：用偏好保持筛选、翻转风险反演和一致性融合稳定噪声 pxtr 集成排序。

## Snap Inc.
- 2026-10 · [LLM-based User-Product Relevance Evaluation for DPA](../2610.14550-snap-dpa-relevance/README.md)：按语义ID与事件类型压缩意图，通过自动发现且人工业务对齐的准则蒸馏学生judge，再计算MicroRel/MacroRel。**成本过高，暂不复现；待验收，未注册可执行入口。**
- 2026-09 · [GRP v0.1](../2609.36688-grp/README.md)：以独立 Semantic ID block、生成/排序梯度隔离和带单边召回保护的 mGRPO，渐进式把统一生成模型接入召回与排序。
- 2026-08 · [CAMIE: Co-Engagement-Aware Multimodal Item Embeddings for Snap Dynamic Product Ads Retrieval](../2608.30255-camie/README.md)：用共同互动商品对训练对称多模态向量，使内容表征同时保留用户旅程中的行为相似性。
- 2026-08 · [SetMIR: Multi-Interest Retrieval as Set Prediction](../2608.30251-setmir/README.md)：把多兴趣召回改写为集合预测，以 presence gate 和 query-level NMS 动态减少重复 ANN 请求。
- 2026-07 · [SnapLGR](../2607.28895-snaplgr/README.md)：把共参与传播、分层 residual SID、token grounding 和 SID SFT 组成生成式召回流水线。
- 2026-07 · [EGR](../2607.23038-egr/README.md)：共享 LLM 联合编码 item 索引和 user query，并持续重叠训练 IRL/NIP。

## University of Science and Technology of China
- 2026-07 · [DIRECTOR](../2607.26418-director/README.md)：用 Sinkhorn transport 与全局匹配并行生成无重复动态索引 slate。

## Technical University of Denmark
- 2026-07 · [ZoRRO](../2607.10910-zorro/README.md)：零训练参数地融合时间衰减、内容相似和类别关系完成新闻个性化。

## Shanghai Jiao Tong University
- 2026-04 · [Modular Representation Compression: Adapting LLMs for Efficient and Effective Recommendations](../2604.18146-marc/README.md)：从中间层抽取任务相关表征，显式解耦推荐适配与低维压缩。

## Alibaba International Digital Commerce Group
- 2026-03 · [RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](../2603.28124-rclrec/README.md)：把转化相关行为逆序组成短课程，为稀疏转化增加中间监督。

## Tongji University
- 2026-03 · [TagLLM: A Fine-Grained Tag Generation Approach for Note Recommendation](../2603.21481-tagllm/README.md)：用用户兴趣手册约束细粒度多模态标签，并把生成能力蒸馏到小模型。

## Bilibili
- 2026-03 · [Constraint-Aware Generative Re-ranking for Multi-Objective Optimization in Advertising Feeds](../2603.04227-cgr/README.md)：在自回归重排中直接执行约束感知奖励剪枝。
- 2026-02 · [Compress, Cross and Scale: Multi-Level Compression Cross Networks for Efficient Scaling in Recommender Systems](../2602.12041-mlcc/README.md)：分层压缩并交叉低维特征，在受控计算量下扩大推荐网络容量。

## Harbin Institute of Technology
- [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance](../../recommendation-components/2612.03806-real-labeling/README.md)：真实REAL含KB/独立Query-Item分析、低置信度替代标签复核、人工错误驱动rubric演化；本地仅Eq6行业混淆格与Algorithm1外部validated-subset簿记。生产11天teacher新标签/蒸馏student干预收入+1.11%、top8badcase下降3pp，扩量与质量不能隔离归因。
- 2026-03 · [Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](../2603.00980-hpgr/README.md)：以 session 层级预训练和偏好引导稀疏注意力建模长行为序列。

## Beihang University
- 2026-10 · [AgentWebRec](../2610.01705-agent-web-rec/README.md)：融合平台语义、用户私有时序记忆和低置信协作模式，同时保持私有记录不出域。
- 2026-09 · [UNIQUE](../2609.23718-unique/README.md)：以反馈感知单层 code 和前缀目标注意力联合训练召回与排序；公开切片未复现论文收益。
- 2026-02 · [Awakening Dormant Users: Generative Recommendation with Counterfactual Functional Role Reasoning](../2602.13134-rolegen/README.md)：通过功能角色和反事实转化路径寻找能激活休眠用户的桥接物品。

## ByteDance AML
- 2026-02 · [Compute Only Once: UG-Separation for Efficient Large Recommendation Models](../2602.10455-ug-sep/README.md)：拆分用户侧与通用计算，使大规模推荐模型复用只需计算一次的表示。

## Beijing University of Posts and Telecommunications
- 2026-02 · [PIT: A Dynamic Personalized Item Tokenizer for End-to-End Generative Recommendation](../2602.08530-pit/README.md)：按用户动态组合 item token，使生成式推荐的语义 ID 同时表达个体偏好。

## North Carolina State University
- 2026-01 · [Zenith: Scaling up Ranking Models for Billion-scale Livestreaming Recommendation](../2601.21285-zenith/README.md)：以 Prime Token Fusion 和 Boost 扩展直播排序模型的深度与宽度。

## Institute of Software, Chinese Academy of Sciences
- 2026-01 · [Unleashing the Potential of Sparse Attention on Long-term Behaviors for CTR Prediction](../2601.17836-sparsectr/README.md)：组合全局、转移和局部稀疏注意力，建模千级长期行为序列。

## Dream11
- 2026-01 · [Hierarchical Contextual Uplift Bandits for Catalog Personalization](../2601.14333-hcub/README.md)：用层级上下文 uplift bandit 在目录个性化中学习增量收益。

## Allegro.com
- 2026-09 · [Beyond Co-purchase Relation: Evolution of Complementary Recommendations at Allegro](../2609.05063-allecompanion/README.md)：用 ComCat 互补类别图、类别约束双塔和 Category Adapter 过滤共购噪声。

## Google Research
- [Online Advertising with Spatial Interactions](../../recommendation-components/2602.12481-spatial-ads/README.md)：实现分组伪圆盘真实LP松弛、x/3独立采样和原式二次稀释，核验组互斥及中心不被覆盖。不包含全广告匹配约化、支付或PTAS，不冒称18近似端到端复现；理论论文没有完整训练实验，不伪造高成本理由。
- [Statistical Learning from Attribution Sets](../../recommendation-components/2602.06276-attribution-sets/README.md)：逐式实现归因集合风险估计、位置先验平方加权与固定分母ERM；有限样本常数函数校验发现v1印刷式不一致并保留反例，未宣称无偏性或推荐效果已验证。完整约7800次训练网格成本过高，不复现（审查DONE）。

## ByteDance
- [OneTrans-GSR: A Generative Slate Ranking Paradigm Unifying Reranking and Mix-Ranking with One Autoregressive Transformer](../../recommendation-components/2611.04720-onetrans-gsr/README.md)：统一自回归policy生成商品/视频/直播/广告的整页序列；离线RM集成、正值几何多目标奖励与SeparateStandardization指导后训练，在线保留硬mask和软业务偏置。本地仅核局部约束/去重和奖励公式，既不声称局部规则保证全局可行，也不把RM代理分数当真实GMV。

## USTC
- [KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation](../../recommendation-components/2611.16795-kuairec-v2-protocol/README.md)：明确按用户逐日leave-one-out为validation，FullMonth按每日验证实例数加权，并用每请求一份召回列表评价所有行为子集。本地只有有限协议接口，无官方数据、模型或多样性benchmark结果。

## Alibaba Group
- [TopoSID: Topological Pairwise Alignment for Semantic ID in Generative Recommendation](../../recommendation-components/2612.20909-toposid/README.md)：对训练交互/属性图的多重 walk 端点先差后扩得到纯阶相似，拼接所选码本向量并执行 margin 回归。
- [BAD: Backtracking Autoregressive Decoding in Generative Recommendation](../../recommendation-components/2612.07775-bad-backtrack/README.md)：输入合法子节点上归一化的 p 与严格正 q；检查平稳方程、质量守恒及反例排序。没有学习回退头、构造语义 ID 或运行 beam search。
- [DNA: Unlocking Depth Scaling in CTR Models](../../recommendation-components/2611.25659-dna/README.md)：DNA把请求U与历史S组成候选无关的双流：每层请求和候选F分别读取同一组历史K/V，随后历史token再反向读取刚更新的U。这样下一层看到的是受当前请求塑形的历史，而不是每层重投影同一S0。请求与历史状态可在同一请求的所有候选间共享。 实际执行小型可微attention、组特异投影、token特异SwiGLU、composite请求投影及D-1次update；比较同缓存逐候选/批量结果，检查padding不影响分数、请求确实改变S、history/request梯度与backward有限性。score返回logits而不是点击概率，Eq13的sigmoid用BCEWithLogits稳定合并；本地QKNorm为逐head L2归一化乘可学习缩放。维度和层数缩小，输入是显式生成token，不含HHFT tokenizer、私有CTR训练、512维生产模型、线上服务或吞吐测量。fixture BCE只表示数值链路，不表示CTR能力。
- [COTTI: Contrastive Training and Time-Aware Inference for Robust Industrial Recommendation under Promotional Drift](../../recommendation-components/2611.22597-cotti/README.md)：COTTI把训练时历史偏好连续性和上线时促销概率修正分开。CPC比较同一用户常态/促销双视图并用可微门控调节一致性；RW按相对历史距离重加权但截断其梯度；ABA在冻结预测器的logit上添加事件强度与预测头方差决定的有界修正。 本地边界：本地只运行CPC/RW/ABA张量；没有历史构造、缺失常态视图回退或服务融合策略。保留paid-item新类目召回下降的作者负结果，不能拿整体AUC覆盖探索代价。

## Taobao
- [MARS Technical Report](../../recommendation-components/2611.24006-mars-fapo/README.md)：MARS让近线0.6B策略为用户产生跨召回、粗排、精排和重排的七维配置，经校验后缓存，在线始终不等待LLM。SFT建立合法格式，FAPO把偏好比较集中到实际不同的动作值token，最后GRPO在沙箱回放和冻结奖励模型上继续优化。正文版权行为Taobao，贡献者按名字母排序，不虚构个人一作机构。 本地边界：本地只实现posterior启发式权重、弱证据翻转规则与FAPO张量损失；没有0.6B生成、字段tokenizer、SFT/GRPO、Sandbox、奖励模型、iGraph缓存或实时推荐。结构token仍有生成梯度，rejected非动作token没有偏好梯度。

## Meta Platforms
- [MLE Agents: Autonomous ML Engineering in Large-scale Recommendation Systems](../../recommendation-components/2611.23910-mle-agents/README.md)：Meta把提假设、改代码、训练和读指标组成有人监督的模型研发循环。2.0每轮名义上并行七个候选和一个方差探针，使用与线上影响校准过的加权NE，而不是只追逐点击AUPRC。失败块名单、结构化输出和只回传近期未采纳赢家控制上下文陈旧；最终模型仍由工程师审核并独立做线上实验。 本地边界：本地只执行目标与完成/准入接口。没有运行Claude研究调用、候选代码生成、私有数据分布式训练或线上A/B，也没有新增可执行Evolve搜索策略。合成输入不代表Meta模型指标。

## 固定v1未列一作机构（不由其他作者邮箱推断）
- [X-split Argus: Learning Reusable History Tokens for Efficient CTR Prediction](../../recommendation-components/2611.24283-xsplit-argus/README.md)：将候选无关的旧历史压成因果编码器末K个状态，在线只编码最近M个事件；候选token再对两段记忆做cross-attention。离线缓存是服务时的执行安排，不是训练时detach压缩器。点击监督头与原始logit的L1蒸馏头共享历史表示，但上线只使用监督头。 本地边界：输入是显式小型事件/候选特征；未训练teacher或复现词表、每日缓存、RTB数据和生产服务。负控改目标/未来反馈保持预测不变；KD反传到compressor，但不能据此推断NE或ACV收益。

## Ant International
- [Antom 3-in-1 Transformer: A Payment Foundation Model](../../recommendation-components/2611.25403-antom-3-in-1/README.md)：Antom把用户/卡/设备历史、当前交易字段和滚动用户图分开编码，再用任务query、共享注意力与稀疏专家做多任务融合。序列先做prefix-future对比，图先做视图对比及关系计数重建；下游图encoder冻结，图表示离线生成并按交易时间查询，其余主要模块在线打分。 只收录经核对的生产证据、方法边界、原图和成本；没有本地模型、训练/推理代码、metrics、GPU回执或Evolve operator。公开IBM/图benchmark的存在不补全缺失配置和私有训练链路；不以小型拼接/MLP冒充7B支付基础模型。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Meta, Inc.
- [Cost-Aware Agentic Feature Optimization System for Fleet-Scale Ranking Models](../../recommendation-components/2611.26531-fleet-feature-optimization/README.md)：Meta把特征创建、FI估计、跨任务Pareto分层、多来源混合和有约束搜索连成fleet级流程。LLM提出假设，确定性工具验证；每个模型同时面对自身serving限制和跨模型共享的上游pipeline预算。另一个模型已经使用某特征时，新增使用不一定新增pipeline成本。 仅实现Pareto层、显式quota混合、集合依赖pipeline差值、删除/同类别补回原语和已完成validation trial准入。FI、成本oracle、删除顺序、训练与资源测量都为外部输入。不运行LLM feature proposer、FI估计、异步研究搜索或生产发布；这是CPU机制合同，不是完整Agent优化系统。

## Autodesk
- [From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation](../../recommendation-components/2611.26096-lser-serving/README.md)：LSER在双塔召回的用户侧融合会话、较长期历史、请求特征与可选LLM语义向量。较重encoder异步nearline计算，在线请求只读取已完成向量并融合/ANN检索。LLM路径并不替代BERT4Rec式encoder，而提供同一时间窗口的补充语义视角。 只实现显式事件的point-in-time切分与已完成缓存向量选择。调用方必须先将events/records隔离为同一user并完成资格过滤与catalog映射；本接口没有user_id权限隔离，不是完整生产防泄漏系统。缺必需向量时显式要求外部cold-start；LLM缺失或关闭时需外部兼容baseline fusion，不能自动改变治疗模型的输入维度。按最大as_of选择和丢弃不完整LLM pair是本地handoff保护约定，不是论文规定的TTL或具体fallback算法。没有BGE/Qwen encoder、16层decoder、InfoNCE训练、私有label receipt、真实embedding store、ANN或模型冷启动。绝不生成假向量，encoder_calls始终为0；这是L0接口而非召回能力。

## JD.com / Tsinghua University
- [CutAgent: Creative-Gene-Driven Planning and Experience-Guided Self-Refinement for High-CTR E-commerce Advertising Video Creation](../../recommendation-components/2611.22418-cutagent/README.md)：CutAgent把多模态商品理解与可靠视频制作拆为GeneAgent和VideoAgent，以结构化creative gene连接。Gene规定narrative units和配音／音乐／脚本规则；前者经高CTR SFT和CTR-level GRPO学习规划，后者展开分镜并检索商品素材、做TTS/BGM和渲染，再只修复带时间证据的缺陷。 本地边界：本篇review-only，完整实验成本过高，不复现（审查DONE）。70K商品每件90–120clips、多模态teacher、8B训练／检索、TTS与渲染、397Bjudge及真实流量均未运行；不下载资源，不编造creative-gene规划器、素材检索或本地CTR。固定v1没有核实本篇作者仓库，FireRed等第三方baseline代码不算CutAgent开源。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Meta Platforms, Inc.
- [TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design](../../recommendation-components/2511.21095-tesr/README.md)：保留生产双塔，按action的author-ID EIM与候选到共享历史的HSTU-derived交互互补；历史请求级复用，fusedkernel与Inductor降低中间流量/重复工作。Basic真实生产A/B提升已核，Advanced结果仅属于混合launchpackage；本地仅文献审查。 **私有资产缺失，不复现（审查 DONE）；成本未知，无可执行入口。**

## China Mobile
- [CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking](../../recommendation-components/2611.40710-cc-rankmixer/README.md)：每个view的FFN权重分解为中心乘相对offset，训练时共享中心以耦合view更新，服务前精确折叠为独立FFN；本地实现GELU前向、有限SGD恒等式与Adagrad后折叠。

## 51job, Inc., Shanghai, China
- [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](../../recommendation-components/2612.04106-job-person-multitask/README.md)：共享4B加LoRA、三独立任务样本、六教师标签融合后SFT/GSPO课程；仅review-only，保留globalAB不显著与posthoc限制。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Tencent Inc.
- [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](../../recommendation-components/2612.00834-moira/README.md)：MoMixer以场景gate、逐token投影、固定无放回元素采样和每层prefix保留场景信号；Moira联合训练full/lite共享embedding并按过去广告位R/Q路由请求。

## Taobao & Tmall Group of Alibaba
- [RADA: Residual-Aware Dual Adaptation for Online Traffic Allocation in E-Commerce](../../recommendation-components/2612.01571-rada/README.md)：外部pCTCVR与机会成本上的折扣guardrail/影子调分、postbatch逐坐标AMSGrad和raw履约欠账/time-to-go校正；不是完整流量系统。

## Shopee Pte. Ltd.
- [Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation](../../recommendation-components/2612.04447-shopee-odt/README.md)：为工业重排保留显式逐项分数、在线业务控制与可行性掩码。深层 ODT 只查询共享历史 K/V，选中项的 K/V 才进入下一轮。

## JD.COM
- [GRAM-RR: Generative Rationale Alignment for Multi-Intent Retrieval and Ranking in E-commerce Search](../../recommendation-components/2612.12974-gram-rr/README.md)：固定 v1 按请求排除全部点击的负例并集，逐保留商品计算对比对齐和无温度 RPA；作者生产 A/B 单列。

## AMAP, Alibaba Group
- [CEMA: Cross-Entity Multimodal Alignment for Local-Life Note Retrieval at AMAP](../../recommendation-components/2612.18101-cema/README.md)：按正例的同类型与 POI 排除规则选出四负例，然后按事件权重、独立分母和组数计算对比目标。

## Google
- [Fast, Cheap, and Faithful: A Regional Sandbox for Autonomous RecSys Research](../../recommendation-components/2612.30146-regional-sandbox/README.md)：保留一个相对封闭地区的所有观看记录，可以在缩小数据规模时保住同一视频的共同观众。论文保留生产架构与特征，线上消费流式数据，离线复用预处理快照。
- [Debate, Distill, Deploy: LLM-Generated Product Titles in Web-Scale E-Commerce Advertising](../../recommendation-components/2612.19625-aira-retail-ads/README.md)：实现外部胜率三轮停滞熔断与 Table 5 三种公开标题计分，保留库存随机实验条件及最终部署规则的披露限制。
- [Approximate Reverse Indexing for Ephemeral Content Retrieval](../../recommendation-components/2612.00284-ari-reverse/README.md)：CPU 只输入小型固定嵌入、列表和显式结束/已看身份；精确 cosine 代替 ScaNN。实际测试核对扇出、去重、乘积、过滤、VCD/CCD；不模拟 TTL 服务或用户流量。

## Walmart Global Tech
- [CaVE: Comparable-Value Mixture-of-Experts for Ranking Heterogeneous Conversions](../../recommendation-components/2612.25649-cave-value/README.md)：实现标签 log1p 压缩、候选条件专家软混合和 CaVE-M/CaVE-V 两种推理计分的合同。

## SK Telecom
- [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](../../recommendation-components/2612.04785-cure-coupled/README.md)：本地仅对调用者提供的单一用户两组数值奖励做校准/优势计算。没有构造伪用户、训练跨域推荐器或对线上效果作归因。

## VK
- [Deep Cross-Division Network for Product-and-Ratio Feature Interactions in Industrial Ranking](../../recommendation-components/2611.27514-dcdn-cross/README.md)：NumPy 双支路按给定权重执行 Eq. 3，负控覆盖正负分母、零、近零、分母掩码与残差。没有训练 ranker、上线或 fused Triton 性能验证。

## University of Delaware; Microsoft
- [Consensus-Anchored Expansion for Noise-Resilient Re-ranking](../../recommendation-components/2612.27849-agre-rank/README.md)：论文先用稀疏与稠密检索结果的一致性选出锚点，再按加权质心扩展查询，最后用原查询方向的几何门控过滤候选。

## Etsy
- [Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling](../../recommendation-components/2612.35836-etsy-mint/README.md)：§2–3 用近三个月是否与该类目交互区分活跃与新购物任务。点击、收藏、搜索、加购和购买各自建塔，使用候选类目、历史类目和时间间隔桶多头加权。训练只打开匹配的点击损失，收藏、加购、购买始终学习。推理时融合各任务分数。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
