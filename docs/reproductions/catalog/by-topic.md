# 按主题

采用“研究方向 → 方法簇 → 论文”的两级结构。同一篇论文可以出现在多个方法簇下；
每次出现都独占一行，并说明它与该方法簇相关的主要机制。

## 展示层生成与个性化

### 标题与展示内容优化
- [Debate, Distill, Deploy: LLM-Generated Product Titles in Web-Scale E-Commerce Advertising](../../recommendation-components/2612.19625-aira-retail-ads/README.md)：实现外部胜率三轮停滞熔断与 Table 5 三种公开标题计分，保留库存随机实验条件及最终部署规则的披露限制。
- [GESE](../2609.15094-gese/README.md)：集合级生成探索后按请求上下文选择标题。

### 个性化创意生成
- [The Company You Keep: Modeling Product Context for Search Advertising Image Generation](../../recommendation-components/2612.44931-product-context/README.md)：同一件商品有哪些值得突出的卖点，取决于旁边出现的商品。作者将历史同屏商品汇总到目标商品层面，用共享的竞争信息生成广告图并比较多张候选。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation](../../recommendation-components/2612.44930-codia/README.md)：标题和主图分别优化时容易重复卖点，甚至传达矛盾信息。CoDiA 先规划标题和视觉内容，再按图文组合的预期点击表现调整两个生成模块。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [Hook First, Play Real: Balancing Personalization and Gameplay Fidelity in Game Video Advertising](../../recommendation-components/2612.23903-gamehook-reward/README.md)：只接受两个概率及外部布尔有效性，计算奖励和组优势。没有生成广告、训练 URM 或把固定验收当作可运行 Agent。
- [MAPS: A Multi-Agent Personalized Script-Driven Video Advertising System Enhanced by Reinforcement Learning](../../recommendation-components/2610.25748-maps-creative/README.md)：以画像、脚本、导演和反思四Agent将广告创意从静态检索转为个性化生成，脚本SFT后用结构、偏好和商品事实的混合奖励优化，再按线上反馈路由最小修改。正文有快手场景量化A/B；仅收录方法与成本，不把奖励加权器包装为完整视频广告系统。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## 排序与长序列建模
- [HELIX](../2609.37183-helix/README.md)：交错扩展序列建模与候选特征交互，并以单向信息流保持用户序列状态可跨候选复用。

### 多任务目标隔离
- [Light Heads](../2609.25433-light-heads/README.md)：给共享排序塔动态挂浅层新目标头，stop-gradient 防止其损伤原任务并支持窗口级重置。

### 预训练与参数高效迁移
- [Progressive Learning from Content to Relevance to Personalization for CTR Prediction](../../recommendation-components/2610.29138-finesid/README.md)：把多尺度视觉和字段化文本离散token送入有序融合/HiFormer，先用教师软相关性训练整个共享预测器，再保留完整状态迁移到个性化CTR微调。正文有淘宝七天量化线上A/B；64H20与私有大数据成本过高，仅收录方法和证据，不提供伪替代运行。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [LazFormer](../2609.14978-lazformer/README.md)：可迁移生成式预训练与轻量排序残差适配。

### 用户状态与偏好修复
- [Not All Is Lost: Repairing Lossy User Preference States of Personalization Encoders](../2610.01270-repair-state/README.md)：从冻结 encoder 的历史 cache 选择纠正证据，以 residual update 修复有损 preference state。

## 大模型能力与推荐融合

### LLM / Foundation model + Recommendation
- [AgentWebRec](../2610.01705-agent-web-rec/README.md)：仅在目标用户证据不足时融合邻居 Agent 的紧凑偏好模式，不传输私有历史。
- [RPTune](../2610.00964-rptune/README.md)：以学习式查询—商品相关性和目录调整项执行裁剪与提示词位置编排。
- [PromptShift](../2609.34229-promptshift/README.md)：比较身份提示与无身份参考列表的偏移，并按用户主流度混合相关分和逆群体流行度进行缓解。
- [Google Music LLM Rationales](../2609.23877-music-rationales/README.md)：离线生成陌生艺人及基于已听艺人的解释，经实体和共享标签校验后缓存供在线使用。
- [ConnectionMind](../2608.10187-connectionmind/README.md)：让 LLM policy 在 typed 社交图上逐步扩展证据路径，并以 SFT、GRPO 和 GNN 蒸馏兼顾推理质量与流量成本。
- [DREAM](../2608.09408-dream/README.md)：以 LLM Meta Engine 将三层用户意图编译为安全的推荐策略覆盖，并通过 Reward Dual Loop 持续沉淀有效结论。
- [Netflix GenRec](../2608.10257-genrec-netflix/README.md)：把用户历史、内容和请求上下文文本化，以 LoRA 后训练 causal LLM，再由 catalog-aware head 输出全目录分数。
- [Open Web UFM](../2607.28019-open-web-ufm/README.md)：在开放网页行为上联合双裁剪对比学习与 next-item 目标预训练共享 user encoder，再迁移到广告 CTR 和访问率任务。
- [RecoReward](../2607.25901-reco-reward/README.md)：用行为推荐器产生 RAS reward 来优化多模态内容描述，但 serving 不读取用户行为。
- [Melo](../2607.23718-melo/README.md)：将 LLM 音乐 Agent 与实体 grounding、检索校验和反思重试组合为生产 playlist 流程。
- [EGR](../2607.23038-egr/README.md)：以同一 LLM 表征 item 索引与用户查询，并联合 item representation learning 和 next-item prediction。
- [RECAP](../2607.15730-recap/README.md)：用 causal Transformer 更新固定容量语义画像，再通过双塔反馈评价器与 GRPO 让画像直接服务未来推荐。
- [RecGPT-V3](../2607.15591-recgpt-v3/README.md)：让 LLM 读取可演化用户记忆并联合生成文本/SID，再以 latent token 重建蒸馏与排序反馈降低显式推理成本。
- [Prompt Generation](../2607.11326-prompt-generation/README.md)：把异构推荐特征转成 Qwen 生成提示，并通过 token 压缩与配置化合并完成召回。
- [Apple Music ELISE](../2607.10239-elise/README.md)：将多语言语义向量召回与 token index 通过分位数匹配融合。
- [NEXT](../2607.24789-next-vlm/README.md)：训练面向推荐的 8B VLM 生成 next-intent query，并把高置信 directed edges 离线物化为 NKG。
- [TokenMinds](../2606.25147-tokenminds/README.md)：把观看、搜索与场景信号编码为稠密用户向量和 SID 用户 token，以双输出和 multi-context decoding 支持下游排序与跨场景复用。
- [Atomic Intent Reasoning](../2606.10357-atomic-intent/README.md)：用大模型离线拆分层级原子意图，在线只检索和聚合缓存意图链。
- [ToolRec](../2606.08466-toolrec/README.md)：为大模型助手显式校准工具相关性与调用成本，抑制无效工具触发。
- [Pinterest Complementary LLM Predictor](../2605.27856-pinterest-ads-llm/README.md)：对广告主列表进行 SFT/GRPO，让 LLM 补充传统召回和排序特征。
- [L2Rec: Towards Dual-View Understanding of LLMs for Personalized Recommendation](../2605.26717-l2rec/README.md)：用个性化双视图 LoRA-MoE 分别适配语义和行为，再自适应融合。
- [MuChator](../2605.27103-muchator/README.md)：从多轮会话发现潜在推荐意图，并融合显式与隐式反馈更新候选。
- [AKT-Rec](../2605.23310-akt-rec/README.md)：用真实 LLM 对齐物品共现和用户兴趣，再以 Semantic ID 支持面向长尾的非对称知识迁移。
- [HARNESS-LM](../2605.23572-harness-lm/README.md)：通过强 teacher、L2 embedding alignment 与冻结文档索引精修构造非对称轻量检索器。
- [TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery](../2605.23702-tubifm/README.md)：以统一 user story 和任务提示让同一模型完成 item、carousel 与 search 排序。
- [LLM Retrieval](../2605.21969-llm-ad-retrieval/README.md)：用 domain SFT 生成层级广告属性，构建语义图并约束召回稳定性。
- [FLUID](../2605.21832-fluid/README.md)：用多模态大模型编码直播切片，经 RQ-KMeans 与 prefix n-gram 形成 LUCID，最终移除候选 item ID。
- [MM-LLM](../2605.09338-mm-llm/README.md)：把多模态内容转为 LLM caption/token 特征，再注入推荐排序模型。
- [UniVA](../2605.05803-univa/README.md)：以 Commercial SID 和 generation-as-ranking 统一广告生成，再用价值对齐 RL 优化收益。
- [RecGPT-Mobile](../2605.04726-recgpt-mobile/README.md)：用端侧 LoRA+INT8 LLM 将近期行为生成为下一意图 query，并依据意图漂移按需触发推理。
- [Modular Representation Compression: Adapting LLMs for Efficient and Effective Recommendations](../2604.18146-marc/README.md)：从中间层抽取任务相关表征，显式解耦推荐适配与低维压缩。
- [LWGR](../2605.18771-lwgr/README.md)：把个性化 soft instruction 注入 LLM 世界知识，并用拉格朗日约束完成分数融合。
- [SOLARIS](../2604.12110-solaris/README.md)：预测未来请求并异步缓存 foundation-model latent，把大模型计算移出线上请求路径。
- [Cross-domain KD](../2603.28994-cross-domain-kd/README.md)：把源域大模型知识蒸馏到目标推荐域，实现零样本跨域迁移。
- [IDProxy](../2603.01590-idproxy/README.md)：把多模态 LLM 内容表征对齐到协同 item-ID 空间，再通过多层 proxy 和 gate 注入工业排序。
- [SIGMA](../2602.22913-sigma/README.md)：用 LLM 做多视角 grounding，并以混合 SID/ID token 训练七任务生成模型。
- [Generative Pseudo-Labeling for Pre-Ranking with LLMs](../2602.20995-gpl-prerank/README.md)：LLM 为未曝光候选生成伪标签，线上预排序器不增加 LLM 时延。
- [RGAlign-Rec: Ranking-Guided Alignment for Latent Query Reasoning in Recommendation Systems](../2602.12968-rgalign-rec/README.md)：用真实排序模型偏好指导潜在 query 的 SFT 与 DPO 对齐。
- [S-GRec](../2602.10606-s-grec/README.md)：用 LLM 个性化语义 judge 产生偏好监督，再以 A2PO 蒸馏到轻量生成器。
- [Self-Evolving RecSys](../2602.10226-self-evolving-rec/README.md)：本地指令 LLM 读取实验 journal，逐轮选择未尝试的优化器、门控与 reward 配置，再以 validation 反馈晋级。
- [Unifying Ranking and Generation in Query Auto-Completion via Retrieval-Augmented Generation and Multi-Objective Alignment](../2602.01023-rag-qac/README.md)：以 RAG、SFT 和 DPO 同时优化补全相关性、安全与 groundedness。
- [LLaTTE](../2601.20083-llatte/README.md)：用 BERT 语义特征、MLA 上游压缩、候选感知在线 attention 和 DHEN 门控连接多阶段序列。
- [RecGPT-V2](../2512.14503-recgpt-v2/README.md)：以层级 multi-agent、meta-prompt 和约束偏好 RL 生成淘宝用户意图标签与解释。
- [CRSD](../2510.11056-crsd/README.md)：用领域 LLM 产生标签与 reasoning 视图，通过同一学生的双视图对比自蒸馏把推理能力压入低延迟排序模型。
- [PLUM](../2510.07784-plum/README.md)：对 LLM 进行推荐语料 CPT 与 SFT，再以 Semantic ID 生成物品序列。
- [PinFM](../2507.12704-pinfm/README.md)：构建推荐 foundation model，并通过预训练—微调适配多个流量场景。
- [FilterLLM](../2502.16924-filterllm/README.md)：让 LLM 从新品文本直接预测用户词表分布，避免逐候选判断。
- [SERAL](../2502.13539-seral/README.md)：用 LLM 认知画像表示用户兴趣，再通过 IPO 与 nearline 链路优化惊喜度推荐。
- [LUM](../2502.08309-lum/README.md)：通过 next-condition-item 与 group query 学习用户知识，再把生成表征注入判别模型。
- [MIM](../2502.00321-mim/README.md)：多模态内容预训练和内容兴趣感知 SFT 把协同偏好对齐到内容空间。
- [MSD](../2412.06860-msd/README.md)：把 teacher 知识自回归蒸馏到 student，并用 LoRA 对齐 CTR 目标。
- [PRECISE](../2412.06308-precise/README.md)：联合 LLM 语义 token 与协同 ID，通过 top-k MoE 和两阶段训练建模用户序列。
- [LEADRE](../2411.13789-leadre/README.md)：以意图感知 Semantic ID 表示广告，并用 DPO 对齐展示与转化偏好。
- [LEARN](../2405.03988-learn/README.md)：冻结 LLM 生成内容增强表征，并用协同域适配改善冷启动。
- [BAHE](../2403.19347-bahe/README.md)：缓存原子行为的浅层语言编码，只在线执行高层行为聚合。
- [LSVCR](../2403.13574-lsvcr/README.md)：用 LoRA 学习 LLM 偏好，再通过 SSC/VCC 双序列目标对齐评论与行为。
- [NoteLLM](../2403.01744-notellm/README.md)：把内容压缩到特殊 token，以 GCL 注入协同信号，并用 CSFT 保持生成能力。
- [BEQUE](../2311.03758-beque/README.md)：生成 query rewrite，并用离线反馈、自采样和 PRO 优化改写质量。
- [KAR](../2306.10933-kar/README.md)：让 LLM 生成用户偏好和物品事实知识，再由 hybrid-expert adapter 融合进推荐器。
- [M6-Rec](../2205.08084-m6rec/README.md)：把多种推荐任务统一成自然语言形式，并以 option-adapter 轻量适配预训练模型。

