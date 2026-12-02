---
hide:
  - toc
---

<!-- Generated learning path; edit docs/learning/topics/*.json. -->

# 生成式视觉任务求解：零样本、提示与上下文学习

[多模态](index.md) / 16 个问题 · 4 篇论文

先看问题，想一想，再展开答案。这里持续积累本子主题各篇论文的问答，一篇论文也可以追加多个问题。

[阅读本主题精读卡片：多篇论文对比、分析与问答](../../deep-dives/multimodal-models/generative-visual-task-solving.md)

<div class="ar-learning-browser" data-learning-browser data-learning-page-size="12" data-learning-unit="问">
<div class="ar-learning-controls">
<label for="learning-search">搜索问题
<input id="learning-search" type="search" data-learning-search placeholder="搜索问题、论文或机制"></label>
</div>
<div class="ar-learning-levels" role="group" aria-label="学习层次">
<span>学习层次</span>
<button type="button" data-learning-level="" aria-pressed="true">全部</button>
<button type="button" data-learning-level="basics" aria-pressed="false">基础理解</button>
<button type="button" data-learning-level="mechanism" aria-pressed="false">核心机制</button>
<button type="button" data-learning-level="comparison" aria-pressed="false">方法对比</button>
<button type="button" data-learning-level="implementation" aria-pressed="false">实现细节</button>
</div>
<p class="ar-learning-status" data-learning-status role="status">16 个问题 · 4 篇论文</p>
<noscript>已显示全部问题；启用 JavaScript 后可搜索和筛选。</noscript>
<div class="ar-learning-grid">
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-icl" data-paper-title="Video models are in-context learners" data-learning-pending="false" data-level="basics" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are in-context learners 多模态大模型 Google DeepMind 2026-11-29 论文在不更新权重、不训练 adapter、不改架构的条件下，向现成 Gemini Omni 1.1 和 Seedance 2.5 提供任务文字、query 图像或视频，以及一个或多个视觉示例。ICL 的操作性判据是上下文示例是否降低同一任务的误差，而非声称揭示了模型内部学习机制。示例既可能澄清输出格式，也可能帮助执行规则；仅凭更多 shot 的曲线，不能完全分离 task recognition 与 task learning。 完整商业 API 矩阵成本过高，不复现（审查 DONE）。教学 no-op=100%、exact=0%、oracle n=4 均值=30%，缩小诊断使用 199 次 bootstrap（公共函数默认 9,999）。历史覆盖缺口正式补录。仅实现 CPU l1_mechanism 提示元数据与评测定义核，不含视频生成、任务能力或可部署选择器。完整商业 API 矩阵成本过高，不复现（审查 DONE）。不实现商业生成器、视频解码、完整 prompt packing、数据集采样、语义评分、幂律显著性或 Wan 模型。调用方必须提供实际 query 元数据、共同分辨率与对齐结果。  生成式视觉任务求解 上下文学习 评估完整性 多模态 生成式视觉任务求解：零样本、提示与上下文学习 Video ICL的学习发生在权重更新还是上下文里？ 主实验不更新商业视频模型权重，也不训练adapter；把输入输出示例放入context后检查同任务误差是否降低。示例可能澄清格式，也可能帮助执行规则，shot曲线本身不能完全分离task recognition与task learning；本地色彩变换不具有这种模型能力。 教学例：给模型展示两组原图与变色结果，再问新图；直接用已知RGB公式算target只是生成评估真值，不是复现模型从示例推断。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<span id="paper-multimodal-models-video-icl-34320d7f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-258a9de44c2379fa">Video ICL的学习发生在权重更新还是上下文里？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-icl">Video models are in-context learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>主实验不更新商业视频模型权重，也不训练adapter；把输入输出示例放入context后检查同任务误差是否降低。示例可能澄清格式，也可能帮助执行规则，shot曲线本身不能完全分离task recognition与task learning；本地色彩变换不具有这种模型能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：给模型展示两组原图与变色结果，再问新图；直接用已知RGB公式算target只是生成评估真值，不是复现模型从示例推断。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式与统计合同、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.40122v1">原论文</a> · <a href="../../../../multimodal-models/2611.40122-video-icl/">实现解读</a> · <a href="#qa-258a9de44c2379fa">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-icl" data-paper-title="Video models are in-context learners" data-learning-pending="false" data-level="mechanism" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are in-context learners 多模态大模型 Google DeepMind 2026-11-29 论文在不更新权重、不训练 adapter、不改架构的条件下，向现成 Gemini Omni 1.1 和 Seedance 2.5 提供任务文字、query 图像或视频，以及一个或多个视觉示例。ICL 的操作性判据是上下文示例是否降低同一任务的误差，而非声称揭示了模型内部学习机制。示例既可能澄清输出格式，也可能帮助执行规则；仅凭更多 shot 的曲线，不能完全分离 task recognition 与 task learning。 完整商业 API 矩阵成本过高，不复现（审查 DONE）。教学 no-op=100%、exact=0%、oracle n=4 均值=30%，缩小诊断使用 199 次 bootstrap（公共函数默认 9,999）。历史覆盖缺口正式补录。仅实现 CPU l1_mechanism 提示元数据与评测定义核，不含视频生成、任务能力或可部署选择器。完整商业 API 矩阵成本过高，不复现（审查 DONE）。不实现商业生成器、视频解码、完整 prompt packing、数据集采样、语义评分、幂律显著性或 Wan 模型。调用方必须提供实际 query 元数据、共同分辨率与对齐结果。  生成式视觉任务求解 上下文学习 评估完整性 多模态 生成式视觉任务求解：零样本、提示与上下文学习 V2V归一MSE和多shot置信区间为什么都不能随意合并样本？ V2V先用每帧自己的no-op MSE归一再平均；先合并分母会改变帧权重。区间需联合重采样相同query在全部shot条件的cluster，保留其全部attempt，再做Cousineau–Morey调整；把attempt独立抽样会破坏query相关性。无界IQM与有界/二元普通均值也不能互换。 教学例：两类帧的no-op MSE为100和400，预测MSE都100；逐帧比值平均为62.5%，合并比值却40%。若同query天生较难，所有shot都应在bootstrap中一起被重复。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-fcb266e5441e7640">V2V归一MSE和多shot置信区间为什么都不能随意合并样本？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-icl">Video models are in-context learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>V2V先用每帧自己的no-op MSE归一再平均；先合并分母会改变帧权重。区间需联合重采样相同query在全部shot条件的cluster，保留其全部attempt，再做Cousineau–Morey调整；把attempt独立抽样会破坏query相关性。无界IQM与有界/二元普通均值也不能互换。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两类帧的no-op MSE为100和400，预测MSE都100；逐帧比值平均为62.5%，合并比值却40%。若同query天生较难，所有shot都应在bootstrap中一起被重复。</p>
<p class="ar-learning-sources">依据：核心公式与统计合同、数据协议与代码映射、结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.40122v1">原论文</a> · <a href="../../../../multimodal-models/2611.40122-video-icl/">实现解读</a> · <a href="#qa-fcb266e5441e7640">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-icl" data-paper-title="Video models are in-context learners" data-learning-pending="false" data-level="comparison" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are in-context learners 多模态大模型 Google DeepMind 2026-11-29 论文在不更新权重、不训练 adapter、不改架构的条件下，向现成 Gemini Omni 1.1 和 Seedance 2.5 提供任务文字、query 图像或视频，以及一个或多个视觉示例。ICL 的操作性判据是上下文示例是否降低同一任务的误差，而非声称揭示了模型内部学习机制。示例既可能澄清输出格式，也可能帮助执行规则；仅凭更多 shot 的曲线，不能完全分离 task recognition 与 task learning。 完整商业 API 矩阵成本过高，不复现（审查 DONE）。教学 no-op=100%、exact=0%、oracle n=4 均值=30%，缩小诊断使用 199 次 bootstrap（公共函数默认 9,999）。历史覆盖缺口正式补录。仅实现 CPU l1_mechanism 提示元数据与评测定义核，不含视频生成、任务能力或可部署选择器。完整商业 API 矩阵成本过高，不复现（审查 DONE）。不实现商业生成器、视频解码、完整 prompt packing、数据集采样、语义评分、幂律显著性或 Wan 模型。调用方必须提供实际 query 元数据、共同分辨率与对齐结果。  生成式视觉任务求解 上下文学习 评估完整性 多模态 生成式视觉任务求解：零样本、提示与上下文学习 与Video zero-shot相比，新增的是何种适配，pass@10能直接对比oracle MSE吗？ zero-shot用任务图和文字、没有输入输出示例；本篇在固定权重下增加context示例。前者pass@10表示至少一次成功的覆盖，后者oracle BoN平均每query的GT归一最小MSE；单位和任务不同，不能排名。两者都没有因此实现一个部署时能找出最好视频的selector。 教学例：十次中一次走通迷宫可令pass@10为1；十次变色视频的最小MSE为20%并不表示80%迷宫正确率，也不保证用户能无GT挑中它。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c5b9be1c1dd11dff">与Video zero-shot相比，新增的是何种适配，pass@10能直接对比oracle MSE吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-icl">Video models are in-context learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>zero-shot用任务图和文字、没有输入输出示例；本篇在固定权重下增加context示例。前者pass@10表示至少一次成功的覆盖，后者oracle BoN平均每query的GT归一最小MSE；单位和任务不同，不能排名。两者都没有因此实现一个部署时能找出最好视频的selector。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：十次中一次走通迷宫可令pass@10为1；十次变色视频的最小MSE为20%并不表示80%迷宫正确率，也不保证用户能无GT挑中它。</p>
<p class="ar-learning-sources">依据：论文离线与线上效果、同主题比较与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.40122v1">原论文</a> · <a href="../../../../multimodal-models/2611.40122-video-icl/">实现解读</a> · <a href="#qa-c5b9be1c1dd11dff">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-icl" data-paper-title="Video models are in-context learners" data-learning-pending="false" data-level="implementation" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are in-context learners 多模态大模型 Google DeepMind 2026-11-29 论文在不更新权重、不训练 adapter、不改架构的条件下，向现成 Gemini Omni 1.1 和 Seedance 2.5 提供任务文字、query 图像或视频，以及一个或多个视觉示例。ICL 的操作性判据是上下文示例是否降低同一任务的误差，而非声称揭示了模型内部学习机制。示例既可能澄清输出格式，也可能帮助执行规则；仅凭更多 shot 的曲线，不能完全分离 task recognition 与 task learning。 完整商业 API 矩阵成本过高，不复现（审查 DONE）。教学 no-op=100%、exact=0%、oracle n=4 均值=30%，缩小诊断使用 199 次 bootstrap（公共函数默认 9,999）。历史覆盖缺口正式补录。仅实现 CPU l1_mechanism 提示元数据与评测定义核，不含视频生成、任务能力或可部署选择器。完整商业 API 矩阵成本过高，不复现（审查 DONE）。不实现商业生成器、视频解码、完整 prompt packing、数据集采样、语义评分、幂律显著性或 Wan 模型。调用方必须提供实际 query 元数据、共同分辨率与对齐结果。  生成式视觉任务求解 上下文学习 评估完整性 多模态 生成式视觉任务求解：零样本、提示与上下文学习 CPU组件为何拒绝IQM非4整除样本、零no-op分母，并把oracle限定为上界？ 原文未给非整数25%裁剪的舍入与零分母处理，自选floor/fraction或epsilon会改变定义，所以明确拒绝；bounded/binary均值不受4整除限制。oracle先按同query基线归一，m≤10时精确枚举至多252子集，再取跨query均值；GT只用于隔离评估，不返回选中索引或接Evolve。完整API矩阵高成本审查DONE，不跑模型或把合成数值当ICL收益。 教学例：6个无界误差不能猜去掉1或1.5项，但6个二元误差可直接取均值。提供GT后得到oracle20%只是最佳可得上界，不是可部署的20%结果。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-6095625fa87d9f2d">CPU组件为何拒绝IQM非4整除样本、零no-op分母，并把oracle限定为上界？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-icl">Video models are in-context learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>原文未给非整数25%裁剪的舍入与零分母处理，自选floor/fraction或epsilon会改变定义，所以明确拒绝；bounded/binary均值不受4整除限制。oracle先按同query基线归一，m≤10时精确枚举至多252子集，再取跨query均值；GT只用于隔离评估，不返回选中索引或接Evolve。完整API矩阵高成本审查DONE，不跑模型或把合成数值当ICL收益。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：6个无界误差不能猜去掉1或1.5项，但6个二元误差可直接取均值。提供GT后得到oracle20%只是最佳可得上界，不是可部署的20%结果。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、结果与负控、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.40122v1">原论文</a> · <a href="../../../../multimodal-models/2611.40122-video-icl/">实现解读</a> · <a href="#qa-6095625fa87d9f2d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:visual-prompt-engineering" data-paper-title="Visual prompt engineering for video models" data-learning-pending="false" data-level="basics" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Visual prompt engineering for video models 多模态大模型 Google DeepMind 2026-07-28 同一个球与斜坡问题，抽象线稿和真实材质场景可能让视频模型表现不同。VIPE 不更新模型参数，而是把视觉输入当作可优化提示：构想编辑、执行图像编辑、可选保真筛选，再生成和评价视频。核心要求是对象对应、数量、布局和任务逻辑不变；更漂亮的图若改变碰撞关系，便不是原任务的有效改写。论文的主要贡献是该输入干预对推理的系统作用，不声称发明了所借用的图像编辑器或 ACE 框架。 继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。review_only；继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。本次只补正式文档与教学材料，不重开实验、不实现编辑器或选择小核、不创建本地指标或 Evolve 算子。无图像编辑、模型下载、数据集下载、视频生成、付费 API 调用、autorater、ACE 树搜索或本地分数。仅核对固定 v1、作者项目和已有成本终态；不通过合成“编辑成功”夹具冒充视频推理能力。项目中可访问数据也不等于公开了编辑/筛选/搜索的完整执行代码。  generative-visual-task-solving visual-prompt-engineering 多模态 生成式视觉任务求解：零样本、提示与上下文学习 把斜坡线稿变成真实木板和台球，为什么可能帮助视频推理，又何时不再算同一道题？ VIPE利用视频模型的表征偏好改善场景一致性，而非改变模型权重。只有对象对应、数量、布局及物理关系保持时才是同任务改写；移动一块木板使球更容易落入正确桶，已经改变任务。 教学例：白圆改成同位置的红色台球可以是外观干预；缩短斜坡、扩大正确桶口或删除障碍则可能泄露或简化答案。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<span id="paper-multimodal-models-visual-prompt-engineering-08a6ea69" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-b922cc36bc98df34">把斜坡线稿变成真实木板和台球，为什么可能帮助视频推理，又何时不再算同一道题？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avisual-prompt-engineering">Visual prompt engineering for video models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>VIPE利用视频模型的表征偏好改善场景一致性，而非改变模型权重。只有对象对应、数量、布局及物理关系保持时才是同任务改写；移动一块木板使球更容易落入正确桶，已经改变任务。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：白圆改成同位置的红色台球可以是外观干预；缩短斜坡、扩大正确桶口或删除障碍则可能泄露或简化答案。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式与搜索协议；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.25537v1">原论文</a> · <a href="../../../../multimodal-models/2607.25537-visual-prompt-engineering/">实现解读</a> · <a href="#qa-b922cc36bc98df34">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:visual-prompt-engineering" data-paper-title="Visual prompt engineering for video models" data-learning-pending="false" data-level="mechanism" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Visual prompt engineering for video models 多模态大模型 Google DeepMind 2026-07-28 同一个球与斜坡问题，抽象线稿和真实材质场景可能让视频模型表现不同。VIPE 不更新模型参数，而是把视觉输入当作可优化提示：构想编辑、执行图像编辑、可选保真筛选，再生成和评价视频。核心要求是对象对应、数量、布局和任务逻辑不变；更漂亮的图若改变碰撞关系，便不是原任务的有效改写。论文的主要贡献是该输入干预对推理的系统作用，不声称发明了所借用的图像编辑器或 ACE 框架。 继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。review_only；继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。本次只补正式文档与教学材料，不重开实验、不实现编辑器或选择小核、不创建本地指标或 Evolve 算子。无图像编辑、模型下载、数据集下载、视频生成、付费 API 调用、autorater、ACE 树搜索或本地分数。仅核对固定 v1、作者项目和已有成本终态；不通过合成“编辑成功”夹具冒充视频推理能力。项目中可访问数据也不等于公开了编辑/筛选/搜索的完整执行代码。  generative-visual-task-solving visual-prompt-engineering 多模态 生成式视觉任务求解：零样本、提示与上下文学习 best-of-5编辑筛选、ACE反馈和逐样本oracle最佳变体是同一个选择器吗？ 不是。Filter检查编辑质量及相对原图保真；freeform ideator不接收下游任务反馈。ACE才用autorater反馈扩展未成功节点；Figure3的逐样本oracle按结果取最佳，仅是上界，不能当成不读gold的部署选择器。 教学例：五张图中先选没有改动球位置的一张是保真筛选；生成后看哪段球落对桶再挑，属于结果导向选择，若逐测试样本用正确答案选就是oracle。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-183771d66f5e32e4">best-of-5编辑筛选、ACE反馈和逐样本oracle最佳变体是同一个选择器吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avisual-prompt-engineering">Visual prompt engineering for video models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。Filter检查编辑质量及相对原图保真；freeform ideator不接收下游任务反馈。ACE才用autorater反馈扩展未成功节点；Figure3的逐样本oracle按结果取最佳，仅是上界，不能当成不读gold的部署选择器。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：五张图中先选没有改动球位置的一张是保真筛选；生成后看哪段球落对桶再挑，属于结果导向选择，若逐测试样本用正确答案选就是oracle。</p>
<p class="ar-learning-sources">依据：核心公式与搜索协议、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.25537v1">原论文</a> · <a href="../../../../multimodal-models/2607.25537-visual-prompt-engineering/">实现解读</a> · <a href="#qa-183771d66f5e32e4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:visual-prompt-engineering" data-paper-title="Visual prompt engineering for video models" data-learning-pending="false" data-level="comparison" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Visual prompt engineering for video models 多模态大模型 Google DeepMind 2026-07-28 同一个球与斜坡问题，抽象线稿和真实材质场景可能让视频模型表现不同。VIPE 不更新模型参数，而是把视觉输入当作可优化提示：构想编辑、执行图像编辑、可选保真筛选，再生成和评价视频。核心要求是对象对应、数量、布局和任务逻辑不变；更漂亮的图若改变碰撞关系，便不是原任务的有效改写。论文的主要贡献是该输入干预对推理的系统作用，不声称发明了所借用的图像编辑器或 ACE 框架。 继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。review_only；继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。本次只补正式文档与教学材料，不重开实验、不实现编辑器或选择小核、不创建本地指标或 Evolve 算子。无图像编辑、模型下载、数据集下载、视频生成、付费 API 调用、autorater、ACE 树搜索或本地分数。仅核对固定 v1、作者项目和已有成本终态；不通过合成“编辑成功”夹具冒充视频推理能力。项目中可访问数据也不等于公开了编辑/筛选/搜索的完整执行代码。  generative-visual-task-solving visual-prompt-engineering 多模态 生成式视觉任务求解：零样本、提示与上下文学习 在同一图上多生成20次，是否等价于探索20种VIPE图像？ 不等价。前者只采样同一个条件分布，后者改变模型看到的表示。在VPCT上可用桶标签投票，但Maze/RushHour轨迹不能直接照搬多数票；其附录pass rate只是聚合潜力代理。成本比较还必须计入编辑、筛选与提示搜索。 教学例：20次生成都沿用会让物体消失的线稿，未必能消除同一表征偏差；写实变体可能改变失败模式，但仍须独立核验任务没变。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-550adc82bd061c33">在同一图上多生成20次，是否等价于探索20种VIPE图像？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avisual-prompt-engineering">Visual prompt engineering for video models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不等价。前者只采样同一个条件分布，后者改变模型看到的表示。在VPCT上可用桶标签投票，但Maze/RushHour轨迹不能直接照搬多数票；其附录pass rate只是聚合潜力代理。成本比较还必须计入编辑、筛选与提示搜索。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：20次生成都沿用会让物体消失的线稿，未必能消除同一表征偏差；写实变体可能改变失败模式，但仍须独立核验任务没变。</p>
<p class="ar-learning-sources">依据：论文离线与线上效果、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.25537v1">原论文</a> · <a href="../../../../multimodal-models/2607.25537-visual-prompt-engineering/">实现解读</a> · <a href="#qa-550adc82bd061c33">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:visual-prompt-engineering" data-paper-title="Visual prompt engineering for video models" data-learning-pending="false" data-level="implementation" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Visual prompt engineering for video models 多模态大模型 Google DeepMind 2026-07-28 同一个球与斜坡问题，抽象线稿和真实材质场景可能让视频模型表现不同。VIPE 不更新模型参数，而是把视觉输入当作可优化提示：构想编辑、执行图像编辑、可选保真筛选，再生成和评价视频。核心要求是对象对应、数量、布局和任务逻辑不变；更漂亮的图若改变碰撞关系，便不是原任务的有效改写。论文的主要贡献是该输入干预对推理的系统作用，不声称发明了所借用的图像编辑器或 ACE 框架。 继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。review_only；继承既有 not_reproduced_high_cost 终态：成本过高，不复现（审查 DONE）。本次只补正式文档与教学材料，不重开实验、不实现编辑器或选择小核、不创建本地指标或 Evolve 算子。无图像编辑、模型下载、数据集下载、视频生成、付费 API 调用、autorater、ACE 树搜索或本地分数。仅核对固定 v1、作者项目和已有成本终态；不通过合成“编辑成功”夹具冒充视频推理能力。项目中可访问数据也不等于公开了编辑/筛选/搜索的完整执行代码。  generative-visual-task-solving visual-prompt-engineering 多模态 生成式视觉任务求解：零样本、提示与上下文学习 论文说VIPE比重复采样更便宜，本次正式补录为何仍不调用模型或写编辑小核？ 相对便宜不是完整预算可承担。单个自动实验18,160段视频按作者历史3.20美元/段已约58,112美元，编辑和其他实验另计；旧账本早已高成本审查DONE。本轮继承终态，只补文献、原图及教学材料，不把数据链接或规则夹具当完整执行代码。 教学例：先加0.40美元编辑以减少每次3.20美元的失败重试，可能有相对收益，却不意味着数万次商业视频调用适合单A100/A30或Mac预算。金额为作者历史美元估计，不是当前报价。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-4c2bbba813f81f52">论文说VIPE比重复采样更便宜，本次正式补录为何仍不调用模型或写编辑小核？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avisual-prompt-engineering">Visual prompt engineering for video models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>相对便宜不是完整预算可承担。单个自动实验18,160段视频按作者历史3.20美元/段已约58,112美元，编辑和其他实验另计；旧账本早已高成本审查DONE。本轮继承终态，只补文献、原图及教学材料，不把数据链接或规则夹具当完整执行代码。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：先加0.40美元编辑以减少每次3.20美元的失败重试，可能有相对收益，却不意味着数万次商业视频调用适合单A100/A30或Mac预算。金额为作者历史美元估计，不是当前报价。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.25537v1">原论文</a> · <a href="../../../../multimodal-models/2607.25537-visual-prompt-engineering/">实现解读</a> · <a href="#qa-4c2bbba813f81f52">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:genception" data-paper-title="Video Generation Models are General-Purpose Vision Learners" data-learning-pending="false" data-level="basics" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video Generation Models are General-Purpose Vision Learners 多模态大模型 Google DeepMind; University of Toronto 2026-07-10 GenCeption不是靠context示例给现成视频生成器临时指定新任务，而是对WAN2.1视频生成backbone做监督多任务后训练。核心是尽量保留原生VAE/text/DiT结构，把迭代生成改成单步感知，并把不同目标统一到可训练的表示与L2目标。只写RGB拼图或一个取负函数不能替代该已训练网络。 成本过高，不复现（审查 DONE）；历史论文资料补录，review_only。成本过高，不复现（审查 DONE）；无本地DiT、RGB任务替身、CPU能力指标或Evolve算子。仅资料、来源、公式与成本审查。无checkpoint、VAE、DiT、稀疏token训练、合成数据生成或评估器；无run命令与metrics。不会用RGB图变换、伪latent或缺失backbone fixture冒充定义算法。  生成式视觉任务求解 监督后训练适配 多模态 生成式视觉任务求解：零样本、提示与上下文学习 GenCeption的通用任务接口为什么不表示零训练或纯ICL？ 文字prompt在已经监督后训练的共享权重中选择目标任务。DiT、稀疏token与MLP经过学习；输入输出示例并非仅推理context。合成训练到真实数据的零样本泛化也仍发生在后训练之后。 教学例：用合成人体法线监督训练再测试真实动物，是OOD迁移；不是第一次看到范例才在context学会法线编码。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<span id="paper-multimodal-models-genception-6ee8e349" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-81b5276e3aa83619">GenCeption的通用任务接口为什么不表示零训练或纯ICL？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Agenception">Video Generation Models are General-Purpose Vision Learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind; University of Toronto</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>文字prompt在已经监督后训练的共享权重中选择目标任务。DiT、稀疏token与MLP经过学习；输入输出示例并非仅推理context。合成训练到真实数据的零样本泛化也仍发生在后训练之后。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：用合成人体法线监督训练再测试真实动物，是OOD迁移；不是第一次看到范例才在context学会法线编码。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.09024v1">原论文</a> · <a href="../../../../multimodal-models/2607.09024-genception/">实现解读</a> · <a href="#qa-81b5276e3aa83619">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:genception" data-paper-title="Video Generation Models are General-Purpose Vision Learners" data-learning-pending="false" data-level="mechanism" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video Generation Models are General-Purpose Vision Learners 多模态大模型 Google DeepMind; University of Toronto 2026-07-10 GenCeption不是靠context示例给现成视频生成器临时指定新任务，而是对WAN2.1视频生成backbone做监督多任务后训练。核心是尽量保留原生VAE/text/DiT结构，把迭代生成改成单步感知，并把不同目标统一到可训练的表示与L2目标。只写RGB拼图或一个取负函数不能替代该已训练网络。 成本过高，不复现（审查 DONE）；历史论文资料补录，review_only。成本过高，不复现（审查 DONE）；无本地DiT、RGB任务替身、CPU能力指标或Evolve算子。仅资料、来源、公式与成本审查。无checkpoint、VAE、DiT、稀疏token训练、合成数据生成或评估器；无run命令与metrics。不会用RGB图变换、伪latent或缺失backbone fixture冒充定义算法。  生成式视觉任务求解 监督后训练适配 多模态 生成式视觉任务求解：零样本、提示与上下文学习 为何输入干净latent、固定t=0，还要取负输出？ 原WAN RectifiedFlow约定预测v=epsilon−x0。GenCeption以cleaninput在t=0取一次DiT输出并取负，使表示更贴近目标latent后训练。不能把此符号与时间约定推广到任意epsilon-prediction模型。 教学例：若底座输出的是epsilon而非velocity，机械取负不会自动得到目标图；必须核原预测参数化。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-c1d73044f7819680">为何输入干净latent、固定t=0，还要取负输出？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Agenception">Video Generation Models are General-Purpose Vision Learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind; University of Toronto</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>原WAN RectifiedFlow约定预测v=epsilon−x0。GenCeption以cleaninput在t=0取一次DiT输出并取负，使表示更贴近目标latent后训练。不能把此符号与时间约定推广到任意epsilon-prediction模型。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：若底座输出的是epsilon而非velocity，机械取负不会自动得到目标图；必须核原预测参数化。</p>
<p class="ar-learning-sources">依据：核心公式与训练合同；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.09024v1">原论文</a> · <a href="../../../../multimodal-models/2607.09024-genception/">实现解读</a> · <a href="#qa-c1d73044f7819680">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:genception" data-paper-title="Video Generation Models are General-Purpose Vision Learners" data-learning-pending="false" data-level="comparison" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video Generation Models are General-Purpose Vision Learners 多模态大模型 Google DeepMind; University of Toronto 2026-07-10 GenCeption不是靠context示例给现成视频生成器临时指定新任务，而是对WAN2.1视频生成backbone做监督多任务后训练。核心是尽量保留原生VAE/text/DiT结构，把迭代生成改成单步感知，并把不同目标统一到可训练的表示与L2目标。只写RGB拼图或一个取负函数不能替代该已训练网络。 成本过高，不复现（审查 DONE）；历史论文资料补录，review_only。成本过高，不复现（审查 DONE）；无本地DiT、RGB任务替身、CPU能力指标或Evolve算子。仅资料、来源、公式与成本审查。无checkpoint、VAE、DiT、稀疏token训练、合成数据生成或评估器；无run命令与metrics。不会用RGB图变换、伪latent或缺失backbone fixture冒充定义算法。  生成式视觉任务求解 监督后训练适配 多模态 生成式视觉任务求解：零样本、提示与上下文学习 单步感知是否证明比固定视频生成器的零样本方式更通用？ 不能。GenCeption换来效率的同时使用监督权重适配、统一编码与稀疏扩展；Veo零样本研究不做这些训练，但需多步生成与任务评分。没有共同模型、数据、训练与测试协议，不能据表格排名通用性。 教学例：有深度监督的单步模型误差更低，不证明它在从未训练过的新输出约定上比context示例更强。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-609b655f6d114272">单步感知是否证明比固定视频生成器的零样本方式更通用？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Agenception">Video Generation Models are General-Purpose Vision Learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind; University of Toronto</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。GenCeption换来效率的同时使用监督权重适配、统一编码与稀疏扩展；Veo零样本研究不做这些训练，但需多步生成与任务评分。没有共同模型、数据、训练与测试协议，不能据表格排名通用性。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：有深度监督的单步模型误差更低，不证明它在从未训练过的新输出约定上比context示例更强。</p>
<p class="ar-learning-sources">依据：同主题比较与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.09024v1">原论文</a> · <a href="../../../../multimodal-models/2607.09024-genception/">实现解读</a> · <a href="#qa-609b655f6d114272">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:genception" data-paper-title="Video Generation Models are General-Purpose Vision Learners" data-learning-pending="false" data-level="implementation" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video Generation Models are General-Purpose Vision Learners 多模态大模型 Google DeepMind; University of Toronto 2026-07-10 GenCeption不是靠context示例给现成视频生成器临时指定新任务，而是对WAN2.1视频生成backbone做监督多任务后训练。核心是尽量保留原生VAE/text/DiT结构，把迭代生成改成单步感知，并把不同目标统一到可训练的表示与L2目标。只写RGB拼图或一个取负函数不能替代该已训练网络。 成本过高，不复现（审查 DONE）；历史论文资料补录，review_only。成本过高，不复现（审查 DONE）；无本地DiT、RGB任务替身、CPU能力指标或Evolve算子。仅资料、来源、公式与成本审查。无checkpoint、VAE、DiT、稀疏token训练、合成数据生成或评估器；无run命令与metrics。不会用RGB图变换、伪latent或缺失backbone fixture冒充定义算法。  生成式视觉任务求解 监督后训练适配 多模态 生成式视觉任务求解：零样本、提示与上下文学习 只实现RGB目标编码和L2，为什么还不能复现GenCeption？ 定义链路还需要训练后的VAE/DiT单步图、dense latent监督、相机raymap布局、稀疏token的RoPE与MLP，以及实际多任务数据。256TPU训练成本终态不复现，不能用伪latent或任务启发式填空。 教学例：把6维raymap直接截成3维会丢信息；正确布局仍只解决数据表示，不产生训练好的几何预测器。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7509d64771c27228">只实现RGB目标编码和L2，为什么还不能复现GenCeption？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Agenception">Video Generation Models are General-Purpose Vision Learners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind; University of Toronto</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>定义链路还需要训练后的VAE/DiT单步图、dense latent监督、相机raymap布局、稀疏token的RoPE与MLP，以及实际多任务数据。256TPU训练成本终态不复现，不能用伪latent或任务启发式填空。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把6维raymap直接截成3维会丢信息；正确布局仍只解决数据表示，不产生训练好的几何预测器。</p>
<p class="ar-learning-sources">依据：核心公式与训练合同、数据协议与代码映射、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2607.09024v1">原论文</a> · <a href="../../../../multimodal-models/2607.09024-genception/">实现解读</a> · <a href="#qa-7509d64771c27228">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-zero-shot" data-paper-title="Video models are zero-shot learners and reasoners" data-learning-pending="false" data-level="basics" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are zero-shot learners and reasoners 多模态大模型 Google DeepMind 2025-09-24 论文问的是“文本到视频生成器是否已经能通过prompt做视觉任务”，不是给模型新增感知head。把任务图作为首帧，配合文本要求，调用未针对该任务微调的Veo 2/3；任务结果以生成视频中的像素呈现，再按任务提取与评分。作者将例子分为perception、modeling、manipulation、reasoning；62个定性任务不是62个严格同协议benchmark。 成本过高，不复现（审查 DONE）；历史论文正式资料补录，review_only。成本过高，不复现（审查 DONE）；无本地模型、任务模拟器、CPU能力指标或Evolve算子。只完成原文、机构、日期、来源和成本审读。不调用Veo、不下载任务集、不生成视频；无代码、训练、runner或metrics。不能用画线/颜色替换等确定性变换伪装Veo的感知或推理。  生成式视觉任务求解 零样本prompt 多模态 生成式视觉任务求解：零样本、提示与上下文学习 任务结果是一段生成视频，为什么仍能研究感知，却不等于ICL？ 视频像素可表达边缘、mask、对象或解题轨迹，所以能用任务判据评估；本篇只有任务图与文字，不给输入输出示例，权重也不变。感知输出媒介与是否上下文学习是不同轴。 教学例：prompt让鸟变红形成mask是零样本任务要求；若另给猫图→红猫mask作为范例，才新增了示例条件。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<span id="paper-multimodal-models-video-zero-shot-2c5373bf" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-abc47160595354c2">任务结果是一段生成视频，为什么仍能研究感知，却不等于ICL？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-zero-shot">Video models are zero-shot learners and reasoners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>视频像素可表达边缘、mask、对象或解题轨迹，所以能用任务判据评估；本篇只有任务图与文字，不给输入输出示例，权重也不变。感知输出媒介与是否上下文学习是不同轴。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：prompt让鸟变红形成mask是零样本任务要求；若另给猫图→红猫mask作为范例，才新增了示例条件。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心机制与评估边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2509.20328v1">原论文</a> · <a href="../../../../multimodal-models/2509.20328-video-zero-shot/">实现解读</a> · <a href="#qa-abc47160595354c2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-zero-shot" data-paper-title="Video models are zero-shot learners and reasoners" data-learning-pending="false" data-level="mechanism" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are zero-shot learners and reasoners 多模态大模型 Google DeepMind 2025-09-24 论文问的是“文本到视频生成器是否已经能通过prompt做视觉任务”，不是给模型新增感知head。把任务图作为首帧，配合文本要求，调用未针对该任务微调的Veo 2/3；任务结果以生成视频中的像素呈现，再按任务提取与评分。作者将例子分为perception、modeling、manipulation、reasoning；62个定性任务不是62个严格同协议benchmark。 成本过高，不复现（审查 DONE）；历史论文正式资料补录，review_only。成本过高，不复现（审查 DONE）；无本地模型、任务模拟器、CPU能力指标或Evolve算子。只完成原文、机构、日期、来源和成本审读。不调用Veo、不下载任务集、不生成视频；无代码、训练、runner或metrics。不能用画线/颜色替换等确定性变换伪装Veo的感知或推理。  生成式视觉任务求解 零样本prompt 多模态 生成式视觉任务求解：零样本、提示与上下文学习 pass@10更高，为何不能当作部署后的十倍采样收益？ 它表示多个生成中存在成功样本，由已知任务判据或人工评估事后识别；没有证明未知答案下的selector能选中。任务取帧/阈值/人工rating不同，API的prompt rewriter也属于黑箱系统。 教学例：十个迷宫视频恰一条合法路径，oracle计成功；若部署时不知哪条合法，随机取一个仍只有十分之一机会。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-ecb73683cc01c912">pass@10更高，为何不能当作部署后的十倍采样收益？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-zero-shot">Video models are zero-shot learners and reasoners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它表示多个生成中存在成功样本，由已知任务判据或人工评估事后识别；没有证明未知答案下的selector能选中。任务取帧/阈值/人工rating不同，API的prompt rewriter也属于黑箱系统。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：十个迷宫视频恰一条合法路径，oracle计成功；若部署时不知哪条合法，随机取一个仍只有十分之一机会。</p>
<p class="ar-learning-sources">依据：核心机制与评估边界、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2509.20328v1">原论文</a> · <a href="../../../../multimodal-models/2509.20328-video-zero-shot/">实现解读</a> · <a href="#qa-ecb73683cc01c912">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-zero-shot" data-paper-title="Video models are zero-shot learners and reasoners" data-learning-pending="false" data-level="comparison" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are zero-shot learners and reasoners 多模态大模型 Google DeepMind 2025-09-24 论文问的是“文本到视频生成器是否已经能通过prompt做视觉任务”，不是给模型新增感知head。把任务图作为首帧，配合文本要求，调用未针对该任务微调的Veo 2/3；任务结果以生成视频中的像素呈现，再按任务提取与评分。作者将例子分为perception、modeling、manipulation、reasoning；62个定性任务不是62个严格同协议benchmark。 成本过高，不复现（审查 DONE）；历史论文正式资料补录，review_only。成本过高，不复现（审查 DONE）；无本地模型、任务模拟器、CPU能力指标或Evolve算子。只完成原文、机构、日期、来源和成本审读。不调用Veo、不下载任务集、不生成视频；无代码、训练、runner或metrics。不能用画线/颜色替换等确定性变换伪装Veo的感知或推理。  生成式视觉任务求解 零样本prompt 多模态 生成式视觉任务求解：零样本、提示与上下文学习 本篇与GenCeption都输出视觉结果，区别只是调用次数吗？ 不是。这里固定Veo权重，通过生成与prompt解任务；GenCeption监督后训练WAN2.1，并在cleanlatent的t=0取负velocity实现单步感知。权重学习、可得模型与评价协议不同，不可直接排能力名次。 教学例：GenCeption用带深度标注数据更新DiT，即使推理只一次，也不是Veo的零样本prompt实验。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-695e4cbf90500187">本篇与GenCeption都输出视觉结果，区别只是调用次数吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-zero-shot">Video models are zero-shot learners and reasoners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。这里固定Veo权重，通过生成与prompt解任务；GenCeption监督后训练WAN2.1，并在cleanlatent的t=0取负velocity实现单步感知。权重学习、可得模型与评价协议不同，不可直接排能力名次。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：GenCeption用带深度标注数据更新DiT，即使推理只一次，也不是Veo的零样本prompt实验。</p>
<p class="ar-learning-sources">依据：同主题比较与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2509.20328v1">原论文</a> · <a href="../../../../multimodal-models/2509.20328-video-zero-shot/">实现解读</a> · <a href="#qa-695e4cbf90500187">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="multimodal-models:video-zero-shot" data-paper-title="Video models are zero-shot learners and reasoners" data-learning-pending="false" data-level="implementation" data-domain="multimodal-models" data-theme="multimodal-models" data-topic="multimodal-models/generative-visual-task-solving" data-search="Video models are zero-shot learners and reasoners 多模态大模型 Google DeepMind 2025-09-24 论文问的是“文本到视频生成器是否已经能通过prompt做视觉任务”，不是给模型新增感知head。把任务图作为首帧，配合文本要求，调用未针对该任务微调的Veo 2/3；任务结果以生成视频中的像素呈现，再按任务提取与评分。作者将例子分为perception、modeling、manipulation、reasoning；62个定性任务不是62个严格同协议benchmark。 成本过高，不复现（审查 DONE）；历史论文正式资料补录，review_only。成本过高，不复现（审查 DONE）；无本地模型、任务模拟器、CPU能力指标或Evolve算子。只完成原文、机构、日期、来源和成本审读。不调用Veo、不下载任务集、不生成视频；无代码、训练、runner或metrics。不能用画线/颜色替换等确定性变换伪装Veo的感知或推理。  生成式视觉任务求解 零样本prompt 多模态 生成式视觉任务求解：零样本、提示与上下文学习 为什么不写颜色替换或统一像素MSE作为本地核心？ 这些不能替代Veo的生成/推理，也不能替代各任务评分。完整18384视频矩阵与闭源API成本明确超预算，终态review-only；小变换若仅检查格式，至多是接口例子，不能报能力复现。 教学例：把输入所有非白像素涂红可能在某张图上像mask，却没有解决对象归属或新任务，不能计为Veo成功。 2026-12-02">
<p class="ar-learning-card__domain"><a href="./">多模态 / 生成式视觉任务求解：零样本、提示与上下文学习</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-139bc8285571e66e">为什么不写颜色替换或统一像素MSE作为本地核心？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=multimodal-models%3Avideo-zero-shot">Video models are zero-shot learners and reasoners</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-02 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这些不能替代Veo的生成/推理，也不能替代各任务评分。完整18384视频矩阵与闭源API成本明确超预算，终态review-only；小变换若仅检查格式，至多是接口例子，不能报能力复现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把输入所有非白像素涂红可能在某张图上像mask，却没有解决对象归属或新任务，不能计为Veo成功。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2509.20328v1">原论文</a> · <a href="../../../../multimodal-models/2509.20328-video-zero-shot/">实现解读</a> · <a href="#qa-139bc8285571e66e">问题链接</a></p>
</details>
</article>
</div>
<button type="button" class="ar-learning-more" data-learning-more hidden>显示更多</button>
</div>


<details class="ar-learning-guide" markdown="1"><summary>主题导读与阅读路线</summary>

## 先想一个问题

生成视频模型怎样从内容生成转向感知与推理，推理时给示例和重新训练有什么区别？

## 记住这一点

先区分改变了什么：Video Zero-Shot用冻结模型与任务提示求解，VIPE改变任务输入图的视觉表示，Video ICL加入输入—输出示例但不更新权重，GenCeption则监督适配生成骨干为共享权重的多任务感知模型。它们可以组成研究路线，却不是同一训练预算或同一能力排行榜。

## 一个例子

让模型把一段视频改成指定色彩映射：文字指令是零样本条件，输入—输出示例可消除映射歧义，而为该任务更新参数已属于适配。三者应在相同query、预算和独立评价器下分别测量，不能把拿到目标图的oracle挑选当成可部署选择策略。

## 什么时候要小心

视频逼真不等于答案正确，更多示例也可能相互干扰。当前本地仅实现Video ICL的CPU变换与评测算术，未生成视频；四篇完整实验均因成本不复现。不能由教学数组、原文示例或oracle上界声称视觉推理能力已复现。

## 先读这几篇

先读零样本论文理解视频作为通用输出空间，再读VIPE区分视觉提示设计，接着读Video ICL的示例、干扰和统计协议；最后用GenCeption检查任务适配的训练边界。

1. [Video models are zero-shot learners and reasoners](../../../multimodal-models/2509.20328-video-zero-shot/README.md) · [原论文](https://arxiv.org/abs/2509.20328v1)
2. [Video models are in-context learners](../../../multimodal-models/2611.40122-video-icl/README.md) · [原论文](https://arxiv.org/abs/2611.40122v1)

## 自测一下

把多个示例拼进冻结视频模型与对生成骨干做任务微调，能否都记成无权重更新的ICL？

??? note "展开参考答案"

    不能。必须分别记录上下文提供的信息、参数是否更新、推理接口和评价预算。微调适配不是无权重更新ICL，oracle利用目标筛选也不是模型自己推断任务。

</details>

[跨主题搜索全部问答](../../all.md) · [最近新增](../../recent.md)
