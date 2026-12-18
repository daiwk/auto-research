# 多模态大模型：按机构/公司/学校

按论文一作第一署名单位聚合；单位内按首次公开日期倒序排列。

## Aalto University

- 2026-10-20 · [Multimodal Reranking Is a System One Decision](../../multimodal-models/2610.28435-system-one-rerank/README.md)（`system-one-rerank`）：论文把重排视作一个选择决策：把 query 和首阶段候选放入同一多模态上下文，让通用视觉语言模型比较全部候选。它不生成排序文本，也不额外训练一个 pointwise reranker，而是在首个答案位置直接读取候选字母的概率。该读出继承 setwise / FIRST 的方法；论文的新论点与实验是通用 VLM 在图像、视觉文档上的零样本表现，以及纯文本 decision tuning 是否迁移到视觉重排。

## Alibaba Cloud Computing

- 2026-10-08 · [V-CoLA: Vision Token Compression with Linear Attention](../../multimodal-models/2610.11251-vcola/README.md)（`vcola`）：传统视觉 Token 筛选依赖 softmax attention 或特征相似度，不能直接迁移到包含 Gated DeltaNet 的混合 VLM。V-CoLA 用线性注意力最终状态的可回读程度衡量长期保留，再用更新前后状态对短窗口 query 的响应变化衡量独特性；按累计重要性划分连续块并加权合并，深层再退出视觉 Token。[方法见官方正文第 3 节](https://arxiv.org/html/2610.11251v1#S3)。

## ByteDance

- 2026-08-12 · [Generation as Auxiliary Supervision: Enhancing Visual Understanding at Zero Inference Overhead via Decoupled Embedding Prediction](../../reproductions/2608.12209-gas/README.md)（`gas`）：常规 MLLM 只用文本 next-token loss，视觉结构只能被语言间接监督；统一理解/生成模型又会把生成参数和开销留到部署阶段。GAS 把生成改成纯训练期辅助任务：理解分支与生成分支共享较低层视觉路径，上层 Transformer 参数解耦；生成分支在与 LLM 输入相同的连续视觉空间自回归预测目标图像 embedding。

## City University of Hong Kong

- 2026-10-08 · [Look Back, Think Ahead: Visual Memory on Demand for Efficient Multimodal Reasoning](../../multimodal-models/2610.12060-vimod/README.md)（`vimod`）：一次性压缩图像可能丢掉后续推理需要的细节。DART 学习可变区域大小和成员，生成始终驻留的 Coarse KV；原始 Fine KV 仍保留。TRACE 根据已生成文本的因果隐状态决定保持或替换工作集，通过 Joint-KV 恢复原始细节。

## Columbia University

- 2026-01-25 · [AVMeme Exam: A Multimodal Multilingual Multicultural Benchmark for LLMs' Contextual and Cultural Knowledge and Thinking](../../multimodal-models/2601.17645-avmeme-exam/README.md)（`avmeme-exam`）：常见语音基准偏向转写与声学事件，难以判断模型是否理解声音在特定社区中的隐喻、幽默和使用场景。AVMeme Exam 收集多语言、多文化短音视频，以选择题同时考察音频、语言、情境、情绪、流行原因、应用方式和世界知识。完整集 `meme-full` 有 1,032 条，移除文本捷径后的主集 `meme-main` 有 846 条。

## ETH Zurich

- 2026-10-23 · [FlexGlue: Sparse-to-Dense Feature Matching and Visual Disambiguation](../../multimodal-models/2610.32976-flexglue/README.md)（`flexglue`）：稀疏matcher受两图keypoint重复检测能力限制，dense matcher则昂贵，而且两者常只在共视正样本训练，面对对称建筑等doppelganger会给出高置信假匹配。FlexGlue在stride8全图token网格上先做self/cross attention，再只对给定query插值读取特征并寻找另一图的坐标。局部3×3窗口读取避免全局期望在多个候选间平均；轻量MLP对两个方向的offset bins取期望做局部细化。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## East China Normal University

- 2026-11-11 · [RSLiveBench-UAV: A Continually Evolving Vision-Language Benchmark for Aerial Spatial Intelligence](../../multimodal-models/2611.14953-rslivebench-uav-protocol/README.md)（`rslivebench-uav-protocol`）：航空空间题需要跨视角实体匹配、真实几何与新观察，不是给旧图片改写问题。作者将持续实地 UAV 采集、实体中心的答案生产、四场景滚动窗口和延迟公开答案组合成持续 benchmark。新版本只接受上一发布与本次发布之间拍摄的图像；每次退役最早入窗场景，更新的是 25% **场景**，不是固定 25% 题目或分数。[§3、附录评分协议](https://arxiv.org/html/2611.14953v1#S3)

## Eastern Institute of Technology, Ningbo

- 2026-04-25 · [MMEB-V3: Measuring the Performance Gaps of Omni-Modality Embedding Models](../../multimodal-models/2604.23321-mmeb-v3/README.md)（`mmeb-v3`）：单一图文检索成绩不足以判断统一嵌入模型是否适合音频、文档、Agent 工具检索或跨模态混合候选。MMEB-V3 将评测扩展为六类、16 个元任务、190 个任务，其中新增 111 个任务：11 个音频、53 个文本和 47 个 Agent 任务。它不仅比较语义匹配，还检查请求的输出模态是否被遵循。

## FAIR at Meta

- 2026-12-16 · [DeFormer: Latent-Based Music Source Separation Beyond Four Stems](../../multimodal-models/2612.27220-deformer/README.md)（`deformer`）：音乐拆分不只包括 bass、drums、vocals 和 other。DeFormer 把原先的四轨捷径扩张到十二类音轨，在 bottleneck 构造每轨潜表示并用 Fusion 与 De-Mix 在解码时交互。训练时每首曲目只包含部分目标轨，稀少乐器既容易输出静音，也容易成为残差泄漏位置。

## FAIR at Meta SuperIntelligence Labs

- 2026-01-07 · [Unified Text-Image Generation with Weakness-Targeted Post-Training](../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md)（`weakness-targeted-rwr`）：固定 v4 研究 BAGEL-14B 的离线图文 reward-weighted regression（RWR）。模型先生成 reasoning，再由可学习的 `<|vision_start|>` 触发图像生成；prompt 不重新插入图像条件，只通过 reasoning 影响后续生成。这个 token 学习控制转换，但不改变发生在 `</think>` 后的时点，也不是每个去噪 step 都生成语言。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Google

- 2026-10-06 · [EmbeddingGemma 2: Unified and Efficient Multimodal Representations](../../multimodal-models/embeddinggemma2/README.md)（`embedding-gemma2`）：EmbeddingGemma 2 将文本、图像、音频与视频映射到统一的 768 维空间，支持检索、分类和聚类。独立模态塔可以按需关闭；文本使用任务前缀，输出经 attention-mask 均值池化，MRL 允许保留前 128/256/512 维并重新归一化，以权衡质量与向量存储成本。

## Google DeepMind

- 2026-12-02 · [Gemini 4 Audio (Live, Live Translate)](../../multimodal-models/google-deepmind-20261202-gemini-4-audio/README.md)（`gemini-4-audio`）：材料描述 Gemini 4 Live 的实时多模态对话、思考档位与主动视频，以及 Live Translate 的流式语音翻译。模型卡声明主要基于 Gemini 3 Pro 并扩展 Gemini 4 Hydrogen 能力，训练数据/硬件细节引用既有卡片，不能据这些材料重构新训练算法。它是新正式评测材料，而不是本地可复现的通用注意力或优化器方法。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- 2026-11-29 · [Video models are in-context learners](../../multimodal-models/2611.40122-video-icl/README.md)（`video-icl`）：论文在不更新权重、不训练 adapter、不改架构的条件下，向现成 Gemini Omni 1.1 和 Seedance 2.5 提供任务文字、query 图像或视频，以及一个或多个视觉示例。ICL 的操作性判据是上下文示例是否降低同一任务的误差，而非声称揭示了模型内部学习机制。示例既可能澄清输出格式，也可能帮助执行规则；仅凭更多 shot 的曲线，不能完全分离 task recognition 与 task learning。
- 2026-07-28 · [Visual prompt engineering for video models](../../multimodal-models/2607.25537-visual-prompt-engineering/README.md)（`visual-prompt-engineering`）：同一个球与斜坡问题，抽象线稿和真实材质场景可能让视频模型表现不同。VIPE 不更新模型参数，而是把视觉输入当作可优化提示：构想编辑、执行图像编辑、可选保真筛选，再生成和评价视频。核心要求是对象对应、数量、布局和任务逻辑不变；更漂亮的图若改变碰撞关系，便不是原任务的有效改写。论文的主要贡献是该输入干预对推理的系统作用，不声称发明了所借用的图像编辑器或 ACE 框架。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- 2025-09-24 · [Video models are zero-shot learners and reasoners](../../multimodal-models/2509.20328-video-zero-shot/README.md)（`video-zero-shot`）：论文问的是“文本到视频生成器是否已经能通过prompt做视觉任务”，不是给模型新增感知head。把任务图作为首帧，配合文本要求，调用未针对该任务微调的Veo 2/3；任务结果以生成视频中的像素呈现，再按任务提取与评分。作者将例子分为perception、modeling、manipulation、reasoning；62个定性任务不是62个严格同协议benchmark。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**
- 2025-07-18 · [Frozen Forecasting: A Unified Evaluation](../../multimodal-models/2507.13942-frozen-forecasting/README.md)（`frozen-forecasting`）：方法分别在冻结视觉表征上训练任务readout与latent diffusion，推理时用固定readout解码预测表征中的多种未来。§4.3说明两者可以同时训练，不要求固定串行顺序；冻结backbone不等于无需训练，readout与forecasting diffusion仍要训练。论文在4帧context后预测12帧，比较像素、深度、点轨迹和框轨迹。
- 2025-02-20 · [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](../../reproductions/2502.14786-siglip2/README.md)（`siglip2`）：SigLIP 2 在 SigLIP 的 pairwise sigmoid loss 上组合 captioning pretraining、global-local self-distillation、masked prediction、在线数据筛选和 NaFlex 动态分辨率，改善语义、定位、 dense feature 与多语言公平性。

## Google DeepMind; University of Toronto

- 2026-07-10 · [Video Generation Models are General-Purpose Vision Learners](../../multimodal-models/2607.09024-genception/README.md)（`genception`）：GenCeption不是靠context示例给现成视频生成器临时指定新任务，而是对WAN2.1视频生成backbone做监督多任务后训练。核心是尽量保留原生VAE/text/DiT结构，把迭代生成改成单步感知，并把不同目标统一到可训练的表示与L2目标。只写RGB拼图或一个取负函数不能替代该已训练网络。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Harvard University

- 2026-06-12 · [MVEB: Massive Video Embedding Benchmark](../../multimodal-models/2606.14958-mveb/README.md)（`mveb`）：固定v1 Section3：MVEB23任务从184任务池缩减；var-length fps2/cap64frames，固定帧模型遵循其训练配置，音频按model采样率/长度；无per-task finetune。分类8shot frozen logistic probe，retrieval cosine/nDCG10，VCQA候选池accuracy，视频/音频版本配对且只跑模型支持modality。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Hugging Face

- 2025-04-07 · [SmolVLM: Redefining small and efficient multimodal models](../../reproductions/2504.05299-smolvlm/README.md)（`smolvlm`）：SmolVLM 重新分配小模型视觉/语言侧算力，以 pixel shuffle 将相邻空间 token 搬到 channel 维，再用 MLP 映射到 LM 空间；同时研究长上下文、图像切片、学习位置 token 和数据配比， 使 256M/500M/2.2B 模型在低显存下保持图像与视频能力。

## Indiana University

- 2026-11-13 · [Towards High-Performance Multimodal Discovery: Evaluating Retrieval Efficacy and Operational Scalability in Digital Libraries](../../multimodal-models/2611.17726-multimodal-library-protocol/README.md)（`multimodal-library-protocol`）：纯 OCR 倒排索引难以按概念搜索图表与复杂排版。作者把教材页渲染成图像，经 ColPali/PaliGemma-3B 生成多向量，用 Qdrant 检索并比较余弦、点积、欧氏和 Manhattan 距离。HNSW、磁盘 Memmap、binary quantization 服务于索引成本；不是训练新的视觉语言架构。[§III—V](https://arxiv.org/html/2611.17726v1#S3)

## Massachusetts Institute of Technology

- 2026-10-08 · [Unsupervised Multimodal Reward Modeling](../../reproductions/2610.12707-umrm/README.md)（`umrm`）：偏好pair昂贵，reward benchmark名次也不必代表部署选择效用。作者冻结Qwen3-VL，在中间language层只均值池化response tokens，再训练无bias线性reward head；公开caption为positive，同一caption的颜色/数量/尺寸/方位单span变化、tail splice、clause shuffle及cross-image caption为negative，不需人工偏好标注。

## Meta Reality Labs

- 2026-12-07 · [Structure-from-Motion by Looping a Feedforward Transformer](../../multimodal-models/2612.10865-loopmap-stop/README.md)（`loopmap-stop`）：循环式 SfM 在难场景需要多轮推理，容易场景可以提前停。LoopMap 用相邻 latent 变化确定实际轮数，无需每轮解码几何。

## Meta Superintelligence Labs

- 2026-10-31 · [GSLM2: Multi-Stream Speech Representation Learning and Generative Spoken Language Modeling](../../multimodal-models/2611.01143-gslm2/README.md)（`gslm2`）：单流口语语言模型通常只量化一个编码器层，可能漏掉其他层的音位和语义信息。GSLM2 的 SpidR 2.0 用可微预测头训练多层语音单元。语言侧先对齐各层在相同音频帧上的单元，再保留任一流变化的位置；各流 embedding 的平均输入共享时序 Transformer。单流输出头只使用过去的多流历史，对本流下个单元打分；生成头另外按顺序生成同一时间位置的多个流，后生成的流可依赖本位置先生成的流。原文训练结合单流损失、转移级自蒸馏与多流生成损失，三项均不在本地切片中。

## Mila - Quebec AI Institute

- 2026-04-17 · [NaijaS2ST: A Multi-Accent Benchmark for Speech-to-Speech Translation in Low-Resource Nigerian Languages](../../multimodal-models/2604.16287-naijas2st/README.md)（`naijas2st`）：核固定v3 Sections3–4及AppendixC：284说话人、约6K平行句、质控后约269h；5shot来自DEV，方向分开；Seamless不支持的Hausa映射Arabic、Naijá映射French仅为fine-tuned extension。S2TT SSA-COMET/ChrF++，S2ST先OmnilingualASR转写再SSA-COMET，不能用文本exactmatch替代。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Northwestern University

- 2026-10-08 · [WOVEN: Weaving Visual World Modeling into Multimodal LLMs](../../reproductions/2610.12417-woven/README.md)（`woven`）：静态识别不等于理解状态变化。WOVEN以$(s,a,s')$为共同对象，用视频生成模型rollout提供结果/中间状态，而非在prompt里预写结果。相同初始状态在不同动作下的rollout提供counterfactual候选；按scene、action、reasoning三个轴形成可控监督，用error-typed distractors区分错误机制。

## Observe.AI, India

- 2026-11-13 · [FEND: Far-End Detection in Outbound Voice AI Calls](../../multimodal-models/2611.18050-fend-protocol/README.md)（`fend-protocol`）：外呼语音系统要区分真人、语音信箱、IVR和另一个AI。误把真人当自动系统会切断有效对话，因此不能只优化AI检测AUC。FEND并行读音频、流式ASR和既有对话模型的工具事件：STFT提示音、多语种关键词、LLM voicemail／IVR工具，以及依赖首轮词间时序的AI节奏分类。工具沿用运行中的对话模型，不等于这里已经实现了“零成本LLM检测”。

## OpenAI

- 2021-02-26 · [Learning Transferable Visual Models From Natural Language Supervision](../../reproductions/2103.00020-clip/README.md)（`clip`）：用独立图像/文本 encoder 将配对样本映射到同一单位球面，通过双向 batch contrastive objective 学习可迁移零样本表示。

## Roblox

- 2026-11-12 · [Back to Pixels: Lifting Latent Video Diffusion into Pixel Space](../../multimodal-models/2611.17336-pixvid/README.md)（`pixvid`）：像素视频生成避免VAE潜空间约束，但直接从零学习大规模时空关系成本很高。PixVid保留预训练latent DiT知识，以离线像素—latent线性对齐融合进patch embedding、校准噪声时间步，再加入detailer处理高频细节。高分辨率patch初始化与新增上采样块控制token数量，不能只把VAE删掉就等同本文。[§2—3](https://arxiv.org/html/2611.17336v1#S2) **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Salesforce Research

- 2023-01-30 · [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](../../reproductions/2301.12597-blip2/README.md)（`blip2`）：BLIP-2 冻结已有视觉 encoder 和 LLM，只训练轻量 Q-Former。固定数量的可学习 query 通过 cross-attention 从视觉 token 提取与语言最相关的信息；第一阶段做图文表征学习，第二阶段将 query 输出投影成冻结 LLM 的 soft visual prompt。

## Sichuan University

- 2026-09-15 · [StackTok: Accelerating VLMs Inference with Budget-Adaptive Visual Token Selection](../../multimodal-models/2609.16841-stacktok/README.md)（`stacktok`）：把 query relevance 作为目标、coverage 作为随预算变化的支撑约束，逐步在两种选取准则间切换。

## Stanford University

- 2026-10-23 · [UniAction: Unified Action Conditioning for World Models](../../multimodal-models/2610.32977-uniaction/README.md)（`uniaction`）：异质动作以不同粒度编码，token较多的动作在同一softmax中会仅因数量而占据更大attention mass。UniAction以共享semantic codebook编码元素身份，将(t,y,x)送入既有视频模型的native positional mechanism，再对action部分统一加一个基数bias，保持action内部相对logits不变，同时移除总mass对Na的线性依赖。

## TU Darmstadt & hessian.AI

- 2026-09-01 · [From Visual Cues to Spoken Narration: Rethinking Audio Description](../../multimodal-models/2609.01725-cue2narrate-drl/README.md)（`cue2narrate-drl`）：固定v1 Section4.3 Eqs5–8：SFT按每个AD目标token求和；positive/negative评分均为同一当前模型和prompt上的token-mean logp，prompt/padding排除；DRL=-logsigmoid((s+−s−)/0.5)，全loss加0.2DRL。离线负caption生成冻结，但其当前模型likelihood仍反传。

## The Chinese University of Hong Kong (CUHK)

- 2026-11-25 · [Agentic LongLive: Asynchronous Agentic Memory for Long Video Generation](../../multimodal-models/2611.34907-agentic-longlive/README.md)（`agentic-longlive`）：实时视频不能提前读脚本、停流等agent或回滚已播放镜头。memory agent只读已揭示prompt而不读生成视频，避免把生成错误写回；维护实体文本/图像，组合长期全局图$G$与每镜头图$M$，由辅助GPU提前编码为attention-sink KV。边界只交换已完整prefill的最新版本；没准备好就用旧版本，不等正在绘制的图。图像首版可先commit，即使未通过检查；后续重画须通过且不降分才能替换。scene routing和实体文本卡只使用已揭示prompt。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## UC Berkeley

- 2026-10-21 · [Agentic World Action Models](../../multimodal-models/2610.30136-aw0/README.md)（`aw0`）：世界动作模型能预测未来视觉和控制轨迹，但通常缺少可组合的技能结构；代码型机器人 Agent 能重用程序，却未必把计划与物理动态预测统一起来。AW-0 在 Mixture-of-Transformers 中组合三个专家：代码专家产生参数化程序片段，视频专家预测未来场景，动作专家产生连续控制。程序既能约束预测，也可在可选执行模式中调用技能库。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## University of Hong Kong

- 2026-12-06 · [Fuxi: Conflict-Aware Tri-Level Coordination for Unified Multimodal Understanding and Generation](../../multimodal-models/2612.09674-fuxi-role/README.md)（`fuxi-role`）：统一理解与生成模型同用骨干时，token 角色对不同深度信息的需求不同。Fuxi 在深度、宽度、表示三层协调，深度支路按角色学习 source 权重。

## University of Modena and Reggio Emilia

- 2026-06-30 · [Editing Everything Everywhere All at Once](../../multimodal-models/2606.31278-mice/README.md)（`mice`）：多区域同时编辑容易把一处指令的属性传到另一处。MICE 在联合注意力中隔离不同文字组，并用实例掩码的平滑空间偏置控制视觉交互，以兼顾局部绑定与周围区域融合。方法不训练新的编辑模型。

## University of Science and Technology of China

- 2026-09-15 · [VideoMM: Adaptive Macro-Micro Inference for Efficient Video MLLMs](../../multimodal-models/2609.16722-videomm/README.md)（`videomm`）：先在低分辨率 Macro Proxy 上定位相关区域，仅在宏观共识不足时激活高保真 Micro Tokens。

## University of Wisconsin-Madison

- 2023-04-17 · [Visual Instruction Tuning](../../reproductions/2304.08485-llava/README.md)（`llava`）：冻结视觉 encoder，用可训练 projector 把视觉特征映射到 LLM token 空间，再在 GPT-4 生成的多模态指令数据上做端到端 instruction tuning。

## Virginia Tech

- 2023-05-24 · [AMELI: Enhancing Multimodal Entity Linking with Fine-Grained Attributes](../../multimodal-models/2305.14725-ameli/README.md)（`ameli`）：同名商品可能仅颜色、显存或容量不同。本文以评论文本/图片指向实体，知识库实体同时有描述、图片和结构化属性。第一阶段用 SBERT/CLIP 检索；第二阶段把属性与评论配对送 DeBERTa NLI、再融合适配后的视觉分数和检索分数。属性抽取用 OCR、字符串匹配、ChatGPT 与 GPT-2，但这些工具不是 NLI/视觉核心的替代品。 **成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。**

## Xiamen University

- 2026-10-09 · [CV-OPD: Contrastive Vision On-policy Distillation](../../reproductions/2610.13264-cv-opd/README.md)（`cv-opd`）：原来的 crop-to-full-image OPD 可以教会模型答案分布，却不必然教会它依赖正确视觉区域。作者在移除答案相关区域后发现，Vision-OPD 仍取得明显高于随机的准确率。CV-OPD 用同图、同尺寸、低 IoU 的负区域构造第二个共享参数教师，把“接近正教师、远离负教师”的约束加入 JSD 蒸馏。

## Xidian University

- 2026-11-26 · [SEARS: Semantic Expert Allocation with Retention-guided Synthesis for Multimodal Continual Instruction Tuning](../../multimodal-models/2611.36074-sears/README.md)（`sears`）：多模态持续指令微调既要保留视觉知识，也要保留任务与回答格式。一个任务一个 expert 时，相似指令可能路由错 expert。SEARS 为每个任务保留独立指令原型，但相似任务共享 projector–LoRA logical root；复用后只对有效 LoRA 矩阵做 Adaptive Retention Synthesis（ARS），新 projector 直接保留。