### 研究Agent与自动实验
- [Weight Coding: Evolving Web-Scale Recommenders through Direct Weight Edits with LLM Agents](../../recommendation-components/2611.29613-weight-coding/README.md)：Weight Coding把已训练权重本身变成可执行编辑对象，固定架构、特征和服务逻辑。LLM Agent先扫描单模块编辑，按独立filter日期排除方向翻转，再直接改值、搜索或重新搜索组合后的参数。编辑原语包括缩放、重置、移除分支、压缩、快照插值、概念方向平移；编辑支持大小不等于独立自由度。原论文的GPU缓存引擎只重算被影响模块及下游，搜索阶段不反传目标模型。 本地CPU参考只实现Table1的缩放、显式reference重置、投影置零、插值、方向平移，以及§3.4反向配对Gaussian ES、centered rank、Adam上升和validation选步。没有compression、LLM假设生成、缓存生产引擎、TorchScript编辑、真实检索模型或线上A/B。原文未公布Adam细节和ties规则，本地显式采用(.9,.999)、epsilon=1e-8和平均并列rank；不能声称恢复私有实现。每seed20步×16对，synthetic quadratic仅查机制；不接Evolve晋级。

### 查询理解与结构化生成
- [OneQuery: Unified Sequence-to-Structure Generation for Multilingual E-commerce Query Understanding](../../recommendation-components/2611.33653-onequery/README.md)：OneQuery把语言识别、纠错、英语翻译和查询标注作为同一次schema引导JSON生成，而不是四个独立模型逐级传错。Stage1混合四类单任务SFT；Stage2从部分标注中保留真值、用Stage1补齐缺字段，清洗后混合3.6M伪标注与310K人工样本；Stage3用任务特定reward做GRPO。生产端14B离线缓存头部查询，蒸馏0.3B学生实时处理尾部。 本地只执行Eq5–13的reward、优势和clipping算术。QT输入为显式tuple列表，不发明私有标注串的parser；无效schema直接拒绝，不猜造格式reward。空串对空串编辑相似度取1、sigma采用总体标准差、delta=1e-8是显式边界约定。没有语言模型、schema约束解码、部分标注补齐、SFT、GRPO参数训练、蒸馏或服务；gold只作为reward计算输入，不存在读取gold的Agent。

## 生成、排序与冷启动
- [UNIQUE](../2609.23718-unique/README.md)：以反馈双塔更新平面码本，让 code 提名与目标相关排序共享早融合用户前缀。
- [ANGLE](../2609.18296-angle/README.md)：以层次文本标识、三目标联合训练和请求侧动态约束实现一步广告检索。

### 搜索、召回与长期价值
- [Where Taste Meets Intent: Relevance-Gated Personalization for Apple Music Search](../../recommendation-components/2612.26242-apple-music-gated/README.md)：按近期历史均值与给定基础相关性信号实现 Eq. (1)–(3) 的四区门控、发现项及历史匹配饱和。
- [MuSeR](../2609.23677-muser/README.md)：对近期、中期、远期行为分层池化，以多兴趣 query 提取偏好并结合候选相关路由进行全库检索。
- [MIMA](../2609.12842-mima/README.md)：用同请求多正例与排他一对一匹配显式监督互补兴趣，并以 activation routing 校准召回通道。
- [VK Friend-GNN](../2608.27413-friend-gnn/README.md)：以多哈希共享表压缩超大用户 embedding，并用时序邻接与 cutoff 避免邻居采样泄漏未来边。
- [DCEO](../2608.25635-dceo/README.md)：用直接因果效应替代短期相关性代理，并以动态多目标权重优化长期用户价值。
- [TransRetrieval](../2608.25528-transretrieval/README.md)：通过 target-token 压缩、多域参数化与深层 Transformer 扩展工业检索。
- [Policy-Grounded Dynamic Facet Suggestions](../2605.16479-policy-facet/README.md)：离线构建 facet taxonomy，在线按 query/member 召回并在策略约束下排序关键词。
- [HILL](../2604.12965-hill-index/README.md)：用跨层 residual quantization 学习 coarse-to-fine 检索索引，减少候选打分量。
- [GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](../2603.19665-genfacet/README.md)：联合生成搜索分面和改写 query，再以检索满意度执行偏好对齐。

### 生成式召回与端到端推荐
- [UniSGR-V2 / TacGR](../2610.16132-unisgr-v2/README.md)：用逐级连续侧信息预测与解码器内交叉条件化语义码生成和排序，并以辅助锚定及单向掩码处理目标坍塌与噪声。**成本过高，暂不复现；待验收，未注册可执行入口。**
- [WeGR](../2610.16979-wegr/README.md)：以查询/商品协同对比、码字刷新和量化残差保真学习语义ID，再让奖励与策略更新在相同前缀范围逐步扩展。
- [Neither Black nor White: Balancing Semantic and Collaborative Signals with Graph-Informed Semantic IDs (GrIS)](../2610.01533-gris/README.md)：将内容语义与协同图联合写入层级 Semantic ID；图为空时退化为内容量化。
- [Generative End-to-end Ad Retrieval at Douyin](../2609.39327-gear/README.md)：用正交基参数化的 BasisVQ/BasisRQ 学习层级广告 Semantic ID，并对碰撞候选执行上下文条件重排。
- [GRP v0.1](../2609.36688-grp/README.md)：用独立 SID block 生成候选，以 stop-gradient 排序头提供 reward，并用 mGRPO 在提升策略时保护 logged-target 召回。
- [X-Rec](../2609.29180-xrec/README.md)：在连续 item 空间以锚点条件化球面流匹配生成多个检索 trigger，并把多步去噪限制在 Transformer 末层。
- [TGR: Advancing Industrial Recommendation from Generative-Paradigm Ranking toward Unified Generation and Reasoning](../2609.00986-tgr/README.md)：统一分层语义 ID 生成、列表排序和离线 reason token 注入，在一套框架中覆盖生成与推理。
- [TAGR](../2608.24034-tagr/README.md)：用稳定两级语义/协同 ID、多尺度用户兴趣和行为价值门控，在直播广告中生成兼顾相关性与商业价值的候选。
- [From a Static Multi-Level Small Semantic Codebook to a Dynamic Single-Level Large Semantic Codebook for Generative Recommendation](../2608.21012-dynamic-codebook/README.md)：用曝光加权动态大码本替代多级小码本，并保留独立碰撞码以缩短 SID 解码。
- [Sona](../2608.11015-sona/README.md)：以历史压缩、层级 Semantic ID 生成和 item ranking 统一原有音乐推荐级联。
- [MetaStrategy](../2608.09440-metastrategy/README.md)：让 LLM 产生 typed ranking strategy，再由确定性 compiler 执行请求级多目标排序。
- [PushDualGen: Enabling LLMs to Generate Semantic IDs with Interpretable Copy for Industrial Push Recommendation](../2608.07989-pushdualgen/README.md)：先生成可服务 SID，再按需生成可解释 copy，并在在线侧融合两种表示。
- [Gryphon-v2](../2608.06213-gryphon-v2/README.md)：共享生成和排序 encoder，以当前 rollout 与真实曝光双路 teacher distillation 统一召回、预排和精排。
- [HRPO](../2608.00750-hrpo/README.md)：将序列总奖励拆成层级 Semantic ID 前缀的 residual credit-to-go，以细粒度组相对更新改善生成推荐轨迹。
- [SnapLGR](../2607.28895-snaplgr/README.md)：以共参与 PPR 监督 residual SID，并经 token grounding 与序列 SFT 生成内容。
- [OxygenREC-v2](../2607.24255-oxygenrec-v2/README.md)：以目标行为 instruction 直接控制 SID 候选生成，再以训练期未来交互做熵感知自蒸馏。
- [UniR²](../2607.24439-unir2/README.md)：把用户 prefix、SID 轨迹和 item features 放入单一 decoder，以 DQ-PCA 和 ranking-only LoRA 同时完成生成召回与多目标排序。
- [Dual-purpose Semantic IDs](../2607.24865-dual-sid/README.md)：以分层协同 SID 统一检索 token 与可重建的内容 embedding，减少推荐模型 I/O。
- [EGR](../2607.23038-egr/README.md)：共享向量空间原生支持 item indexing 与 query retrieval。
- [BARGE](../2607.21028-barge/README.md)：以 ICA 保留 item 内多 token 结构，用 HPR 修正逐层 beam 漂移，并融合两个正交量化通道的候选。
- [TSGR](../2607.18796-tsgr/README.md)：用 residual semantic prefix 和并行价值码同时表达商品语义、全局价值与 query 条件价值，再联合训练 VRM。
- [RecGPT-V3](../2607.15591-recgpt-v3/README.md)：用两级 RQ-VAE 建立 SID 模态，联合记忆驱动意图与 latent reasoning 生成可直接检索的商品标识。
- [NONTP](../2607.12277-nontp/README.md)：用 EMA 未来状态对比和跨域池化补充 NTP 监督，并在推理时移除全部辅助分支。
- [Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](../2607.26073-guess-where-you-go/README.md)：把时空历史编码为 SID，并以课程训练和长期反馈优化下一 POI 生成。
- [Prompt Generation](../2607.11326-prompt-generation/README.md)：把异构特征压缩为生成提示，并以配置驱动方式支持多种召回合并策略。
- [CMSL](../2606.28533-cmsl/README.md)：以可学习 lenses 切分多兴趣 strand，再使用 HSTU 生成推荐结果。
- [Recommendation as Generation](../2606.25496-rag-generation/README.md)：以解耦 Semantic ID 让推荐意图可同时驱动候选选择和个性化视频生成。
- [G2Rec](../2606.20554-g2rec/README.md)：联合 soft graph 与生成式双目标学习结构化用户—物品关系。
- [SSRLive](../2606.06970-ssrlive/README.md)：用静态/动态 Semantic ID 和用户—直播间交叉模块生成可随实时状态变化的直播表示。
- [DeGRe](../2605.25749-degre/README.md)：用离线前瞻列表价值产生 dense prefix labels，再蒸馏到低延迟在线生成器。
- [From Item-Only to Query-Item: Query-Conditioned Generative Search with QGS in Quark](../2605.25514-qgs/README.md)：把 query-item 联合序列交给 Linear HSTU，并融合稀疏交叉特征做生成式搜索。
- [GrowthGR](../2605.17994-growthgr/README.md)：把新品长期 uplift 纳入生成式召回 reward，以 MoPO 平衡即时和长期价值。
- [CQ-SID](../2605.14434-cq-sid/README.md)：以类目约束残差 Semantic ID 缩小生成空间，再由专家奖励引导 group-relative 策略更新。
- [UniVA](../2605.05803-univa/README.md)：使用 Commercial SID、generation-as-ranking 和价值引导 trie beam 生成广告候选。
- [GloRank](../2604.25291-glorank/README.md)：全局 SID action space、listwise SFT 与组相对奖励共同优化全库生成重排。
- [Beyond Static Collision Handling: Adaptive Semantic ID Learning for Multimodal Recommendation at Industrial Scale](../2604.23522-adasid/README.md)：依据碰撞负载、语义相容性和训练阶段动态调节 SID 重叠约束。
- [GenRec](../2604.14878-genrec/README.md)：把整页作为 NTP 目标，并以 GRPO-SR 和 NLL 约束联合优化 page policy。
- [LWGR](../2605.18771-lwgr/README.md)：把 LLM 世界知识与推荐分数做约束融合，生成兼顾相关性与知识性的候选。
- [UniRec: Bridging the Expressive Gap between Generative and Discriminative Recommendation via Chain-of-Attribute](../2604.12234-unirec-coa/README.md)：先生成属性链再生成容量受限 SID，并以 RFT/DPO 对齐业务目标。
- [MBGR](../2604.02684-mbgr/README.md)：以 business-aware SID、共享专家和动态标签路由联合多个业务生成目标。
- [RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](../2603.28124-rclrec/README.md)：把转化相关行为逆序组成短课程，为稀疏转化增加中间监督。
- [GateSID: Adaptive Gating for Semantic-Collaborative Alignment in Cold-Start Recommendation](../2603.22916-gatesid/README.md)：用冷启动感知门控动态融合语义 SID 与协同行为信号。
- [AIGQ: An End-to-End Hybrid Generative Architecture for E-commerce Query Recommendation](../2603.19710-aigq/README.md)：组合 Direct/Reasoning query 生成、IL-GRPO 与混合在线服务。
- [GLIDE](../2603.17540-glide/README.md)：用 residual Semantic ID 与长短期双 prompt 直接生成召回候选，强化非习惯内容探索。
- [Stop Treating Collisions Equally: Qualification-Aware Semantic ID Learning for Recommendation at Industrial Scale](../2603.00632-quasid/README.md)：按业务资格信号设定碰撞 margin，提升冷启动 SID 可辨识度。
- [GRC](../2602.23639-grc/README.md)：用结构化反思标签、轨迹 GRPO 和熵调度纠正 Semantic ID 自回归错误。
- [GR4AD](../2602.22732-gr4ad/README.md)：结合用户感知 Semantic ID、LazyAR 和可变长度生成完成广告召回。
- [SIGMA](../2602.22913-sigma/README.md)：以多视角 grounding 和混合 SID/ID token 进行多任务生成式推荐。
- [MFLI](../2602.16124-mfli/README.md)：把语义、新鲜度等多个索引 facet 联合学习，并以请求相关 allocation 完成快速召回。
- [Climber-Pilot: A Non-Myopic Generative Recommendation Model Towards Better Instruction-Following](../2602.13581-climber-pilot/README.md)：将多步消费前瞻蒸馏到单步召回，并在注意力内注入业务指令。
- [S-GRec](../2602.10606-s-grec/README.md)：用 LLM judge 生成个性化偏好监督，再通过 A2PO 蒸馏到 SID 生成器。
- [DiffuReason: Bridging Latent Reasoning and Generative Refinement for Sequential Recommendation](../2602.09744-diffureason/README.md)：将 Thinking Tokens、扩散去噪和 GRPO 组成端到端序列推荐。
- [PIT: A Dynamic Personalized Item Tokenizer for End-to-End Generative Recommendation](../2602.08530-pit/README.md)：按用户动态组合 item token，使生成式推荐的语义 ID 同时表达个体偏好。
- [DOS](../2602.04460-dos/README.md)：以协同/语义双流和正交 residual quantization 对齐 SID codebook 与生成空间。
- [OneMall](../2601.21770-onemall/README.md)：以场景 prompt、Semantic ID 和跨行为融合统一多个电商生成推荐场景。
- [S2GR: Stepwise Semantic-Guided Reasoning in Latent Space for Generative Recommendation](../2601.18664-s2gr/README.md)：把语义引导逐步写入潜空间推理，增强生成式推荐的中间决策。
- [PROMISE: Process Reward Models Unlock Test-Time Scaling Laws in Generative Recommendations](../2601.04674-promise/README.md)：以过程奖励监督生成式推荐的中间推理，而非只依赖最终命中。
- [HiGR](../2512.24787-higr/README.md)：通过层级 Semantic ID、粗到细 slate decoder 和 ORPO 生成整组推荐结果。
- [DualGR](../2511.12518-dualgr/README.md)：以长短兴趣路由、约束 SID 前缀和曝光惩罚改善生成召回。
- [IntSR](../2509.21179-intsr/README.md)：用显式 query、隐式会话意图与时间上下文统一搜索和推荐生成。
- [OnePiece](../2509.18091-onepiece/README.md)：在级联推荐中加入 context token、块级 latent reasoning 与渐进多任务训练。
- [OneRec-V2](../2508.20900-onerec-v2/README.md)：用 lazy decoder 提升生成效率，并通过真实反馈 RL 与 GBPO 优化序列。
- [GenRank](../2505.04180-genrank/README.md)：把点击、互动等动作编码成生成目标，以 action-oriented generation 完成排序。
- [PinRec](../2504.10507-pinrec/README.md)：根据目标 outcome 条件生成多 token 物品表示，直接完成召回。
- [COBRA](../2503.02453-cobra/README.md)：级联稀疏生成与稠密生成，在逐级缩小空间的同时保持精排能力。
- [OneRec](../2502.18965-onerec/README.md)：把推荐建模为 session Semantic ID 序列生成，并用 MoE 与偏好优化对齐反馈。
- [SessionRec](../2502.10157-sessionrec/README.md)：按 session 自回归生成候选，并结合曝光负例与 hard negative 训练。
- [LEADRE](../2411.13789-leadre/README.md)：生成意图感知 Semantic ID，并用 DPO 对齐广告序列的业务偏好。
- [HSTU](../2402.17152-hstu/README.md)：用分层顺序转导单元和生成式目标统一超长序列推荐。
- [TIGER](../2305.05065-tiger/README.md)：先用 RQ-VAE 构造层级 Semantic ID，再自回归生成目标物品。

