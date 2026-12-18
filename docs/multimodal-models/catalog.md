# 多模态大模型方法索引

本页汇总论文实现与高成本研究资料；收录不等于已实现。公开数据实跑与 GPU 验收状态请查各篇详情和回执。
底座 connector 与论文 genome 的对应关系也在同一处维护。

## 论文实现与研究资料

<div class="ar-method-index" markdown>

| 方法族 | 论文 / 官方模型 | 机构与日期 | Adapter / 独立组件 |
|---|---|---|---|
| 音乐音源分离 | [DeFormer: Latent-Based Music Source Separation Beyond Four Stems](../multimodal-models/2612.27220-deformer/README.md) | FAIR at Meta，2026-12-16 | `deformer` |
| 视觉状态转移监督 | [Structure-from-Motion by Looping a Feedforward Transformer](../multimodal-models/2612.10865-loopmap-stop/README.md) | Meta Reality Labs，2026-12-07 | `loopmap-stop` |
| 多实例编辑与注意力隔离 | [Fuxi: Conflict-Aware Tri-Level Coordination for Unified Multimodal Understanding and Generation](../multimodal-models/2612.09674-fuxi-role/README.md) | University of Hong Kong，2026-12-06 | `fuxi-role` |
| 原生音频与实时交互 | [Gemini 4 Audio (Live, Live Translate)](../multimodal-models/google-deepmind-20261202-gemini-4-audio/README.md) | Google DeepMind，2026-12-02 | 未复现（高成本资料） |
| 无权重更新的视频上下文学习 | [Video models are in-context learners](../multimodal-models/2611.40122-video-icl/README.md) | Google DeepMind，2026-11-29 | `video-icl` |
| 持续指令适配与LoRA合成 | [SEARS: Semantic Expert Allocation with Retention-guided Synthesis for Multimodal Continual Instruction Tuning](../multimodal-models/2611.36074-sears/README.md) | Xidian University，2026-11-26 | `sears` |
| 长视频生成与Agent记忆 | [Agentic LongLive: Asynchronous Agentic Memory for Long Video Generation](../multimodal-models/2611.34907-agentic-longlive/README.md) | The Chinese University of Hong Kong (CUHK)，2026-11-25 | 未复现（高成本资料） |
| 语音事件与人类误报评测 | [FEND: Far-End Detection in Outbound Voice AI Calls](../multimodal-models/2611.18050-fend-protocol/README.md) | Observe.AI, India，2026-11-13 | `fend-protocol` |
| 页面检索与系统测量 | [Towards High-Performance Multimodal Discovery: Evaluating Retrieval Efficacy and Operational Scalability in Digital Libraries](../multimodal-models/2611.17726-multimodal-library-protocol/README.md) | Indiana University，2026-11-13 | `multimodal-library-protocol` |
| 视觉状态转移监督 | [Back to Pixels: Lifting Latent Video Diffusion into Pixel Space](../multimodal-models/2611.17336-pixvid/README.md) | Roblox，2026-11-12 | 未复现（高成本资料） |
| 持续航空空间评测 | [RSLiveBench-UAV: A Continually Evolving Vision-Language Benchmark for Aerial Spatial Intelligence](../multimodal-models/2611.14953-rslivebench-uav-protocol/README.md) | East China Normal University，2026-11-11 | `rslivebench-uav-protocol` |
| 多流语音单元与打分 | [GSLM2: Multi-Stream Speech Representation Learning and Generative Spoken Language Modeling](../multimodal-models/2611.01143-gslm2/README.md) | Meta Superintelligence Labs，2026-10-31 | `gslm2` |
| 图像匹配与稀疏对应 | [FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation](../multimodal-models/2610.32976-flexglue/README.md) | ETH Zurich，2026-10-23 | 未复现（高成本资料） |
| 统一动作表示与条件注意力 | [UniAction: Unified Action Conditioning for World Models](../multimodal-models/2610.32977-uniaction/README.md) | Stanford University，2026-10-23 | `uniaction` |
| 代码、视频与动作联合生成 | [Agentic World Action Models](../multimodal-models/2610.30136-aw0/README.md) | UC Berkeley，2026-10-21 | 未复现（高成本资料） |
| 单次前向结构化重排 | [Multimodal Reranking Is a System One Decision](../multimodal-models/2610.28435-system-one-rerank/README.md) | Aalto University，2026-10-20 | `system-one-rerank` |
| 视觉证据约束蒸馏 | [CV-OPD: Contrastive Vision On-policy Distillation](../reproductions/2610.13264-cv-opd/README.md) | Xiamen University，2026-10-09 | `cv-opd` |
| 视觉 token 压缩与动态证据恢复 | [Look Back, Think Ahead: Visual Memory on Demand for Efficient Multimodal Reasoning](../multimodal-models/2610.12060-vimod/README.md) | City University of Hong Kong，2026-10-08 | `vimod` |
| 冻结中间层探针与验证器自举 | [Unsupervised Multimodal Reward Modeling](../reproductions/2610.12707-umrm/README.md) | Massachusetts Institute of Technology，2026-10-08 | `umrm` |
| 视觉 token 压缩与动态证据恢复 | [V-CoLA: Vision Token Compression with Linear Attention](../multimodal-models/2610.11251-vcola/README.md) | Alibaba Cloud Computing，2026-10-08 | `vcola` |
| 视觉状态转移监督 | [WOVEN: Weaving Visual World Modeling into Multimodal LLMs](../reproductions/2610.12417-woven/README.md) | Northwestern University，2026-10-08 | `woven` |
| 视觉 token 与跨模态检索 | [EmbeddingGemma 2: Unified and Efficient Multimodal Representations](../multimodal-models/embeddinggemma2/README.md) | Google，2026-10-06 | `embedding-gemma2` |
| 视觉 token 与跨模态检索 | [StackTok: Accelerating VLMs Inference with Budget-Adaptive Visual Token Selection](../multimodal-models/2609.16841-stacktok/README.md) | Sichuan University，2026-09-15 | `stacktok` |
| 视频理解与 token 压缩 | [VideoMM: Adaptive Macro-Micro Inference for Efficient Video MLLMs](../multimodal-models/2609.16722-videomm/README.md) | University of Science and Technology of China，2026-09-15 | `videomm` |
| 音频描述与对比排序 | [From Visual Cues to Spoken Narration: Rethinking Audio Description](../multimodal-models/2609.01725-cue2narrate-drl/README.md) | TU Darmstadt & hessian.AI，2026-09-01 | `cue2narrate-drl` |
| 生成辅助监督与理解增强 | [Generation as Auxiliary Supervision: Enhancing Visual Understanding at Zero Inference Overhead via Decoupled Embedding Prediction](../reproductions/2608.12209-gas/README.md) | ByteDance，2026-08-12 | `gas` |
| 视觉提示工程 | [Visual prompt engineering for video models](../multimodal-models/2607.25537-visual-prompt-engineering/README.md) | Google DeepMind，2026-07-28 | 未复现（仅研究资料） |
| 生成骨干的任务适配 | [Video Generation Models are General-Purpose Vision Learners](../multimodal-models/2607.09024-genception/README.md) | Google DeepMind; University of Toronto，2026-07-10 | 未复现（仅研究资料） |
| 多实例编辑与注意力隔离 | [Editing Everything Everywhere All at Once](../multimodal-models/2606.31278-mice/README.md) | University of Modena and Reggio Emilia，2026-06-30 | `mice` |
| 视频嵌入统一评测 | [MVEB: Massive Video Embedding Benchmark](../multimodal-models/2606.14958-mveb/README.md) | Harvard University，2026-06-12 | 未复现（高成本资料） |
| 全模态嵌入与模态遵循 | [MMEB-V3: Measuring the Performance Gaps of Omni-Modality Embedding Models](../multimodal-models/2604.23321-mmeb-v3/README.md) | Eastern Institute of Technology, Ningbo，2026-04-25 | `mmeb-v3` |
| 低资源语音翻译评测 | [NaijaS2ST: A Multi-Accent Benchmark for Speech-to-Speech Translation in Low-Resource Nigerian Languages](../multimodal-models/2604.16287-naijas2st/README.md) | Mila - Quebec AI Institute，2026-04-17 | 未复现（高成本资料） |
| 音视频文化理解评测 | [AVMeme Exam: A Multimodal Multilingual Multicultural Benchmark for LLMs' Contextual and Cultural Knowledge and Thinking](../multimodal-models/2601.17645-avmeme-exam/README.md) | Columbia University，2026-01-25 | `avmeme-exam` |
| 图文联合生成与奖励后训练 | [Unified Text-Image Generation with Weakness-Targeted Post-Training](../multimodal-models/2601.04339-weakness-targeted-rwr/README.md) | FAIR at Meta SuperIntelligence Labs，2026-01-07 | 未复现（仅研究资料） |
| 零样本感知与推理 | [Video models are zero-shot learners and reasoners](../multimodal-models/2509.20328-video-zero-shot/README.md) | Google DeepMind，2025-09-24 | 未复现（仅研究资料） |
| 未来轨迹与分布评测 | [Frozen Forecasting: A Unified Evaluation](../multimodal-models/2507.13942-frozen-forecasting/README.md) | Google DeepMind，2025-07-18 | `frozen-forecasting` |
| 高效视觉 token 压缩 | [SmolVLM: Redefining small and efficient multimodal models](../reproductions/2504.05299-smolvlm/README.md) | Hugging Face，2025-04-07 | `smolvlm` |
| 对比预训练与自蒸馏 | [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](../reproductions/2502.14786-siglip2/README.md) | Google DeepMind，2025-02-20 | `siglip2` |
| 跨模态对齐与检索 | [AMELI: Enhancing Multimodal Entity Linking with Fine-Grained Attributes](../multimodal-models/2305.14725-ameli/README.md) | Virginia Tech，2023-05-24 | 未复现（仅研究资料） |
| 视觉 token 与跨模态检索 | [Visual Instruction Tuning](../reproductions/2304.08485-llava/README.md) | University of Wisconsin-Madison，2023-04-17 | `llava` |
| 跨模态连接器与冻结骨干 | [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](../reproductions/2301.12597-blip2/README.md) | Salesforce Research，2023-01-30 | `blip2` |
| 视觉 token 与跨模态检索 | [Learning Transferable Visual Models From Natural Language Supervision](../reproductions/2103.00020-clip/README.md) | OpenAI，2021-02-26 | `clip` |

</div>

## 可进入 evolve 的论文算子

| Genome | 来源 | 主要变化 |
|---|---|---|
| `micro_vlm_linear` | CLIP / LLaVA 基础投影 | 保留全部 patch token 的线性连接器 |
| `micro_vlm_mlp` | LLaVA | 两层非线性 projector |
| `micro_vlm_qformer` | BLIP-2 | 可学习 query cross-attention，16→4 token |
| `micro_vlm_pixelshuffle` | SmolVLM | 2×2 space-to-depth，16→4 token |
| `objective:siglip2` | SigLIP 2 | sigmoid 图文目标与 masked-view consistency |

分类浏览：[按机构/公司/学校](catalog/by-organization.md) · [按主题](catalog/by-topic.md) · [按年份](catalog/by-year.md)
