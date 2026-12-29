# 搜广推与 LLM 应用论文与资料索引

本页由统一论文规格生成的 `docs/research-manifest.json` 构建；元数据维护入口是
打包的 `paper.yaml` 和按领域保存的 catalog 规格，不直接编辑生成产物。
背景、架构、公式、原文效果和本地实验请进入独立详情页。

## 论文实现与研究资料

<div class="ar-method-index" markdown>

| 方向 | 方法 | 机构与日期 | 原作者代码 | 本地入口 |
|---|---|---|---|---|
| notification filtering | [Pushes in a Burst Share Their Clicks: Randomized Evidence from a Notification Filter](../../recommendation-components/2612.44087-burst-push/README.md) | Meta，2026-12-28 | 未发现官方代码 | `burst-push`：仅低成本组件，完整实验不复现 |
| SGBC | [SGBC: A Stackelberg Game for Bidding and Charge Correction](../../recommendation-components/2612.44833-sgbc/README.md) | JD.com，2026-12-28 | 未发现官方代码 | `sgbc`：仅低成本组件，完整实验不复现 |
| The Company You Keep | [The Company You Keep: Modeling Product Context for Search Advertising Image Generation](../../recommendation-components/2612.44931-product-context/README.md) | Sun Yat-sen University，2026-12-28 | [原作者入口](https://github.com/JD-GenX/Context_Aware_Gen)；Verified author repository | 计划键 `product-context`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| CoDiA | [When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation](../../recommendation-components/2612.44930-codia/README.md) | Sun Yat-sen University，2026-12-28 | [原作者入口](https://github.com/JD-GenX/CoDiA)；Verified author repository | 计划键 `codia`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| ranking | [The Scalpel Edit: Targeted Weight Editing for LLM Rankers in Tencent Yuanbao Search](../../recommendation-components/2612.40698-scalpel-edit/README.md) | Tencent Yuanbao Team，2026-12-24 | 未发现官方代码 | `scalpel-edit`：仅低成本组件，完整实验不复现 |
| conversion rate | [Beyond the Click Path: Cross-Entry Order Supervision for Conversion Rate Prediction](../../recommendation-components/2612.33820-ceos/README.md) | Meituan，2026-12-21 | 未发现官方代码 | `ceos`：仅低成本组件，完整实验不复现 |
| pathwise credit | [From Sessions to Tokens: Pathwise Credit Assignment for Long-Term User Engagement in Generative Recommendation](../../recommendation-components/2612.35210-s2t-po/README.md) | City University of Hong Kong，2026-12-21 | [原作者入口](https://github.com/Applied-Machine-Learning-Lab/KDD2027-S2TPO)；Verified author repository | 计划键 `s2t-po`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| shopping missions | [Improving Both Active and New Shopping Mission Engagement with Lightweight Interest Modeling](../../recommendation-components/2612.35836-etsy-mint/README.md) | Etsy Inc.，2026-12-21 | 未发现官方代码 | 计划键 `etsy-mint`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| token mixing | [UniMixer-V2: Co-Scaling Feature Interaction and Sequence Modeling in Recommenders](../../recommendation-components/2612.34300-unimixer-v2/README.md) | Kuaishou Technology，2026-12-21 | 未发现官方代码 | 计划键 `unimixer-v2`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| regional sampling | [Fast, Cheap, and Faithful: A Regional Sandbox for Autonomous RecSys Research](../../recommendation-components/2612.30146-regional-sandbox/README.md) | Google，2026-12-18 | 未发现官方代码 | `regional-sandbox`：仅低成本组件，完整实验不复现 |
| hybrid retrieval | [Consensus-Anchored Expansion for Noise-Resilient Re-ranking](../../recommendation-components/2612.27849-agre-rank/README.md) | University of Delaware; Microsoft，2026-12-17 | [原作者入口](https://github.com/Nischal1011/agrerank-retrieval)；Public author source located and linked. | `agre-rank`：仅低成本组件，完整实验不复现 |
| 召回与匹配 | [From Relevance to Utility: Yuanbao Search for LLM Agents](../../recommendation-components/2612.29115-yuanbao-utility/README.md) | Tencent Inc.，2026-12-17 | 未发现官方代码 | `yuanbao-utility`：仅低成本组件，完整实验不复现 |
| RecFormer | [RecFormer: Unified Feature Interaction and Sequence Modeling from Co-Scaling to Industrial Serving](../../recommendation-components/2612.26106-recformer-kd/README.md) | Tencent Inc.，2026-12-16 | 未发现官方代码 | `recformer-kd`：仅低成本组件，完整实验不复现 |
| 搜索、召回与长期价值 | [Where Taste Meets Intent: Relevance-Gated Personalization for Apple Music Search](../../recommendation-components/2612.26242-apple-music-gated/README.md) | Apple，2026-12-16 | 未发现官方代码 | `apple-music-gated`：仅低成本组件，完整实验不复现 |
| 因果推断与长期价值 | [CaVE: Comparable-Value Mixture-of-Experts for Ranking Heterogeneous Conversions](../../recommendation-components/2612.25649-cave-value/README.md) | Walmart Global Tech，2026-12-15 | 未发现官方代码 | `cave-value`：仅低成本组件，完整实验不复现 |
| GCR | [Generative Contextual Ranking: Request-Level Global Optimization of Recommendation Slates](../../recommendation-components/2612.25623-gcr-slate/README.md) | Meta AI，2026-12-15 | 未发现官方代码 | `gcr-slate`：仅低成本组件，完整实验不复现 |
| GameHook | [Hook First, Play Real: Balancing Personalization and Gameplay Fidelity in Game Video Advertising](../../recommendation-components/2612.23903-gamehook-reward/README.md) | University of Science and Technology of China / Kuaishou Technology，2026-12-15 | 未发现官方代码 | `gamehook-reward`：仅低成本组件，完整实验不复现 |
| FiGen | [FiGen: Fine-Grained Generation for Interaction-Enhanced Pre-Ranking in Short-Video Search](../../recommendation-components/2612.22932-figen-cvae/README.md) | Kuaishou Technology，2026-12-14 | 未发现官方代码 | `figen-cvae`：仅低成本组件，完整实验不复现 |
| 语义标识与增量更新 | [TopoSID: Topological Pairwise Alignment for Semantic ID in Generative Recommendation](../../recommendation-components/2612.20909-toposid/README.md) | Zhejiang University，2026-12-13 | 未发现官方代码 | `toposid`：仅低成本组件，完整实验不复现 |
| 标题与展示内容优化 | [Debate, Distill, Deploy: LLM-Generated Product Titles in Web-Scale E-Commerce Advertising](../../recommendation-components/2612.19625-aira-retail-ads/README.md) | Google，2026-12-12 | 未发现官方代码 | `aira-retail-ads`：仅低成本组件，完整实验不复现 |
| multimodal-retrieval | [CEMA: Cross-Entity Multimodal Alignment for Local-Life Note Retrieval at AMAP](../../recommendation-components/2612.18101-cema/README.md) | AMAP, Alibaba Group，2026-12-11 | 未发现官方代码 | `cema`：仅低成本组件，完整实验不复现 |
| generative-retrieval-reasoning | [One Model, Two Query Worlds: Unifying Keyword and Natural-Language Query Understanding at NetEase Cloud Music](../../recommendation-components/2612.16518-music-onemodel/README.md) | NetEase Cloud Music，2026-12-10 | 未发现官方代码 | `music-onemodel`：仅低成本组件，完整实验不复现 |
| RoLGaL | [RoLGaL: Robust Learning for CVR Prediction via Guardrail-Guided Labeling](../../recommendation-components/2612.15876-rolgal-cvr/README.md) | Meta，2026-12-09 | 未发现官方代码 | `rolgal-cvr`：仅低成本组件，完整实验不复现 |
| generative-retrieval-reasoning | [GRAM-RR: Generative Rationale Alignment for Multi-Intent Retrieval and Ranking in E-commerce Search](../../recommendation-components/2612.12974-gram-rr/README.md) | JD.COM，2026-12-08 | 未发现官方代码 | `gram-rr`：仅低成本组件，完整实验不复现 |
| BAD | [BAD: Backtracking Autoregressive Decoding in Generative Recommendation](../../recommendation-components/2612.07775-bad-backtrack/README.md) | Zhejiang University，2026-12-04 | 未发现官方代码 | `bad-backtrack`：仅低成本组件，完整实验不复现 |
| CURE | [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](../../recommendation-components/2612.04785-cure-coupled/README.md) | SK Telecom / KAIST，2026-12-03 | [原作者入口](https://github.com/cpark88/CURE)；[Public author source](https://github.com/cpark88/CURE/tree/5f2359ba4d18f13940f4c527003f5472470b9365); commit and source tree verified. | `cure-coupled`：仅低成本组件，完整实验不复现 |
| slates-business-value | [Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation](../../recommendation-components/2612.04447-shopee-odt/README.md) | Shopee Pte. Ltd.，2026-12-02 | 未发现官方代码 | `shopee-odt`：仅低成本组件，完整实验不复现 |
| 招聘多任务匹配 | [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](../../recommendation-components/2612.04106-job-person-multitask/README.md) | 51job, Inc., Shanghai, China，2026-12-02 | 未发现官方代码 | 资料键 `job-person-multitask`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 检索与匹配 | [REAL: A Rubric- and Evidence-driven Agentic Labeling Framework for Search Relevance](../../recommendation-components/2612.03806-real-labeling/README.md) | Harbin Institute of Technology，2026-12-02 | 未发现官方代码 | `real-labeling`：仅低成本组件，完整实验不复现 |
| RLEF | [RLEF: Reinforcement Learning from Ecosystem Feedback for LLM-Powered Industrial Retrieval](../../recommendation-components/2612.03359-rlef-retrieval/README.md) | Meta Platforms, Inc.，2026-12-02 | 未发现官方代码 | `rlef-retrieval`：仅低成本组件，完整实验不复现 |
| 周期履约 | [RADA: Residual-Aware Dual Adaptation for Online Traffic Allocation in E-Commerce](../../recommendation-components/2612.01571-rada/README.md) | Taobao & Tmall Group of Alibaba，2026-12-01 | 未发现官方代码 | `rada`：仅低成本组件，完整实验不复现 |
| history-ranking-backbones | [Scenario- and Value-Aware Model Scaling for Ad Ranking on Heterogeneous Traffic](../../recommendation-components/2612.00834-moira/README.md) | Tencent Inc.，2026-12-01 | 未发现官方代码 | `moira`：仅低成本组件，完整实验不复现 |
| ARI | [Approximate Reverse Indexing for Ephemeral Content Retrieval](../../recommendation-components/2612.00284-ari-reverse/README.md) | Google LLC，2026-11-30 | 未发现官方代码 | `ari-reverse`：仅低成本组件，完整实验不复现 |
| 生成、排序与冷启动 | [CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking](../../recommendation-components/2611.40710-cc-rankmixer/README.md) | China Mobile / Migu Music，2026-11-30 | 未发现官方代码 | `cc-rankmixer`：仅低成本组件，完整实验不复现 |
| 多阶段排序与混排 | [OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking](../../recommendation-components/2611.40289-omniprerank/README.md) | Alibaba / Taobao & Tmall Group，2026-11-30 | 未发现官方代码 | `omniprerank`：仅低成本组件，完整实验不复现 |
| 生成、排序与冷启动 | [MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services](../../recommendation-components/2611.36946-mt-star/README.md) | Meituan，2026-11-27 | 未发现官方代码 | `mt-star`：仅低成本组件，完整实验不复现 |
| 训练目标与决策优化 | [DuoFormer: Parallel Shared and Task-Specific Modeling for Industrial Multi-Task Recommendation](../../recommendation-components/2611.35395-duoformer/README.md) | Alibaba Group，2026-11-26 | 未发现官方代码 | `duoformer`：仅低成本组件，完整实验不复现 |
| 多阶段排序与混排 | [From Visual Similarity to Exact Match: Joint Mining of Product and User Interactions for VLM Ranking in E-commerce Multimodal Search](../../recommendation-components/2611.35508-rem/README.md) | Taobao & Tmall Group of Alibaba，2026-11-26 | 未发现官方代码 | `rem`：仅低成本组件，完整实验不复现 |
| 生成、排序与冷启动 | [Multi-Modal Causal Disentanglement for Multi-Domain Sequential Audio Recommendation](../../recommendation-components/2611.33628-camar/README.md) | Hangzhou Dianzi University / NetEase Cloud Music; co-first author Pengcheng Li, NetEase Cloud Music，2026-11-25 | 未发现官方代码 | `camar`：仅低成本组件，完整实验不复现 |
| 大模型能力与推荐融合 | [OneQuery: Unified Sequence-to-Structure Generation for Multilingual E-commerce Query Understanding](../../recommendation-components/2611.33653-onequery/README.md) | Xiamen University; co-first author Jiejie Qin, Alibaba Group; Harbin Institute of Technology collaborator，2026-11-25 | 未发现官方代码 | `onequery`：仅低成本组件，完整实验不复现 |
| retrieval-matching | [LARF: Learning-aligned Reasoning Framework for Search Relevance](../../recommendation-components/2611.32125-larf/README.md) | Yuanbao Team, Tencent，2026-11-24 | 未发现官方代码 | `larf`：仅低成本组件，完整实验不复现 |
| 多任务与联合建模 | [LazUnirec: Unifying Retrieval and Ranking in Multi-scenario Industrial Recommendation](../../recommendation-components/2611.32590-lazunirec/README.md) | Alibaba International Digital Commerce Group，2026-11-24 | 未发现官方代码 | `lazunirec`：仅低成本组件，完整实验不复现 |
| 研究与服务闭环 | [Weight Coding: Evolving Web-Scale Recommenders through Direct Weight Edits with LLM Agents](../../recommendation-components/2611.29613-weight-coding/README.md) | Pinterest，2026-11-22 | 未发现官方代码 | `weight-coding`：仅低成本组件，完整实验不复现 |
| DCDN | [Deep Cross-Division Network for Product-and-Ratio Feature Interactions in Industrial Ranking](../../recommendation-components/2611.27514-dcdn-cross/README.md) | AI VK / Lomonosov Moscow State University，2026-11-20 | [原作者入口](https://github.com/rw404/DCDN)；[Public author source](https://github.com/rw404/DCDN/tree/fcc5926db2a7a4ca1683340e4d4bc930b7d29ccb); commit and source tree verified. | `dcdn-cross`：仅低成本组件，完整实验不复现 |
| 内容理解、审核与风险控制 | [Antom 3-in-1 Transformer: A Payment Foundation Model](../../recommendation-components/2611.25403-antom-3-in-1/README.md) | Ant International，2026-11-19 | 未发现官方代码 | 计划键 `antom-3-in-1`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 研究与服务闭环 | [Cost-Aware Agentic Feature Optimization System for Fleet-Scale Ranking Models](../../recommendation-components/2611.26531-fleet-feature-optimization/README.md) | Meta, Inc.，2026-11-19 | 未发现官方代码 | `fleet-feature-optimization`：仅低成本组件，完整实验不复现 |
| 排序网络与长序列 | [DNA: Unlocking Depth Scaling in CTR Models](../../recommendation-components/2611.25659-dna/README.md) | Alibaba Group，2026-11-19 | 未发现官方代码 | `dna`：仅低成本组件，完整实验不复现 |
| 大模型能力与推荐融合 | [From Sessions to Serving: Integrating LLM-Based Embeddings into Retrieval for Production Content Recommendation](../../recommendation-components/2611.26096-lser-serving/README.md) | Autodesk，2026-11-19 | 未发现官方代码 | `lser-serving`：仅低成本组件，完整实验不复现 |
| 研究与服务闭环 | [MARS Technical Report](../../recommendation-components/2611.24006-mars-fapo/README.md) | Taobao，2026-11-18 | 未发现官方代码 | `mars-fapo`：仅低成本组件，完整实验不复现 |
| 研究与服务闭环 | [MLE Agents: Autonomous ML Engineering in Large-scale Recommendation Systems](../../recommendation-components/2611.23910-mle-agents/README.md) | Meta Platforms，2026-11-18 | 未发现官方代码 | `mle-agents`：仅低成本组件，完整实验不复现 |
| 排序网络与长序列 | [X-split Argus: Learning Reusable History Tokens for Efficient CTR Prediction](../../recommendation-components/2611.24283-xsplit-argus/README.md) | 固定v1未列一作机构（不由其他作者邮箱推断），2026-11-18 | 未发现官方代码 | `xsplit-argus`：仅低成本组件，完整实验不复现 |
| 训练目标与决策优化 | [COTTI: Contrastive Training and Time-Aware Inference for Robust Industrial Recommendation under Promotional Drift](../../recommendation-components/2611.22597-cotti/README.md) | Alibaba Group，2026-11-17 | 未发现官方代码 | `cotti`：仅低成本组件，完整实验不复现 |
| 广告与商业决策 | [CutAgent: Creative-Gene-Driven Planning and Experience-Guided Self-Refinement for High-CTR E-commerce Advertising Video Creation](../../recommendation-components/2611.22418-cutagent/README.md) | JD.com / Tsinghua University，2026-11-17 | 未发现官方代码 | 资料键 `cutagent`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 检索与匹配 | [From Relevance to Utility: Rubric Alignment in Yuanbao Search](../../recommendation-components/2611.22503-yuanbao-rubric/README.md) | Tencent，2026-11-17 | 未发现官方代码 | `yuanbao-rubric`：仅低成本组件，完整实验不复现 |
| 检索与匹配 | [IntentFlow: An Intent-Driven Real-Time Multimodal Search System with Image-Text Queries at Xiaohongshu](../../recommendation-components/2611.20448-intentflow/README.md) | Xiaohongshu，2026-11-16 | 未发现官方代码 | `intentflow`：仅低成本组件，完整实验不复现 |
| 生成式推荐与语义ID | [KuaiRecV2: Benchmarking Large-Scale Continual Learning for Diversified and Multi-task Recommendation](../../recommendation-components/2611.16795-kuairec-v2-protocol/README.md) | University of Science and Technology of China，2026-11-12 | [原作者入口](https://github.com/cxli2333/KuaiRecV2)；论文链接作者仓库，但2026-11-15GitHubAPI404，未核实可访问实现/数据、license/SHA，未下载或接入官方benchmark。 | `kuairec-v2-protocol`：CPU 评测接口，不执行模型 |
| 生成式推荐与语义ID | [ReSID: Rethinking Long-Tail Retrieval in Generative Recommendation through item Reachability](../../recommendation-components/2611.16404-resid/README.md) | Alibaba International Digital Commerce Group，2026-11-12 | [原作者入口](https://github.com/Gabriel-reina/ReSID)；原作者公开Apache-2.0仓库已核；工业数据与生产服务未开放。 | `resid`：仅低成本组件，完整实验不复现 |
| 生成式推荐与语义ID | [TriGen: A Generative Paradigm for Trigger-Induced Recommendation](../../recommendation-components/2611.16395-trigen/README.md) | Alibaba International Digital Commerce Group，2026-11-12 | 未发现官方代码 | `trigen`：仅低成本组件，完整实验不复现 |
| 重排与混排 | [Beyond Independent Predictions: Learning the Browsing Journey for Sequence-Level Re-ranking](../../recommendation-components/2611.07591-ice/README.md) | Alibaba Taobao & Tmall Group，2026-11-05 | 未发现官方代码 | `ice`：仅低成本组件，完整实验不复现 |
| 召回 | [From Waste to Discovery: Recycling High-Scored Unexposed Candidates in Taobao Feed Recommendation](../../recommendation-components/2611.05997-ured/README.md) | Alibaba Taobao & Tmall Group，2026-11-04 | 未发现官方代码 | `ured`：仅低成本组件，完整实验不复现 |
| 重排与混排 | [OneTrans-GSR: A Generative Slate Ranking Paradigm Unifying Reranking and Mix-Ranking with One Autoregressive Transformer](../../recommendation-components/2611.04720-onetrans-gsr/README.md) | ByteDance，2026-11-03 | 未发现官方代码 | `onetrans-gsr`：仅低成本组件，完整实验不复现 |
| 生成式召回 | [ReuseGR: Offline–Online Decoupled Generative Retrieval via Adaptive Prefix Reuse](../../recommendation-components/2611.04259-reusegr/README.md) | Xidian University，2026-11-03 | 未发现官方代码 | `reusegr`：仅低成本组件，完整实验不复现 |
| 本地搜索 | [SPADE: Spatiotemporal Preference Alignment and Diversity Enhancement for Local Search](../../recommendation-components/2611.04662-spade-local-search/README.md) | Meituan，2026-11-03 | 未发现官方代码 | `spade-local-search`：仅低成本组件，完整实验不复现 |
| 召回 | [WeSearch: A Unified Model-Centric Retrieval Framework for WeChat Search](../../recommendation-components/2611.00530-wesearch/README.md) | Tencent，2026-10-31 | 未发现官方代码 | `wesearch`：仅低成本组件，完整实验不复现 |
| 多目标蒸馏 | [KL-MOPD: Discrepancy-Aware Multi-Objective On-Policy Distillation for Generative Recommendation](../../recommendation-components/2610.36973-kl-mopd/README.md) | Zhejiang University，2026-10-27 | [原作者入口](https://github.com/Yandorn/KL-MOPD)；作者正文链接仓库可访问，固定28d9bcbd8fc9f5ccaa52def5db77d4c34bade965；本地独立据公式实现，不复制上游 | `kl-mopd`：仅低成本组件，完整实验不复现 |
| 多模态生成式搜索 | [PailitaoMMSearch2.0 Technical Report: Scaling Generative Retrieval to Unified End-to-End Multimodal Search](../../recommendation-components/2610.36958-pailitao-mmsearch2/README.md) | Taobao & Tmall Group of Alibaba，2026-10-27 | 未发现官方代码 | 计划键 `pailitao-mmsearch2`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 生成式召回 | [PinGER: Token-Efficient Generative Retrieval with Semantic IDs](../../recommendation-components/2610.33435-pinger/README.md) | Pinterest，2026-10-24 | 未发现官方代码 | `pinger`：仅低成本组件，完整实验不复现 |
| 广告价值预估 | [Hierarchical GTV Estimation: Bridging the Gap between Container-Level Ranking and Item-Level Conversion](../../recommendation-components/2610.32420-hge/README.md) | Meituan，2026-10-23 | 未发现官方代码 | `hge`：仅低成本组件，完整实验不复现 |
| 广告出价与预算控制 | [Reinforcement Learning for Controller Parameters in the Auto-Bidding System at Pinterest](../../recommendation-components/2610.33248-pinterest-rlbp/README.md) | Pinterest Inc.，2026-10-23 | 未发现官方代码 | `pinterest-rlbp`：仅低成本组件，完整实验不复现 |
| 大模型能力与推荐融合 | [OneLatent: Latent Reasoning for Efficient Foundation Recommendation Models](../../recommendation-components/2610.30675-onelatent/README.md) | Kuaishou Technology，2026-10-22 | 未发现官方代码 | 计划键 `onelatent`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 召回与匹配 | [PAIR: Preference-Aligned Intent Retrieval for Premium People Recommendation at LinkedIn](../../recommendation-components/2610.30941-pair/README.md) | LinkedIn，2026-10-22 | 未发现官方代码 | `pair`：仅低成本组件，完整实验不复现 |
| 排序与长序列建模 | [Progressive Learning from Content to Relevance to Personalization for CTR Prediction](../../recommendation-components/2610.29138-finesid/README.md) | Alibaba Group，2026-10-21 | 未发现官方代码 | 计划键 `finesid`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 排序与决策优化 | [Baseline and Incremental: User, Item, and Request Debiasing in Instagram Feed Ranking](../../recommendation-components/2610.27423-baseline-incremental/README.md) | Meta，2026-10-20 | 未发现官方代码 | `baseline-incremental`：仅低成本组件，完整实验不复现 |
| 长序列推荐 | [ECHO: Efficient Cascade with Homogeneous Operators for Distillation-Guided 100K-Sequence Modeling](../../recommendation-components/2610.28569-echo-selector-loss/README.md) | Kuaishou Technology，2026-10-20 | 未发现官方代码 | `echo-selector-loss`：仅低成本组件，完整实验不复现 |
| 生成式推荐 | [SPAR: Stepwise Personalized Autoregressive Recommendation with Prefix-Balanced Semantic IDs](../../recommendation-components/2610.27898-spar-prefix-balance/README.md) | University of Electronic Science and Technology of China，2026-10-20 | 未发现官方代码 | `spar-prefix-balance`：仅低成本组件，完整实验不复现 |
| 生成式推荐 | [Don't Rewrite the SID Map: Topology Preservation for Generative Retrieval in Dynamic E-Commerce Search](../../recommendation-components/2610.26105-sid-topology/README.md) | Alibaba / Taobao & Tmall Group，2026-10-19 | 未发现官方代码 | `sid-topology`：仅低成本组件，完整实验不复现 |
| 展示层生成与个性化 | [MAPS: A Multi-Agent Personalized Script-Driven Video Advertising System Enhanced by Reinforcement Learning](../../recommendation-components/2610.25748-maps-creative/README.md) | Beihang University，2026-10-19 | 未发现官方代码 | 计划键 `maps-creative`：成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。 |
| 训练目标与决策优化 | [CASI: Credit Assignment via Set Intervention for Agentic Retrieval](../2610.20293-casi/README.md) | Xiaohongshu，2026-10-14 | 未发现官方代码 | `casi`：仅低成本组件，完整实验不复现 |
| 生成、排序与冷启动 | [UniSGR-V2: Stepwise Target-Side Feature Anticipation and Crossing for Generative Recommendation](../2610.16132-unisgr-v2/README.md) | Alibaba International Digital Commerce Group，2026-10-12 | 未发现官方代码 | 计划键 `unisgr-v2`：成本过高，暂不复现；待验收，未注册可执行入口。 |
| 生成、排序与冷启动 | [WeGR: Unified Generative Retrieval for Industrial Search Systems in WeChat](../2610.16979-wegr/README.md) | WeChat E-commerce Search team（正文未单列作者机构），2026-10-12 | 未发现官方代码 | `wegr` |
| 内容理解、审核与风险控制 | [LLM-based User-Product Relevance Evaluation for Dynamic Product Advertising](../2610.14550-snap-dpa-relevance/README.md) | Snap Inc.，2026-10-10 | 未发现官方代码 | 计划键 `snap-dpa-relevance`：成本过高，暂不复现；待验收，未注册可执行入口。 |
| Serving 与研究基础设施 | [FORTE: A Production Framework for Feature Evaluation and Deprecation in Industrial Recommender Systems](../2610.13806-forte/README.md) | Pinterest，2026-10-09 | 未发现官方代码 | `forte` |
| 大模型能力与推荐融合 | [AgentWebRec: Compact Evidence Fusion over the Agent Web for Personalized Recommendation](../2610.01705-agent-web-rec/README.md) | Beihang University，2026-10-01 | 未发现官方代码 | `agent-web-rec` |
| 生成、排序与冷启动 | [Neither Black nor White: Balancing Semantic and Collaborative Signals with Graph-Informed Semantic IDs (GrIS)](../2610.01533-gris/README.md) | Huawei Ireland Research Centre，2026-10-01 | [已开源](https://github.com/hirc-airecs/graph-informed-sids) | `gris` |
| 排序与长序列建模 | [Not All Is Lost: Repairing Lossy User Preference States of Personalization Encoders](../2610.01270-repair-state/README.md) | 原文首页未列第一作者机构，2026-10-01 | 未发现官方代码 | `repair-state` |
| Serving 与研究基础设施 | [Optimizing Effective Training Time for Large-Scale Recommendation Systems](../2610.02057-effective-training-time/README.md) | Meta Platforms, Inc.，2026-10-01 | 未发现官方代码 | `effective-training-time` |
| 大模型能力与推荐融合 | [RPTune: Learned Context Curation for LLM Catalog Search](../2610.00964-rptune/README.md) | Google，2026-10-01 | 未发现官方代码 | `rptune` |
| 生成、排序与冷启动 | [Generative End-to-end Ad Retrieval at Douyin](../2609.39327-gear/README.md) | ByteDance，2026-09-30 | 未发现官方代码 | `gear` |
| 生成、排序与冷启动 | [Beyond Interaction Capacity: Estimator Scaling with Recursive Models for CTR Prediction](../2609.37905-recap-ctr/README.md) | Georgia Institute of Technology / Google Research，2026-09-29 | 未发现官方代码 | `recap-ctr` |
| 生成、排序与冷启动 | [Challenges and Solutions for Bandits in the Wild: Warm-Started Mixture Bandits for Cross-Cohort Slate Recommendation](../2609.37800-cohortmix-ts/README.md) | DFKI / RPTU Kaiserslautern-Landau，2026-09-29 | [已开源](https://github.com/etowho/university-games) | `cohortmix-ts` |
| 生成、排序与冷启动 | [GRP v0.1 Technical Report](../2609.36688-grp/README.md) | Snap Inc.，2026-09-29 | 未发现官方代码 | `grp` |
| 排序与长序列建模 | [HELIX: Purified and Unified - Rethinking Feature Interaction and Sequence Modeling for Large-Scale Recommendation](../2609.37183-helix/README.md) | TikTok / ByteDance，2026-09-29 | 未发现官方代码 | `helix` |
| Serving 与研究基础设施 | [EvoSkillRec: Skill-Genome Evolution for Recommender Architecture Discovery](../2609.34552-evoskillrec/README.md) | City University of Hong Kong，2026-09-28 | [已开源](https://github.com/Xiaopengli1/EvoSkill-Rec) | `evoskillrec` |
| 大模型能力与推荐融合 | [Measuring and Mitigating Identity-Cue Preference Drift in LLM-based Recommender Systems](../2609.34229-promptshift/README.md) | University of Electronic Science and Technology of China，2026-09-28 | 未发现官方代码 | `promptshift` |
| Serving 与研究基础设施 | [Mend the Measurement Gap: Latent User Preference Modeling for Short-Form Video Recommendation](../2609.32839-flvm/README.md) | Google / YouTube，2026-09-26 | 未发现官方代码 | `flvm` |
| 生成、排序与冷启动 | [KuaFu: Compressing Long User Behavior into Understanding at Billion Scale](../2609.31045-kuafu/README.md) | Tencent，2026-09-25 | 未发现官方代码 | `kuafu` |
| 生成、排序与冷启动 | [X-Rec Technical Report](../2609.29180-xrec/README.md) | TikTok (ByteDance)，2026-09-24 | 未发现官方代码 | `xrec` |
| 多目标与多任务学习 | [Learned Cross-Task Relationships in Multi-Task Models](../../recommendation-components/2609.28776-cross-task-relationships/README.md) | Google，2026-09-23 | 未发现官方代码 | `cross-task-relationships`：仅低成本组件，完整实验不复现 |
| 多阶段排序与混排 | [OneTrans-V2: Unifying Retrieval, Pre-rank, and Fine-rank with One Transformer in Industrial Recommender](../2609.28589-onetrans-v2/README.md) | ByteDance，2026-09-23 | 未发现官方代码 | `onetrans-v2` |
| 排序与长序列建模 | [Lightweight Ranking Heads: Accelerating Multi-Task Experimentation in Production Recommender Systems](../2609.25433-light-heads/README.md) | Google，2026-09-21 | 未发现官方代码 | `light-heads` |
| 大模型能力与推荐融合 | [Explainable Recommendations at Scale: LLM Rationales for YouTube Music Artist Discovery](../2609.23877-music-rationales/README.md) | Google，2026-09-20 | 未发现官方代码 | `music-rationales` |
| 生成、排序与冷启动 | [MuSeR: Scalable Long-sequence Recommendation with Multi-interest Modeling](../2609.23677-muser/README.md) | Baidu，2026-09-20 | 未发现官方代码 | `muser` |
| 生成、排序与冷启动 | [UNIQUE: A Unified Retrieval and Ranking System for Large-Scale Feed Recommendation](../2609.23718-unique/README.md) | Beihang University，2026-09-20 | 未发现官方代码 | `unique` |
| Serving 与研究基础设施 | [Verify, Don't Trust: Agentic Model Development for Video Discovery Retrieval at Scale](../2609.21257-evopilot/README.md) | Meta Platforms，2026-09-18 | 未发现官方代码 | `evopilot` |
| 生成、排序与冷启动 | [One-Step Retrieval Framework for Real-Time Sponsored Search Ads Using Hierarchical Text Representations](../2609.18296-angle/README.md) | Tencent，2026-09-16 | 未发现官方代码 | `angle` |
| 展示层生成与个性化 | [Generate to Explore, Select to Exploit: Aligning LLM-based Headline Generation with Personalized Recommendation](../2609.15094-gese/README.md) | Baidu，2026-09-14 | 未发现官方代码 | `gese` |
| 排序与长序列建模 | [LazFormer: Scaling Transformers for Industrial Recommendation via Transferable Generative Pre-training](../2609.14978-lazformer/README.md) | Alibaba International Digital Commerce Group，2026-09-14 | 未发现官方代码 | `lazformer` |
| 生成、排序与冷启动 | [ChronicleRec: Pre-training Temporally Anchored Tokens for Lifelong User Modeling](../2609.12375-chronicle-rec/README.md) | Tencent，2026-09-11 | 未发现官方代码 | `chronicle-rec` |
| 生成、排序与冷启动 | [MIMA: Multi-Interest Recommendation via Multi-Positive Exclusive Assignment](../2609.12842-mima/README.md) | Alibaba International Digital Commerce Group，2026-09-11 | 未发现官方代码 | `mima` |
| 内容理解、审核与风险控制 | [SIRF: A Spec-Internalized Risk Foundation Model for Industrial Content Risk Control](../2609.11752-sirf/README.md) | Xiaohongshu，2026-09-10 | 未发现官方代码 | `sirf` |
| 多阶段排序与混排 | [UniRec: Cross-Stage Multi-Task Fusion with Preference Optimization for Cascaded Recommender Systems](../2609.11052-unirec/README.md) | Kuaishou，2026-09-10 | 未发现官方代码 | `unirec`：仅低成本组件，完整实验不复现 |
| Serving 与研究基础设施 | [BAFF: Bid-Aware Filter Family for Mitigating Training Data Interference in RTB A/B Tests](../2609.08725-baff/README.md) | Dable，2026-09-08 | 未发现官方代码 | `baff` |
| 多阶段排序与混排 | [SequenceO1: End-to-End Ultra-Long (100K) Sequence Modeling in Recommendation with Low-Rank Caching](../2609.08443-sequenceo1/README.md) | ByteDance / Douyin，2026-09-08 | 未发现官方代码 | `sequenceo1` |
| Serving 与研究基础设施 | [AutoLR: Automating the Path from Research to Launch Review in Industrial Recommender Systems](../2609.04871-autolr/README.md) | NetEase, Inc.，2026-09-04 | 未发现官方代码 | `autolr` |
| Serving 与研究基础设施 | [Beyond Co-purchase Relation: Evolution of Complementary Recommendations at Allegro](../2609.05063-allecompanion/README.md) | Allegro.com，2026-09-04 | 未发现官方代码 | `allecompanion` |
| Serving 与研究基础设施 | [CORAL: An LLM-Native Harness for Production Recommender Systems](../2609.02730-coral/README.md) | Meta AI，2026-09-02 | 未发现官方代码 | `coral` |
| 生成、排序与冷启动 | [From Language to Behavior: Scaling Sequence Transformers for Industrial Recommendation Ranking with Rec-Native Designs](../2609.01240-rest/README.md) | ByteDance，2026-09-01 | 未发现官方代码 | `rest` |
| 生成、排序与冷启动 | [TGR: Advancing Industrial Recommendation from Generative-Paradigm Ranking toward Unified Generation and Reasoning](../2609.00986-tgr/README.md) | Tencent，2026-09-01 | 未发现官方代码 | `tgr` |
| 内容理解、审核与风险控制 | [CAMIE: Co-Engagement-Aware Multimodal Item Embeddings for Snap Dynamic Product Ads Retrieval](../2608.30255-camie/README.md) | Snap Inc.，2026-08-31 | 未发现官方代码 | `camie` |
| Serving 与研究基础设施 | [SetMIR: Multi-Interest Retrieval as Set Prediction](../2608.30251-setmir/README.md) | Snap Inc.，2026-08-31 | 未发现官方代码 | `setmir` |
| 生成、排序与冷启动 | [Scaling Graph Neural Networks for Friend Recommendation: Multi-Hash User Embeddings and Temporal Neighbor Sampling](../2608.27413-friend-gnn/README.md) | AI VK，2026-08-27 | [已开源](https://github.com/makut/VK-GNN) | `friend-gnn` |
| 生成、排序与冷启动 | [DCEO: Direct Causal Effect Optimization for Long-Term User Value Modeling in E-commerce Search](../2608.25635-dceo/README.md) | Taobao & Tmall Group, Alibaba，2026-08-26 | 未发现官方代码 | `dceo` |
| 生成、排序与冷启动 | [TransRetrieval: Scaling Up Transformer-Based Retrieval for Industrial Recommendation](../2608.25528-transretrieval/README.md) | Renmin University of China / Taobao & Tmall Group, Alibaba，2026-08-26 | 未发现官方代码 | `transretrieval` |
| 生成、排序与冷启动 | [TAGR: Temporally Adaptive Generative Recommendation for Industrial Live-Streaming Advertising](../2608.24034-tagr/README.md) | Kuaishou Technology，2026-08-25 | 未发现官方代码 | `tagr` |
| 生成、排序与冷启动 | [From a Static Multi-Level Small Semantic Codebook to a Dynamic Single-Level Large Semantic Codebook for Generative Recommendation](../2608.21012-dynamic-codebook/README.md) | Kuaishou Technology，2026-08-21 | 未发现官方代码 | `dynamic-codebook` |
| 生成、排序与冷启动 | [OneModel: A Unified Foundation for Platform-Scale Multi-Scenario Ranking](../2608.18606-onemodel/README.md) | Xiaohongshu，2026-08-19 | 未发现官方代码 | `onemodel` |
| 内容理解、审核与风险控制 | [Multimedia Asset Personalization via Multimodal Embeddings at Netflix](../2608.18322-netflix-mediafm/README.md) | Netflix，2026-08-18 | 未发现官方代码 | `netflix-mediafm` |
| 多阶段排序与混排 | [Once Generated, Ranked: End-to-End Generative Slate Recommendation with Unified Semantic-Collaborative IDs](../2608.17613-ogr/README.md) | Kuaishou Technology，2026-08-18 | 未发现官方代码 | `ogr` |
| 生成、排序与冷启动 | [DrEM: Dual-Side Robust Ensemble Ranking from Noisy User Preference Predictions in Video Recommendation](../2608.12778-drem/README.md) | Shenzhen University，2026-08-13 | 未发现官方代码 | `drem` |
| 生成、排序与冷启动 | [Sona Technical Report](../2608.11015-sona/README.md) | Yandex，2026-08-11 | 未发现官方代码 | `sona` |
| 大模型能力与推荐融合 | [ConnectionMind: A General Social-Personalized Recommendation System with LLM Reasoning](../2608.10187-connectionmind/README.md) | Michigan State University，2026-08-10 | 未发现官方代码 | `connectionmind` |
| 大模型能力与推荐融合 | [DREAM: A Dual-Loop Recommendation Evolution Framework Powered by Large Language Models](../2608.09408-dream/README.md) | Taobao & Tmall Group / Alibaba，2026-08-10 | 未发现官方代码 | `dream` |
| 训练目标与决策优化 | [From Prediction to Incrementality: Causal Optimization for Large-Scale Targeting and Recommendation](../2608.10182-incrementality/README.md) | LinkedIn，2026-08-10 | 未发现官方代码 | `incrementality` |
| 大模型能力与推荐融合 | [GenRec: An LLM-Backed Recommendation Ranker at Netflix](../2608.10257-genrec-netflix/README.md) | Netflix，2026-08-10 | 未发现官方代码 | `genrec-netflix` |
| 生成、排序与冷启动 | [IntHQ: Task-Interactive Hierarchical Query on Dual-Stream Representations for Generative Recommendation](../2608.09634-inthq/README.md) | Amap / Alibaba，2026-08-10 | 未发现官方代码 | `inthq` |
| 生成、排序与冷启动 | [MetaStrategy: Generative Ranking with Executable LLM Strategies](../2608.09440-metastrategy/README.md) | Alibaba / Taobao，2026-08-10 | 未发现官方代码 | `metastrategy` |
| 生成、排序与冷启动 | [PushDualGen: Enabling LLMs to Generate Semantic IDs with Interpretable Copy for Industrial Push Recommendation](../2608.07989-pushdualgen/README.md) | Kuaishou Technology，2026-08-08 | 未发现官方代码 | `pushdualgen` |
| 生成、排序与冷启动 | [Teacher Retains Full Tokens, Student Merges Efficiently: TM20K for E-Commerce Sequence Modeling in Ad Recommendation](../2608.07055-tm20k/README.md) | ByteDance，2026-08-07 | 未发现官方代码 | `tm20k` |
| 生成、排序与冷启动 | [Gryphon-v2: One Model in Place of a Cascade — Generate-and-Rank Recommender with Rollout Distillation](../2608.06213-gryphon-v2/README.md) | Yandex，2026-08-06 | 未发现官方代码 | `gryphon-v2` |
| 多阶段排序与混排 | [DEGR: Dual Exploration-Driven Generative Re-Ranking for Adaptive Cross-Request Context Bridging](../2608.04809-degr/README.md) | JD.com，2026-08-05 | 未发现官方代码 | `degr` |
| 多阶段排序与混排 | [Multi-Objective Ranking for Live-Streaming: Balancing Fresh and Delayed Signals with Segment-Aware Targeting](../2608.04455-twitch-mor/README.md) | Twitch，2026-08-05 | 未发现官方代码 | `twitch-mor` |
| 生成、排序与冷启动 | [LLM-Derived Priors for Thompson Sampling in Cold-Start Comment Recommendation](../2608.03382-llm-ts-prior/README.md) | NAVER WEBTOON，2026-08-04 | 未发现官方代码 | `llm-ts-prior` |
| 多阶段排序与混排 | [A Self-Triggered Agentic Push Recommendation System](../2608.01949-steps/README.md) | ByteDance / Douyin，2026-08-03 | 未发现官方代码 | `steps` |
| 内容理解、审核与风险控制 | [Douyin Multimodal Embedding Model Technical Report](../2608.02148-dme/README.md) | ByteDance / Douyin，2026-08-03 | 未发现官方代码 | `dme` |
| 训练目标与决策优化 | [Knowledge–Geometry Decoupling: Refreshable Pretrained Transfer for Streaming Recommendation](../2608.02738-kgd/README.md) | Xiamen University / Shopee，2026-08-03 | [已开源](https://github.com/FuCongResearchSquad/KGD4REC) | `kgd` |
| 多阶段排序与混排 | [SPEAR: Selection-aware Personalized End-to-end Adaptive Rewriting and Retrieval for Community Search](../2608.01738-spear/README.md) | Dewu，2026-08-03 | [已开源](https://github.com/mallocagi1-cell/spear) | `spear` |
| 生成、排序与冷启动 | [Hierarchical Residual Policy Optimization for Generative Recommendations](../2608.00750-hrpo/README.md) | City University of Hong Kong / Kuaishou，2026-08-01 | [已开源](https://github.com/Applied-Machine-Learning-Lab/KDD2026-HRPO) | `hrpo` |
| 内容理解、审核与风险控制 | [GALA: Generative Aligned Learning for Adaptive Multimodal Representation in the Taobao Shangou Recommender System](../2607.29213-gala/README.md) | Rajax Network Technology / Taobao Shangou / Alibaba，2026-07-31 | 未发现官方代码 | `gala` |
| 训练目标与决策优化 | [RecHarness: A Bandit-Routed Agentic Harness for Self-Evolving Recommender Systems](../2607.29241-recharness/README.md) | Huazhong Agricultural University (Kuaishou internship)，2026-07-31 | [已开源](https://github.com/6lyc/RecHarness) | `recharness` |
| 生成、排序与冷启动 | [TransX: Scaling Transformer-based Recommendation via Behavioral and Serving Stream Crossings](../2607.28940-transx/README.md) | LinkedIn，2026-07-31 | 未发现官方代码 | `transx`：仅低成本组件，完整实验不复现 |
| 大模型能力与推荐融合 | [Building a User Foundation Model for the Open Web](../2607.28019-open-web-ufm/README.md) | Teads，2026-07-30 | 未发现官方代码 | `open-web-ufm` |
| 生成、排序与冷启动 | [CCFormer: Efficient Cross-Field Interaction and Hierarchical Sequence Compression for Industrial Recommendation at Tencent](../2607.28070-ccformer/README.md) | Tencent Platform and Content Group，2026-07-30 | 未发现官方代码 | `ccformer` |
| 训练目标与决策优化 | [From Understanding to Action: Feedback-Grounded Policy Discovery for Generative Recommendation](../2607.27789-feedback-policy/README.md) | Huazhong Agricultural University (Kuaishou internship)，2026-07-30 | 未发现官方代码 | `feedback-policy` |
| 生成、排序与冷启动 | [Heterogeneous Ranking in Industrial-Scale Recommender Systems: A Case Study](../2607.27577-ha-moe/README.md) | Google / Discover，2026-07-30 | 未发现官方代码 | `ha-moe` |
| 生成、排序与冷启动 | [LLM-Based Generative Retrieval for Snapchat Content Recommendation](../2607.28895-snaplgr/README.md) | Snap Inc.，2026-07-30 | 未发现官方代码 | `snaplgr` |
| 生成、排序与冷启动 | [ROCS: Request-Oriented Compute Sharing for Efficient Large-Scale Recommendation](../2607.27744-rocs/README.md) | Meta AI，2026-07-30 | [已开源](https://github.com/pytorch/FBGEMM/tree/main/fbgemm_gpu/experimental/ikbo) | `rocs` |
| 训练目标与决策优化 | [ASARL: Autonomous Social-Aware Relevance Learning for QQ Search](../2607.26593-asarl/README.md) | Tencent PCG，2026-07-29 | 未发现官方代码 | `asarl` |
| 生成、排序与冷启动 | [ClockRoPE: Random Fourier Rotations for Temporal Routine Modeling](../2607.26369-clockrope/README.md) | YouTube / Google DeepMind，2026-07-29 | 未发现官方代码 | `clockrope` |
| 多阶段排序与混排 | [DIRECTOR: Dynamic Index-based Recommendation with Transport-Optimized Retrieval](../2607.26418-director/README.md) | University of Science and Technology of China，2026-07-29 | 未发现官方代码 | `director` |
| 多阶段排序与混排 | [OneShot: Index-in-Ranking with Neural Scoring for Large-Scale Retrieval](../2607.27475-oneshot-index/README.md) | Meta / Instagram，2026-07-29 | 未发现官方代码 | `oneshot-index` |
| 多阶段排序与混排 | [PSG: Pair-Space Generation for Efficient Generative Reranking](../2607.26427-psg/README.md) | Kuaishou Technology，2026-07-29 | 未发现官方代码 | `psg` |
| 训练目标与决策优化 | [Beyond Single-Episode Optimization: Sliding-Window Aware Generative Auto-Bidding for Long-Term Advertising Effectiveness](../2607.25233-swag-bid/README.md) | Alibaba International Digital Commerce / Dalian University of Technology，2026-07-28 | 未发现官方代码 | `swag-bid` |
| 大模型能力与推荐融合 | [RecoReward: Recommender-Guided Multimodal Description Generation for Recommendation](../2607.25901-reco-reward/README.md) | Kuaishou / Nankai University / Chinese Academy of Sciences，2026-07-28 | 未发现官方代码 | `reco-reward` |
| 训练目标与决策优化 | [Reward Guided Decoding for Generative Recommendation](../2607.25344-reward-guided-decoding/README.md) | Institute of Information Engineering, Chinese Academy of Sciences，2026-07-28 | 未发现官方代码 | `reward-guided-decoding` |
| 生成、排序与冷启动 | [TWICE: Two-Clock, Two-Window Learning for Long-Horizon Conversion Prediction in Online Advertising](../2607.25404-twice/README.md) | Kuaishou，2026-07-28 | 未发现官方代码 | `twice` |
| 生成、排序与冷启动 | [CORE: A Unified Cascaded Ordinal Relevance Estimation Framework for E-commerce Search](../2607.24417-core-relevance/README.md) | Meituan / Beijing Institute of Technology，2026-07-27 | 未发现官方代码 | `core-relevance` |
| Serving 与研究基础设施 | [Memory Layer: Train the In-Model Cache for Recommendation Models](../2607.25110-memory-layer/README.md) | Meta / Instagram Reels，2026-07-27 | 未发现官方代码 | `memory-layer` |
| 生成、排序与冷启动 | [Mosaic: A Fleet of User Embedding Specialists for Recommendation at Meta](../2607.24015-mosaic/README.md) | Meta，2026-07-27 | 未发现官方代码 | `mosaic` |
| 生成、排序与冷启动 | [OxygenREC-v2: Internalizing Discrimination into Generative Recommendation](../2607.24255-oxygenrec-v2/README.md) | JD.COM，2026-07-27 | 未发现官方代码 | `oxygenrec-v2` |
| 生成、排序与冷启动 | [SpecFormer: Mitigating Embedding and Attention Collapse via Spectral-Aware Transformer for Recommendation](../2607.24025-specformer/README.md) | Zhejiang University，2026-07-27 | 未发现官方代码 | `specformer` |
| 生成、排序与冷启动 | [Unifying Generative Recall and Multi-Objective Ranking in a Single Decoder-Only Sequence](../2607.24439-unir2/README.md) | Kuaishou / IIE, CAS / UCAS，2026-07-27 | 未发现官方代码 | `unir2` |
| 生成、排序与冷启动 | [Breaking the Loop: An Empirical Comparison of Strategies for Novelty and Freshness in YouTube Music](../2607.23749-youtube-freshness/README.md) | YouTube Music / Google，2026-07-26 | 未发现官方代码 | `youtube-freshness` |
| 大模型能力与推荐融合 | [Melo: A Production LLM-Powered Music Recommendation Agent](../2607.23718-melo/README.md) | NetEase Cloud Music / Zhejiang University of Technology，2026-07-26 | 未发现官方代码 | `melo` |
| 生成、排序与冷启动 | [Tokens are All You Need: Dual-purpose Semantic IDs for Achieving LLM-Level I/O Efficiency in Recommendation Systems](../2607.24865-dual-sid/README.md) | Google DeepMind / YouTube，2026-07-26 | 未发现官方代码 | `dual-sid` |
| 大模型能力与推荐融合 | [EGR: Embedding-Native Generative Retrieval with a Shared LLM](../2607.23038-egr/README.md) | Snap Inc.，2026-07-25 | 未发现官方代码 | `egr` |
| 生成、排序与冷启动 | [Bridging the Structural Gap: Adapting Autoregressive Generation for Recommendation](../2607.21028-barge/README.md) | Tencent，2026-07-23 | 未发现官方代码 | `barge` |
| 生成、排序与冷启动 | [PinEqualizer: Full Funnel Content Exploration and Debiasing System at Pinterest](../2607.22518-pinequalizer/README.md) | Pinterest，2026-07-23 | 未发现官方代码 | `pinequalizer` |
| Serving 与研究基础设施 | [PinDCO: Whole-Page Aware Dynamic Creative Optimization at Scale](../2609.11943-pindco/README.md) | Pinterest，2026-07-21 | 未发现官方代码 | `pindco` |
| 生成、排序与冷启动 | [TSGR: Taobao Search Generative Retrieval](../2607.18796-tsgr/README.md) | Taobao & Tmall Group of Alibaba / Zhejiang University，2026-07-21 | 未发现官方代码 | `tsgr` |
| 训练目标与决策优化 | [RAMP: Robust Ad Recommendation Under Limited Personalized-Feature Availability via Masking and Alignment Pathways](../2607.17473-ramp/README.md) | Huawei Ireland Research Center / University College Dublin，2026-07-20 | [已开源](https://github.com/Ruixinhua/RAMP) | `ramp` |
| Serving 与研究基础设施 | [RecEvolve: A Knowledge-Driven Autonomous Agent System for Recommender Systems](../2609.01622-recevolve/README.md) | Google，2026-07-20 | 未发现官方代码 | `recevolve` |
| 生成、排序与冷启动 | [Pin-SCALE: Semantic Cascading and Alignment Learning for Engagement-Aware IDs in Cold-Start Recommendations](../sigir2026-pin-scale-pin-scale/README.md) | Pinterest，2026-07-19 | 未发现官方代码 | `pin-scale` |
| 训练目标与决策优化 | [Uncertainty as Remedy: Mitigating Satisfaction Label Bias in Short Video Multi-Objective Ensemble Ranking](../2607.17092-uame/README.md) | Kuaishou Technology，2026-07-19 | 未发现官方代码 | `uame` |
| 生成、排序与冷启动 | [WHALE: A Scalable Unified Model for Recommendation with Wukong-HSTU Architecture](../2607.17017-whale/README.md) | Meta Platforms, Inc.，2026-07-19 | 未发现官方代码 | `whale` |
| 大模型能力与推荐融合 | [RECAP: Feedback-Driven Streaming Semantic User Profiles for Short-Video Recommendation](../2607.15730-recap/README.md) | Kuaishou Technology / USTC，2026-07-17 | 未发现官方代码 | `recap` |
| 大模型能力与推荐融合 | [RecGPT-V3 Technical Report](../2607.15591-recgpt-v3/README.md) | Alibaba / Taobao，2026-07-17 | 未发现官方代码 | `recgpt-v3` |
| 多阶段排序与混排 | [LLM-Based Re-Ranking for Real Estate Search](../2607.14835-real-estate-rerank/README.md) | QuintoAndar，2026-07-16 | 未发现官方代码 | `real-estate-rerank` |
| 训练目标与决策优化 | [Adaptive Ad Load Design for Sponsored Search Markets: Evidence, Theory, and Deployment](../2607.14418-adaptive-ad-load/README.md) | University of Washington，2026-07-15 | 未发现官方代码 | `adaptive-ad-load` |
| 生成、排序与冷启动 | [Long-History User Transformers for Real-Time Ad Ranking](../2607.14331-long-history-transformer/README.md) | Yandex，2026-07-15 | 未发现官方代码 | `long-history-transformer` |
| 训练目标与决策优化 | [Long-term User Engagement Optimization through Model-agnostic Downstream Rewards Learning](../2607.14192-downstream-rewards/README.md) | Pinterest，2026-07-15 | 未发现官方代码 | `downstream-rewards` |
| 生成、排序与冷启动 | [TMallGS: Scaling Unified Feature and Sequence Modeling for Generative E-commerce Search](../2607.13398-tmallgs/README.md) | Taobao & Tmall Group of Alibaba，2026-07-15 | 未发现官方代码 | `tmallgs` |
| 生成、排序与冷启动 | [Cheaper is Better: A Discount-Aware Network for Conversion Rate Prediction in E-commerce Recommendation System](../2607.12578-danet/README.md) | Alibaba Group / Tmall，2026-07-14 | [已开源](https://github.com/tangrc/DANet) | `danet` |
| 训练目标与决策优化 | [Deep-learning Causal Retrieval Optimization for Efficient e-commerce Distribution in Pinterest](../2607.14161-causal-retrieval/README.md) | Pinterest，2026-07-14 | 未发现官方代码 | `causal-retrieval` |
| 生成、排序与冷启动 | [Learning to Forget: Satiation-Aware Long-Sequence Transducers for Mitigating Post-Purchase Redundancy](../2607.12714-sam/README.md) | Alibaba Group，2026-07-14 | 未发现官方代码 | `sam` |
| 生成、排序与冷启动 | [MESH: Scaling Up Retrieval with Heterogeneous Content Unification](../2607.12392-mesh/README.md) | Pinterest，2026-07-14 | 未发现官方代码 | `mesh` |
| 生成、排序与冷启动 | [Not Only NTP: Extending Training Signal Coverage for Generative Recommendation](../2607.12277-nontp/README.md) | Meituan，2026-07-14 | 未发现官方代码 | `nontp` |
| 生成、排序与冷启动 | [Proximity Features: Privacy-Compliant Cold-Start Personalization at Airbnb](../2607.12246-proximity-features/README.md) | Airbnb，2026-07-14 | 未发现官方代码 | `proximity-features` |
| 生成、排序与冷启动 | [SlimPer: Make Personalization Model Slim and Smart](../2607.12281-slimper/README.md) | Meta Platforms, Inc.，2026-07-14 | 未发现官方代码 | `slimper` |
| 生成、排序与冷启动 | [Guess Where You Go: Generative Next Point-of-Interest Recommendation in Amap](../2607.26073-guess-where-you-go/README.md) | Amap / Alibaba，2026-07-13 | [已开源](https://github.com/alibaba/SimCIT) | `guess-where-you-go` |
| 生成、排序与冷启动 | [ZoRRO: A Zero-Weight Personalized Recommender System for Scalable News Recommendation](../2607.10910-zorro/README.md) | Technical University of Denmark，2026-07-12 | 未发现官方代码 | `zorro` |
| 大模型能力与推荐融合 | [Multilingual Semantic Retrieval for Apple Music Search](../2607.10239-elise/README.md) | Apple，2026-07-11 | 未发现官方代码 | `elise` |
| 训练目标与决策优化 | [Real-Time Hard Negative Sampling via LLM-based Clustering for Large-Scale Two-Tower Retrieval](../2607.00448-cluster-goobs/README.md) | Meta，2026-07-01 | 未发现官方代码 | `cluster-goobs` |
| 大模型能力与推荐融合 | [Prompt Generation Technical Report](../2607.11326-prompt-generation/README.md) | Alibaba / Taobao Search，2026-07 | 未发现官方代码 | `prompt-generation` |
| 多阶段排序与混排 | [GenPage: Towards End-to-End Generative Homepage Construction at Netflix](../2606.31031-genpage/README.md) | Netflix，2026-06-30 | 未发现官方代码 | `genpage` |
| 多阶段排序与混排 | [POEM: Partial-Order Enhanced Real-Time Sequential Modeling for Recommendation](../2606.29946-poem/README.md) | Kuaishou，2026-06-29 | 未发现官方代码 | `poem` |
| 大模型能力与推荐融合 | [NEXT: Reasoning-Driven Video Recommendation via a Vision-Language Model](../2607.24789-next-vlm/README.md) | Meta，2026-06-27 | 未发现官方代码 | `next-vlm` |
| 生成、排序与冷启动 | [CMSL: Constructive Multi-Sequence Learning for Recommendation Systems](../2606.28533-cmsl/README.md) | Meta，2026-06-26 | 未发现官方代码 | `cmsl` |
| Serving 与研究基础设施 | [NOVA: A Verification-Aware Agent Harness for Architecture Evolution in Industrial Recommender Systems](../2606.27243-nova/README.md) | Tencent，2026-06-25 | 未发现官方代码 | `nova` |
| 生成、排序与冷启动 | [UniFormer: Efficient and Unified Model-Centric Scaling for Industrial Recommendation](../2606.27058-uniformer/README.md) | Kuaishou，2026-06-25 | 未发现官方代码 | `uniformer` |
| 生成、排序与冷启动 | [Recommendation as Generation: Unifying Personalized Video Generation and Recommendation at Industrial Scale](../2606.25496-rag-generation/README.md) | Kuaishou / Beihang University，2026-06-24 | 未发现官方代码 | `rag-generation` |
| 大模型能力与推荐融合 | [TokenMinds: Pretrained User Tokens and Embeddings for User Understanding in Large Recommender Systems](../2606.25147-tokenminds/README.md) | Google DeepMind / YouTube，2026-06-23 | 未发现官方代码 | `tokenminds` |
| 生成、排序与冷启动 | [Structuring and Tokenizing Distributed User Interest Context for Generative Recommendation](../2606.20554-g2rec/README.md) | Meta，2026-06-18 | 未发现官方代码 | `g2rec` |
| 生成、排序与冷启动 | [JourneyFormer: Encoding Airbnb Guest Journey with Sequence Modeling](../2606.19108-journeyformer/README.md) | Airbnb，2026-06-17 | 未发现官方代码 | `journeyformer` |
| Serving 与研究基础设施 | [RankGraph-2: Lifecycle Co-Design for Billion-Node Graph Learning in Recommendation](../2606.18379-rankgraph2/README.md) | Meta，2026-06-16 | 未发现官方代码 | `rankgraph2` |
| Serving 与研究基础设施 | [EvoRec: Self-Evolving Agentic Recommender Systems](../2606.28368-evorec/README.md) | Alibaba International Digital Commerce Group，2026-06-15 | 未发现官方代码 | `evorec` |
| 生成、排序与冷启动 | [OneRank: Unified Transformer-Native Ranking Architecture for Multi-Task Recommendation](../2606.16838-onerank/README.md) | Renmin University of China，2026-06-15 | 未发现官方代码 | `onerank` |
| 多阶段排序与混排 | [PIANO: Personalized Reranking via Information Aggregation Node for Music Search Optimization](../2606.16641-piano/README.md) | NetEase Cloud Music，2026-06-15 | 未发现官方代码 | `piano` |
| 大模型能力与推荐融合 | [Atomic Intent Reasoning: Bringing LLM Semantics to Industrial Cross-Domain Recommendations](../2606.10357-atomic-intent/README.md) | The Hong Kong Polytechnic University，2026-06-09 | 未发现官方代码 | `atomic-intent` |
| 大模型能力与推荐融合 | [ToolRec: Calibrated Preference Alignment for Query Recommendation in On-Device Assistants](../2606.08466-toolrec/README.md) | Huazhong University of Science and Technology，2026-06-07 | 未发现官方代码 | `toolrec` |
| 生成、排序与冷启动 | [SSRLive: Live Streaming Recommendation with Dynamic Semantic ID](../2606.06970-ssrlive/README.md) | Taobao & Tmall Group, Alibaba，2026-06-05 | 未发现官方代码 | `ssrlive` |
| 生成、排序与冷启动 | [Taiji: Pareto Optimal Policy Optimization with Semantics-IDs Trade-off for Industrial LLM-Enhanced Recommendation](../2606.03866-taiji/README.md) | Kuaishou Technology，2026-06-02 | 未发现官方代码 | `taiji` |
| 训练目标与决策优化 | [Synthetic Data from Cross-Domain Events for Large-Scale Recommendation Systems](../2606.00282-scalr/README.md) | Meta，2026-05-29 | 未发现官方代码 | `scalr` |
| 训练目标与决策优化 | [Rec-Distill: An Industrial Distillation Pipeline for Large-Scale Recommendation Models](../2605.29755-rec-distill/README.md) | ByteDance / Douyin / TikTok，2026-05-28 | 未发现官方代码 | `rec-distill` |
| 训练目标与决策优化 | [Causal Representation Learning for Generalisable Recommendation](../2605.27043-causal-representation/README.md) | University of Warwick，2026-05-26 | 未发现官方代码 | `causal-representation` |
| 大模型能力与推荐融合 | [L2Rec: Towards Dual-View Understanding of LLMs for Personalized Recommendation](../2605.26717-l2rec/README.md) | NetEase Cloud Music，2026-05-26 | 未发现官方代码 | `l2rec` |
| 大模型能力与推荐融合 | [MuChator: Enabling Active Music Discovery via Conversational Music LLMs in Douyin Music](../2605.27103-muchator/README.md) | ByteDance，2026-05-26 | 未发现官方代码 | `muchator` |
| 训练目标与决策优化 | [Stochastic Primal-Dual Decoding for Multiobjective Generative Recommender Systems](../2607.19357-primal-dual-decoding/README.md) | Spotify，2026-05-26 | 未发现官方代码 | `primal-dual-decoding` |
| 生成、排序与冷启动 | [DeGRe: Listwise Generative Reranking with Offline Lookahead Distillation](../2605.25749-degre/README.md) | Alibaba Group / Zhejiang University，2026-05-25 | 未发现官方代码 | `degre` |
| 生成、排序与冷启动 | [From Item-Only to Query-Item: Query-Conditioned Generative Search with QGS in Quark](../2605.25514-qgs/README.md) | University of Science and Technology of China / Alibaba，2026-05-25 | 未发现官方代码 | `qgs` |
| 大模型能力与推荐融合 | [From Head to Tail: Asymmetric Knowledge Transfer in Long-tail Recommendation with Generative Semantic IDs](../2605.23310-akt-rec/README.md) | Alibaba Group / Peking University，2026-05-22 | 未发现官方代码 | `akt-rec` |
| 大模型能力与推荐融合 | [HARNESS-LM: A Three-Phase Training Recipe for Harnessing SLMs in Sponsored Search Retrieval](../2605.23572-harness-lm/README.md) | Microsoft AI / Bing Ads，2026-05-22 | 未发现官方代码 | `harness-lm` |
| 生成、排序与冷启动 | [Memento: Personalized RAG-Style Long-Retention Data Scaling for Online Ads Recommendation](../2605.24051-memento/README.md) | Meta，2026-05-22 | 未发现官方代码 | `memento` |
| 大模型能力与推荐融合 | [TubiFM: Unified Item, Carousel, and Search Ranking for Streaming Discovery](../2605.23702-tubifm/README.md) | Tubi，2026-05-22 | 未发现官方代码 | `tubifm` |
| 大模型能力与推荐融合 | [FLUID: From Ephemeral IDs to Multimodal Semantic Codes for Industrial-Scale Livestreaming Recommendation](../2605.21832-fluid/README.md) | TikTok / ByteDance，2026-05-20 | 未发现官方代码 | `fluid` |
| 训练目标与决策优化 | [PEARL: Unbiased Percentile Estimation via Contrastive Learning for Industrial-Scale Livestream Recommendation](../2605.21752-pearl-percentile/README.md) | TikTok，2026-05-20 | 未发现官方代码 | `pearl-percentile` |
| 训练目标与决策优化 | [Divergence Meets Consensus: A Multi-Source Negative Sampling Framework for Sequential Recommendation](../2605.19651-mdcns/README.md) | 论文作者团队（原文未标注公司），2026-05-19 | [已开源](https://github.com/Lyz103/SIGIR26-MDCNS) | `mdcns` |
| 训练目标与决策优化 | [DADF: A Distribution-Aware Debiasing Framework for Watch-Time Regression in Recommender Systems](../2605.17863-dadf/README.md) | Kuaishou Technology，2026-05-18 | [已开源](https://github.com/liuzhao09/DADF) | `dadf` |
| 生成、排序与冷启动 | [Towards Sustainable Growth: A Multi-Value-Aware Retrieval Framework for E-Commerce Search](../2605.17994-growthgr/README.md) | Alibaba Group / Taobao & Tmall，2026-05-18 | 未发现官方代码 | `growthgr` |
| 生成、排序与冷启动 | [Policy-Grounded Dynamic Facet Suggestions for Job Search](../2605.16479-policy-facet/README.md) | LinkedIn，2026-05-15 | 未发现官方代码 | `policy-facet` |
| 生成、排序与冷启动 | [Efficient Generative Retrieval for E-commerce Search with Semantic Cluster IDs and Expert-Guided RL](../2605.14434-cq-sid/README.md) | Alibaba Taobao & Tmall Group，2026-05-14 | 未发现官方代码 | `cq-sid` |
| 生成、排序与冷启动 | [UxSID: Semantic-Aware User Interests Modeling for Ultra-Long Sequence](../2605.09040-uxsid/README.md) | Kuaishou，2026-05-09 | 未发现官方代码 | `uxsid` |
| 多阶段排序与混排 | [A Production-Ready RL Framework for Personalized Utility Tuning with Pareto Sweeping in Pinterest Recommender Systems](../2605.16344-prl-puts/README.md) | Pinterest，2026-05-08 | 未发现官方代码 | `prl-puts` |
| 训练目标与决策优化 | [Bridging Passive and Active: Enhancing Conversation Starter Recommendation via Active Expression Modeling](../2605.05855-pa-bridge/README.md) | ByteDance，2026-05-07 | 未发现官方代码 | `pa-bridge` |
| 生成、排序与冷启动 | [Effective Knowledge Transfer for Multi-Task Recommendation Models](../2605.05730-ektm/README.md) | Huawei Technologies，2026-05-07 | 未发现官方代码 | `ektm` |
| 大模型能力与推荐融合 | [RecGPT-Mobile: On-Device Large Language Models for User Intent Understanding in Taobao Feed Recommendation](../2605.04726-recgpt-mobile/README.md) | Alibaba / Taobao，2026-05-06 | 未发现官方代码 | `recgpt-mobile` |
| 生成、排序与冷启动 | [Beyond Item IDs: Scaling Short-Form-Video Recommendation via Semantic-Native Long Sequence Modeling](../2606.07546-semantic-native-longseq/README.md) | Google，2026-05-04 | 未发现官方代码 | `semantic-native-longseq` |
| 大模型能力与推荐融合 | [A General Framework for Multimodal LLM-Based Multimedia Understanding in Large-Scale Recommendation Systems](../2605.09338-mm-llm/README.md) | Meta，2026-05 | 未发现官方代码 | `mm-llm` |
| 大模型能力与推荐融合 | [Fine-Tuned LLM as a Complementary Predictor Improving Ads System](../2605.27856-pinterest-ads-llm/README.md) | Pinterest，2026-05 | 未发现官方代码 | `pinterest-ads-llm` |
| 大模型能力与推荐融合 | [LLM Retrieval for Stable and Predictable Ad Recommendations](../2605.21969-llm-ad-retrieval/README.md) | Meta，2026-05 | 未发现官方代码 | `llm-ad-retrieval` |
| 大模型能力与推荐融合 | [LWGR: Lagrangian-Constrained Personalized World Knowledge for Generative Recommendation](../2605.18771-lwgr/README.md) | Alibaba International / CAS，2026-05 | 未发现官方代码 | `lwgr` |
| 大模型能力与推荐融合 | [Unified Value Alignment for Generative Recommendation in Industrial Advertising](../2605.05803-univa/README.md) | Tencent / WeChat Channels，2026-05 | 未发现官方代码 | `univa` |
| 生成、排序与冷启动 | [From Local Indices to Global Identifiers: Generative Reranking via Global Action Space](../2604.25291-glorank/README.md) | City University of Hong Kong / Kuaishou / UC San Diego，2026-04-28 | 未发现官方代码 | `glorank` |
| 生成、排序与冷启动 | [Beyond Static Collision Handling: Adaptive Semantic ID Learning for Multimodal Recommendation at Industrial Scale](../2604.23522-adasid/README.md) | University of Electronic Science and Technology of China / Kuaishou，2026-04-26 | 未发现官方代码 | `adasid` |
| 训练目标与决策优化 | [AgenticRecTune: Multi-Agent with Self-Evolving Skillhub for Recommendation System Optimization](../2604.26969-agentic-rec-tune/README.md) | Google / Discover，2026-04-21 | 未发现官方代码 | `agentic-rec-tune` |
| 多阶段排序与混排 | [CS3: Efficient Online Capability Synergy for Two-Tower Recommendation](../2604.19269-cs3/README.md) | Kuaishou Technology，2026-04-21 | [已开源](https://github.com/lixiangwang/CS3Rec) | `cs3` |
| 大模型能力与推荐融合 | [Modular Representation Compression: Adapting LLMs for Efficient and Effective Recommendations](../2604.18146-marc/README.md) | Shanghai Jiao Tong University，2026-04-20 | 未发现官方代码 | `marc` |
| 生成、排序与冷启动 | [RankUp: Towards High-rank Representations for Large Scale Advertising Recommender Systems](../2604.17878-rankup/README.md) | Tencent，2026-04-20 | 未发现官方代码 | `rankup` |
| 生成、排序与冷启动 | [GenRec: A Preference-Oriented Generative Framework for Large-Scale Recommendation](../2604.14878-genrec/README.md) | JD.com，2026-04-16 | 未发现官方代码 | `genrec` |
| 生成、排序与冷启动 | [Efficient Retrieval Scaling with Hierarchical Indexing for Large Scale Recommendation](../2604.12965-hill-index/README.md) | Meta / Facebook and Instagram Ads，2026-04-14 | 未发现官方代码 | `hill-index` |
| 生成、排序与冷启动 | [UniRec: Bridging the Expressive Gap between Generative and Discriminative Recommendation via Chain-of-Attribute](../2604.12234-unirec-coa/README.md) | Authors did not disclose affiliation / large-scale e-commerce platform，2026-04-14 | 未发现官方代码 | `unirec-coa` |
| 大模型能力与推荐融合 | [SOLARIS: Speculative Offloading of Latent-bAsed Representation for Inference Scaling](../2604.12110-solaris/README.md) | Meta，2026-04-13 | 未发现官方代码 | `solaris` |
| 生成、排序与冷启动 | [SID-Coord: Coordinating Semantic IDs for ID-based Ranking in Short-Video Search](../2604.10471-sid-coord/README.md) | Kuaishou Technology，2026-04-12 | 未发现官方代码 | `sid-coord` |
| 多阶段排序与混排 | [Dual-Rerank: Fusing Sequential Dependencies and Utility for Generative Reranking](../2604.07420-dual-rerank/README.md) | Kuaishou Technology，2026-04-08 | 未发现官方代码 | `dual-rerank` |
| 生成、排序与冷启动 | [MBGR: Multi-Business Generative Recommendation](../2604.02684-mbgr/README.md) | Meituan，2026-04-03 | 未发现官方代码 | `mbgr` |
| 生成、排序与冷启动 | [RCLRec: Reverse Curriculum Learning for Modeling Sparse Conversions in Generative Recommendation](../2603.28124-rclrec/README.md) | Alibaba International Digital Commerce Group，2026-03-30 | 未发现官方代码 | `rclrec` |
| 生成、排序与冷启动 | [UniScale: Synergistic Entire Space Data and Model Scaling for Search Ranking](../2603.24226-uniscale/README.md) | Taobao & Tmall Group / Alibaba，2026-03-25 | 未发现官方代码 | `uniscale` |
| 生成、排序与冷启动 | [GateSID: Adaptive Gating for Semantic-Collaborative Alignment in Cold-Start Recommendation](../2603.22916-gatesid/README.md) | Alibaba International Digital Commerce，2026-03-24 | 未发现官方代码 | `gatesid` |
| 内容理解、审核与风险控制 | [TagLLM: A Fine-Grained Tag Generation Approach for Note Recommendation](../2603.21481-tagllm/README.md) | Tongji University，2026-03-23 | 未发现官方代码 | `tagllm` |
| 生成、排序与冷启动 | [AIGQ: An End-to-End Hybrid Generative Architecture for E-commerce Query Recommendation](../2603.19710-aigq/README.md) | Taobao & Tmall Group / Alibaba，2026-03-20 | 未发现官方代码 | `aigq` |
| 生成、排序与冷启动 | [GenFacet: End-to-End Generative Faceted Search via Multi-Task Preference Alignment in E-Commerce](../2603.19665-genfacet/README.md) | JD.com，2026-03-20 | 未发现官方代码 | `genfacet` |
| 训练目标与决策优化 | [SaFRO: Satisfaction-Aware Fusion via Dual-Relative Policy Optimization for Short-Video Search](../2603.19585-safro/README.md) | Kuaishou Technology，2026-03-20 | 未发现官方代码 | `safro` |
| 生成、排序与冷启动 | [Deploying Semantic ID-based Generative Retrieval for Large-Scale Podcast Discovery at Spotify](../2603.17540-glide/README.md) | Spotify，2026-03-18 | 未发现官方代码 | `glide` |
| 多阶段排序与混排 | [Constraint-Aware Generative Re-ranking for Multi-Objective Optimization in Advertising Feeds](../2603.04227-cgr/README.md) | Bilibili，2026-03-04 | 未发现官方代码 | `cgr` |
| 生成、排序与冷启动 | [Not All Candidates are Created Equal: Heterogeneity-Aware Pre-ranking](../2603.03770-hap/README.md) | ByteDance / Toutiao，2026-03-04 | [已开源](https://github.com/Toutiao-Rec/HAP) | `hap` |
| 生成、排序与冷启动 | [SORT: A Systematically Optimized Ranking Transformer for Industrial-scale Recommenders](../2603.03988-sort-ranking/README.md) | Alibaba International Digital Commerce，2026-03-04 | 未发现官方代码 | `sort-ranking` |
| 生成、排序与冷启动 | [OneRanker: Unified Generation and Ranking with One Model in Industrial Advertising Recommendation](../2603.02999-oneranker/README.md) | Tencent，2026-03-03 | 未发现官方代码 | `oneranker` |
| 生成、排序与冷启动 | [PinCLIP: Large-scale Foundational Multimodal Representation at Pinterest](../2603.03544-pinclip/README.md) | Pinterest，2026-03-03 | 未发现官方代码 | `pinclip` |
| 大模型能力与推荐融合 | [IDProxy: Cold-Start CTR Prediction for Ads and Recommendation at Xiaohongshu with Multimodal LLMs](../2603.01590-idproxy/README.md) | Xiaohongshu / Shanghai Jiao Tong University / Fudan University，2026-03-02 | 未发现官方代码 | `idproxy` |
| 生成、排序与冷启动 | [Beyond the Flat Sequence: Hierarchical and Preference-Aware Generative Recommendations](../2603.00980-hpgr/README.md) | Harbin Institute of Technology，2026-03-01 | 未发现官方代码 | `hpgr` |
| 大模型能力与推荐融合 | [Zero-shot Cross-domain Knowledge Distillation: A Case study on YouTube Music](../2603.28994-cross-domain-kd/README.md) | Google / YouTube，2026-03 | 未发现官方代码 | `cross-domain-kd` |
| 生成、排序与冷启动 | [Stop Treating Collisions Equally: Qualification-Aware Semantic ID Learning for Recommendation at Industrial Scale](../2603.00632-quasid/README.md) | University of Electronic Science and Technology of China / Kuaishou，2026-02-28 | 未发现官方代码 | `quasid` |
| 生成、排序与冷启动 | [Learning to Reflect and Correct: Towards Better Decoding Trajectories for Large-Scale Generative Recommendation](../2602.23639-grc/README.md) | Alibaba International / Wuhan University，2026-02-27 | 未发现官方代码 | `grc` |
| 生成式推荐 | [Vectorizing the Trie: Efficient Constrained Decoding for LLM-based Generative Retrieval on Accelerators](../../recommendation-components/2602.22647-static-constraint-decoding/README.md) | Google，2026-02-26 | [已开源](https://github.com/youtube/static-constraint-decoding) | `static-constraint-decoding`：仅低成本组件，完整实验不复现 |
| 大模型能力与推荐融合 | [Generative Pseudo-Labeling for Pre-Ranking with LLMs](../2602.20995-gpl-prerank/README.md) | Alibaba Group / Renmin University，2026-02-24 | 未发现官方代码 | `gpl-prerank` |
| 生成、排序与冷启动 | [HiSAC: Hierarchical Sparse Activation Compression for Ultra-long Sequence Modeling in Recommenders](../2602.21009-hisac/README.md) | Alibaba / Taobao，2026-02-24 | 未发现官方代码 | `hisac` |
| 训练目标与决策优化 | [A Long-term Value Prediction Framework In Video Ranking](../2602.17058-ltv-video-ranking/README.md) | Alibaba Group / Tsinghua University，2026-02-19 | 未发现官方代码 | `ltv-video-ranking` |
| 生成、排序与冷启动 | [Bending the Scaling Law Curve in Large-Scale Recommendation Systems](../2602.16986-ultra-hstu/README.md) | Meta，2026-02-19 | 未发现官方代码 | `ultra-hstu` |
| 生成、排序与冷启动 | [Rethinking ANN-based Retrieval: Multifaceted Learnable Index for Large-scale Recommendation System](../2602.16124-mfli/README.md) | Meta，2026-02-18 | 未发现官方代码 | `mfli` |
| 生成、排序与冷启动 | [MixFormer: Co-Scaling Up Dense and Sequence in Industrial Recommenders](../2602.14110-mixformer/README.md) | ByteDance / Douyin，2026-02-15 | 未发现官方代码 | `mixformer` |
| 生成、排序与冷启动 | [Climber-Pilot: A Non-Myopic Generative Recommendation Model Towards Better Instruction-Following](../2602.13581-climber-pilot/README.md) | NetEase Cloud Music，2026-02-14 | 未发现官方代码 | `climber-pilot` |
| 训练目标与决策优化 | [Awakening Dormant Users: Generative Recommendation with Counterfactual Functional Role Reasoning](../2602.13134-rolegen/README.md) | Beihang University，2026-02-13 | 未发现官方代码 | `rolegen` |
| Serving 与研究基础设施 | [CAPTS: Channel-Aware, Preference-Aligned Trigger Selection for Multi-Channel Item-to-Item Retrieval](../2602.12564-capts/README.md) | Kuaishou Technology，2026-02-13 | 未发现官方代码 | `capts` |
| 训练目标与决策优化 | [Jointly Optimizing Debiased CTR and Uplift for Coupons Marketing: A Unified Causal Framework](../2602.12972-unimvt/README.md) | Kuaishou Technology，2026-02-13 | 未发现官方代码 | `unimvt` |
| 大模型能力与推荐融合 | [RGAlign-Rec: Ranking-Guided Alignment for Latent Query Reasoning in Recommendation Systems](../2602.12968-rgalign-rec/README.md) | Forth AI / Shopee / Singapore University of Technology and Design，2026-02-13 | 未发现官方代码 | `rgalign-rec` |
| 内容理解、审核与风险控制 | [RQ-GMM: Residual Quantized Gaussian Mixture Model for Multimodal Semantic Discretization in CTR Prediction](../2602.12593-rq-gmm/README.md) | Tencent，2026-02-13 | 未发现官方代码 | `rq-gmm` |
| 生成、排序与冷启动 | [An Industrial-Scale Sequential Recommender for LinkedIn Feed Ranking](../2602.12354-linkedin-feed-sr/README.md) | LinkedIn，2026-02-12 | 未发现官方代码 | `linkedin-feed-sr` |
| 生成、排序与冷启动 | [Compress, Cross and Scale: Multi-Level Compression Cross Networks for Efficient Scaling in Recommender Systems](../2602.12041-mlcc/README.md) | Bilibili，2026-02-12 | 未发现官方代码 | `mlcc` |
| 空间外部性与广告分配 | [Online Advertising with Spatial Interactions](../../recommendation-components/2602.12481-spatial-ads/README.md) | Google Research，2026-02-12 | 未发现官方代码 | `spatial-ads`：仅低成本组件，完整实验不复现 |
| Serving 与研究基础设施 | [CADET: Context-Conditioned Ads CTR Prediction With a Decoder-Only Transformer](../2602.11410-cadet/README.md) | LinkedIn，2026-02-11 | 未发现官方代码 | `cadet` |
| 生成、排序与冷启动 | [Compute Only Once: UG-Separation for Efficient Large Recommendation Models](../2602.10455-ug-sep/README.md) | ByteDance AML，2026-02-11 | 未发现官方代码 | `ug-sep` |
| 生成、排序与冷启动 | [DiffuReason: Bridging Latent Reasoning and Generative Refinement for Sequential Recommendation](../2602.09744-diffureason/README.md) | Tencent，2026-02-10 | 未发现官方代码 | `diffureason` |
| 生成、排序与冷启动 | [Kunlun: Establishing Scaling Laws for Massive-Scale Recommendation Systems through Unified Architecture Design](../2602.10016-kunlun/README.md) | Meta，2026-02-10 | 未发现官方代码 | `kunlun` |
| 内容理解、审核与风险控制 | [SARM: LLM-Augmented Semantic Anchor for End-to-End Live-Streaming Ranking](../2602.09401-sarm/README.md) | Institute of Information Engineering, CAS / Kuaishou，2026-02-10 | 未发现官方代码 | `sarm` |
| 大模型能力与推荐融合 | [Self-Evolving Recommendation System: End-To-End Autonomous Model Optimization With LLM Agents](../2602.10226-self-evolving-rec/README.md) | Google / YouTube，2026-02-10 | 未发现官方代码 | `self-evolving-rec` |
| Serving 与研究基础设施 | [SMES: Towards Scalable Multi-Task Recommendation via Expert Sparsity](../2602.09386-smes/README.md) | Kuaishou Technology，2026-02-10 | 未发现官方代码 | `smes` |
| Serving 与研究基础设施 | [ML-DCN: Masked Low-Rank Deep Crossing Network Towards Scalable Ads Click-through Rate Prediction at Pinterest](../2602.09194-ml-dcn/README.md) | Pinterest，2026-02-09 | 未发现官方代码 | `ml-dcn` |
| 生成、排序与冷启动 | [PIT: A Dynamic Personalized Item Tokenizer for End-to-End Generative Recommendation](../2602.08530-pit/README.md) | Beijing University of Posts and Telecommunications，2026-02-09 | 未发现官方代码 | `pit` |
| 生成、排序与冷启动 | [MDL: A Unified Multi-Distribution Learner in Large-scale Industrial Recommendation through Tokenization](../2602.07520-mdl/README.md) | ByteDance / Douyin，2026-02-07 | 未发现官方代码 | `mdl` |
| 生成、排序与冷启动 | [MSN: A Memory-based Sparse Activation Scaling Framework for Large-scale Industrial Recommendation](../2602.07526-msn/README.md) | ByteDance / Douyin Search，2026-02-07 | 未发现官方代码 | `msn` |
| 广告归因与弱监督 | [Statistical Learning from Attribution Sets](../../recommendation-components/2602.06276-attribution-sets/README.md) | Google Research，2026-02-06 | 未发现官方代码 | `attribution-sets`：仅低成本组件，完整实验不复现 |
| 生成、排序与冷启动 | [TokenMixer-Large: Scaling Up Large Ranking Models in Industrial Recommenders](../2602.06563-tokenmixer-large/README.md) | ByteDance，2026-02-06 | 未发现官方代码 | `tokenmixer-large` |
| 生成、排序与冷启动 | [DOS: Dual-Flow Orthogonal Semantic IDs for Recommendation in Meituan](../2602.04460-dos/README.md) | Meituan，2026-02-04 | 未发现官方代码 | `dos` |
| 大模型能力与推荐融合 | [Unifying Ranking and Generation in Query Auto-Completion via Retrieval-Augmented Generation and Multi-Objective Alignment](../2602.01023-rag-qac/README.md) | Apple，2026-02-01 | 未发现官方代码 | `rag-qac` |
| 生成、排序与冷启动 | [Generative Recommendation for Large-Scale Advertising](../2602.22732-gr4ad/README.md) | Kuaishou，2026-02 | 未发现官方代码 | `gr4ad` |
| 大模型能力与推荐融合 | [S-GRec: Personalized Semantic-Aware Generative Recommendation with Asymmetric Advantage](../2602.10606-s-grec/README.md) | Tencent / WeChat Channels，2026-02 | 未发现官方代码 | `s-grec` |
| 大模型能力与推荐融合 | [SIGMA: A Semantic-Grounded Instruction-Driven Generative Multi-Task Recommender at AliExpress](../2602.22913-sigma/README.md) | Alibaba / AliExpress，2026-02 | 未发现官方代码 | `sigma` |
| 生成、排序与冷启动 | [OneMall: One Model, More Scenarios -- End-to-End Generative Recommender Family at Kuaishou E-Commerce](../2601.21770-onemall/README.md) | Kuaishou，2026-01-29 | 未发现官方代码 | `onemall` |
| 生成、排序与冷启动 | [Zenith: Scaling up Ranking Models for Billion-scale Livestreaming Recommendation](../2601.21285-zenith/README.md) | North Carolina State University，2026-01-29 | 未发现官方代码 | `zenith` |
| Serving 与研究基础设施 | [Towards End-to-End Alignment of User Satisfaction via Questionnaire in Video Recommendation](../2601.20215-easq/README.md) | Kuaishou Technology，2026-01-28 | 未发现官方代码 | `easq` |
| 大模型能力与推荐融合 | [LLaTTE: Scaling Laws for Multi-Stage Sequence Modeling in Large-Scale Ads Recommendation](../2601.20083-llatte/README.md) | Meta，2026-01-27 | 未发现官方代码 | `llatte` |
| 生成、排序与冷启动 | [S2GR: Stepwise Semantic-Guided Reasoning in Latent Space for Generative Recommendation](../2601.18664-s2gr/README.md) | Kuaishou Technology，2026-01-26 | 未发现官方代码 | `s2gr` |
| 生成、排序与冷启动 | [Unleashing the Potential of Sparse Attention on Long-term Behaviors for CTR Prediction](../2601.17836-sparsectr/README.md) | Institute of Software, Chinese Academy of Sciences，2026-01-25 | 未发现官方代码 | `sparsectr` |
| 训练目标与决策优化 | [Hierarchical Contextual Uplift Bandits for Catalog Personalization](../2601.14333-hcub/README.md) | Dream11，2026-01-20 | 未发现官方代码 | `hcub` |
| 生成、排序与冷启动 | [HyFormer: Revisiting the Roles of Sequence Modeling and Feature Interaction in CTR Prediction](../2601.12681-hyformer/README.md) | ByteDance / Douyin Search，2026-01-19 | 未发现官方代码 | `hyformer` |
| Serving 与研究基础设施 | [Applying Embedding-Based Retrieval to Airbnb Search](../2601.06873-airbnb-ebr/README.md) | Airbnb，2026-01-11 | 未发现官方代码 | `airbnb-ebr` |
| 生成、排序与冷启动 | [PROMISE: Process Reward Models Unlock Test-Time Scaling Laws in Generative Recommendations](../2601.04674-promise/README.md) | Kuaishou Technology，2026-01-08 | 未发现官方代码 | `promise` |
| 多阶段排序与混排 | [Rethinking Multi-objective Ranking Ensemble in Recommender System: From Score Fusion to Rank Consistency](../2601.02955-harmonrank/README.md) | Kuaishou Technology，2026-01-06 | 未发现官方代码 | `harmonrank` |
| 生成、排序与冷启动 | [Cold-Starting Podcast Ads and Promotions with Multi-Task Learning on Spotify](../2601.02306-podcast-mtl/README.md) | Spotify，2026-01-05 | 未发现官方代码 | `podcast-mtl` |
| 生成、排序与冷启动 | [HiGR: Industrial-Scale Hierarchical Generative Slate Recommendation Framework in Tencent](../2512.24787-higr/README.md) | Tencent，2025-12-31 | 未发现官方代码 | `higr` |
| 大模型能力与推荐融合 | [RecGPT-V2 Technical Report](../2512.14503-recgpt-v2/README.md) | Alibaba / Taobao，2025-12-16 | 未发现官方代码 | `recgpt-v2` |
| 训练目标与决策优化 | [ELBO_TDS: Temporal Distribution Shift Generalization for Industry-Scale Recommender Systems](../../recommendation-components/2511.21032-elbo-tds/README.md) | Shopee，2025-11-26 | [原作者入口](https://github.com/FuCongResearchSquad/ELBO4TDS)；公开作者仓库已核验，许可证未找到；按公式独立实现 | `elbo-tds`：仅低成本组件，完整实验不复现 |
| 序列与图结构 | [TESR: Target-Aware Early-Stage Ranking through Model–Serving Co-Design](../../recommendation-components/2511.21095-tesr/README.md) | Meta Platforms, Inc.，2025-11-26 | 未发现官方代码 | 资料键 `tesr`：私有资产缺失，不复现（审查 DONE）；成本未知，无可执行入口。 |
| 生成、排序与冷启动 | [DualGR: Generative Retrieval with Long and Short-Term Interests Modeling](../2511.12518-dualgr/README.md) | USTC / Kuaishou Technology，2025-11-16 | 未发现官方代码 | `dualgr` |
| 生成、排序与冷启动 | [OneTrans: Unified Feature Interaction and Sequence Modeling with One Transformer in Industrial Recommender](../2510.26104-onetrans/README.md) | ByteDance，2025-10-30 | 未发现官方代码 | `onetrans` |
| 大模型能力与推荐融合 | [From Reasoning LLMs to BERT: A Two-Stage Distillation Framework for Search Relevance](../2510.11056-crsd/README.md) | Meituan，2025-10-13 | 未发现官方代码 | `crsd` |
| 大模型能力与推荐融合 | [PLUM: Adapting Pre-trained Language Models for Industrial-scale Generative Recommendations](../2510.07784-plum/README.md) | Google DeepMind / YouTube，2025-10-09 | 未发现官方代码 | `plum` |
| 生成、排序与冷启动 | [IntSR: An Integrated Generative Framework for Search and Recommendation](../2509.21179-intsr/README.md) | Alibaba / Amap，2025-09-25 | 未发现官方代码 | `intsr` |
| 生成、排序与冷启动 | [OnePiece: Bringing Context Engineering and Reasoning to Industrial Cascade Ranking](../2509.18091-onepiece/README.md) | Shopee，2025-09-22 | 未发现官方代码 | `onepiece` |
| 训练目标与决策优化 | [Deep Reinforcement Learning for Ranking Utility Tuning in the Ad Recommender System at Pinterest](../2509.05292-drl-put/README.md) | Pinterest，2025-09-05 | 未发现官方代码 | `drl-put` |
| 训练目标与决策优化 | [MPFormer: Adaptive Framework for Industrial Multi-Task Personalized Sequential Retriever](../2508.20400-mpformer/README.md) | Kuaishou Technology，2025-08-28 | 未发现官方代码 | `mpformer` |
| 生成、排序与冷启动 | [OneRec-V2 Technical Report](../2508.20900-onerec-v2/README.md) | Kuaishou，2025-08 | 未发现官方代码 | `onerec-v2` |
| 生成、排序与冷启动 | [SaviorRec: Semantic-Behavior Alignment for Cold-Start Recommendation](../2508.01375-saviorrec/README.md) | Alibaba，2025-08 | 未发现官方代码 | `saviorrec` |
| 生成、排序与冷启动 | [RankMixer: Scaling Up Ranking Models in Industrial Recommenders](../2507.15551-rankmixer/README.md) | ByteDance / Douyin，2025-07-21 | 未发现官方代码 | `rankmixer` |
| 生成、排序与冷启动 | [Click A, Buy B: Rethinking Conversion Attribution in E-Commerce Recommendations](../2507.15113-click-a-buy-b/README.md) | Pinterest，2025-07-20 | 未发现官方代码 | `click-a-buy-b` |
| 大模型能力与推荐融合 | [PinFM: Foundation Model for User Activity Sequences at a Billion-scale Visual Discovery Platform](../2507.12704-pinfm/README.md) | Pinterest，2025-07-17 | 未发现官方代码 | `pinfm` |
| 生成、排序与冷启动 | [Scaling Recommender Transformers to One Billion Parameters](../2507.15994-argus/README.md) | Yandex，2025-07 | 未发现官方代码 | `argus` |
| 生成、排序与冷启动 | [Macro Graph of Experts for Billion-Scale Multi-Task Recommendation](../2506.10520-mgoe/README.md) | Alibaba，2025-06-12 | [已开源](https://github.com/RainmannnnN/MGOE) | `mgoe` |
| Serving 与研究基础设施 | [RADAR: Recall Augmentation through Deferred Asynchronous Retrieval](../2506.07261-radar/README.md) | Meta，2025-06-08 | 未发现官方代码 | `radar` |
| 生成、排序与冷启动 | [TransAct V2: Lifelong User Action Sequence Modeling on Pinterest Recommendation](../2506.02267-transact-v2/README.md) | Pinterest，2025-06-02 | 未发现官方代码 | `transact-v2` |
| 生成、排序与冷启动 | [A Generative Re-ranking Model for List-level Multi-objective Optimization at Taobao](../2505.07197-sort-gen/README.md) | Alibaba / Taobao & Tmall，2025-05-12 | 未发现官方代码 | `sort-gen` |
| 生成、排序与冷启动 | [LONGER: Scaling Up Long Sequence Modeling in Industrial Recommenders](../2505.04421-longer/README.md) | ByteDance / Douyin，2025-05-07 | 未发现官方代码 | `longer` |
| 生成、排序与冷启动 | [Towards Large-scale Generative Ranking](../2505.04180-genrank/README.md) | Xiaohongshu，2025-05 | 未发现官方代码 | `genrank` |
| 生成、排序与冷启动 | [PinRec: Outcome-Conditioned, Multi-Token Generative Retrieval for Industry-Scale Recommendation Systems](../2504.10507-pinrec/README.md) | Pinterest，2025-04 | 未发现官方代码 | `pinrec` |
| 生成、排序与冷启动 | [Sparse Meets Dense: Unified Generative Recommendations with Cascaded Sparse-Dense Representations](../2503.02453-cobra/README.md) | Baidu，2025-03 | 未发现官方代码 | `cobra` |
| 生成、排序与冷启动 | [OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment](../2502.18965-onerec/README.md) | Kuaishou，2025-02-26 | 未发现官方代码 | `onerec` |
| 大模型能力与推荐融合 | [FilterLLM: Text-To-Distribution LLM for Billion-Scale Cold-Start Recommendation](../2502.16924-filterllm/README.md) | Alibaba，2025-02-24 | 未发现官方代码 | `filterllm` |
| 生成、排序与冷启动 | [FuXi-α: Scaling Recommendation Model with Feature Interaction Enhanced Transformer](../2502.03036-fuxi-alpha/README.md) | Huawei / USTC，2025-02-05 | [已开源](https://github.com/USTC-StarTeam/FuXi-alpha) | `fuxi-alpha` |
| 大模型能力与推荐融合 | [MIM: Multi-modal Content Interest Modeling Paradigm for User Behavior Modeling](../2502.00321-mim/README.md) | Alibaba / Taobao，2025-02-01 | [已开源](https://pan.quark.cn/s/8fc8ec3e74f3) | `mim` |
| 大模型能力与推荐融合 | [Bursting Filter Bubble: Enhancing Serendipity Recommendations with Aligned Large Language Models](../2502.13539-seral/README.md) | Alibaba / Taobao，2025-02 | 未发现官方代码 | `seral` |
| 生成、排序与冷启动 | [SessionRec: Next Session Prediction Paradigm For Generative Sequential Recommendation](../2502.10157-sessionrec/README.md) | Meituan，2025-02 | 未发现官方代码 | `sessionrec` |
| 大模型能力与推荐融合 | [Unlocking Scaling Law in Industrial Recommendation Systems with a Three-step Paradigm based Large User Model](../2502.08309-lum/README.md) | Alibaba，2025-02 | 未发现官方代码 | `lum` |
| 生成、排序与冷启动 | [AdaF²M²: Comprehensive Learning and Responsive Leveraging Features in Recommendation System](../2501.15816-adaf2m2/README.md) | ByteDance / Douyin，2025-01-27 | 未发现官方代码 | `adaf2m2` |
| 大模型能力与推荐融合 | [Balancing Efficiency and Effectiveness: An LLM-Infused Approach for Optimized CTR Prediction](../2412.06860-msd/README.md) | Meituan，2024-12 | 未发现官方代码 | `msd` |
| 大模型能力与推荐融合 | [PRECISE: Pre-training Sequential Recommenders with Collaborative and Semantic Information](../2412.06308-precise/README.md) | Tencent / WeChat，2024-12 | 未发现官方代码 | `precise` |
| 大模型能力与推荐融合 | [LEADRE: Multi-Faceted Knowledge Enhanced LLM Empowered Display Advertisement Recommender System](../2411.13789-leadre/README.md) | Tencent / WeChat，2024-11 | 未发现官方代码 | `leadre` |
| 生成、排序与冷启动 | [TWIN V2: Scaling Ultra-Long User Behavior Sequence Modeling for Enhanced CTR Prediction at Kuaishou](../2407.16357-twin-v2/README.md) | Kuaishou，2024-07-23 | 未发现官方代码 | `twin-v2` |
| 多阶段排序与混排 | [Contextual Distillation Model for Diversified Recommendation](../2406.09021-cdm/README.md) | Kuaishou Technology，2024-06-13 | 未发现官方代码 | `cdm` |
| 生成、排序与冷启动 | [Counteracting Duration Bias in Video Recommendation via Counterfactual Watch Time](../2406.07932-cwm/README.md) | Kuaishou Technology / Renmin University of China，2024-06-12 | [已开源](https://github.com/hyz20/CWM) | `cwm` |
| 大模型能力与推荐融合 | [Knowledge Adaptation from Large Language Model to Recommendation for Practical Industrial Application](../2405.03988-learn/README.md) | Kuaishou，2024-05 | 未发现官方代码 | `learn` |
| 大模型能力与推荐融合 | [A Large Language Model Enhanced Sequential Recommender for Joint Video and Comment Recommendation](../2403.13574-lsvcr/README.md) | Kuaishou，2024-03 | [已开源](https://github.com/RUCAIBox/LSVCR) | `lsvcr` |
| 大模型能力与推荐融合 | [Breaking the Length Barrier: LLM-Enhanced CTR Prediction in Long Textual User Behaviors](../2403.19347-bahe/README.md) | Ant Group，2024-03 | 未发现官方代码 | `bahe` |
| 大模型能力与推荐融合 | [NoteLLM: A Retrievable Large Language Model for Note Recommendation](../2403.01744-notellm/README.md) | Xiaohongshu，2024-03 | 未发现官方代码 | `notellm` |
| 生成、排序与冷启动 | [Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers for Generative Recommendations](../2402.17152-hstu/README.md) | Meta，2024-02-27 | [已开源](https://github.com/meta-recsys/generative-recommenders) | `hstu` |
| 大模型能力与推荐融合 | [Large Language Model based Long-tail Query Rewriting in Taobao Search](../2311.03758-beque/README.md) | Alibaba，2023-11 | 未发现官方代码 | `beque` |
| 大模型能力与推荐融合 | [Towards Open-World Recommendation with Knowledge Augmentation from Large Language Models](../2306.10933-kar/README.md) | Huawei，2023-06 | 未发现官方代码 | `kar` |
| 生成、排序与冷启动 | [Recommender Systems with Generative Retrieval](../2305.05065-tiger/README.md) | Google / Google DeepMind，2023-05-08 | 未发现官方代码 | `tiger` |
| 大模型能力与推荐融合 | [M6-Rec: Generative Pretrained Language Models are Open-Ended Recommender Systems](../2205.08084-m6rec/README.md) | Alibaba，2022-05 | 未发现官方代码 | `m6rec` |
| 生成、排序与冷启动 | [Progressive Layered Extraction (PLE): A Novel Multi-Task Learning Model for Personalized Recommendations](../recsys2020-ple-ple/README.md) | Tencent，2020-09-22 | 未发现官方代码 | `ple` |
| 生成、排序与冷启动 | [DCN V2: Improved Deep & Cross Network and Practical Lessons for Web-scale Learning to Rank Systems](../2008.13535-dcn-v2/README.md) | Google，2020-08-19 | 未发现官方代码 | `dcn-v2` |
| 生成、排序与冷启动 | [Search-based User Interest Modeling with Lifelong Sequential Behavior Data for CTR Prediction](../2006.05639-sim/README.md) | Alibaba，2020-06-10 | 未发现官方代码 | `sim` |
| 生成、排序与冷启动 | [Behavior Sequence Transformer for E-commerce Recommendation in Alibaba](../1905.06874-bst/README.md) | Alibaba，2019-05-15 | 未发现官方代码 | `bst` |
| 生成、排序与冷启动 | [Deep Interest Evolution Network for Click-Through Rate Prediction](../1809.03672-dien/README.md) | Alibaba，2018-09-11 | [已开源](https://github.com/mouna99/dien) | `dien` |
| 生成、排序与冷启动 | [Self-Attentive Sequential Recommendation](../1808.09781-sasrec/README.md) | UC San Diego，2018-08-20 | [已开源](https://github.com/kang205/SASRec) | `sasrec` |
| 生成、排序与冷启动 | [Modeling Task Relationships in Multi-task Learning with Multi-gate Mixture-of-Experts](../kdd2018-mmoe-mmoe/README.md) | Google，2018-08-19 | 未发现官方代码 | `mmoe` |
| 生成、排序与冷启动 | [Entire Space Multi-Task Model: An Effective Approach for Estimating Post-Click Conversion Rate](../1804.07931-esmm/README.md) | Alibaba，2018-04-21 | 未发现官方代码 | `esmm` |
| 生成、排序与冷启动 | [Deep Interest Network for Click-Through Rate Prediction](../1706.06978-din/README.md) | Alibaba，2017-06-21 | [已开源](https://github.com/zhougr1993/DeepInterestNetwork) | `din` |
| 生成、排序与冷启动 | [DeepFM: A Factorization-Machine based Neural Network for CTR Prediction](../1703.04247-deepfm/README.md) | Huawei Noah's Ark Lab，2017-03-13 | 未发现官方代码 | `deepfm` |
| 生成、排序与冷启动 | [Deep Neural Networks for YouTube Recommendations](../recsys2016-youtube-dnn-youtube-dnn/README.md) | Google / YouTube，2016-09-15 | 未发现官方代码 | `youtube-dnn` |
| 生成、排序与冷启动 | [Wide & Deep Learning for Recommender Systems](../1606.07792-wide-deep/README.md) | Google，2016-06-24 | [已开源](https://github.com/tensorflow/models/tree/master/official/r1/wide_deep) | `wide-deep` |

</div>

分类浏览：

- [按公司](by-company.md)
- [按主题](by-topic.md)
- [按年月](by-month.md)