### 排序网络与长序列
- [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](../../recommendation-components/2612.34300-unimixer-v2/README.md)：§4–6 先用各 token 独立的局部矩阵在通道间混合，再为每个通道配置独立的全局矩阵跨 token 混合。nUniMixer-Seq 在每一层将隐状态间的固定混合与查询原始历史的交叉注意力结合。UI 变体让用户侧仅读用户信息，候选侧同时读两侧，从而在同一请求中复用用户计算。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [RecFormer: Unified Feature Interaction and Sequence Modeling from Co-Scaling to Industrial Serving](../../recommendation-components/2612.26106-recformer-kd/README.md)：CPU 输入任务 mask、缓存概率、已经投影的两路 hidden 和 teacher 向量，按论文 loss 运算；不模拟 Transformer、query decoder 训练或 GPU 服务。
- [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](../../recommendation-components/2612.00834-moira/README.md)：MoMixer以场景gate、逐token投影、固定无放回元素采样和每层prefix保留场景信号；Moira联合训练full/lite共享embedding并按过去广告位R/Q路由请求。
- [Deep Cross-Division Network for Product-and-Ratio Feature Interactions in Industrial Ranking](../../recommendation-components/2611.27514-dcdn-cross/README.md)：NumPy 双支路按给定权重执行 Eq. 3，负控覆盖正负分母、零、近零、分母掩码与残差。没有训练 ranker、上线或 fused Triton 性能验证。
- [RECAP CTR](../2609.37905-recap-ctr/README.md)：在共享参数递归 backbone 上形成多条 estimator route，以 route 平均与训练轨迹 EMA 扩展 estimator scaling；无线上 A/B，只作为诊断与 Evolve 算子。
- [KuaFu](../2609.31045-kuafu/README.md)：将单条行为独立编码、双轴压缩成可复用缓存，按顺序送入解码器，并以阶段化训练约束压缩事实保真。
- [ChronicleRec](../2609.12375-chronicle-rec/README.md)：以非均匀历史合并、因果 query 锚点和多 horizon alignment 生成可缓存的长期用户 token。
- [From Language to Behavior: Scaling Sequence Transformers for Industrial Recommendation Ranking with Rec-Native Designs](../2609.01240-rest/README.md)：用双门控时序编码抑制行为噪声，并将重型用户编码与轻量候选交叉解耦，实现请求内共享计算。
- [OneModel](../2608.18606-onemodel/README.md)：将推荐、广告与商家混合行为映射到共享序列模型，并以 SAIM 场景门控兼顾迁移和专门化。
- [DrEM](../2608.12778-drem/README.md)：在 logit 扰动下反演 pair-label 翻转风险，并以一致性融合降低多目标排序漂移。
- [IntHQ: Task-Interactive Hierarchical Query on Dual-Stream Representations for Generative Recommendation](../2608.09634-inthq/README.md)：让多个业务任务在长短双流的不同层级执行交互查询，而非仅共享底层编码。
- [Netflix GenRec](../2608.10257-genrec-netflix/README.md)：用 prefill-only LLM 取代逐 token 解码，联合 catalog head、language loss 和 reward-weighted ranking loss 执行大目录精排。
- [TM20K](../2608.07055-tm20k/README.md)：教师保留完整历史，学生把连续行为合并到固定 token 预算并蒸馏注意力。
- [TransX](../2607.28940-transx/README.md)：离线缓存行为流，在线候选只对 global-local cache 做 cross-attention。
- [CCFormer](../2607.28070-ccformer/README.md)：以字段分离的 ID/content 编码和门控融合增强冷内容泛化，再分层压缩远期 token、保留近期行为细节。
- [HA-MoE](../2607.27577-ha-moe/README.md)：用内容异构性控制多门控 MoE，在同一排序器内平衡通用与领域专长信号。
- [ROCS](../2607.27744-rocs/README.md)：把 request-side encoder 与 candidate-side late interaction 解耦，使同一表征路径覆盖大候选检索和精排序批量打分。
- [ClockRoPE](../2607.26369-clockrope/README.md)：从周期 kernel 的 Fourier 变换采样旋转频率，让 attention 同时识别 recency 与日/周 routine。
- [TWICE](../2607.25404-twice/README.md)：以点击/转化双时钟和单调 delay CDF 处理长期转化反馈未成熟问题。
- [CORE](../2607.24417-core-relevance/README.md)：将有序相关性拆成 High/Non-High 与条件 Mid/Low 两道边界，并把 step-GRPO reasoning 经 PostCoT 蒸馏给在线双头排序器。
- [Mosaic](../2607.24015-mosaic/README.md)：把不同归纳偏置的 user embedding 作为可独立演进的 specialist fleet，用 MRM 复合监督和去冗余损失增加下游有效信息。
- [SpecFormer](../2607.24025-specformer/README.md)：以可学习谱软化和谱残差位置编码缓解 embedding/attention collapse。
- [YouTube Freshness](../2607.23749-youtube-freshness/README.md)：联合训练去偏与 serving 探索，专门改善新发行内容的曝光反馈闭环。
- [WHALE](../2607.17017-whale/README.md)：逐层耦合 Wukong 高阶交互和门控 HSTU 序列状态，避免双分支只在末端融合。
- [Long-History User Transformers](../2607.14331-long-history-transformer/README.md)：把长历史异步压缩成固定缓存，线上只运行近期事件 Transformer，兼顾历史容量与实时延迟。
- [TMallGS](../2607.13398-tmallgs/README.md)：对异构字段使用独立 QKV、噪声门控、FiLM 和 progressive loss，统一特征交互与序列建模。
- [DANet](../2607.12578-danet/README.md)：联合兴趣网络、折扣时频表征和用户/促销分布修正预测转化率。
- [MESH](../2607.12392-mesh/README.md)：用异构模块塔、信号放大与 RGBC 缓解 fresh/tail 梯度被头部内容淹没的问题。
- [SAM](../2607.12714-sam/README.md)：预测品类补货周期并动态屏蔽购买前已满足意图，降低购买后重复推荐。
- [SlimPer](../2607.12281-slimper/README.md)：以固定 knowledge slots 反复访问原始用户 token，把逐层状态从序列长度中解耦并支持 request-only 共享。
- [ZoRRO](../2607.10910-zorro/README.md)：无需训练，用 recency、semantic 和 category 关系直接排序新闻候选。
- [UniFormer](../2606.27058-uniformer/README.md)：在特征空间和任务空间中组织统一语义 token 与交互模块。
- [JourneyFormer: Encoding Airbnb Guest Journey with Sequence Modeling](../2606.19108-journeyformer/README.md)：统一编码长短 guest journey 与事件时间，在生产搜索中替代手工序列特征。
- [OneRank](../2606.16838-onerank/README.md)：将结构特征、任务 token 和任务私有通道放入同一 Transformer-native ranking 架构。
- [Memento](../2605.24051-memento/README.md)：用 query-conditioned MMR 动态平衡相关性与多样性。
- [UxSID](../2605.09040-uxsid/README.md)：用兴趣锚点压缩全历史，再以目标语义 ID 做两级探针和全局门控，让语义相近候选共享可缓存的用户兴趣记忆。
- [Effective Knowledge Transfer for Multi-Task Recommendation Models](../2605.05730-ektm/README.md)：按任务相似度把 CTR 知识迁移到多个 CVR 塔，并抑制难例负迁移。
- [Semantic-Native Long Sequence Modeling](../2606.07546-semantic-native-longseq/README.md)：以层级语义 ID、bigram、时间折叠和 global-local pooling 扩展视频长历史。
- [RankUp: Towards High-rank Representations for Large Scale Advertising Recommender Systems](../2604.17878-rankup/README.md)：随机置换多 embedding、全局 token 和任务解耦共同提升表征有效秩。
- [UniScale: Synergistic Entire Space Data and Model Scaling for Search Ranking](../2603.24226-uniscale/README.md)：以 Entire-Space 数据和分层异构融合协同扩展搜索排序模型。
- [HAP](../2603.03770-hap/README.md)：按候选难度分配轻量或强分支并对齐异构预排输出。
- [SORT: A Systematically Optimized Ranking Transformer for Industrial-scale Recommenders](../2603.03988-sort-ranking/README.md)：系统优化 token 化、注意力和 FFN，统一替代工业 DLRM 排序。
- [OneRanker](../2603.02999-oneranker/README.md)：用 fake item token 和一致性损失统一 generation/value/ranking。
- [Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](../2603.00980-hpgr/README.md)：以 session 层级预训练和偏好引导稀疏注意力建模长行为序列。
- [HiSAC](../2602.21009-hisac/README.md)：用层级投票压缩超长历史，再以 query-conditioned soft routing 选择兴趣 agent。
- [ULTRA-HSTU](../2602.16986-ultra-hstu/README.md)：以半局部 attention、LBSL 逐层扩窗和 Mixture of Transducers 扩展 16k 用户历史。
- [MixFormer](../2602.14110-mixformer/README.md)：在统一网络中融合 dense 特征交互和序列建模，并按预算选择训练模块。
- [An Industrial-Scale Sequential Recommender for LinkedIn Feed Ranking](../2602.12354-linkedin-feed-sr/README.md)：用工业长序列推荐器重写 LinkedIn Feed 排序与服务链路。
- [Compress, Cross and Scale: Multi-Level Compression Cross Networks for Efficient Scaling in Recommender Systems](../2602.12041-mlcc/README.md)：分层压缩并交叉低维特征，在受控计算量下扩大推荐网络容量。
- [Compute Only Once: UG-Separation for Efficient Large Recommendation Models](../2602.10455-ug-sep/README.md)：拆分用户侧与通用计算，使大规模推荐模型复用只需计算一次的表示。
- [Kunlun](../2602.10016-kunlun/README.md)：在每层组合 GDPA Transformer 与分层 seed/global interaction block，并以 CompSkip 稳定深层训练。
- [MDL](../2602.07520-mdl/README.md)：把 feature、scenario 和 task token 化，让领域与任务参与每层特征交互。
- [MSN](../2602.07526-msn/README.md)：把大容量参数放入稀疏 Product-Key Memory，只激活 top-k 槽位控制计算。
- [TokenMixer-Large](../2602.06563-tokenmixer-large/README.md)：用 mixing/reverting、双粒度 SwiGLU、interval residual 和辅助监督扩展工业精排。
- [Zenith: Scaling up Ranking Models for Billion-scale Livestreaming Recommendation](../2601.21285-zenith/README.md)：以 Prime Token Fusion 和 Boost 扩展直播排序模型的深度与宽度。
- [Unleashing the Potential of Sparse Attention on Long-term Behaviors for CTR Prediction](../2601.17836-sparsectr/README.md)：组合全局、转移和局部稀疏注意力，建模千级长期行为序列。
- [HyFormer](../2601.12681-hyformer/README.md)：联合用户序列与 query decoding，通过 query boosting 强化搜索排序。
- [OneTrans](../2510.26104-onetrans/README.md)：用统一因果 Transformer 覆盖多场景排序，并复用 KV cache。
- [ARGUS](../2507.15994-argus/README.md)：分解用户反馈与物品表示，在 Transformer 中建模超长音乐序列。
- [RankMixer](../2507.15551-rankmixer/README.md)：交替使用 token mixing 与逐 token FFN，并探索稀疏 MoE 扩容。
- [Click A, Buy B](../2507.15113-click-a-buy-b/README.md)：联合 CABA/CABB 分支和商品 taxonomy 重构电商转化归因。
- [MGOE](../2506.10520-mgoe/README.md)：把多任务相关性编码成宏观图，再由 graph experts 和任务塔联合预测。
- [TransAct V2](../2506.02267-transact-v2/README.md)：以候选感知终身序列和 next-action 多任务目标增强排序。
- [SORT-Gen](../2505.07197-sort-gen/README.md)：以 causal ordered regression 学习列表前缀的 CLICK/PAY 价值，通过多目标队列和内嵌 MMR 生成最终重排列表。
- [LONGER](../2505.04421-longer/README.md)：结合混合注意力、InnerTrans、token merge 与 KV cache 扩展超长序列。
- [FuXi-α](../2502.03036-fuxi-alpha/README.md)：用多通道注意力和 multi-stage FFN 扩展特征交互模型容量。
- [AdaF²M²](../2501.15816-adaf2m2/README.md)：用 feature-mask 多次前向和 state-aware adapter 改善特征学习与状态适配。
- [TWIN-V2](../2407.16357-twin-v2/README.md)：把百万级生命周期行为离线压缩为层次兴趣簇，再以候选相关粗搜和精确注意力恢复原始行为信号。
- [CWM](../2406.07932-cwm/README.md)：估计统一时长干预下的反事实观看收益以抵消 duration bias。
- [PLE](../recsys2020-ple-ple/README.md)：把共享与任务专属 experts 分开，并以 CGC gate 渐进抽取多任务表示。
- [DCN-V2](../2008.13535-dcn-v2/README.md)：使用低秩专家混合显式构造特征交互，并与 deep tower 联合排序。
- [SIM](../2006.05639-sim/README.md)：用候选条件 GSU 从超长历史中搜索相关子序列，再由 ESU 计算精确候选—行为交互。
- [BST](../1905.06874-bst/README.md)：让 Transformer 联合编码候选商品与带位置的行为序列。
- [DIEN](../1809.03672-dien/README.md)：用辅助监督抽取兴趣状态，再让候选相关门控驱动兴趣演化。
- [SASRec](../1808.09781-sasrec/README.md)：以因果自注意力编码行为序列，并预测下一物品。
- [MMoE](../kdd2018-mmoe-mmoe/README.md)：共享一组 experts，但由每个任务的独立 gate 学习不同专家组合。
- [ESMM](../1804.07931-esmm/README.md)：用 CTR 与 CTCVR 的 entire-space 联合目标学习 CVR，避免只看点击样本造成选择偏差。
- [DIN](../1706.06978-din/README.md)：使用候选感知局部激活从历史行为中提取相关兴趣，是经典 CTR 排序结构。
- [DeepFM](../1703.04247-deepfm/README.md)：让 FM 二阶交互与 deep 分支共享 embedding，端到端覆盖低阶和高阶特征组合。
- [YouTube DNN](../recsys2016-youtube-dnn-youtube-dnn/README.md)：把观看历史聚合为用户向量并经非线性塔变换，以 item embedding 点积完成候选召回。
- [Wide & Deep](../1606.07792-wide-deep/README.md)：联合显式 wide 交叉与 deep 表征，是工业精排从线性模型向深度模型过渡的经典骨架。

### 冷启动与语义-行为对齐
- [CohortMix-TS](../2609.37800-cohortmix-ts/README.md)：从历史 cohort 构造固定强度混合 Beta 先验，为新用户 warm-start slate bandit，再按真实反馈更新后验。
- [LLM Thompson Priors](../2608.03382-llm-ts-prior/README.md)：把 LLM 对新评论质量的语义判断编码为分群 Beta 先验，再让真实曝光反馈逐步覆盖先验。
- [PinEqualizer](../2607.22518-pinequalizer/README.md)：在 corpus、召回、排序和 utility 全漏斗识别 fresh 内容瓶颈，以内容特征、engagement dropout、cohort calibration 和 UCB 打破曝光反馈回路。
- [Pin-SCALE](../sigir2026-pin-scale-pin-scale/README.md)：以 engagement-aware residual codebook 和多视角对齐把 Semantic ID 接入判别式召回。
- [Proximity Features](../2607.12246-proximity-features/README.md)：以自适应群体地理 key 聚合行为，为匿名和首次访问用户提供冷启动特征。
- [Taiji](../2606.03866-taiji/README.md)：自适应融合语义匹配与协同信号，在冷启动覆盖和成熟内容精度之间选择 Pareto 工作点。
- [LLM Retrieval](../2605.21969-llm-ad-retrieval/README.md)：生成 creative 层级语义属性，并用 primary/shadow 机制稳定广告召回。
- [SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](../2604.10471-sid-coord/README.md)：以层级 SID、目标感知 HID–SID 门控和兴趣对齐增强长尾泛化。
- [PinCLIP](../2603.03544-pinclip/README.md)：把图文 contrastive learning 与 Pin-Board 共现邻居对齐，改善 fresh 内容表示。
- [Podcast MTL](../2601.02306-podcast-mtl/README.md)：共享 organic stream 与 ads/promotion 表征，把高资源任务知识迁移到冷启动 podcast。
- [SaviorRec](../2508.01375-saviorrec/README.md)：用行为监督训练内容 encoder，生成 RQ Semantic ID，再通过多行为模块对齐冷启动物品。
- [PRECISE](../2412.06308-precise/README.md)：联合 LLM 语义 token 与协同 ID，并针对冷启动物品进行序列预训练。

### 语义标识与增量更新
- [TopoSID: Topological Pairwise Alignment for Semantic ID in Generative Recommendation](../../recommendation-components/2612.20909-toposid/README.md)：对训练交互/属性图的多重 walk 端点先差后扩得到纯阶相似，拼接所选码本向量并执行 margin 回归。
- [SPAR: Stepwise Personalized Autoregressive Recommendation with Prefix-Balanced Semantic IDs](../../recommendation-components/2610.27898-spar-prefix-balance/README.md)：PATH按已生成SID前缀读取粗到细用户记忆，RQ-PIB在冻结残差码本后按历史交互负载修复兄弟分支；本地只实现含不可分商品权重上界的最小可行失真移动，不声称全局最优、不训练PATH/Qwen/DPO。
- [Don't Rewrite the SID Map: Topology Preservation for Generative Retrieval in Dynamic E-Commerce Search](../../recommendation-components/2610.26105-sid-topology/README.md)：冻结旧商品完整三层SID，只按新价值排名给新商品分配路径，允许新商品与原头部token碰撞，不通过移动旧路径强行去重。实现价值先验、HC桶、增量插入和映射漂移审计；语义前缀由调用方提供，不训练RQ-VAE或LLM，64卡生产完整实验成本过高不复现。

### 长序列压缩与检索
- [ECHO: Efficient Cascade with Homogeneous Operators for Distillation-Guided 100K-Sequence Modeling](../../recommendation-components/2610.28569-echo-selector-loss/README.md)：用户侧DS保存原始历史记录，再由目标感知TFR读取；候选感知教师用逐目标软分布和选择边界成对监督训练DS。本地实现温度缩放CE、detached挖掘/权重与全batch归一边界损失，A100验证梯度隔离；不实现完整TWIN、实时双图或排名能力。

### 大模型能力与推荐融合
- [PailitaoMMSearch2.0 Technical Report: Scaling Generative Retrieval to Unified End-to-End Multimodal Search](../../recommendation-components/2610.36958-pailitao-mmsearch2/README.md)：以原图和自由文本直接生成商品SID集合，用组合数据工具、商品知识CPT、混合推理预算SFT和意图均衡RL扩展统一多模态搜索。Sample–Beam分离推理采样与SID束生成以对齐多结果服务；完整实验高成本不复现。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [PinGER: Token-Efficient Generative Retrieval with Semantic IDs](../../recommendation-components/2610.33435-pinger/README.md)：用训练专用SID与历史dense的非对称mask保留多级监督而压缩服务输入，再按共同前缀深度分配beam并用所有前缀DPO加NTP锚校准排序偏好。本地仅实现可核对的数值机制，不实现生产模型/稀疏kernel或复现线上收益。

### 工程与推理效率
- [ReuseGR: Offline–Online Decoupled Generative Retrieval via Adaptive Prefix Reuse](../../recommendation-components/2611.04259-reusegr/README.md)：7B离线模型按query规划SID前缀，0.5B在当前用户历史下补全后缀；ReuseCut以历史覆盖选择复用深度，BudgetCut再学习集合相关的分支准入。本地只核深度标签/冷miss与准备好depth0的区别及分数接口，不把固定规则冒充学习的BudgetCut。

### 训练目标与决策优化
- [SPADE: Spatiotemporal Preference Alignment and Diversity Enhancement for Local Search](../../recommendation-components/2611.04662-spade-local-search/README.md)：OA-BPE用业务价值加权token-pair计数，STAR以软门控编码时空位置，MARS-DPO对齐生产偏好，SDBS按父beam排序给予有界sigmoid奖励。本地只实现分词/解码算子；首beam自身零奖励不意味着任意参数下top1永不被其他beam超过。

### 多任务学习与多目标优化
- [Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](../../recommendation-components/2611.33628-camar/README.md)：CAMAR先用共享跨域RQ-VAE语义ID、独立域序列encoder形成偏好，再用有向域对的两层ReLU PCN对缺失域补全。每域线性拆出invariant/specific两部分；平方内积约束二者，GRL分类器去除invariant的域信息，仅invariant参与active-domain self-attention，最后按域gate融合共享向量与本域specific。该结构约束不是仅靠一个正则项声称发现真实因果因素。 只实现给定per-domain state/candidate张量上的Eq5–7、9–15：真实两层PCN、双线性factor、单层active-only MHA、域gate/classifier、GRL、正交和sampled-softmax。没有多模态encoder、RQ-VAE/语义码本、item/history backbone、Eq8 task-level冷启动Lcf、完整LTN或三阶段训练器；因此不宣称完整CAMAR。bias-free factor、MHA细节/MLP隐藏宽度等原文未唯一给出，显式采用本地参考配置。
- [LazUnirec: Unifying Retrieval and Ranking in Multi-scenario Industrial Recommendation](../../recommendation-components/2611.32590-lazunirec/README.md)：LazUnirec把历史、trigger、多兴趣检索query和同请求候选组织到同一Transformer，但不要求召回与排序完全共用全部参数。召回/排序各有Q/K/V低秩残差与private FFN expert，另由条件router选择top-2 shared experts。按scenario/task观察共享参数的归一化梯度历史，以EMA方向方差估计可靠性，停止梯度后重加权任务损失；排序还向召回做请求内候选分布蒸馏。 执行Eq7低秩任务投影、Eq10/11 sparse shared/private输出组合、Eq12–14 EMA evidence/相对权重/停止梯度及Eq15–17请求内MaxSim/KL，并用真实autograd验证参数路径。输入router scores/expert outputs/已探测gradient与interest probabilities是显式张量，不虚构未给细节的条件router或概率头。未实现完整Transformer/RMSNorm/attention mask、embedding、场景数据管线、expert网络、MoE z-loss、训练调度与部署；因此不是完整模型、正式benchmark或Evolve算子。

### 粗排与精排
- [CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking](../../recommendation-components/2611.40710-cc-rankmixer/README.md)：每个view的FFN权重分解为中心乘相对offset，训练时共享中心以耦合view更新，服务前精确折叠为独立FFN；本地实现GELU前向、有限SGD恒等式与Adagrad后折叠。

### 生成式推荐
- [MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services](../../recommendation-components/2611.36946-mt-star/README.md)：生成式本地生活检索用路径/首分叉两级偏好信用，结合clipped PPO、正样本NLL与地理有效性约束；本地只做BGPO旧策略信用和真实CPU loss反向。

## 训练目标与决策优化

### 采样、蒸馏与强化学习
- [From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation](../../recommendation-components/2612.35210-s2t-po/README.md)：§3.2–3.5 用自助采样训练的评论家集成对同一请求的候选整页估值，扣除分歧惩罚后在组内标准化。固定其他商品，将一个商品的语义 ID 从全 PAD 依次恢复。各步价值差提供局部贡献，页内中心化后叠加到等分的页面优势。训练用逐 token 裁剪目标与前向 KL，线上无需评论家。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [CASI](../2610.20293-casi/README.md)：冻结一次检索的候选快照，重组子集并以 Shapley 分配动作信用，再通过有界零和投影生成优势。本地只执行 CPU 信用组件，私有拍卖与 LLM 策略训练不复现。
- [LLM Thompson Priors](../2608.03382-llm-ts-prior/README.md)：用 LLM 初始化分群 bandit 先验，并由 Thompson Sampling 在持续反馈下完成可校正的冷启动决策。
- [KGD](../2608.02738-kgd/README.md)：以 BMTP 和冻结知识分支保留可刷新的预训练信息，并用正交 ACR 控制它与协同几何的干扰。
- [HRPO](../2608.00750-hrpo/README.md)：依据层级生成前缀的后续收益分配 residual credit，使组相对策略优化不再只依赖整序列标量奖励。
- [RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](../2607.29241-recharness/README.md)：用 bandit 在有限预算下路由候选结构实验，并把验证反馈写回下一轮。
- [From Understanding to Action: Feedback-Grounded Policy Discovery for Generative Recommendation](../2607.27789-feedback-policy/README.md)：从真实反馈发现生成策略，再用双空间关系蒸馏到轻量线上排序器。
- [ASARL](../2607.26593-asarl/README.md)：用多 Agent 校验与补齐长尾 relevance 数据，执行 SCT、交互偏好优化和在线 student 蒸馏。
- [Reward Guided Decoding](../2607.25344-reward-guided-decoding/README.md)：用 reward 对生成先验做指数倾斜，并以 KL 温度限制策略偏离。
- [RAMP](../2607.17473-ramp/README.md)：以富个性化路径为 teacher，通过 feature mask 和 KL alignment 改善仅有公共字段的流量。
- [UAME](../2607.17092-uame/README.md)：利用 Gaussian 排序不确定性识别多 pxtr 冲突样本，并自适应提高高偏差 pair 的训练权重。
- [Downstream Rewards](../2607.14192-downstream-rewards/README.md)：先筛选预测长期参与度的候选奖励，再将独立 reward heads 与即时目标联合优化。
- [Cluster GOOBS](../2607.00448-cluster-goobs/README.md)：用在线聚类感知的 sampler 扩大样本覆盖并缓解头部集中。
- [SCALR](../2606.00282-scalr/README.md)：学习跨域条件分布并概率采样合成训练事件，替代覆盖度较低的确定性 top-k 翻译。
- [Rec-Distill](../2605.29755-rec-distill/README.md)：结合 batch/stream teacher，把大模型知识蒸馏到轻量 student。
- [Pinterest Complementary LLM Predictor](../2605.27856-pinterest-ads-llm/README.md)：先用 SFT 学习广告主列表，再以 GRPO 奖励优化列表质量。
- [Stochastic Primal-Dual Decoding](../2607.19357-primal-dual-decoding/README.md)：在逐 token 解码中同步更新随机约束乘子，以无需重训的方式控制序列级业务目标。
- [MDCNS](../2605.19651-mdcns/README.md)：从多种负样本分布协同采样，并通过双模型交替更新减少偏差。
- [UniVA](../2605.05803-univa/README.md)：在请求内归一化 eCPM reward，并交替执行监督学习与强化学习。
- [AgenticRecTune](../2604.26969-agentic-rec-tune/README.md)：用 Actor–Critic 生成和审查配置，以 Online agent 回收实验反馈并由 SkillHub 跨轮复用。
- [LWGR](../2605.18771-lwgr/README.md)：用 reference confidence 约束融合结果，并通过 primal-dual 更新拉格朗日乘子。
- [Cross-domain KD](../2603.28994-cross-domain-kd/README.md)：把源域 teacher 知识蒸馏到目标域，减少跨域冷启动监督需求。
- [SaFRO: Satisfaction-Aware Fusion via Dual-Relative Policy Optimization for Short-Video Search](../2603.19585-safro/README.md)：用满意度奖励和双重相对优势优化短视频搜索多任务融合。
- [GR4AD](../2602.22732-gr4ad/README.md)：通过 RSPO 优化可变长度广告生成，并结合 LazyAR 降低推理成本。
- [S-GRec](../2602.10606-s-grec/README.md)：只采样少量 PSJ 反馈，并用 advantage 符号门控和幅度约束稳定 A2PO。
- [DRL-PUT](../2509.05292-drl-put/README.md)：使用 logged propensity 和策略梯度自动调节广告排序 utility 权重。
- [MPFormer](../2508.20400-mpformer/README.md)：目标 token 与动态 quota 让多任务检索共享训练/serving 资源。
- [OneRec-V2](../2508.20900-onerec-v2/README.md)：利用真实时长反馈和 GBPO 对生成序列进行强化学习。
- [SERAL](../2502.13539-seral/README.md)：通过 IPO 对齐惊喜度偏好，并在 nearline 链路应用认知画像。
- [LEADRE](../2411.13789-leadre/README.md)：使用 DPO 对齐 Semantic ID 生成与广告转化偏好。
- [BEQUE](../2311.03758-beque/README.md)：结合离线检索反馈、自采样和 PRO，优化生成式 query rewrite。

### 因果推断与长期价值
- [Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter](../../recommendation-components/2612.44087-burst-push/README.md)：连续推送会争夺同一次点击。Meta 利用实际过滤器在打分后独立随机扣留推送的日志，估计少发一条时，后续候选能接回多少点击。做决策时只看上一条候选的间隔和类型。
- [CaVE: Comparable-Value Mixture-of-Experts for Ranking Heterogeneous Conversions](../../recommendation-components/2612.25649-cave-value/README.md)：实现标签 log1p 压缩、候选条件专家软混合和 CaVE-M/CaVE-V 两种推理计分的合同。
- [From Prediction to Incrementality](../2608.10182-incrementality/README.md)：估计潜在结果差与不确定度，在同一触达预算下优化增量价值。
- [SWAG](../2607.25233-swag-bid/README.md)：把七日滑窗长期目标编码为 future plan，并门控影响当前广告 bid。
- [Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment](../2607.14418-adaptive-ad-load/README.md)：从随机现场实验学习收入—转化曲线，再按请求动态选择广告数量。
- [Downstream Rewards](../2607.14192-downstream-rewards/README.md)：筛选能预测未来参与度的长期 reward，再以独立 reward heads 注入多个推荐 surface。
- [Causal Retrieval](../2607.14161-causal-retrieval/README.md)：用 doubly-robust uplift 估计触发 shopping candidate generator 的增量收益，并同时考虑召回成本。
- [Causal Representation Learning for Generalisable Recommendation](../2605.27043-causal-representation/README.md)：从表征中残差化环境混杂信号，保留可跨环境迁移的因果偏好。
- [PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](../2605.21752-pearl-percentile/README.md)：通过多样本对比估计低方差行为 percentile，并扩展到多个直播目标。
- [DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](../2605.17863-dadf/README.md)：冻结成熟 watch-time 模型，学习分布感知乘性残差且保持服务接口不变。
- [GrowthGR](../2605.17994-growthgr/README.md)：把新品长期 ItemLTV 纳入生成式召回 reward，平衡即时反馈与长期价值。
- [PA-Bridge](../2605.05855-pa-bridge/README.md)：约束主动搜索与被动推荐的分布距离，并保留两域各自可辨识的偏好信号。
- [A Long-term Value Prediction Framework In Video Ranking](../2602.17058-ltv-video-ranking/README.md)：组合位置去偏、会话归因与作者周期任务建模长期价值。
- [Awakening Dormant Users: Generative Recommendation with Counterfactual Functional Role Reasoning](../2602.13134-rolegen/README.md)：通过功能角色和反事实转化路径寻找能激活休眠用户的桥接物品。
- [Jointly Optimizing Debiased CTR and Uplift for Coupons Marketing: A Unified Causal Framework](../2602.12972-unimvt/README.md)：联合学习去偏 CTR 与因果 uplift，并显式估计 treatment 和 counterfactual 响应。
- [Hierarchical Contextual Uplift Bandits for Catalog Personalization](../2601.14333-hcub/README.md)：用层级上下文 uplift bandit 在目录个性化中学习增量收益。

### 多任务与联合标签
- [Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction](../../recommendation-components/2612.33820-ceos/README.md)：用户没点本次曝光也可能在别处下单。CEOS 在转化骨干上并列训练点击与未点击两类订单头，使跨入口订单也能更新共享表示，线上仍沿用点击路径。
- [RoLGaL: Robust Learning for CVR Prediction via Guardrail-Guided Labeling](../../recommendation-components/2612.15876-rolgal-cvr/README.md)：本地输入已给定观测、先验、guardrail 和方差/阈值，稳定计算 posterior 与风险门；未训练广告模型或估计这些输入。
- [Learned Cross-Task Relationships in Multi-Task Models](../../recommendation-components/2609.28776-cross-task-relationships/README.md)：在共享多任务网络中加入成对 cross-label 或缺失的无条件辅助头，显式估计联合概率与协方差。公开 KuaiRand 小切片对比原始边际头、真实联合标签和打乱联合标签控制；不混淆辅助训练收益与把新预测输入下游 RL 策略的生产收益。

### 广告归因与弱监督
- [Statistical Learning from Attribution Sets](../../recommendation-components/2602.06276-attribution-sets/README.md)：逐式实现归因集合风险估计、位置先验平方加权与固定分母ERM；有限样本常数函数校验发现v1印刷式不一致并保留反例，未宣称无偏性或推荐效果已验证。完整约7800次训练网格成本过高，不复现（审查DONE）。

### 基线与增量去偏
- [Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking](../../recommendation-components/2610.27423-baseline-incremental/README.md)：保留原始参与度预测，并为相对用户、商品或请求基线的增量项独立加权；实现logit/raw比较、sigmoid门、hinge及地板不消失的降权门。正文有全流量部署与四臂线上消融；本地仅L1评分机制，不复现私有排名系统或线上收益。

### 广告与商业决策
- [SGBC: A Stackelberg Game for Bidding and Charge Correction](../../recommendation-components/2612.44833-sgbc/README.md)：广告主先出价，结算模块观察分配和基础收费后才能调整价格。调整会影响后续可用预算，两种策略须结合整条投放轨迹评估。
- [Hierarchical GTV Estimation: Bridging the Gap between Container-Level Ranking and Item-Level Conversion](../../recommendation-components/2610.32420-hge/README.md)：先以商品自注意力编码竞争，再注入用户/门店/上下文；将门店GTV拆为转化概率乘条件商品购买概率、数量和价格之和，再用有符号残差与按样本门控融合通用回归。本地是Eqs2--11可微L1组件，不含DIN/DCN、论文完整Dice塔或生产训练，不能声称复现+1.42%线上收益。
- [Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest](../../recommendation-components/2610.33248-pinterest-rlbp/README.md)：保留高频PID，在日级从9个P/I倍率动作中选择，分别回归预算利用率与CPC相对生产基线的变化，再按生命周期融合并top-K随机选择。实际部署gamma为0；本地实现双头目标、负CPC奖励与有界策略/IPS核，不实现私有Q网络或线上出价。

### 大模型能力与推荐融合
- [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](../../recommendation-components/2612.04785-cure-coupled/README.md)：本地仅对调用者提供的单一用户两组数值奖励做校准/优势计算。没有构造伪用户、训练跨域推荐器或对线上效果作归因。
- [KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](../../recommendation-components/2610.36973-kl-mopd/README.md)：先在冻结初始学生的生成前缀上按位置估计到两位教师的反向KL，以其比例固定教师权重。当前学生在自己的前缀上最小化加权反向KL；本地仅实现校准和可微损失，不运行推荐器或继承线上收入增益。

### 多任务与联合建模
- [Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling](../../recommendation-components/2612.35836-etsy-mint/README.md)：§2–3 用近三个月是否与该类目交互区分活跃与新购物任务。点击、收藏、搜索、加购和购买各自建塔，使用候选类目、历史类目和时间间隔桶多头加权。训练只打开匹配的点击损失，收藏、加购、购买始终学习。推理时融合各任务分数。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](../../recommendation-components/2611.35395-duoformer/README.md)：DuoFormer让共享特征与任务hub/facet从早期并行交互，角色掩码限制信息流，低秩K/V增量按任务解释特征，CDGR用上一步梯度分歧协调共享与适配更新。本地仅CPU掩码/显式增量/EMA与真实stop-gradient核，不是完整推荐训练。

## 多阶段排序与混排

### 实时序列与 listwise 重排
- [SequenceO1](../2609.08443-sequenceo1/README.md)：将远期超长历史压成固定预算 prototype sketch，再与近期行为分支融合。
- [POEM](../2606.29946-poem/README.md)：用当前请求的多路 rank signal 构造偏序序列，补充纯时间历史。
- [PIANO](../2606.16641-piano/README.md)：query-driven interest refiner 选择相关历史，information node 汇总候选列表并条件化 item score。

### 召回、粗排与精排协同
- [OneTrans-V2](../2609.28589-onetrans-v2/README.md)：检索、预排与精排共用因果用户上下文，以决策条件 SID 检索和精排蒸馏协调级联阶段。
- [UniRec](../2609.11052-unirec/README.md)：联合预排与精排融合，以纵向偏好对齐、紧凑 pairwise 聚合和组相对正则协调级联阶段。
- [SPEAR](../2608.01738-spear/README.md)：以双 embedding 和乘法选择门把 query rewrite 与 item relevance 端到端对齐，同时保留原 query residual。
- [STEPS](../2608.01949-steps/README.md)：以 planning、execution、filter 三 Agent 联合决定推送动作和下一次系统唤醒时刻。
- [ROCS](../2607.27744-rocs/README.md)：把 request-side encoder 与 candidate-side late interaction 解耦，使同一表征路径覆盖大候选检索和精排序批量打分。
- [OneShot](../2607.27475-oneshot-index/README.md)：把索引 assignment 与排序目标共同训练，再在命中路径内执行比点积更强的 neural scoring。
- [SlimPer](../2607.12281-slimper/README.md)：以固定 knowledge slots 反复读取用户历史，让 request-only 表征可跨候选复用，再进行候选相关精排。
- [CS3](../2604.19269-cs3/README.md)：在保持双塔 ANN 召回兼容的前提下，通过循环修正、跨塔同步和级联教师增强交互能力。
- [COBRA](../2503.02453-cobra/README.md)：先执行稀疏生成缩小候选空间，再用稠密生成细排，形成级联召回—排序路径。

### 重排、混排与多目标页面决策
- [Generative Contextual Ranking: Request-Level Global Optimization of Recommendation Slates](../../recommendation-components/2612.25623-gcr-slate/README.md)：CPU 函数接收固定候选集与 prefix→分数回调，检查动态顺序、去重、硬约束和无可行项时停止；不声称重现学习式 predictor 或 compiled serving。
- [Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation](../../recommendation-components/2612.04447-shopee-odt/README.md)：为工业重排保留显式逐项分数、在线业务控制与可行性掩码。深层 ODT 只查询共享历史 K/V，选中项的 K/V 才进入下一轮。
- [Beyond Independent Predictions: Learning the Browsing Journey for Sequence-Level Re-ranking](../../recommendation-components/2611.07591-ice/README.md)：将展示到点击拆成达到曝光与条件点击；浏览深度尾和约束曝光，停止梯度门控抑制未曝光上下文，列表 KL 建模点击竞争。本地只验证张量组件。
- [Once Generated, Ranked: End-to-End Generative Slate Recommendation with Unified Semantic-Collaborative IDs](../2608.17613-ogr/README.md)：以统一语义-协同 ID 生成整张 slate，再用列表反馈做保守策略对齐。
- [DEGR](../2608.04809-degr/README.md)：用 cohort 内 embedding 多样性、adaptive reward ORPO 和 greedy selection 控制跨曝光重复。
- [Twitch Multi-Objective Ranking](../2608.04455-twitch-mor/README.md)：以 fresh/delayed 标签、生命周期 gate 和共享专家统一直播场景的多目标排序，显式平衡即时互动与滞后价值。
- [DIRECTOR](../2607.26418-director/README.md)：以最优运输协调位置分布，再用硬全局匹配消除重复候选。
- [PSG](../2607.26427-psg/README.md)：将两个有序 item 编成 pair token，使六 item slate 仅需三步生成。
- [LLM-Based Re-Ranking for Real Estate Search](../2607.14835-real-estate-rerank/README.md)：结合对话需求、房源属性、文本描述与候选集合统计执行 LLM 重排。
- [GenPage: Towards End-to-End Generative Homepage Construction at Netflix](../2606.31031-genpage/README.md)：用一个模型直接生成整页，并以长期用户奖励和业务约束进行后训练。
- [Pinterest Complementary LLM Predictor](../2605.27856-pinterest-ads-llm/README.md)：把 LLM advertiser prior 与常规候选按 validation 选择的 quota 混合，再作为排序特征使用。
- [DeGRe](../2605.25749-degre/README.md)：将离线 lookahead 的列表价值蒸馏为在线 dense prefix labels，降低生成式重排延迟。
- [Memento](../2605.24051-memento/README.md)：用 query-conditioned MMR 在相关性和多样性之间动态调整混排权重。
- [A Production-Ready RL Framework for Personalized Utility Tuning with Pareto Sweeping in Pinterest Recommender Systems](../2605.16344-prl-puts/README.md)：以双头 Q 网络和 Pareto 扫描选择可治理的个性化多目标 utility 策略。
- [GenRec](../2604.14878-genrec/README.md)：把整页结果作为生成目标，并联合 page reward 与 NLL 约束优化页面级决策。
- [Dual-Rerank](../2604.07420-dual-rerank/README.md)：AR 教师刻画顺序依赖，NAR 学生并行推理并联合列表效用蒸馏。
- [Constraint-Aware Generative Re-ranking for Multi-Objective Optimization in Advertising Feeds](../2603.04227-cgr/README.md)：在自回归重排中直接执行约束感知奖励剪枝。
- [Rethinking Multi-objective Ranking Ensemble in Recommender System: From Score Fusion to Rank Consistency](../2601.02955-harmonrank/README.md)：用关系感知注意力和一致性约束协调多阶段工业排序。
- [DRL-PUT](../2509.05292-drl-put/README.md)：利用 logged propensity 和策略梯度自动调节广告混排 utility 权重。
- [SORT-Gen](../2505.07197-sort-gen/README.md)：以 ordered regression 估计列表前缀价值，再按 CLICK/PAY 队列、mask 和 MMR 生成混排结果。
- [CDM](../2406.09021-cdm/README.md)：用 MMR 教师生成可控多样性列表并蒸馏上下文边际收益。

### 大模型能力与推荐融合
- [WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search](../../recommendation-components/2611.00530-wesearch/README.md)：先检索粗粒度簇并合并其中的原子文档，再用OPQ查表粗排和特征FFN精排，避免固定SID的早期路径错误；固定簇与码本支持新文档滚动挂载。本地仅验证候选空间、量化距离恒等式与新旧快照隔离，不代表训练/生产质量复现。

### 训练目标与决策优化
- [OneTrans-GSR: A Generative Slate Ranking Paradigm Unifying Reranking and Mix-Ranking with One Autoregressive Transformer](../../recommendation-components/2611.04720-onetrans-gsr/README.md)：统一自回归policy生成商品/视频/直播/广告的整页序列；离线RM集成、正值几何多目标奖励与SeparateStandardization指导后训练，在线保留硬mask和软业务偏置。本地仅核局部约束/去重和奖励公式，既不声称局部规则保证全局可行，也不把RM代理分数当真实GMV。

### 重排与混排
- [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](../../recommendation-components/2611.35508-rem/README.md)：REM用行为监督teacher蒸馏内容student，检索schema约束查询VLM，并以AVF-IPF属性匹配和意图policy控制视觉/属性分级顺序，最后仅在同tier内按个性化打平。本地只执行CPU属性计分与显式tier词典序，不生成属性、policy或模型预测。

### 粗排与精排
- [The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search](../../recommendation-components/2612.40698-scalpel-edit/README.md)：垂直搜索需要扩大同一查询下高低等级文档的分差，还要限制通用查询的相对分数变化。冻结末端特征后，独立打分头的变化可以直接用线性方程求解。
- [FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search](../../recommendation-components/2612.22932-figen-cvae/README.md)：本地逐方向计算给定重建向量和高斯参数的 loss，另计算给定投影上的目标注意力。没有训练 CVAE 或生产双塔；两方向调用该公式后由实际训练器求和。
- [OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking](../../recommendation-components/2611.40289-omniprerank/README.md)：以共享早期计算和完整隐藏状态交接，把粗排浅层与截断后的精排深层接成渐进计算；本地只实现状态续算、缓存失效与整包回退，不是生产粗精排服务。

## 内容理解、审核与风险控制

### 内容理解与语义表征
- [CAMIE: Co-Engagement-Aware Multimodal Item Embeddings for Snap Dynamic Product Ads Retrieval](../2608.30255-camie/README.md)：用共同互动商品对训练对称多模态向量，使内容表征同时保留用户旅程中的行为相似性。
- [Multimedia Asset Personalization via Multimodal Embeddings at Netflix](../2608.18322-netflix-mediafm/README.md)：把冻结多模态 embedding 接入统一资产双塔，并用查询相似度增强搜索画布打分。
- [DME](../2608.02148-dme/README.md)：以对比预训练建立统一向量空间，再用 typed latent reasoning 和双向重建保留检索相关的细粒度多模态证据。
- [GALA: Generative Aligned Learning for Adaptive Multimodal Representation in the Taobao Shangou Recommender System](../2607.29213-gala/README.md)：通过三元组预训练、GRPO 行为对齐和 ID/多模态门控形成可部署表示。
- [FLUID](../2605.21832-fluid/README.md)：把直播内容切片量化为两级 LUCID，以内容表示替代生命周期很短的候选 ID。
- [MM-LLM](../2605.09338-mm-llm/README.md)：把图像、视频等内容转换为 caption/token 特征，再注入推荐模型增强内容理解。
- [TagLLM: A Fine-Grained Tag Generation Approach for Note Recommendation](../2603.21481-tagllm/README.md)：用用户兴趣手册约束细粒度多模态标签，并把生成能力蒸馏到小模型。
- [PinCLIP](../2603.03544-pinclip/README.md)：把图文对比学习与 Pin-Board 共现邻居目标结合，改善 fresh 内容表示。
- [IDProxy](../2603.01590-idproxy/README.md)：把多模态内容先对齐到 item-ID 协同空间，再通过多层 proxy 与 gate 接入排序。
- [RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](../2602.12593-rq-gmm/README.md)：以残差高斯混合量化替代硬聚类，用概率语义 ID 增强多模态 CTR。
- [SARM: LLM-Augmented Semantic Anchor for End-to-End Live-Streaming Ranking](../2602.09401-sarm/README.md)：离线 MLLM 生成语义 anchor，轻量非对称模块注入直播排序。
- [MIM](../2502.00321-mim/README.md)：以遮盖多模态预训练和内容兴趣感知 SFT 对齐内容与协同空间。
- [PRECISE](../2412.06308-precise/README.md)：联合 LLM 语义 token 与协同 ID，并针对冷启动内容进行序列预训练。

### 相关性审核与数据质量
- [LLM-based User-Product Relevance Evaluation for DPA](../2610.14550-snap-dpa-relevance/README.md)：通过SID与事件分层意图、人工业务对齐的准则和教师学生蒸馏构建相关性judge，再分别按用户-候选对与用户等权聚合。**成本过高，暂不复现；待验收，未注册可执行入口。**
- [ASARL](../2607.26593-asarl/README.md)：以 Reason、Critic 和 Gen Agent 审核、修复长尾 relevance 数据，再蒸馏到线上 student。
- [CORE](../2607.24417-core-relevance/README.md)：把 High/Mid/Low 相关性拆成级联边界，用 step-GRPO 训练 reasoning 后蒸馏给在线审核/排序头。
- [MESH](../2607.12392-mesh/README.md)：通过异构塔与 residual gated bias correction 防止 fresh/tail 内容信号被头部样本淹没。
- [Cluster GOOBS](../2607.00448-cluster-goobs/README.md)：用在线聚类感知采样扩大训练覆盖，降低头部内容对数据分布的支配。

### 隐私、策略约束与风险控制
!!! note "审核风控覆盖边界"
    当前实现主要覆盖相关性审核、训练数据质量、隐私受限特征与策略约束；内容安全、
    作弊/欺诈和广告合规仍是明确缺口，不能用相关性模型冒充已实现。

- [SIRF](../2609.11752-sirf/README.md)：通过 EntiGraph、MAGA 与账户级 CoT 合成长尾规则训练数据，把 trigger/exemption 关系内化进风控模型并按 P95 门槛出 verdict。
- [RAMP](../2607.17473-ramp/README.md)：训练个性化/公共双路径，并用 feature mask 与预测对齐适配隐私受限和字段缺失流量。
- [UAME](../2607.17092-uame/README.md)：显式建模多目标不确定性和标签冲突，降低高分歧样本对排序策略的风险。
- [Causal Retrieval](../2607.14161-causal-retrieval/README.md)：用 doubly-robust uplift 同时评估触发候选源的增量收益与调用成本，控制无效干预。
- [Proximity Features](../2607.12246-proximity-features/README.md)：以隐私合规的群体地理特征服务匿名用户，避免依赖持久用户 ID。

## Serving 与研究基础设施

### 特征评估与退役
- [FORTE](../2610.13806-forte/README.md)：用类型约束的配对扰动、跨时间窗多目标门槛和真实重训选择可退役特征，再审计依赖消费者的移除顺序。

### 自主研究与反馈闭环
- [Fast, Cheap, and Faithful: A Regional Sandbox for Autonomous RecSys Research](../../recommendation-components/2612.30146-regional-sandbox/README.md)：保留一个相对封闭地区的所有观看记录，可以在缩小数据规模时保住同一视频的共同观众。论文保留生产架构与特征，线上消费流式数据，离线复用预处理快照。
- [EvoSkillRec](../2609.34552-evoskillrec/README.md)：把推荐结构拆成带类型的可执行 skill genome，只将 validation 改善的组合晋级到可复用技能库。
- [EvoPilot](../2609.21257-evopilot/README.md)：把 shared base、数据、评测器与有效输出深度固定成比较协议，只接纳经产物校验和人工审核的 treatment 结论。
- [AutoLR: Automating the Path from Research to Launch Review in Industrial Recommender Systems](../2609.04871-autolr/README.md)：以多专家评审、证据加权预算和确定性晋级门串联研究、实验与上线评审。
- [CORAL](../2609.02730-coral/README.md)：在预算与执行约束下让 LLM 连续提出推荐配置，并以最近实验记忆和生产反馈驱动下一轮优化。
- [RecEvolve](../2609.01622-recevolve/README.md)：以知识库驱动候选提案、隔离实验、critic gate、冠军继承和回滚，形成可审计的推荐自主进化闭环。

### Serving / efficiency
- [Optimizing Effective Training Time for Large-Scale Recommendation Systems](../2610.02057-effective-training-time/README.md)：把 wall time 拆为真正消费新数据的训练时间与初始化、编译、checkpoint、发布和恢复损耗，并按 owner 定位。
- [ROCS](../2607.27744-rocs/README.md)：请求表征只计算一次，候选相关交互延后并批量执行；本地同时报告排序质量和进程内候选评分吞吐。
- [Memory Layer](../2607.25110-memory-layer/README.md)：把 cache 纳入模型训练，以 eta=1 writeback 和 always-on 属性表征消除训练服务偏差与冷启动缺口。
- [Prompt Generation](../2607.11326-prompt-generation/README.md)：训练和 serving 共享特征配置，并通过 event replay 与 token compression 控制延迟。
- [NOVA](../2606.27243-nova/README.md)：用四级验证、失败方向和 architecture gradient 提高自动架构进化的有效通过率。
- [RankGraph-2](../2606.18379-rankgraph2/README.md)：离线预计算 popularity-corrected PPR 并用 cluster index 压缩线上图召回。
- [EvoRec](../2606.28368-evorec/README.md)：把历史实验蒸馏为可复用 skill memory，使自动研究方法本身跨代进化。
- [Pinterest Complementary LLM Predictor](../2605.27856-pinterest-ads-llm/README.md)：离线批量生成 advertiser prior，线上作为传统候选生成的补充信号。
- [UniVA](../2605.05803-univa/README.md)：按请求构造个性化 trie，并用 value-guided beam search 约束有效广告路径。
- [CS3](../2604.19269-cs3/README.md)：在保持双塔 ANN 兼容的前提下，以循环修正、跨塔同步和教师协同补充交互能力。
- [LWGR](../2605.18771-lwgr/README.md)：在 nearline 阶段缓存世界知识，线上只执行轻量 cross-attention 融合。
- [SIGMA](../2602.22913-sigma/README.md)：使用 prefix-local item retrieval 和 nearline U2I 控制生成检索成本。
- [Vectorizing the Trie: Efficient Constrained Decoding for LLM-based Generative Retrieval on Accelerators](../../recommendation-components/2602.22647-static-constraint-decoding/README.md)：将合法 item-token 前缀树离线转换为 CSR 状态迁移，解码时用向量化候选抽取与早层 dense lookup 在设备内更新 beam。实现保留 log-softmax 后掩码和父 beam 状态重排；只验证有限公开 ID 约束，不把确定性 ID 编码称为学得的语义 ID，也不宣称线上收益。
- [S-GRec](../2602.10606-s-grec/README.md)：LLM judge 只在训练期调用，线上仅部署轻量 SID generator。
- [OneTrans](../2510.26104-onetrans/README.md)：在多场景间共享因果 Transformer，并复用 KV cache 加速线上推理。
- [OneRec-V2](../2508.20900-onerec-v2/README.md)：用 lazy decoder 和并行策略降低生成式推荐延迟。
- [RADAR](../2506.07261-radar/README.md)：将高成本全排序移到请求后异步执行，并缓存为下一请求召回候选。
- [LONGER](../2505.04421-longer/README.md)：通过 token merge、混合注意力和缓存降低超长序列 serving 成本。
- [MSD](../2412.06860-msd/README.md)：把 teacher 知识蒸馏到小模型，并以 LoRA 与缓存表征控制 CTR serving 成本。
- [BAHE](../2403.19347-bahe/README.md)：缓存原子行为的浅层编码，只在线执行高层序列聚合。
- [BEQUE](../2311.03758-beque/README.md)：将检索反馈放在离线训练阶段，线上只保留轻量 query 生成。
- [M6-Rec](../2205.08084-m6rec/README.md)：冻结大部分预训练语言模型，仅用 option-adapter 适配推荐任务。

### 广告与商业决策
- [BAFF](../2609.08725-baff/README.md)：用广告排名差和出价差的双轴过滤，降低 RTB A/B 对侧策略造成的训练日志干扰。
- [PinDCO](../2609.11943-pindco/README.md)：组件专塔预测创意增量分数，PAM 对创意尺寸施加整页像素惩罚，并结合候选预筛和探索反馈。
- [CADET: Context-Conditioned Ads CTR Prediction With a Decoder-Only Transformer](../2602.11410-cadet/README.md)：以候选后上下文条件化的 Decoder-only Transformer 统一广告 CTR。
- [ML-DCN: Masked Low-Rank Deep Crossing Network Towards Scalable Ads Click-through Rate Prediction at Pinterest](../2602.09194-ml-dcn/README.md)：用可学习 mask 与低秩交叉扩大 DCN 容量并保持线上成本中性。

### 召回、触发与多通道路由
- [Beyond Co-purchase Relation: Evolution of Complementary Recommendations at Allegro](../2609.05063-allecompanion/README.md)：用 ComCat 互补类别图、类别约束双塔和 Category Adapter 过滤共购噪声。
- [SetMIR: Multi-Interest Retrieval as Set Prediction](../2608.30251-setmir/README.md)：把多兴趣召回改写为集合预测，以 presence gate 和 query-level NMS 动态减少重复 ANN 请求。
- [CAPTS: Channel-Aware, Preference-Aligned Trigger Selection for Multi-Channel Item-to-Item Retrieval](../2602.12564-capts/README.md)：以价值感知匹配和跨渠道自适应路由选择 I2I 召回 trigger。
- [Applying Embedding-Based Retrieval to Airbnb Search](../2601.06873-airbnb-ebr/README.md)：用旅程级检索和多阶段排序统一 Airbnb 的体验推荐链路。

### 多任务学习与多目标优化
- [FLVM](../2609.32839-flvm/README.md)：以受限混杂基线、停止梯度和固定稀疏路由共同学习观看、点击、喜欢和讨厌，避免直接把单一行为当作用户价值。
- [SMES: Towards Scalable Multi-Task Recommendation via Expert Sparsity](../2602.09386-smes/README.md)：用渐进式稀疏路由和去重执行，为不同任务动态分配专家容量。
- [Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](../2601.20215-easq/README.md)：用独立 LoRA 与多任务路径把稀疏问卷满意度接入持续在线学习。

## 广告与商业决策


### 空间外部性与分配
- [Online Advertising with Spatial Interactions](../../recommendation-components/2602.12481-spatial-ads/README.md)：实现分组伪圆盘真实LP松弛、x/3独立采样和原式二次稀释，核验组互斥及中心不被覆盖。不包含全广告匹配约化、支付或PTAS，不冒称18近似端到端复现；理论论文没有完整训练实验，不伪造高成本理由。

### 约束分配与在线优化
- [RADA: Residual-Aware Dual Adaptation for Online Traffic Allocation in E-Commerce](../../recommendation-components/2612.01571-rada/README.md)：外部pCTCVR与机会成本上的折扣guardrail/影子调分、postbatch逐坐标AMSGrad和raw履约欠账/time-to-go校正；不是完整流量系统。

## 其他工业组件


### 大模型能力与推荐融合
- [From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation](../../recommendation-components/2611.26096-lser-serving/README.md)：LSER在双塔召回的用户侧融合会话、较长期历史、请求特征与可选LLM语义向量。较重encoder异步nearline计算，在线请求只读取已完成向量并融合/ANN检索。LLM路径并不替代BERT4Rec式encoder，而提供同一时间窗口的补充语义视角。 只实现显式事件的point-in-time切分与已完成缓存向量选择。调用方必须先将events/records隔离为同一user并完成资格过滤与catalog映射；本接口没有user_id权限隔离，不是完整生产防泄漏系统。缺必需向量时显式要求外部cold-start；LLM缺失或关闭时需外部兼容baseline fusion，不能自动改变治疗模型的输入维度。按最大as_of选择和丢弃不完整LLM pair是本地handoff保护约定，不是论文规定的TTL或具体fallback算法。没有BGE/Qwen encoder、16层decoder、InfoNCE训练、私有label receipt、真实embedding store、ANN或模型冷启动。绝不生成假向量，encoder_calls始终为0；这是L0接口而非召回能力。
- [OneLatent: Latent Reasoning for Efficient Foundation Recommendation Models](../../recommendation-components/2610.30675-onelatent/README.md)：用探索/评价/归因三视角监督、三阶段latent-token对齐和活跃度课程训练，将在线生成缩为三层SID；异步缓存避开请求关键路径。正文量化A/B与全流量部署符合工业证据门槛；完整实验成本过高，不复现（审查 DONE）。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

### 召回与匹配
- [PAIR: Preference-Aligned Intent Retrieval for Premium People Recommendation at LinkedIn](../../recommendation-components/2610.30941-pair/README.md)：通过曝光条件偏好对比目标、可学习位置历史注意力和归一化加性融合建模职业社交互补意图。本地仅实现可独立验证的向量/损失组件；原8GPU私有数据完整实验成本过高，不复现（审查 DONE）。

### 训练目标与决策优化
- [COTTI: Contrastive Training and Time-Aware Inference for Robust Industrial Recommendation under Promotional Drift](../../recommendation-components/2611.22597-cotti/README.md)：COTTI把训练时历史偏好连续性和上线时促销概率修正分开。CPC比较同一用户常态/促销双视图并用可微门控调节一致性；RW按相对历史距离重加权但截断其梯度；ABA在冻结预测器的logit上添加事件强度与预测头方差决定的有界修正。 本地边界：本地只运行CPC/RW/ABA张量；没有历史构造、缺失常态视图回退或服务融合策略。保留paid-item新类目召回下降的作者负结果，不能拿整体AUC覆盖探索代价。
- [ELBO_TDS: Temporal Distribution Shift Generalization for Industry-Scale Recommender Systems](../../recommendation-components/2511.21032-elbo-tds/README.md)：ELBO-TDS假设短期变化围绕相对稳定的用户/商品因素发生。它不只对齐增广表示：固定单位方差的encoder后验经重参数采样，decoder保留个体特征，跨视图prior约束抑制暂态噪声；任务预测只用原始观测的确定性均值。统计特征做分桶邻域扰动，序列随机mask，类别embedding dropout，再用全局特征选择限制增广强度。 本地L1只实现Eq3–7/Algorithm1的小型双encoder/decoder与dot-product预测器、单位高斯重参数采样和slot级增广。输入为调用者给定的分桶ID或已嵌入浮点slot：不读取生产特征或学习真实稳定因素。slot选择、各slot独立mask、MSE的元素均值是显式本地配置；没有完整字段embedding/dropout分组、时序增量trainer、MMoE、私有排序链路或公开benchmark效果比较。

### 检索与匹配
- [From Relevance to Utility: Rubric Alignment in Yuanbao Search](../../recommendation-components/2611.22503-yuanbao-rubric/README.md)：传统逐文档相关性不等于给下游推理提供有用证据。元宝先生成查询特定的加权正向标准和扣分标准，用蒸馏标签统一训练召回与四头排序，再用集合奖励训练选择器。低于组均值的轨迹并不接受负优势惩罚，而是按奖励差蒸馏组内最佳轨迹。 本地边界：没有运行 rubric 生成、DeepSeek judge、Qwen 编码器或真实搜索。诊断检查最佳轨迹有蒸馏梯度、失败轨迹没有模仿梯度、奖励不反传、padding 梯度为零；它们不是答案准确率。
- [IntentFlow: An Intent-Driven Real-Time Multimodal Search System with Image-Text Queries at Xiaohongshu](../../recommendation-components/2611.20448-intentflow/README.md)：相同图片上的找同款、找搭配和问使用信息需要不同证据，纯视觉相似性不足。IntentFlow将意图层级、可验证三档相关性、agentic数据构造、多模态检索和意图条件重排统一起来。索引固定后只在查询侧进行高层LoRA与六专家残差投影，避免全库重算。 本地边界：输入仅为外部融合特征和候选分数；没有用规则假装0.8B意图识别器，也未实现完整LoRA/VLM、agentic核验或NDCG权重训练链。文档输入在诊断中保持不变，不意味着语义召回已提升。

### 研究与服务闭环
- [Cost-Aware Agentic Feature Optimization System for Fleet-Scale Ranking Models](../../recommendation-components/2611.26531-fleet-feature-optimization/README.md)：Meta把特征创建、FI估计、跨任务Pareto分层、多来源混合和有约束搜索连成fleet级流程。LLM提出假设，确定性工具验证；每个模型同时面对自身serving限制和跨模型共享的上游pipeline预算。另一个模型已经使用某特征时，新增使用不一定新增pipeline成本。 仅实现Pareto层、显式quota混合、集合依赖pipeline差值、删除/同类别补回原语和已完成validation trial准入。FI、成本oracle、删除顺序、训练与资源测量都为外部输入。不运行LLM feature proposer、FI估计、异步研究搜索或生产发布；这是CPU机制合同，不是完整Agent优化系统。
- [MARS Technical Report](../../recommendation-components/2611.24006-mars-fapo/README.md)：MARS让近线0.6B策略为用户产生跨召回、粗排、精排和重排的七维配置，经校验后缓存，在线始终不等待LLM。SFT建立合法格式，FAPO把偏好比较集中到实际不同的动作值token，最后GRPO在沙箱回放和冻结奖励模型上继续优化。正文版权行为Taobao，贡献者按名字母排序，不虚构个人一作机构。 本地边界：本地只实现posterior启发式权重、弱证据翻转规则与FAPO张量损失；没有0.6B生成、字段tokenizer、SFT/GRPO、Sandbox、奖励模型、iGraph缓存或实时推荐。结构token仍有生成梯度，rejected非动作token没有偏好梯度。
- [MLE Agents: Autonomous ML Engineering in Large-scale Recommendation Systems](../../recommendation-components/2611.23910-mle-agents/README.md)：Meta把提假设、改代码、训练和读指标组成有人监督的模型研发循环。2.0每轮名义上并行七个候选和一个方差探针，使用与线上影响校准过的加权NE，而不是只追逐点击AUPRC。失败块名单、结构化输出和只回传近期未采纳赢家控制上下文陈旧；最终模型仍由工程师审核并独立做线上实验。 本地边界：本地只执行目标与完成/准入接口。没有运行Claude研究调用、候选代码生成、私有数据分布式训练或线上A/B，也没有新增可执行Evolve搜索策略。合成输入不代表Meta模型指标。

### 排序网络与长序列
- [DNA: Unlocking Depth Scaling in CTR Models](../../recommendation-components/2611.25659-dna/README.md)：DNA把请求U与历史S组成候选无关的双流：每层请求和候选F分别读取同一组历史K/V，随后历史token再反向读取刚更新的U。这样下一层看到的是受当前请求塑形的历史，而不是每层重投影同一S0。请求与历史状态可在同一请求的所有候选间共享。 实际执行小型可微attention、组特异投影、token特异SwiGLU、composite请求投影及D-1次update；比较同缓存逐候选/批量结果，检查padding不影响分数、请求确实改变S、history/request梯度与backward有限性。score返回logits而不是点击概率，Eq13的sigmoid用BCEWithLogits稳定合并；本地QKNorm为逐head L2归一化乘可学习缩放。维度和层数缩小，输入是显式生成token，不含HHFT tokenizer、私有CTR训练、512维生产模型、线上服务或吞吐测量。fixture BCE只表示数值链路，不表示CTR能力。
- [X-split Argus: Learning Reusable History Tokens for Efficient CTR Prediction](../../recommendation-components/2611.24283-xsplit-argus/README.md)：将候选无关的旧历史压成因果编码器末K个状态，在线只编码最近M个事件；候选token再对两段记忆做cross-attention。离线缓存是服务时的执行安排，不是训练时detach压缩器。点击监督头与原始logit的L1蒸馏头共享历史表示，但上线只使用监督头。 本地边界：输入是显式小型事件/候选特征；未训练teacher或复现词表、每日缓存、RTB数据和生产服务。负控改目标/未来反馈保持预测不变；KD反传到compressor，但不能据此推断NE或ACV收益。

### 内容理解、审核与风险控制
- [Antom 3-in-1 Transformer: A Payment Foundation Model](../../recommendation-components/2611.25403-antom-3-in-1/README.md)：Antom把用户/卡/设备历史、当前交易字段和滚动用户图分开编码，再用任务query、共享注意力与稀疏专家做多任务融合。序列先做prefix-future对比，图先做视图对比及关系计数重建；下游图encoder冻结，图表示离线生成并按交易时间查询，其余主要模块在线打分。 只收录经核对的生产证据、方法边界、原图和成本；没有本地模型、训练/推理代码、metrics、GPU回执或Evolve operator。公开IBM/图benchmark的存在不补全缺失配置和私有训练链路；不以小型拼接/MLP冒充7B支付基础模型。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

### retrieval-matching
- [LARF: Learning-aligned Reasoning Framework for Search Relevance](../../recommendation-components/2611.32125-larf/README.md)：三阶段相关性学习：label-conditioned多agent CoT只构造SFT训练target；DGRPO结合五维ordinal奖励、query内排序一致性、外部规则一致性和terminal六digit margin；双head联合分类/生成目标后仅分类路径服务。

### 广告与商业决策
- [CutAgent: Creative-Gene-Driven Planning and Experience-Guided Self-Refinement for High-CTR E-commerce Advertising Video Creation](../../recommendation-components/2611.22418-cutagent/README.md)：CutAgent把多模态商品理解与可靠视频制作拆为GeneAgent和VideoAgent，以结构化creative gene连接。Gene规定narrative units和配音／音乐／脚本规则；前者经高CTR SFT和CTR-level GRPO学习规划，后者展开分镜并检索商品素材、做TTS/BGM和渲染，再只修复带时间证据的缺陷。 本地边界：本篇review-only，完整实验成本过高，不复现（审查DONE）。70K商品每件90–120clips、多模态teacher、8B训练／检索、TTS与渲染、397Bjudge及真实流量均未运行；不下载资源，不编造creative-gene规划器、素材检索或本地CTR。固定v1没有核实本篇作者仓库，FireRed等第三方baseline代码不算CutAgent开源。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

### 序列与图结构
- [TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design](../../recommendation-components/2511.21095-tesr/README.md)：保留生产双塔，按action的author-ID EIM与候选到共享历史的HSTU-derived交互互补；历史请求级复用，fusedkernel与Inductor降低中间流量/重复工作。Basic真实生产A/B提升已核，Advanced结果仅属于混合launchpackage；本地仅文献审查。 **私有资产缺失，不复现（审查 DONE）；成本未知，无可执行入口。**

### hybrid retrieval
- [Consensus-Anchored Expansion for Noise-Resilient Re-ranking](../../recommendation-components/2612.27849-agre-rank/README.md)：论文先用稀疏与稠密检索结果的一致性选出锚点，再按加权质心扩展查询，最后用原查询方向的几何门控过滤候选。

## 召回与匹配


### 召回、触发与多通道路由
- [CEMA: Cross-Entity Multimodal Alignment for Local-Life Note Retrieval at AMAP](../../recommendation-components/2612.18101-cema/README.md)：按正例的同类型与 POI 排除规则选出四负例，然后按事件权重、独立分母和组数计算对比目标。
- [Approximate Reverse Indexing for Ephemeral Content Retrieval](../../recommendation-components/2612.00284-ari-reverse/README.md)：CPU 只输入小型固定嵌入、列表和显式结束/已看身份；精确 cosine 代替 ScaNN。实际测试核对扇出、去重、乘积、过滤、VCD/CCD；不模拟 TTL 服务或用户流量。
- [From Waste to Discovery: Recycling High-Scored Unexposed Candidates in Taobao Feed Recommendation](../../recommendation-components/2611.05997-ured/README.md)：从排序器已打分但未展示的候选中按会话保留高分项，聚合后按时间去重，再按近期曝光类目和商品去重筛选。本地仅验证时间、截断与过滤顺序。

### 招聘匹配与多任务学习
- [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](../../recommendation-components/2612.04106-job-person-multitask/README.md)：共享4B加LoRA、三独立任务样本、六教师标签融合后SFT/GSPO课程；仅review-only，保留globalAB不显著与posthoc限制。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

### 相关性标注与评测
- [From Relevance to Utility: Yuanbao Search for LLM Agents](../../recommendation-components/2612.29115-yuanbao-utility/README.md)：实现新稿文档与集合效用 Eq. (1)–(9) 的确定性运算，沿用调用者提供的合格证据状态。
- [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance](../../recommendation-components/2612.03806-real-labeling/README.md)：真实REAL含KB/独立Query-Item分析、低置信度替代标签复核、人工错误驱动rubric演化；本地仅Eq6行业混淆格与Algorithm1外部validated-subset簿记。生产11天teacher新标签/蒸馏student干预收入+1.11%、top8badcase下降3pp，扩量与质量不能隔离归因。

### 生成式召回与意图条件
- [One Model, Two Query Worlds: Unifying Keyword and Natural-Language Query Understanding at NetEase Cloud Music](../../recommendation-components/2612.16518-music-onemodel/README.md)：按前五条扩展路径的去重检索并集、真实消费权重和字段护栏给奖励，组优势按有效轨迹求解，裁剪与 KL 只读扩展掩码。
- [GRAM-RR: Generative Rationale Alignment for Multi-Intent Retrieval and Ranking in E-commerce Search](../../recommendation-components/2612.12974-gram-rr/README.md)：固定 v1 按请求排除全部点击的负例并集，逐保留商品计算对比对齐和无温度 RPA；作者生产 A/B 单列。
- [BAD: Backtracking Autoregressive Decoding in Generative Recommendation](../../recommendation-components/2612.07775-bad-backtrack/README.md)：输入合法子节点上归一化的 p 与严格正 q；检查平稳方程、质量守恒及反例排序。没有学习回退头、构造语义 ID 或运行 beam search。
- [RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval](../../recommendation-components/2612.03359-rlef-retrieval/README.md)：CPU 输入完整固定排序、目标权重和外部格式计数，执行 DR-DCG、固定 z 归一化、格式罚项及中心化；不加载生产 encoder、私有日志或策略。

## 生成式推荐与语义ID


### 持续学习与公共评测
- [KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation](../../recommendation-components/2611.16795-kuairec-v2-protocol/README.md)：明确按用户逐日leave-one-out为validation，FullMonth按每日验证实例数加权，并用每请求一份召回列表评价所有行为子集。本地只有有限协议接口，无官方数据、模型或多样性benchmark结果。

### 生成式召回与长尾检索
- [ReSID: Rethinking Long-Tail Retrieval in Generative Recommendation through item Reachability](../../recommendation-components/2611.16404-resid/README.md)：用独立子空间长parallel SID避免残差链误差，完整词表log-prior校准配合prefix log-mean-exp势能引导beam，再按Hamming partial matching排序。本地只实现冻结输入上的有限CPU核，不训练推荐器。

### 生成式召回与意图条件
- [TriGen: A Generative Paradigm for Trigger-Induced Recommendation](../../recommendation-components/2611.16395-trigen/README.md)：固定窗口尾部重复trigger，双条件路径直接读取pristine history，分别pool后逐level路由并用独立PFFN持续调制BOS/已观察prefix。本地无完整encoder-decoder推荐训练，MLP内部两层GELU为明示选择。
