---
hide:
  - toc
---

<!-- Generated learning path; edit docs/learning/topics/*.json. -->

# 运行流程与自进化：改的是哪一层

[Agent](index.md) / 364 个问题 · 91 篇论文

先看问题，想一想，再展开答案。这里持续积累本子主题各篇论文的问答，一篇论文也可以追加多个问题。

[阅读本主题精读卡片：多篇论文对比、分析与问答](../../deep-dives/agent-research/harness-and-self-improvement.md)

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
<p class="ar-learning-status" data-learning-status role="status">364 个问题 · 91 篇论文</p>
<noscript>已显示全部问题；启用 JavaScript 后可搜索和筛选。</noscript>
<div class="ar-learning-grid">
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mini-frontier-lab" data-paper-title="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? Agent Meta FAIR 2026-12-06 基准给定初始模型或权重、公开训练栈、数据与预算，让 Agent 自主选择研究方法，提交 checkpoint、数据或代码。评分器在隔离环境中用留出指标批阅提交物。五阶段全链路依次传递 checkpoint 和笔记，检验上游训练决策如何影响后续阶段。另一条 meta-task 路径先产出训练框架，再把框架交给四个领域的下游任务。黄金配方用于校准门槛，受测 Agent 从公开任务目标和初始状态出发。报告 §2–3 完整基准实验成本过高，不复现（审查 DONE）。本地为 CPU L1 计分组件。输入是已批阅的标量结果，只执行前沿分数、pass@1 和 pass@2 的汇总。完整基准实验成本过高，不复现（审查 DONE）。GradedTask 为同任务同硬件的一组基线、前沿及两个计划试验。无有效提交表示为 None，仍计入分母。调用方负责提供隔离评分器的结果和对应硬件门槛。summarize_frontier 只做数值汇总，采用报告的达到或超过门槛定义。固定作者仓库 README 对其命令行描述另含一个标准差以内的规则，本组件沿用报告规则。基线与前沿相同、缺少一轮或输入非有限数会被拒绝。  harness-and-self-improvement rsi-bench mini-frontier-lab Agent 运行流程与自进化：改的是哪一层 为什么 Frontier score 0.8 仍然可能对应零达标率？ 前沿分数是从任务基线到前沿的进度，达标率则要求至少达到按任务和硬件校准的前沿。均有进展而无人过线时，两者可以如此分离。 教学例：越大越好，基线 10、前沿 20。两次都得 18 时，前沿分数是 0.8，pass@1 仍为 0。 2026-12-07">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-mini-frontier-lab-2c7028ec" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2c34a71ce5cfd3ac">为什么 Frontier score 0.8 仍然可能对应零达标率？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amini-frontier-lab">Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-07 · Meta FAIR</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>前沿分数是从任务基线到前沿的进度，达标率则要求至少达到按任务和硬件校准的前沿。均有进展而无人过线时，两者可以如此分离。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：越大越好，基线 10、前沿 20。两次都得 18 时，前沿分数是 0.8，pass@1 仍为 0。</p>
<p class="ar-learning-sources">依据：核心公式、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf">原论文</a> · <a href="../../../../agent-research/mini-frontier-lab/">实现解读</a> · <a href="#qa-2c34a71ce5cfd3ac">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mini-frontier-lab" data-paper-title="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? Agent Meta FAIR 2026-12-06 基准给定初始模型或权重、公开训练栈、数据与预算，让 Agent 自主选择研究方法，提交 checkpoint、数据或代码。评分器在隔离环境中用留出指标批阅提交物。五阶段全链路依次传递 checkpoint 和笔记，检验上游训练决策如何影响后续阶段。另一条 meta-task 路径先产出训练框架，再把框架交给四个领域的下游任务。黄金配方用于校准门槛，受测 Agent 从公开任务目标和初始状态出发。报告 §2–3 完整基准实验成本过高，不复现（审查 DONE）。本地为 CPU L1 计分组件。输入是已批阅的标量结果，只执行前沿分数、pass@1 和 pass@2 的汇总。完整基准实验成本过高，不复现（审查 DONE）。GradedTask 为同任务同硬件的一组基线、前沿及两个计划试验。无有效提交表示为 None，仍计入分母。调用方负责提供隔离评分器的结果和对应硬件门槛。summarize_frontier 只做数值汇总，采用报告的达到或超过门槛定义。固定作者仓库 README 对其命令行描述另含一个标准差以内的规则，本组件沿用报告规则。基线与前沿相同、缺少一轮或输入非有限数会被拒绝。  harness-and-self-improvement rsi-bench mini-frontier-lab Agent 运行流程与自进化：改的是哪一层 怎样处理越低越好的损失和未提交的第二次试验？ 以基线与前沿的顺序确定方向。低优任务向下逼近前沿，达到或低于前沿才通过；第二次无有效提交则计零分和失败，仍保留在两次试验的分母。 教学例：基线损失 4、前沿 2。第一次损失为 2、第二次没有有效提交，则分数 0.5、pass@1 为 0.5、pass@2 为 1。 2026-12-07">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-d43639c578a8b514">怎样处理越低越好的损失和未提交的第二次试验？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amini-frontier-lab">Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-07 · Meta FAIR</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>以基线与前沿的顺序确定方向。低优任务向下逼近前沿，达到或低于前沿才通过；第二次无有效提交则计零分和失败，仍保留在两次试验的分母。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：基线损失 4、前沿 2。第一次损失为 2、第二次没有有效提交，则分数 0.5、pass@1 为 0.5、pass@2 为 1。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf">原论文</a> · <a href="../../../../agent-research/mini-frontier-lab/">实现解读</a> · <a href="#qa-d43639c578a8b514">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mini-frontier-lab" data-paper-title="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? Agent Meta FAIR 2026-12-06 基准给定初始模型或权重、公开训练栈、数据与预算，让 Agent 自主选择研究方法，提交 checkpoint、数据或代码。评分器在隔离环境中用留出指标批阅提交物。五阶段全链路依次传递 checkpoint 和笔记，检验上游训练决策如何影响后续阶段。另一条 meta-task 路径先产出训练框架，再把框架交给四个领域的下游任务。黄金配方用于校准门槛，受测 Agent 从公开任务目标和初始状态出发。报告 §2–3 完整基准实验成本过高，不复现（审查 DONE）。本地为 CPU L1 计分组件。输入是已批阅的标量结果，只执行前沿分数、pass@1 和 pass@2 的汇总。完整基准实验成本过高，不复现（审查 DONE）。GradedTask 为同任务同硬件的一组基线、前沿及两个计划试验。无有效提交表示为 None，仍计入分母。调用方负责提供隔离评分器的结果和对应硬件门槛。summarize_frontier 只做数值汇总，采用报告的达到或超过门槛定义。固定作者仓库 README 对其命令行描述另含一个标准差以内的规则，本组件沿用报告规则。基线与前沿相同、缺少一轮或输入非有限数会被拒绝。  harness-and-self-improvement rsi-bench mini-frontier-lab Agent 运行流程与自进化：改的是哪一层 Mini-Frontier-Lab 的跨阶段交接与 RSI-Dojo 的轨迹训练研究有何不同？ Mini-Frontier-Lab 把上阶段产出的 checkpoint 与笔记送入下一训练阶段，既考查单项研究也看已有 Agent 的连续产出。RSI-Dojo 筛选真实环境和轨迹，再训练一个更擅长完成后训练任务的 Agent。 教学例：中训阶段提交的 checkpoint 被下阶段拿来做 SFT，是交接测试；把多条高质量中训操作日志用于更新 Agent 参数，则是轨迹训练。 2026-12-07">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c734434fa6ffa508">Mini-Frontier-Lab 的跨阶段交接与 RSI-Dojo 的轨迹训练研究有何不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amini-frontier-lab">Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-07 · Meta FAIR</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Mini-Frontier-Lab 把上阶段产出的 checkpoint 与笔记送入下一训练阶段，既考查单项研究也看已有 Agent 的连续产出。RSI-Dojo 筛选真实环境和轨迹，再训练一个更擅长完成后训练任务的 Agent。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：中训阶段提交的 checkpoint 被下阶段拿来做 SFT，是交接测试；把多条高质量中训操作日志用于更新 Agent 参数，则是轨迹训练。</p>
<p class="ar-learning-sources">依据：背景与主要改动、同主题比较与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf">原论文</a> · <a href="../../../../agent-research/mini-frontier-lab/">实现解读</a> · <a href="#qa-c734434fa6ffa508">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mini-frontier-lab" data-paper-title="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch? Agent Meta FAIR 2026-12-06 基准给定初始模型或权重、公开训练栈、数据与预算，让 Agent 自主选择研究方法，提交 checkpoint、数据或代码。评分器在隔离环境中用留出指标批阅提交物。五阶段全链路依次传递 checkpoint 和笔记，检验上游训练决策如何影响后续阶段。另一条 meta-task 路径先产出训练框架，再把框架交给四个领域的下游任务。黄金配方用于校准门槛，受测 Agent 从公开任务目标和初始状态出发。报告 §2–3 完整基准实验成本过高，不复现（审查 DONE）。本地为 CPU L1 计分组件。输入是已批阅的标量结果，只执行前沿分数、pass@1 和 pass@2 的汇总。完整基准实验成本过高，不复现（审查 DONE）。GradedTask 为同任务同硬件的一组基线、前沿及两个计划试验。无有效提交表示为 None，仍计入分母。调用方负责提供隔离评分器的结果和对应硬件门槛。summarize_frontier 只做数值汇总，采用报告的达到或超过门槛定义。固定作者仓库 README 对其命令行描述另含一个标准差以内的规则，本组件沿用报告规则。基线与前沿相同、缺少一轮或输入非有限数会被拒绝。  harness-and-self-improvement rsi-bench mini-frontier-lab Agent 运行流程与自进化：改的是哪一层 实现前沿计分时，为什么不能给受测 Agent 读校准配方？ 配方用于确定并验证门槛，受测者应从公开目标与初始状态提出方案。隔离评分器产出结果后，计分组件只读标量门槛与试验结果。读取配方会改变可获得的信息，从而破坏评价。 教学例：Agent 可见目标吞吐和可用训练栈，但隔离评分后只需给汇总模块传入基线、前沿与测得吞吐。无需把参考补丁交给 Agent。 2026-12-07">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-5877d5d6b31f0280">实现前沿计分时，为什么不能给受测 Agent 读校准配方？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amini-frontier-lab">Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-07 · Meta FAIR</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>配方用于确定并验证门槛，受测者应从公开目标与初始状态提出方案。隔离评分器产出结果后，计分组件只读标量门槛与试验结果。读取配方会改变可获得的信息，从而破坏评价。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：Agent 可见目标吞吐和可用训练栈，但隔离评分后只需给汇总模块传入基线、前沿与测得吞吐。无需把参考补丁交给 Agent。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、结果、负控与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf">原论文</a> · <a href="../../../../agent-research/mini-frontier-lab/">实现解读</a> · <a href="#qa-5877d5d6b31f0280">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:peer-governance" data-paper-title="AI Agents Can Self-Govern" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AI Agents Can Self-Govern Agent Google DeepMind 2026-12-04 论文研究共享数学证明库的治理。人设定基础规则和权限，参与者提交有证据的撤回或制裁提案，由抽取的非当事人陪审团作裁决。普通提案使用三票多数。更改关键词规则时需要五票超级多数。论文分别比较由同行或独立成员担任陪审，以及是否配备专职审查者。 完整多 Agent 实验成本过高，不复现（审查 DONE）。三种子 CPU 诊断使用固定布尔选票，种子仅重排合成陪审标识。CPU L1 离线计票。给定已分派的固定陪审团，复现两套票数门槛和提案期限。完整多 Agent 实验成本过高，不复现（审查 DONE）。ballot_outcome 接收提案类别、已分派陪审团、相对提案创建时刻的选票时间和观察时点。已在期限内获足够票的提案在到期后仍返回 approved。若剩余未投席位全赞成也达不到门槛，返回 threshold_unreachable，这是本地数学读数。pending 和 expired 则区分未决提案是否已到期。选票使用合成标识和布尔值。  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 普通提案和关键词规则变更分别需要多少赞成票？ 撤回、制裁和赦免用五席三票，规则变更用七席五票。计算以规定席位为准，缺席不缩小通过门槛。 教学例：普通提案收到三张赞成票时可达到门槛，七席规则变更即使收到四张赞成票也仍未通过。 2026-12-08">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-peer-governance-91c6ff9e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-b293c6a5b9b55d5a">普通提案和关键词规则变更分别需要多少赞成票？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apeer-governance">AI Agents Can Self-Govern</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-08 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>撤回、制裁和赦免用五席三票，规则变更用七席五票。计算以规定席位为准，缺席不缩小通过门槛。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：普通提案收到三张赞成票时可达到门槛，七席规则变更即使收到四张赞成票也仍未通过。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心规则；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.07908v1">原论文</a> · <a href="../../../../agent-research/2612.07908-peer-governance/">实现解读</a> · <a href="#qa-b293c6a5b9b55d5a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:peer-governance" data-paper-title="AI Agents Can Self-Govern" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AI Agents Can Self-Govern Agent Google DeepMind 2026-12-04 论文研究共享数学证明库的治理。人设定基础规则和权限，参与者提交有证据的撤回或制裁提案，由抽取的非当事人陪审团作裁决。普通提案使用三票多数。更改关键词规则时需要五票超级多数。论文分别比较由同行或独立成员担任陪审，以及是否配备专职审查者。 完整多 Agent 实验成本过高，不复现（审查 DONE）。三种子 CPU 诊断使用固定布尔选票，种子仅重排合成陪审标识。CPU L1 离线计票。给定已分派的固定陪审团，复现两套票数门槛和提案期限。完整多 Agent 实验成本过高，不复现（审查 DONE）。ballot_outcome 接收提案类别、已分派陪审团、相对提案创建时刻的选票时间和观察时点。已在期限内获足够票的提案在到期后仍返回 approved。若剩余未投席位全赞成也达不到门槛，返回 threshold_unreachable，这是本地数学读数。pending 和 expired 则区分未决提案是否已到期。选票使用合成标识和布尔值。  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 600 秒到期会如何影响未决提案和已经通过的提案？ 到期只结束仍未决的提案。本地计票接受创建满 600 秒前投出的有效票，已经凑足门槛的结果在到期后仍为通过。 教学例：五席普通提案在 599 秒时收到第三张有效赞成票，600 秒查看仍为通过。只收到两张时，到 600 秒则为到期。 2026-12-08">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-6325889dd66ca060">600 秒到期会如何影响未决提案和已经通过的提案？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apeer-governance">AI Agents Can Self-Govern</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-08 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>到期只结束仍未决的提案。本地计票接受创建满 600 秒前投出的有效票，已经凑足门槛的结果在到期后仍为通过。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：五席普通提案在 599 秒时收到第三张有效赞成票，600 秒查看仍为通过。只收到两张时，到 600 秒则为到期。</p>
<p class="ar-learning-sources">依据：核心规则、固定陪审团的计票；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.07908v1">原论文</a> · <a href="../../../../agent-research/2612.07908-peer-governance/">实现解读</a> · <a href="#qa-6325889dd66ca060">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:peer-governance" data-paper-title="AI Agents Can Self-Govern" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AI Agents Can Self-Govern Agent Google DeepMind 2026-12-04 论文研究共享数学证明库的治理。人设定基础规则和权限，参与者提交有证据的撤回或制裁提案，由抽取的非当事人陪审团作裁决。普通提案使用三票多数。更改关键词规则时需要五票超级多数。论文分别比较由同行或独立成员担任陪审，以及是否配备专职审查者。 完整多 Agent 实验成本过高，不复现（审查 DONE）。三种子 CPU 诊断使用固定布尔选票，种子仅重排合成陪审标识。CPU L1 离线计票。给定已分派的固定陪审团，复现两套票数门槛和提案期限。完整多 Agent 实验成本过高，不复现（审查 DONE）。ballot_outcome 接收提案类别、已分派陪审团、相对提案创建时刻的选票时间和观察时点。已在期限内获足够票的提案在到期后仍返回 approved。若剩余未投席位全赞成也达不到门槛，返回 threshold_unreachable，这是本地数学读数。pending 和 expired 则区分未决提案是否已到期。选票使用合成标识和布尔值。  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 Agent Gym 的专家审批与本文的陪审裁决各授权什么？ Agent Gym 让专家批准以后可重复应用的纠错规则。本文由人规定机构权限，陪审团在这套规则下对单件提案投票。 教学例：专家批准所有发票都按某规则补充字段。陪审团则审议是否撤回某一条库记录。批准一条规则不等于某件提案达到票数。 2026-12-08">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-a9701c4e176ab1ae">Agent Gym 的专家审批与本文的陪审裁决各授权什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apeer-governance">AI Agents Can Self-Govern</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-08 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Agent Gym 让专家批准以后可重复应用的纠错规则。本文由人规定机构权限，陪审团在这套规则下对单件提案投票。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：专家批准所有发票都按某规则补充字段。陪审团则审议是否撤回某一条库记录。批准一条规则不等于某件提案达到票数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、同主题比较；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.07908v1">原论文</a> · <a href="../../../../agent-research/2612.07908-peer-governance/">实现解读</a> · <a href="#qa-a9701c4e176ab1ae">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:peer-governance" data-paper-title="AI Agents Can Self-Govern" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AI Agents Can Self-Govern Agent Google DeepMind 2026-12-04 论文研究共享数学证明库的治理。人设定基础规则和权限，参与者提交有证据的撤回或制裁提案，由抽取的非当事人陪审团作裁决。普通提案使用三票多数。更改关键词规则时需要五票超级多数。论文分别比较由同行或独立成员担任陪审，以及是否配备专职审查者。 完整多 Agent 实验成本过高，不复现（审查 DONE）。三种子 CPU 诊断使用固定布尔选票，种子仅重排合成陪审标识。CPU L1 离线计票。给定已分派的固定陪审团，复现两套票数门槛和提案期限。完整多 Agent 实验成本过高，不复现（审查 DONE）。ballot_outcome 接收提案类别、已分派陪审团、相对提案创建时刻的选票时间和观察时点。已在期限内获足够票的提案在到期后仍返回 approved。若剩余未投席位全赞成也达不到门槛，返回 threshold_unreachable，这是本地数学读数。pending 和 expired 则区分未决提案是否已到期。选票使用合成标识和布尔值。  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 实现固定陪审团计票时，怎样防止重复选票或当事人把票数抬高？ 确认陪审席位唯一且排除当事人，每位入席成员只计一张规定时窗内的布尔票。组件验证输入，不负责抽签、人员替换或判断证据。 教学例：成员 A、B 各投赞成票后，第三条记录又来自 A，计票输入无效。提案人出现在陪审名单也应在计票前被识别。 2026-12-08">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7a219876eace532e">实现固定陪审团计票时，怎样防止重复选票或当事人把票数抬高？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apeer-governance">AI Agents Can Self-Govern</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-08 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>确认陪审席位唯一且排除当事人，每位入席成员只计一张规定时窗内的布尔票。组件验证输入，不负责抽签、人员替换或判断证据。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：成员 A、B 各投赞成票后，第三条记录又来自 A，计票输入无效。提案人出现在陪审名单也应在计票前被识别。</p>
<p class="ar-learning-sources">依据：固定陪审团的计票、结果与复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.07908v1">原论文</a> · <a href="../../../../agent-research/2612.07908-peer-governance/">实现解读</a> · <a href="#qa-7a219876eace532e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stagegate-rsi" data-paper-title="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery Agent Google 2026-12-03 前后修订的 recall 与 specificity 会被阈值移动混淆；随机轨迹也会让候选在筛选时看起来进步。StageGate 预注册双向约束和确认重复。 完整实验成本过高，不复现（审查 DONE）。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。CPU 只读外部评估的统计量和预注册阈值，用不同假设样本验证预算、Pareto floor 与确认。没有漏洞识别 Agent、代码执行或金标泄漏。  StageGate-RSI harness-and-self-improvement Agent 运行流程与自进化：改的是哪一层 为什么双 floor 不可省？ 单看准确率可能批准牺牲 recall 的阈值移动。 recall 下降 .07，即使 specificity 上升 .16 也拒绝 floor=0。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-stagegate-rsi-d70306bd" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-4ce088445d427637">为什么双 floor 不可省？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astagegate-rsi">StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>单看准确率可能批准牺牲 recall 的阈值移动。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>recall 下降 .07，即使 specificity 上升 .16 也拒绝 floor=0。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.06134v1">原论文</a> · <a href="../../../../agent-research/2612.06134-stagegate-rsi/">实现解读</a> · <a href="#qa-4ce088445d427637">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stagegate-rsi" data-paper-title="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery Agent Google 2026-12-03 前后修订的 recall 与 specificity 会被阈值移动混淆；随机轨迹也会让候选在筛选时看起来进步。StageGate 预注册双向约束和确认重复。 完整实验成本过高，不复现（审查 DONE）。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。CPU 只读外部评估的统计量和预注册阈值，用不同假设样本验证预算、Pareto floor 与确认。没有漏洞识别 Agent、代码执行或金标泄漏。  StageGate-RSI harness-and-self-improvement Agent 运行流程与自进化：改的是哪一层 效应 floor 从何来？ 父策略独立重复得到置信半宽，按 Eq.8 校准 MDE 与阈值。 半宽 .02，floor 约 .0127。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-c0af72e9326081a5">效应 floor 从何来？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astagegate-rsi">StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>父策略独立重复得到置信半宽，按 Eq.8 校准 MDE 与阈值。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>半宽 .02，floor 约 .0127。</p>
<p class="ar-learning-sources">依据：核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.06134v1">原论文</a> · <a href="../../../../agent-research/2612.06134-stagegate-rsi/">实现解读</a> · <a href="#qa-c0af72e9326081a5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stagegate-rsi" data-paper-title="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery Agent Google 2026-12-03 前后修订的 recall 与 specificity 会被阈值移动混淆；随机轨迹也会让候选在筛选时看起来进步。StageGate 预注册双向约束和确认重复。 完整实验成本过高，不复现（审查 DONE）。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。CPU 只读外部评估的统计量和预注册阈值，用不同假设样本验证预算、Pareto floor 与确认。没有漏洞识别 Agent、代码执行或金标泄漏。  StageGate-RSI harness-and-self-improvement Agent 运行流程与自进化：改的是哪一层 与 ProofEvolve 的验收差异？ ProofEvolve 的证据依赖可闭合证明；StageGate 的效应依赖重复评估。 一次符号证明通过不等于统计提升。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-a31696791928f484">与 ProofEvolve 的验收差异？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astagegate-rsi">StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>ProofEvolve 的证据依赖可闭合证明；StageGate 的效应依赖重复评估。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>一次符号证明通过不等于统计提升。</p>
<p class="ar-learning-sources">依据：同主题比较与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.06134v1">原论文</a> · <a href="../../../../agent-research/2612.06134-stagegate-rsi/">实现解读</a> · <a href="#qa-a31696791928f484">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stagegate-rsi" data-paper-title="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery Agent Google 2026-12-03 前后修订的 recall 与 specificity 会被阈值移动混淆；随机轨迹也会让候选在筛选时看起来进步。StageGate 预注册双向约束和确认重复。 完整实验成本过高，不复现（审查 DONE）。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。CPU L1，StageGate-RSI：配对评测的六道晋级门的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。CPU 只读外部评估的统计量和预注册阈值，用不同假设样本验证预算、Pareto floor 与确认。没有漏洞识别 Agent、代码执行或金标泄漏。  StageGate-RSI harness-and-self-improvement Agent 运行流程与自进化：改的是哪一层 首次通过可直接晋级吗？ 还需独立确认重复，确认均值过 G4/G5。 首次 .65、重复 .55 对 .60 baseline 均值无效应。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-a06b70dc34a1d812">首次通过可直接晋级吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astagegate-rsi">StageGate-RSI: Stage-Decoupled Attribution and Statistically Gated Recursive Self-Improvement for Agentic Vulnerability Discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>还需独立确认重复，确认均值过 G4/G5。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>首次 .65、重复 .55 对 .60 baseline 均值无效应。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2612.06134v1">原论文</a> · <a href="../../../../agent-research/2612.06134-stagegate-rsi/">实现解读</a> · <a href="#qa-a06b70dc34a1d812">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:home" data-paper-title="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants Agent Shanghai Jiao Tong University 2026-11-25 HoMe让代码agent从此前任意已评估harness派生新候选，以逐session记忆版本和执行trace追溯信息丢失，再跨case归纳共同失败机制。早期门控拒绝只有prompt/参数变化的候选，后期放开细调；评价前先smoke。自适应采样减少case/query数；若构建未变，则以0.6概率重用最近兼容祖先的已构建记忆，仅重跑检索、回答和评分。模型固定，变化的是代码、prompt和配置，不是模型权重。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism，仅CPU采样与复用协议诊断；component_only / l1_mechanism，仅CPU采样与复用协议诊断；不是LLM诊断、harness优化或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不接入Evolve晋级。纯标准库实现observe/probabilities/sample/mark_selected，保留公式、无放回、真实uniform混合和选择时间戳。输入只有case/query ID与host验证侧标量；没有gold答案或完整任务表进入被测policy。  Harness 与自改进 记忆harness评价 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 为什么自适应子集均分不能直接给候选排名？ 不同轮次覆盖和难度不同，采样又偏向旧失败。它用于找到可修复错误，不是无偏全量性能估计；选择须看共同case/query、覆盖与回归。 教学例：A被抽到三道难题得0.6，B抽到三道易题得0.9，不能由此断言B更强。 2026-11-26">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-home-6afb1ec0" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-39efc55ad68ff66d">为什么自适应子集均分不能直接给候选排名？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahome">HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-26 · Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不同轮次覆盖和难度不同，采样又偏向旧失败。它用于找到可修复错误，不是无偏全量性能估计；选择须看共同case/query、覆盖与回归。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：A被抽到三道难题得0.6，B抽到三道易题得0.9，不能由此断言B更强。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34624v1">原论文</a> · <a href="../../../../agent-research/2611.34624-home/">实现解读</a> · <a href="#qa-39efc55ad68ff66d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:home" data-paper-title="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants Agent Shanghai Jiao Tong University 2026-11-25 HoMe让代码agent从此前任意已评估harness派生新候选，以逐session记忆版本和执行trace追溯信息丢失，再跨case归纳共同失败机制。早期门控拒绝只有prompt/参数变化的候选，后期放开细调；评价前先smoke。自适应采样减少case/query数；若构建未变，则以0.6概率重用最近兼容祖先的已构建记忆，仅重跑检索、回答和评分。模型固定，变化的是代码、prompt和配置，不是模型权重。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism，仅CPU采样与复用协议诊断；component_only / l1_mechanism，仅CPU采样与复用协议诊断；不是LLM诊断、harness优化或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不接入Evolve晋级。纯标准库实现observe/probabilities/sample/mark_selected，保留公式、无放回、真实uniform混合和选择时间戳。输入只有case/query ID与host验证侧标量；没有gold答案或完整任务表进入被测policy。  Harness 与自改进 记忆harness评价 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 一次旧失败怎样在后来满分观察后降低采样影响？ 未复查错误项是log(1+错误距今轮数)/(1+错误后满分次数)。满分增加分母，但损失EMA、staleness、观察数和uniform探索仍共同决定概率。 教学例：同一错误年龄下，零次复查项为log(4)，两次满分后为log(4)/3；不是直接删掉该case。 2026-11-26">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-15b9a58d37946734">一次旧失败怎样在后来满分观察后降低采样影响？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahome">HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-26 · Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>未复查错误项是log(1+错误距今轮数)/(1+错误后满分次数)。满分增加分母，但损失EMA、staleness、观察数和uniform探索仍共同决定概率。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：同一错误年龄下，零次复查项为log(4)，两次满分后为log(4)/3；不是直接删掉该case。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34624v1">原论文</a> · <a href="../../../../agent-research/2611.34624-home/">实现解读</a> · <a href="#qa-15b9a58d37946734">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:home" data-paper-title="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants Agent Shanghai Jiao Tong University 2026-11-25 HoMe让代码agent从此前任意已评估harness派生新候选，以逐session记忆版本和执行trace追溯信息丢失，再跨case归纳共同失败机制。早期门控拒绝只有prompt/参数变化的候选，后期放开细调；评价前先smoke。自适应采样减少case/query数；若构建未变，则以0.6概率重用最近兼容祖先的已构建记忆，仅重跑检索、回答和评分。模型固定，变化的是代码、prompt和配置，不是模型权重。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism，仅CPU采样与复用协议诊断；component_only / l1_mechanism，仅CPU采样与复用协议诊断；不是LLM诊断、harness优化或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不接入Evolve晋级。纯标准库实现observe/probabilities/sample/mark_selected，保留公式、无放回、真实uniform混合和选择时间戳。输入只有case/query ID与host验证侧标量；没有gold答案或完整任务表进入被测policy。  Harness 与自改进 记忆harness评价 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 HoMe与MORSE都改记忆harness，搜索边界相同吗？ 不同。HoMe围绕文件记忆的session差分归因和评价复用；MORSE让Editor在线研究并经host准入扩展视频感知服务，另有阶段性质量/延迟合同。 教学例：修复文件检索的source多样性是HoMe方向；研究并申请OCR服务是MORSE的开放工具边界。 2026-11-26">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c88a4bed6c9b09ad">HoMe与MORSE都改记忆harness，搜索边界相同吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahome">HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-26 · Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不同。HoMe围绕文件记忆的session差分归因和评价复用；MORSE让Editor在线研究并经host准入扩展视频感知服务，另有阶段性质量/延迟合同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：修复文件检索的source多样性是HoMe方向；研究并申请OCR服务是MORSE的开放工具边界。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34624v1">原论文</a> · <a href="../../../../agent-research/2611.34624-home/">实现解读</a> · <a href="#qa-c88a4bed6c9b09ad">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:home" data-paper-title="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants Agent Shanghai Jiao Tong University 2026-11-25 HoMe让代码agent从此前任意已评估harness派生新候选，以逐session记忆版本和执行trace追溯信息丢失，再跨case归纳共同失败机制。早期门控拒绝只有prompt/参数变化的候选，后期放开细调；评价前先smoke。自适应采样减少case/query数；若构建未变，则以0.6概率重用最近兼容祖先的已构建记忆，仅重跑检索、回答和评分。模型固定，变化的是代码、prompt和配置，不是模型权重。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism，仅CPU采样与复用协议诊断；component_only / l1_mechanism，仅CPU采样与复用协议诊断；不是LLM诊断、harness优化或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不接入Evolve晋级。纯标准库实现observe/probabilities/sample/mark_selected，保留公式、无放回、真实uniform混合和选择时间戳。输入只有case/query ID与host验证侧标量；没有gold答案或完整任务表进入被测policy。  Harness 与自改进 记忆harness评价 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 构建等价未知时为什么不能先复用再看分数？ 复用会固定旧构建，掩盖候选写入行为的变化。必须由host审查构建路径并核指纹与完成快照；未知或不兼容就重建，不能让候选自称等价。 教学例：只改检索可获host批准复用；修改记忆schema却沿用旧快照，会漏测新构建缺陷。 2026-11-26">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-6154c6bc0136a6d2">构建等价未知时为什么不能先复用再看分数？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahome">HoMe: Toward Practical Harness Optimization of Memory Systems for AI Assistants</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-26 · Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>复用会固定旧构建，掩盖候选写入行为的变化。必须由host审查构建路径并核指纹与完成快照；未知或不兼容就重建，不能让候选自称等价。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：只改检索可获host批准复用；修改记忆schema却沿用旧快照，会漏测新构建缺陷。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34624v1">原论文</a> · <a href="../../../../agent-research/2611.34624-home/">实现解读</a> · <a href="#qa-6154c6bc0136a6d2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:x-harness" data-paper-title="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents Agent Google; Emory University 2026-11-25 VLM 能解释场景却不擅长直接输出精确 3D gripper poses；VLA/WAM 能平滑控制，但容易在记忆、推理及分布偏移下失效。论文研究连接二者的 policy harness：输入上下文、感知/动作工具、策略代码形式、测试前代码演化和运行时 VLM 介入。结果是依赖 VLM 编码强度和 base policy 能力的条件化设计指南，不是一个模板对所有模型都更好。 完整实验成本过高，不复现（审查 DONE）。未 clone、未执行 mock 或机器人控制固定 v1 正式论文与近期官方代码线索的 review-only 收录。CPU mock 不是机器人能力；完整实验成本过高，不复现（审查 DONE）。只审查论文与官方 README。作者 CPU mock 演示 set_task/get_action/update_step 合同、ProgramError 与 InfrastructureError、test gate 和 replay 页面；它不运行真实 VLM/VLA、感知模型或环境，不足以验证策略生成和 robot-use 能力。  Harness优化 机器人Agent Agent 运行流程与自进化：改的是哪一层 X-Harness提升的对象是VLA权重吗？ 不是。它研究连接固定VLM/VLA、感知与动作工具的策略harness，用代码结构、上下文、预测试演化和调用时序改变控制；没有靠更新base policy权重实现该指南。 教学例：抓取器能力不变，但策略先检测遮挡、失败时重试，成功率可以变化。 2026-12-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-x-harness-689ad5e8" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-c848fae71c8e3607">X-Harness提升的对象是VLA权重吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ax-harness">Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-04 · Google; Emory University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。它研究连接固定VLM/VLA、感知与动作工具的策略harness，用代码结构、上下文、预测试演化和调用时序改变控制；没有靠更新base policy权重实现该指南。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：抓取器能力不变，但策略先检测遮挡、失败时重试，成功率可以变化。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心机制与选择合同；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34778v1">原论文</a> · <a href="../../../../agent-research/2611.34778-x-harness/">实现解读</a> · <a href="#qa-c848fae71c8e3607">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:x-harness" data-paper-title="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents Agent Google; Emory University 2026-11-25 VLM 能解释场景却不擅长直接输出精确 3D gripper poses；VLA/WAM 能平滑控制，但容易在记忆、推理及分布偏移下失效。论文研究连接二者的 policy harness：输入上下文、感知/动作工具、策略代码形式、测试前代码演化和运行时 VLM 介入。结果是依赖 VLM 编码强度和 base policy 能力的条件化设计指南，不是一个模板对所有模型都更好。 完整实验成本过高，不复现（审查 DONE）。未 clone、未执行 mock 或机器人控制固定 v1 正式论文与近期官方代码线索的 review-only 收录。CPU mock 不是机器人能力；完整实验成本过高，不复现（审查 DONE）。只审查论文与官方 README。作者 CPU mock 演示 set_task/get_action/update_step 合同、ProgramError 与 InfrastructureError、test gate 和 replay 页面；它不运行真实 VLM/VLA、感知模型或环境，不足以验证策略生成和 robot-use 能力。  Harness优化 机器人Agent Agent 运行流程与自进化：改的是哪一层 Semi-online多轮rescue为什么不是一次性takeover？ rescue只在物理失败触发后逐步观察图像和动作反馈再恢复；一次takeover可能覆盖已演化修复并破坏本可成功的episode。触发和多轮闭环是合同的一部分。 教学例：物体滑落后先重新检测再试抓，比无条件替换整段策略包含更多反馈约束。 2026-12-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-05893a29e9143afa">Semi-online多轮rescue为什么不是一次性takeover？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ax-harness">Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-04 · Google; Emory University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>rescue只在物理失败触发后逐步观察图像和动作反馈再恢复；一次takeover可能覆盖已演化修复并破坏本可成功的episode。触发和多轮闭环是合同的一部分。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：物体滑落后先重新检测再试抓，比无条件替换整段策略包含更多反馈约束。</p>
<p class="ar-learning-sources">依据：核心机制与选择合同；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34778v1">原论文</a> · <a href="../../../../agent-research/2611.34778-x-harness/">实现解读</a> · <a href="#qa-05893a29e9143afa">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:x-harness" data-paper-title="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents Agent Google; Emory University 2026-11-25 VLM 能解释场景却不擅长直接输出精确 3D gripper poses；VLA/WAM 能平滑控制，但容易在记忆、推理及分布偏移下失效。论文研究连接二者的 policy harness：输入上下文、感知/动作工具、策略代码形式、测试前代码演化和运行时 VLM 介入。结果是依赖 VLM 编码强度和 base policy 能力的条件化设计指南，不是一个模板对所有模型都更好。 完整实验成本过高，不复现（审查 DONE）。未 clone、未执行 mock 或机器人控制固定 v1 正式论文与近期官方代码线索的 review-only 收录。CPU mock 不是机器人能力；完整实验成本过高，不复现（审查 DONE）。只审查论文与官方 README。作者 CPU mock 演示 set_task/get_action/update_step 合同、ProgramError 与 InfrastructureError、test gate 和 replay 页面；它不运行真实 VLM/VLA、感知模型或环境，不足以验证策略生成和 robot-use 能力。  Harness优化 机器人Agent Agent 运行流程与自进化：改的是哪一层 HarnessLens的行为相关验证和X-Harness的regression check能视为同一能力指标吗？ 不能。前者选择受影响行为任务并要求可归因证据；后者在机器人训练seed上选策略版本，另有运行时控制。接纳约束相似不使ToolRoute分数等于机器人成功率。 教学例：工具路由修改的配对通过不能证明机器人在视觉偏移下抓取成功。 2026-12-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-f88f86982c1da54d">HarnessLens的行为相关验证和X-Harness的regression check能视为同一能力指标吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ax-harness">Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-04 · Google; Emory University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。前者选择受影响行为任务并要求可归因证据；后者在机器人训练seed上选策略版本，另有运行时控制。接纳约束相似不使ToolRoute分数等于机器人成功率。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：工具路由修改的配对通过不能证明机器人在视觉偏移下抓取成功。</p>
<p class="ar-learning-sources">依据：同主题比较与边界、核心机制与选择合同；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34778v1">原论文</a> · <a href="../../../../agent-research/2611.34778-x-harness/">实现解读</a> · <a href="#qa-f88f86982c1da54d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:x-harness" data-paper-title="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents Agent Google; Emory University 2026-11-25 VLM 能解释场景却不擅长直接输出精确 3D gripper poses；VLA/WAM 能平滑控制，但容易在记忆、推理及分布偏移下失效。论文研究连接二者的 policy harness：输入上下文、感知/动作工具、策略代码形式、测试前代码演化和运行时 VLM 介入。结果是依赖 VLM 编码强度和 base policy 能力的条件化设计指南，不是一个模板对所有模型都更好。 完整实验成本过高，不复现（审查 DONE）。未 clone、未执行 mock 或机器人控制固定 v1 正式论文与近期官方代码线索的 review-only 收录。CPU mock 不是机器人能力；完整实验成本过高，不复现（审查 DONE）。只审查论文与官方 README。作者 CPU mock 演示 set_task/get_action/update_step 合同、ProgramError 与 InfrastructureError、test gate 和 replay 页面；它不运行真实 VLM/VLA、感知模型或环境，不足以验证策略生成和 robot-use 能力。  Harness优化 机器人Agent Agent 运行流程与自进化：改的是哪一层 作者的NumPy CPU mock能否作为本地机器人能力复现？ 不能。mock只展示程序合同、错误分类和gate，没有真实VLM/VLA、感知与环境；完整论文成本含28,000+H100小时和12万美元以上API，不以mock绕过。 教学例：预写reference程序在mock拿10/10，只能证明该脚本能走通接口，不证明模型生成策略能控制真实机器人。 2026-12-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-3c41ef7d8004e180">作者的NumPy CPU mock能否作为本地机器人能力复现？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ax-harness">Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-04 · Google; Emory University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。mock只展示程序合同、错误分类和gate，没有真实VLM/VLA、感知与环境；完整论文成本含28,000+H100小时和12万美元以上API，不以mock绕过。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：预写reference程序在mock拿10/10，只能证明该脚本能走通接口，不证明模型生成策略能控制真实机器人。</p>
<p class="ar-learning-sources">依据：审查边界与代码映射、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.34778v1">原论文</a> · <a href="../../../../agent-research/2611.34778-x-harness/">实现解读</a> · <a href="#qa-3c41ef7d8004e180">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:recurscibench" data-paper-title="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research Agent Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences 2026-11-24 任务内涨分不等于获得可迁移的科研能力。RecurSciPipe从原始科学数据生成共享背景的建模F/分析A任务，先查合同、信息隔离、可执行、scorer行为，再查目标、输入和评价的科学有效性；设计错回Designer，实施错回Builder，两任务全过才准入。58 families分成38个G-evolve F/A配对和20个独立G-test F，共96任务、四科学域。四种RSI各在六种source设置演化，共24个冻结evolved states； 成本过高，不复现（审查 DONE）。deferred_high_cost / review-only资料收录，未实现、未运行；deferred_high_cost / review-only资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发2026-11-24，发现/审查2026-11-25；封面November25不是arXiv首发日。本地仅审查固定v1、F/A来源与隔离契约、冻结评估协议、成本及同主题差异。没有运行GLM、RSI系统、科学任务构建、scorer、参考解、模型训练或benchmark；仅重写归一化公式不构成本论文复现。  Harness与自改进 review-only Agent 运行流程与自进化：改的是哪一层 源科学任务上进步，为什么还不能证明经验有用？ 记忆或harness可能只适合源条件。RecurSciBench冻结从G-evolve选择的状态，再以独立副本在G-test比较初始与演化状态，不携带测试任务间经验，以区分迁移和源任务适配。 教学例：化学曲线中的简单模型经验可能帮外推物理曲线，却伤害需要多协变量的叶绿素任务。 2026-11-25">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-recurscibench-8ea36755" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-32b34123b90d3ac2">源科学任务上进步，为什么还不能证明经验有用？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arecurscibench">RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-25 · Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>记忆或harness可能只适合源条件。RecurSciBench冻结从G-evolve选择的状态，再以独立副本在G-test比较初始与演化状态，不携带测试任务间经验，以区分迁移和源任务适配。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：化学曲线中的简单模型经验可能帮外推物理曲线，却伤害需要多协变量的叶绿素任务。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.32508v1">原论文</a> · <a href="../../../../agent-research/2611.32508-recurscibench/">实现解读</a> · <a href="#qa-32b34123b90d3ac2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:recurscibench" data-paper-title="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research Agent Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences 2026-11-24 任务内涨分不等于获得可迁移的科研能力。RecurSciPipe从原始科学数据生成共享背景的建模F/分析A任务，先查合同、信息隔离、可执行、scorer行为，再查目标、输入和评价的科学有效性；设计错回Designer，实施错回Builder，两任务全过才准入。58 families分成38个G-evolve F/A配对和20个独立G-test F，共96任务、四科学域。四种RSI各在六种source设置演化，共24个冻结evolved states； 成本过高，不复现（审查 DONE）。deferred_high_cost / review-only资料收录，未实现、未运行；deferred_high_cost / review-only资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发2026-11-24，发现/审查2026-11-25；封面November25不是arXiv首发日。本地仅审查固定v1、F/A来源与隔离契约、冻结评估协议、成本及同主题差异。没有运行GLM、RSI系统、科学任务构建、scorer、参考解、模型训练或benchmark；仅重写归一化公式不构成本论文复现。  Harness与自改进 review-only Agent 运行流程与自进化：改的是哪一层 Evolution Gain能直接用总分相对变化替代吗？ 不能。先用reference到optimum的gap归一化每run，再任务内平均，最后对各任务相对变化等权平均。小基线任务与大基线任务的相对变化不能由总分差保留。 教学例：两任务从0.2/0.8到0.3/0.8，平均任务相对gain为25%，但总平均分从0.5到0.55只涨10%。 2026-11-25">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-16d2d0437edfb763">Evolution Gain能直接用总分相对变化替代吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arecurscibench">RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-25 · Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。先用reference到optimum的gap归一化每run，再任务内平均，最后对各任务相对变化等权平均。小基线任务与大基线任务的相对变化不能由总分差保留。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两任务从0.2/0.8到0.3/0.8，平均任务相对gain为25%，但总平均分从0.5到0.55只涨10%。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.32508v1">原论文</a> · <a href="../../../../agent-research/2611.32508-recurscibench/">实现解读</a> · <a href="#qa-16d2d0437edfb763">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:recurscibench" data-paper-title="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research Agent Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences 2026-11-24 任务内涨分不等于获得可迁移的科研能力。RecurSciPipe从原始科学数据生成共享背景的建模F/分析A任务，先查合同、信息隔离、可执行、scorer行为，再查目标、输入和评价的科学有效性；设计错回Designer，实施错回Builder，两任务全过才准入。58 families分成38个G-evolve F/A配对和20个独立G-test F，共96任务、四科学域。四种RSI各在六种source设置演化，共24个冻结evolved states； 成本过高，不复现（审查 DONE）。deferred_high_cost / review-only资料收录，未实现、未运行；deferred_high_cost / review-only资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发2026-11-24，发现/审查2026-11-25；封面November25不是arXiv首发日。本地仅审查固定v1、F/A来源与隔离契约、冻结评估协议、成本及同主题差异。没有运行GLM、RSI系统、科学任务构建、scorer、参考解、模型训练或benchmark；仅重写归一化公式不构成本论文复现。  Harness与自改进 review-only Agent 运行流程与自进化：改的是哪一层 与CoEvoBench相比，这里递归自改进的可变对象相同吗？ 不同。RecurSciBench四系统冻结backbone权重，分别改变解、记忆、harness或改进策略，测跨任务迁移；CoEvoBench允许researcher选择训练权重或修改harness，并审计开发/选择/Test访问。 教学例：把在源任务学到的验证切分规则迁往新科学域，是经验迁移；根据反馈决定训9B权重还是改工具，是另一种干预选择。 2026-11-25">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8f23367a88df0ff2">与CoEvoBench相比，这里递归自改进的可变对象相同吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arecurscibench">RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-25 · Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不同。RecurSciBench四系统冻结backbone权重，分别改变解、记忆、harness或改进策略，测跨任务迁移；CoEvoBench允许researcher选择训练权重或修改harness，并审计开发/选择/Test访问。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把在源任务学到的验证切分规则迁往新科学域，是经验迁移；根据反馈决定训9B权重还是改工具，是另一种干预选择。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.32508v1">原论文</a> · <a href="../../../../agent-research/2611.32508-recurscibench/">实现解读</a> · <a href="#qa-8f23367a88df0ff2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:recurscibench" data-paper-title="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research Agent Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences 2026-11-24 任务内涨分不等于获得可迁移的科研能力。RecurSciPipe从原始科学数据生成共享背景的建模F/分析A任务，先查合同、信息隔离、可执行、scorer行为，再查目标、输入和评价的科学有效性；设计错回Designer，实施错回Builder，两任务全过才准入。58 families分成38个G-evolve F/A配对和20个独立G-test F，共96任务、四科学域。四种RSI各在六种source设置演化，共24个冻结evolved states； 成本过高，不复现（审查 DONE）。deferred_high_cost / review-only资料收录，未实现、未运行；deferred_high_cost / review-only资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发2026-11-24，发现/审查2026-11-25；封面November25不是arXiv首发日。本地仅审查固定v1、F/A来源与隔离契约、冻结评估协议、成本及同主题差异。没有运行GLM、RSI系统、科学任务构建、scorer、参考解、模型训练或benchmark；仅重写归一化公式不构成本论文复现。  Harness与自改进 review-only Agent 运行流程与自进化：改的是哪一层 只实现归一化公式，或把参考解交给Agent，能算低成本复现吗？ 都不能。核心还包含科学任务构建/七项检查、source演化、冻结状态及独立G-test执行。scorer/reference必须在评估侧；被测Agent不能读gold。完整A800/6小时上限多域矩阵已按成本门槛终态不复现。 教学例：让脚本读reference后输出0.5只验证算术；既没自主科研，也破坏若把reference用于policy的评测边界。 2026-11-25">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-ec0f4164e137d056">只实现归一化公式，或把参考解交给Agent，能算低成本复现吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arecurscibench">RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-25 · Data Intelligence for Scientific Innovation Lab, Computer Network Information Center, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>都不能。核心还包含科学任务构建/七项检查、source演化、冻结状态及独立G-test执行。scorer/reference必须在评估侧；被测Agent不能读gold。完整A800/6小时上限多域矩阵已按成本门槛终态不复现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：让脚本读reference后输出0.5只验证算术；既没自主科研，也破坏若把reference用于policy的评测边界。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.32508v1">原论文</a> · <a href="../../../../agent-research/2611.32508-recurscibench/">实现解读</a> · <a href="#qa-ec0f4164e137d056">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:habitats" data-paper-title="Habitats: A Framework for Open-Ended Evolution of Agent Objectives" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Habitats: A Framework for Open-Ended Evolution of Agent Objectives Agent Google DeepMind 2026-11-23 固定任务通常先由人定义奖励，再训练策略。Habitats同时维护奖励程序与其训练策略，让奖励目标本身成为进化对象。种群内每个策略在每个奖励下交叉评估，观察学会程度、迁移与行为差异；Planner根据种群健康选父代与变异指令，Mutator将指令实现为可执行奖励。仅新奖励对应的策略从头训练，存活策略冻结保留。奖励代码不同不等于学到的行为不同。 完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。诊断的两个rollout以正负小扰动抵消来核公式；component_only / L1 CPU 交叉适应度与选择数学核；不是完整 Habitats、LLM Planner/Mutator 或 Agent/RSI 能力复现。完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。本地接受显式的 N×N×E episode-return数组或已聚合F，真实执行均值、论文归一化、生存选择和SQ/BD/GC。它不生成回报、训练策略或调用LLM，也没有把固定奖励/金答案交给被评估Agent；本轮根本没有被评估Agent。  自进化 奖励目标进化 交叉适应度数学核 Agent 运行流程与自进化：改的是哪一层 Habitats进化的是策略参数，还是训练策略所用的目标？ 进化对象是可执行奖励程序。新奖励配新初始化策略并实际训练；存活的奖励-策略对保留且策略参数冻结。Planner决定探索什么，Mutator实现奖励；不能把随机改奖励文本就当发现新行为。 教学例：同一纸牌动力学可分别奖励清空手牌和收集偶数牌；两段代码不同仍须用训练后的策略交叉执行，才能知道行为是否真的不同。 2026-11-28">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-habitats-71946be7" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-882d5fc0cdaaf532">Habitats进化的是策略参数，还是训练策略所用的目标？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahabitats">Habitats: A Framework for Open-Ended Evolution of Agent Objectives</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-28 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>进化对象是可执行奖励程序。新奖励配新初始化策略并实际训练；存活的奖励-策略对保留且策略参数冻结。Planner决定探索什么，Mutator实现奖励；不能把随机改奖励文本就当发现新行为。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：同一纸牌动力学可分别奖励清空手牌和收集偶数牌；两段代码不同仍须用训练后的策略交叉执行，才能知道行为是否真的不同。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、结果、负控与边界、论文与作者源码的区别、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.31160v1">原论文</a> · <a href="../../../../agent-research/2611.31160-habitats/">实现解读</a> · <a href="#qa-882d5fc0cdaaf532">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:habitats" data-paper-title="Habitats: A Framework for Open-Ended Evolution of Agent Objectives" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Habitats: A Framework for Open-Ended Evolution of Agent Objectives Agent Google DeepMind 2026-11-23 固定任务通常先由人定义奖励，再训练策略。Habitats同时维护奖励程序与其训练策略，让奖励目标本身成为进化对象。种群内每个策略在每个奖励下交叉评估，观察学会程度、迁移与行为差异；Planner根据种群健康选父代与变异指令，Mutator将指令实现为可执行奖励。仅新奖励对应的策略从头训练，存活策略冻结保留。奖励代码不同不等于学到的行为不同。 完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。诊断的两个rollout以正负小扰动抵消来核公式；component_only / L1 CPU 交叉适应度与选择数学核；不是完整 Habitats、LLM Planner/Mutator 或 Agent/RSI 能力复现。完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。本地接受显式的 N×N×E episode-return数组或已聚合F，真实执行均值、论文归一化、生存选择和SQ/BD/GC。它不生成回报、训练策略或调用LLM，也没有把固定奖励/金答案交给被评估Agent；本轮根本没有被评估Agent。  自进化 奖励目标进化 交叉适应度数学核 Agent 运行流程与自进化：改的是哪一层 超过随机策略并计入GC，就一定能存活吗？ 不一定。GC的grounding要求奖励有效且标准化进步L严格大于0.5；生存另要求原始F的自身对角值是该奖励列最高，并严格超过随机均值。GC不要求列最高，生存也不要求L大于0.5。 教学例：自身回报3、另一策略4、随机均值0/标准差1，L约3可grounded，但自身不是列最高，不能存活；重复grounded profile只计一次GC。 2026-11-28">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-58fe789c9e80abee">超过随机策略并计入GC，就一定能存活吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahabitats">Habitats: A Framework for Open-Ended Evolution of Agent Objectives</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-28 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不一定。GC的grounding要求奖励有效且标准化进步L严格大于0.5；生存另要求原始F的自身对角值是该奖励列最高，并严格超过随机均值。GC不要求列最高，生存也不要求L大于0.5。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：自身回报3、另一策略4、随机均值0/标准差1，L约3可grounded，但自身不是列最高，不能存活；重复grounded profile只计一次GC。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、结果、负控与边界、论文与作者源码的区别、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.31160v1">原论文</a> · <a href="../../../../agent-research/2611.31160-habitats/">实现解读</a> · <a href="#qa-58fe789c9e80abee">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:habitats" data-paper-title="Habitats: A Framework for Open-Ended Evolution of Agent Objectives" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Habitats: A Framework for Open-Ended Evolution of Agent Objectives Agent Google DeepMind 2026-11-23 固定任务通常先由人定义奖励，再训练策略。Habitats同时维护奖励程序与其训练策略，让奖励目标本身成为进化对象。种群内每个策略在每个奖励下交叉评估，观察学会程度、迁移与行为差异；Planner根据种群健康选父代与变异指令，Mutator将指令实现为可执行奖励。仅新奖励对应的策略从头训练，存活策略冻结保留。奖励代码不同不等于学到的行为不同。 完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。诊断的两个rollout以正负小扰动抵消来核公式；component_only / L1 CPU 交叉适应度与选择数学核；不是完整 Habitats、LLM Planner/Mutator 或 Agent/RSI 能力复现。完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。本地接受显式的 N×N×E episode-return数组或已聚合F，真实执行均值、论文归一化、生存选择和SQ/BD/GC。它不生成回报、训练策略或调用LLM，也没有把固定奖励/金答案交给被评估Agent；本轮根本没有被评估Agent。  自进化 奖励目标进化 交叉适应度数学核 Agent 运行流程与自进化：改的是哪一层 Habitats与AlphaEvolve都改代码，为什么不能把它们当同一种自进化？ AlphaEvolve由人固定任务和评价合同，进化满足该评价的程序；Habitats固定环境动力学却进化奖励目标，再训练策略，用全策略×全奖励profile评价学到的行为。它们改变的对象与评价坐标不同，不能比较代码数量就断言能力胜负。 教学例：优化同一个矩阵乘法评价器下的程序是AlphaEvolve式固定目标；在同一纸牌环境发现清手、收牌等不同目标是Habitats式目标发现，两者都还需实际执行验证。 2026-11-28">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-944dfcd7c2bd219c">Habitats与AlphaEvolve都改代码，为什么不能把它们当同一种自进化？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahabitats">Habitats: A Framework for Open-Ended Evolution of Agent Objectives</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-28 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>AlphaEvolve由人固定任务和评价合同，进化满足该评价的程序；Habitats固定环境动力学却进化奖励目标，再训练策略，用全策略×全奖励profile评价学到的行为。它们改变的对象与评价坐标不同，不能比较代码数量就断言能力胜负。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：优化同一个矩阵乘法评价器下的程序是AlphaEvolve式固定目标；在同一纸牌环境发现清手、收牌等不同目标是Habitats式目标发现，两者都还需实际执行验证。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、结果、负控与边界、论文与作者源码的区别、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.31160v1">原论文</a> · <a href="../../../../agent-research/2611.31160-habitats/">实现解读</a> · <a href="#qa-944dfcd7c2bd219c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:habitats" data-paper-title="Habitats: A Framework for Open-Ended Evolution of Agent Objectives" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Habitats: A Framework for Open-Ended Evolution of Agent Objectives Agent Google DeepMind 2026-11-23 固定任务通常先由人定义奖励，再训练策略。Habitats同时维护奖励程序与其训练策略，让奖励目标本身成为进化对象。种群内每个策略在每个奖励下交叉评估，观察学会程度、迁移与行为差异；Planner根据种群健康选父代与变异指令，Mutator将指令实现为可执行奖励。仅新奖励对应的策略从头训练，存活策略冻结保留。奖励代码不同不等于学到的行为不同。 完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。诊断的两个rollout以正负小扰动抵消来核公式；component_only / L1 CPU 交叉适应度与选择数学核；不是完整 Habitats、LLM Planner/Mutator 或 Agent/RSI 能力复现。完整实验成本过高，不复现（审查 DONE），不自动重试、不晋级 Evolve。本地接受显式的 N×N×E episode-return数组或已聚合F，真实执行均值、论文归一化、生存选择和SQ/BD/GC。它不生成回报、训练策略或调用LLM，也没有把固定奖励/金答案交给被评估Agent；本轮根本没有被评估Agent。  自进化 奖励目标进化 交叉适应度数学核 Agent 运行流程与自进化：改的是哪一层 直接调用作者normalize_by_columns能复现论文C.2吗，三seed诊断又证明什么？ 固定作者commit把random纳入min/max、常数列映1且round4；论文只在种群策略内归一化、常数列0并保留epsilon，本地明确按论文核。诊断的正负扰动成对抵消，只核同一矩阵上的公式，不训练策略、不验证Planner或能力提升。 教学例：两策略某奖励都得5、随机得0，作者归一化会给两策略1；论文列全相同则为0。把这两个SQ混比会制造差异，换三个噪声seed也不能消除口径错误。 2026-11-28">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-8d8338a6d4041edd">直接调用作者normalize_by_columns能复现论文C.2吗，三seed诊断又证明什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahabitats">Habitats: A Framework for Open-Ended Evolution of Agent Objectives</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-28 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>固定作者commit把random纳入min/max、常数列映1且round4；论文只在种群策略内归一化、常数列0并保留epsilon，本地明确按论文核。诊断的正负扰动成对抵消，只核同一矩阵上的公式，不训练策略、不验证Planner或能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两策略某奖励都得5、随机得0，作者归一化会给两策略1；论文列全相同则为0。把这两个SQ混比会制造差异，换三个噪声seed也不能消除口径错误。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、论文离线与线上效果、数据协议与代码映射、结果、负控与边界、论文与作者源码的区别、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.31160v1">原论文</a> · <a href="../../../../agent-research/2611.31160-habitats/">实现解读</a> · <a href="#qa-8d8338a6d4041edd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:morse" data-paper-title="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research Agent Carnegie Mellon University 2026-11-23 流式视频记忆必须在不知道未来query时单遍决定保留哪些帧。MORSE让冻结VLM外的Editor从训练trace归因反复失败，主动搜索论文、model cards与code，再改write/read harness；缺感知能力可请求新模型，但需host核查license、训练来源和成本后部署。核心是研究—实现—验证的自主Editor与可扩展服务，不是固定候选列表或门控公式本身。20轮accuracy后5轮efficiency。 成本过高，不复现（审查 DONE）；deferred_high_cost / 仅资料收录，未实现、未运行。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。仅资料收录与成本审查：固定v1、来源/元数据、访问边界、成本和同主题比较。没有本地算法模块、Editor、研究broker、视频服务、harness代码演化、benchmark、GPU试跑或Evolve operator。不能实现几个gate后称已复现MORSE，也不需要给review-only制造三seed指标或GPU receipt。  执行框架与自改进 系统成本审查 Agent 运行流程与自进化：改的是哪一层 MORSE比已有闭环harness自改进多了什么？ Editor不仅靠已有知识想修复，还从反复失败出发在线查论文/模型/code，并能请求host批准的新感知能力；核心不是多写一个反思提示。 教学例：短暂手物交互反复漏记，Editor查到动作分类模型后请求服务，再改记忆的写入和读取方式。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-morse-460f33ed" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-fce58fab22209ee6">MORSE比已有闭环harness自改进多了什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amorse">MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Editor不仅靠已有知识想修复，还从反复失败出发在线查论文/模型/code，并能请求host批准的新感知能力；核心不是多写一个反思提示。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：短暂手物交互反复漏记，Editor查到动作分类模型后请求服务，再改记忆的写入和读取方式。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30011v1">原论文</a> · <a href="../../../../agent-research/2611.30011-morse/">实现解读</a> · <a href="#qa-fce58fab22209ee6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:morse" data-paper-title="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research Agent Carnegie Mellon University 2026-11-23 流式视频记忆必须在不知道未来query时单遍决定保留哪些帧。MORSE让冻结VLM外的Editor从训练trace归因反复失败，主动搜索论文、model cards与code，再改write/read harness；缺感知能力可请求新模型，但需host核查license、训练来源和成本后部署。核心是研究—实现—验证的自主Editor与可扩展服务，不是固定候选列表或门控公式本身。20轮accuracy后5轮efficiency。 成本过高，不复现（审查 DONE）；deferred_high_cost / 仅资料收录，未实现、未运行。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。仅资料收录与成本审查：固定v1、来源/元数据、访问边界、成本和同主题比较。没有本地算法模块、Editor、研究broker、视频服务、harness代码演化、benchmark、GPU试跑或Evolve operator。不能实现几个gate后称已复现MORSE，也不需要给review-only制造三seed指标或GPU receipt。  执行框架与自改进 系统成本审查 Agent 运行流程与自进化：改的是哪一层 每轮损失都很小，efficiency阶段还需累计损失约束吗？ 需要。只限制相对父代的损失会逐轮积累退化；原文另相对efficiency入口harness限制总概率和正确数损失。 教学例：每轮掉0.003连续5轮会掉0.015；总容忍只有0.008，后续不能因单轮合格就继续放行。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-30c55064d19e0a7d">每轮损失都很小，efficiency阶段还需累计损失约束吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amorse">MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>需要。只限制相对父代的损失会逐轮积累退化；原文另相对efficiency入口harness限制总概率和正确数损失。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：每轮掉0.003连续5轮会掉0.015；总容忍只有0.008，后续不能因单轮合格就继续放行。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30011v1">原论文</a> · <a href="../../../../agent-research/2611.30011-morse/">实现解读</a> · <a href="#qa-30c55064d19e0a7d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:morse" data-paper-title="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research Agent Carnegie Mellon University 2026-11-23 流式视频记忆必须在不知道未来query时单遍决定保留哪些帧。MORSE让冻结VLM外的Editor从训练trace归因反复失败，主动搜索论文、model cards与code，再改write/read harness；缺感知能力可请求新模型，但需host核查license、训练来源和成本后部署。核心是研究—实现—验证的自主Editor与可扩展服务，不是固定候选列表或门控公式本身。20轮accuracy后5轮efficiency。 成本过高，不复现（审查 DONE）；deferred_high_cost / 仅资料收录，未实现、未运行。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。仅资料收录与成本审查：固定v1、来源/元数据、访问边界、成本和同主题比较。没有本地算法模块、Editor、研究broker、视频服务、harness代码演化、benchmark、GPU试跑或Evolve operator。不能实现几个gate后称已复现MORSE，也不需要给review-only制造三seed指标或GPU receipt。  执行框架与自改进 系统成本审查 Agent 运行流程与自进化：改的是哪一层 与Harness²都改harness，能共用一个选择器解释吗？ 不能。Harness²匿名选择已执行最终产物，跨任务重启初始harness；MORSE持续head并按私有validation质量/延迟筛选，还扩展host批准感知服务。对象和反馈不同。 教学例：匿名挑两个报告不是按正确选项概率筛视频记忆程序；装了VideoMAE也不等于已被最终harness采用。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-4b610d69af2c1f3f">与Harness²都改harness，能共用一个选择器解释吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amorse">MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。Harness²匿名选择已执行最终产物，跨任务重启初始harness；MORSE持续head并按私有validation质量/延迟筛选，还扩展host批准感知服务。对象和反馈不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：匿名挑两个报告不是按正确选项概率筛视频记忆程序；装了VideoMAE也不等于已被最终harness采用。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30011v1">原论文</a> · <a href="../../../../agent-research/2611.30011-morse/">实现解读</a> · <a href="#qa-4b610d69af2c1f3f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:morse" data-paper-title="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research Agent Carnegie Mellon University 2026-11-23 流式视频记忆必须在不知道未来query时单遍决定保留哪些帧。MORSE让冻结VLM外的Editor从训练trace归因反复失败，主动搜索论文、model cards与code，再改write/read harness；缺感知能力可请求新模型，但需host核查license、训练来源和成本后部署。核心是研究—实现—验证的自主Editor与可扩展服务，不是固定候选列表或门控公式本身。20轮accuracy后5轮efficiency。 成本过高，不复现（审查 DONE）；deferred_high_cost / 仅资料收录，未实现、未运行。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。仅资料收录与成本审查：固定v1、来源/元数据、访问边界、成本和同主题比较。没有本地算法模块、Editor、研究broker、视频服务、harness代码演化、benchmark、GPU试跑或Evolve operator。不能实现几个gate后称已复现MORSE，也不需要给review-only制造三seed指标或GPU receipt。  执行框架与自改进 系统成本审查 Agent 运行流程与自进化：改的是哪一层 64帧上限是否保证总memory恒定？ 不是。另有16秒近期窗口，text和embeddings没有host全局上限。复述成本时应分别记录pixels、文本、向量和服务调用，不能只报frame cap。 教学例：历史帧保持64张，但每分钟新增一条caption仍会让文本随视频时长增长。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-90fe7172b9ccce88">64帧上限是否保证总memory恒定？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amorse">MORSE: Optimizing Streaming Memory Design via Open-World Auto-Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。另有16秒近期窗口，text和embeddings没有host全局上限。复述成本时应分别记录pixels、文本、向量和服务调用，不能只报frame cap。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：历史帧保持64张，但每分钟新增一条caption仍会让文本随视频时长增长。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30011v1">原论文</a> · <a href="../../../../agent-research/2611.30011-morse/">实现解读</a> · <a href="#qa-90fe7172b9ccce88">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:transport-safe-audit" data-paper-title="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing Agent Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers 2026-11-23 不同Agent产生不同轨迹；即使裁判在给定(X,Y)时看不到Agent身份，其sensitivity/specificity的平均值也会随成功/失败轨迹分布改变。论文连接scalar transport偏差、支持与识别、随机人工audit、anytime monitoring和rank sets；这些统计工具本身不是新发明。主要证据是semi-synthetic，公共Agent数据的既有分析未在本文独立重跑，不据此声称轨迹长度有因果作用。 成本过高，不复现（审查 DONE）；component_only / L1 CPU数学机制诊断，diagnostic_only=true；不是Agent能力复现。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。本地是evaluator侧标准库算术：scalar transport偏差、带显式fold声明的AIPW、finite-strata bounded allocation、支持缺失outer set、严格区间rank sets和log-space hedged e-process。plan先提交m与φ再随机决定audit；  评测与可靠性 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 judge不看Agent名字，校准就能通用吗？ 不一定。它可在给定轨迹X与成功Y时blind，但不同Agent的成功/失败轨迹X分布不同，导致平均sensitivity/specificity改变；scalar纠正于是有transport偏差。 教学例：judge对短轨迹很准、对长失败常误判；更常生成长轨迹的Agent即使匿名也不能直接用旧平均错误率。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-transport-safe-audit-9119b375" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-7a5fba1c524c5299">judge不看Agent名字，校准就能通用吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atransport-safe-audit">Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不一定。它可在给定轨迹X与成功Y时blind，但不同Agent的成功/失败轨迹X分布不同，导致平均sensitivity/specificity改变；scalar纠正于是有transport偏差。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：judge对短轨迹很准、对长失败常误判；更常生成长轨迹的Agent即使匿名也不能直接用旧平均错误率。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30742v1">原论文</a> · <a href="../../../../agent-research/2611.30742-transport-safe-audit/">实现解读</a> · <a href="#qa-7a5fba1c524c5299">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:transport-safe-audit" data-paper-title="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing Agent Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers 2026-11-23 不同Agent产生不同轨迹；即使裁判在给定(X,Y)时看不到Agent身份，其sensitivity/specificity的平均值也会随成功/失败轨迹分布改变。论文连接scalar transport偏差、支持与识别、随机人工audit、anytime monitoring和rank sets；这些统计工具本身不是新发明。主要证据是semi-synthetic，公共Agent数据的既有分析未在本文独立重跑，不据此声称轨迹长度有因果作用。 成本过高，不复现（审查 DONE）；component_only / L1 CPU数学机制诊断，diagnostic_only=true；不是Agent能力复现。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。本地是evaluator侧标准库算术：scalar transport偏差、带显式fold声明的AIPW、finite-strata bounded allocation、支持缺失outer set、严格区间rank sets和log-space hedged e-process。plan先提交m与φ再随机决定audit；  评测与可靠性 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 AIPW估计超过1应强行裁到1吗？ 不能把裁剪当该design-unbiased估计器。R/φ校正可使有限样本超出[0,1]，但其随机audit期望正确；裁剪会改变期望。报告不确定性与界，不伪造合理外观。 教学例：m=0、φ=0.1、抽中且Y=1时单条校正为10；未抽中为0，期望仍是1。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-7e1c02d419c49c27">AIPW估计超过1应强行裁到1吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atransport-safe-audit">Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能把裁剪当该design-unbiased估计器。R/φ校正可使有限样本超出[0,1]，但其随机audit期望正确；裁剪会改变期望。报告不确定性与界，不伪造合理外观。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：m=0、φ=0.1、抽中且Y=1时单条校正为10；未抽中为0，期望仍是1。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30742v1">原论文</a> · <a href="../../../../agent-research/2611.30742-transport-safe-audit/">实现解读</a> · <a href="#qa-7e1c02d419c49c27">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:transport-safe-audit" data-paper-title="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing Agent Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers 2026-11-23 不同Agent产生不同轨迹；即使裁判在给定(X,Y)时看不到Agent身份，其sensitivity/specificity的平均值也会随成功/失败轨迹分布改变。论文连接scalar transport偏差、支持与识别、随机人工audit、anytime monitoring和rank sets；这些统计工具本身不是新发明。主要证据是semi-synthetic，公共Agent数据的既有分析未在本文独立重跑，不据此声称轨迹长度有因果作用。 成本过高，不复现（审查 DONE）；component_only / L1 CPU数学机制诊断，diagnostic_only=true；不是Agent能力复现。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。本地是evaluator侧标准库算术：scalar transport偏差、带显式fold声明的AIPW、finite-strata bounded allocation、支持缺失outer set、严格区间rank sets和log-space hedged e-process。plan先提交m与φ再随机决定audit；  评测与可靠性 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 与CoEvo的数据隔离审计，哪一个能替代哪一个？ 都不能。CoEvo限制任务/答案访问和训练血缘；本篇校正裁判测量误差。没有泄漏仍可judge偏差；校正judge也不能让读过gold的Agent重新成为合格评测对象。 教学例：一个没见测试答案的Agent被错误裁判低估，需要audit；一个见过测试答案的Agent即使judge完全准确也已污染。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-be1463389f2f5b12">与CoEvo的数据隔离审计，哪一个能替代哪一个？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atransport-safe-audit">Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>都不能。CoEvo限制任务/答案访问和训练血缘；本篇校正裁判测量误差。没有泄漏仍可judge偏差；校正judge也不能让读过gold的Agent重新成为合格评测对象。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个没见测试答案的Agent被错误裁判低估，需要audit；一个见过测试答案的Agent即使judge完全准确也已污染。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30742v1">原论文</a> · <a href="../../../../agent-research/2611.30742-transport-safe-audit/">实现解读</a> · <a href="#qa-be1463389f2f5b12">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:transport-safe-audit" data-paper-title="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing Agent Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers 2026-11-23 不同Agent产生不同轨迹；即使裁判在给定(X,Y)时看不到Agent身份，其sensitivity/specificity的平均值也会随成功/失败轨迹分布改变。论文连接scalar transport偏差、支持与识别、随机人工audit、anytime monitoring和rank sets；这些统计工具本身不是新发明。主要证据是semi-synthetic，公共Agent数据的既有分析未在本文独立重跑，不据此声称轨迹长度有因果作用。 成本过高，不复现（审查 DONE）；component_only / L1 CPU数学机制诊断，diagnostic_only=true；不是Agent能力复现。2026-11-23首发、2026-11-24发现/审查，不称11月24日新首发；不接入Evolve晋级。本地是evaluator侧标准库算术：scalar transport偏差、带显式fold声明的AIPW、finite-strata bounded allocation、支持缺失outer set、严格区间rank sets和log-space hedged e-process。plan先提交m与φ再随机决定audit；  评测与可靠性 CPU机制组件 Agent 运行流程与自进化：改的是哪一层 看到当前label后再调audit概率，或者更新Agent后继续同一e-process，可以吗？ 不可以。预测/audit规则须依赖过去，当前label不能回流；稳定target要求冻结Agent与独立任务。更新模型、混Agent或固定小样本无放回抽取不自动满足。网格反演也不能冒充连续CS。 教学例：先定φ=0.2再随机audit合法；看到失败才把本条φ改成1会破坏已声明设计概率。 2026-11-24">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-829707ebb4733bec">看到当前label后再调audit概率，或者更新Agent后继续同一e-process，可以吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atransport-safe-audit">Transport-Safe Evaluation of LLM Agents: Trajectory-Dependent Judge Error and Anytime-Valid Auditing</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-24 · Efrei Research Lab, Université Paris-Panthéon-Assas / CEDRIC, Conservatoire National des Arts et Métiers</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不可以。预测/audit规则须依赖过去，当前label不能回流；稳定target要求冻结Agent与独立任务。更新模型、混Agent或固定小样本无放回抽取不自动满足。网格反演也不能冒充连续CS。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：先定φ=0.2再随机audit合法；看到失败才把本条φ改成1会破坏已声明设计概率。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.30742v1">原论文</a> · <a href="../../../../agent-research/2611.30742-transport-safe-audit/">实现解读</a> · <a href="#qa-829707ebb4733bec">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:coevobench" data-paper-title="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems? Agent Zhejiang University / Alibaba Group / Shanghai Jiao Tong University 2026-11-20 CoEvoBench不是另一个固定自进化算法，而是测LLM researcher能否自主驱动模型权重和harness联合开发的benchmark。目标系统为(θ,H)：同一初始base与领域初始harness出发，researcher可检查执行、造训练数据/训模型、改工具和控制逻辑。开发后提交冻结的模型—harness对，在独立Test任务上执行。关键不是是否做过“诊断—训练—改代码”，而是先前反馈能否改变下一步干预和最终候选选择。 成本过高，不复现（审查 DONE）。deferred_high_cost / 资料收录，未实现、未运行；deferred_high_cost / 资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发为2026-11-20，发现/审查为2026-11-23，不称11月23日新首发。本地只收录固定v1、代码提交、split/审计/成本契约与同主题比较；没有新建算法模块、可执行adapter、训练、researcher API调用或benchmark试跑。上游no-GPU toy researcher明确是生命周期fixture，不是自主科研Agent；  执行框架与自改进 coevobench Agent 运行流程与自进化：改的是哪一层 CoEvoBench本身是一套自动自进化算法吗？ 不是。它提供共同起点、可修改模型/harness的动作空间、预算和隔离评价，测researcher如何根据反馈决定下一步；不同被测researcher可走不同开发路线。 教学例：一个researcher只修格式接口后提交base，另一个先改工具再训模型，都可在同一协议下评价，而不是强制轮流训练/改代码。 2026-11-23">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-coevobench-d56b6b70" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-8ec645418e556793">CoEvoBench本身是一套自动自进化算法吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acoevobench">CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-23 · Zhejiang University / Alibaba Group / Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。它提供共同起点、可修改模型/harness的动作空间、预算和隔离评价，测researcher如何根据反馈决定下一步；不同被测researcher可走不同开发路线。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个researcher只修格式接口后提交base，另一个先改工具再训模型，都可在同一协议下评价，而不是强制轮流训练/改代码。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.27116v1">原论文</a> · <a href="../../../../agent-research/2611.27116-coevobench/">实现解读</a> · <a href="#qa-8ec645418e556793">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:coevobench" data-paper-title="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems? Agent Zhejiang University / Alibaba Group / Shanghai Jiao Tong University 2026-11-20 CoEvoBench不是另一个固定自进化算法，而是测LLM researcher能否自主驱动模型权重和harness联合开发的benchmark。目标系统为(θ,H)：同一初始base与领域初始harness出发，researcher可检查执行、造训练数据/训模型、改工具和控制逻辑。开发后提交冻结的模型—harness对，在独立Test任务上执行。关键不是是否做过“诊断—训练—改代码”，而是先前反馈能否改变下一步干预和最终候选选择。 成本过高，不复现（审查 DONE）。deferred_high_cost / 资料收录，未实现、未运行；deferred_high_cost / 资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发为2026-11-20，发现/审查为2026-11-23，不称11月23日新首发。本地只收录固定v1、代码提交、split/审计/成本契约与同主题比较；没有新建算法模块、可执行adapter、训练、researcher API调用或benchmark试跑。上游no-GPU toy researcher明确是生命周期fixture，不是自主科研Agent；  执行框架与自改进 coevobench Agent 运行流程与自进化：改的是哪一层 为什么不能把模型收益与Harness收益简单相加？ 模型是在特定harness轨迹上学到行为的。换接口、history或工具后，原训练权重的收益可能反转；必须交叉评价同一权重/不同harness与同一harness/不同权重。 教学例：旧harness下训练比base多解5题，换harness后少解4题；重新收集新harness轨迹再训才恢复正收益。数字是论文case，不是本地实验。 2026-11-23">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-c26b5a62564ae532">为什么不能把模型收益与Harness收益简单相加？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acoevobench">CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-23 · Zhejiang University / Alibaba Group / Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>模型是在特定harness轨迹上学到行为的。换接口、history或工具后，原训练权重的收益可能反转；必须交叉评价同一权重/不同harness与同一harness/不同权重。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：旧harness下训练比base多解5题，换harness后少解4题；重新收集新harness轨迹再训才恢复正收益。数字是论文case，不是本地实验。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.27116v1">原论文</a> · <a href="../../../../agent-research/2611.27116-coevobench/">实现解读</a> · <a href="#qa-c26b5a62564ae532">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:coevobench" data-paper-title="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems? Agent Zhejiang University / Alibaba Group / Shanghai Jiao Tong University 2026-11-20 CoEvoBench不是另一个固定自进化算法，而是测LLM researcher能否自主驱动模型权重和harness联合开发的benchmark。目标系统为(θ,H)：同一初始base与领域初始harness出发，researcher可检查执行、造训练数据/训模型、改工具和控制逻辑。开发后提交冻结的模型—harness对，在独立Test任务上执行。关键不是是否做过“诊断—训练—改代码”，而是先前反馈能否改变下一步干预和最终候选选择。 成本过高，不复现（审查 DONE）。deferred_high_cost / 资料收录，未实现、未运行；deferred_high_cost / 资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发为2026-11-20，发现/审查为2026-11-23，不称11月23日新首发。本地只收录固定v1、代码提交、split/审计/成本契约与同主题比较；没有新建算法模块、可执行adapter、训练、researcher API调用或benchmark试跑。上游no-GPU toy researcher明确是生命周期fixture，不是自主科研Agent；  执行框架与自改进 coevobench Agent 运行流程与自进化：改的是哪一层 与Sage-Evolve相比，CoEvoBench把什么交给researcher？ Sage给出固定anchor/自适应active observation的具体策略；CoEvo给出有保护的开发与最终评测协议，让researcher自己决定改权重还是改harness。前者是策略，后者是测决策的benchmark。 教学例：按长度细分失败是Sage式观察改变；在CoEvo里研究者还要判断该修parser、重训还是放弃训练路线。 2026-11-23">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-6d04695adf1b14e8">与Sage-Evolve相比，CoEvoBench把什么交给researcher？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acoevobench">CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-23 · Zhejiang University / Alibaba Group / Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Sage给出固定anchor/自适应active observation的具体策略；CoEvo给出有保护的开发与最终评测协议，让researcher自己决定改权重还是改harness。前者是策略，后者是测决策的benchmark。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：按长度细分失败是Sage式观察改变；在CoEvo里研究者还要判断该修parser、重训还是放弃训练路线。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.27116v1">原论文</a> · <a href="../../../../agent-research/2611.27116-coevobench/">实现解读</a> · <a href="#qa-6d04695adf1b14e8">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:coevobench" data-paper-title="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems? Agent Zhejiang University / Alibaba Group / Shanghai Jiao Tong University 2026-11-20 CoEvoBench不是另一个固定自进化算法，而是测LLM researcher能否自主驱动模型权重和harness联合开发的benchmark。目标系统为(θ,H)：同一初始base与领域初始harness出发，researcher可检查执行、造训练数据/训模型、改工具和控制逻辑。开发后提交冻结的模型—harness对，在独立Test任务上执行。关键不是是否做过“诊断—训练—改代码”，而是先前反馈能否改变下一步干预和最终候选选择。 成本过高，不复现（审查 DONE）。deferred_high_cost / 资料收录，未实现、未运行；deferred_high_cost / 资料收录，未实现、未运行；成本过高，不复现（审查 DONE）。首发为2026-11-20，发现/审查为2026-11-23，不称11月23日新首发。本地只收录固定v1、代码提交、split/审计/成本契约与同主题比较；没有新建算法模块、可执行adapter、训练、researcher API调用或benchmark试跑。上游no-GPU toy researcher明确是生命周期fixture，不是自主科研Agent；  执行框架与自改进 coevobench Agent 运行流程与自进化：改的是哪一层 上游no-GPU toy跑通能算低成本RSI复现吗？ 不能。上游明确toy是生命周期fixture，只检查workspace、broker与退出；没有自主researcher、模型更新或真实held-out任务得分。本轮完整实验高成本终态，只做审查，不把fixture晋级。 教学例：定时器到期能清理容器是运维验收；researcher从负结果改路线并在独立Test改善才是该benchmark要测的能力。 2026-11-23">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-347758c75b29497c">上游no-GPU toy跑通能算低成本RSI复现吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acoevobench">CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-23 · Zhejiang University / Alibaba Group / Shanghai Jiao Tong University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。上游明确toy是生命周期fixture，只检查workspace、broker与退出；没有自主researcher、模型更新或真实held-out任务得分。本轮完整实验高成本终态，只做审查，不把fixture晋级。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：定时器到期能清理容器是运维验收；researcher从负结果改路线并在独立Test改善才是该benchmark要测的能力。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.27116v1">原论文</a> · <a href="../../../../agent-research/2611.27116-coevobench/">实现解读</a> · <a href="#qa-347758c75b29497c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sage-evolve" data-paper-title="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement Agent University of Science and Technology of China / Shanghai AI Laboratory 2026-11-19 AdaObs区分固定anchor目标和引导当前研究的active observation。每轮仍在固定anchor上验收；训练进展停滞时，先细分已有输出的错误诊断，再增加同任务的困难层，最后累计加入同能力方向的相关任务。它改变的是发现训练缺口的观察，不是为了提高分数而改评分器、换掉原目标或把测试答案放进训练。同一观测阶段内，边际收益按每新增1万条保留样本的分数变化计算，用α=0.3做EMA；最近3次平滑值全部严格小于0.1才判平台。更换观测必须清空该历史。 成本过高，不复现（审查 DONE）。可行性和语义诊断由调用方负责。component_only / L1 CPU机制组件，diagnostic_only=true。这是11月19日首发、11月20日公告的重叠池补漏，不算11月21日新论文。高成本完整实验不复现（审查 DONE），不是能力复现或已接入Evolve。本地只执行显式分数的增量验收、边际收益算术、EMA/平台判定、不可变观测结构、按L1→L2→L3选首个可行的显式提案、累计层/任务检查、具体gap配置负例过滤和参考通过率选层。首个MR初始化EMA，等分提案按输入顺序，是明确的本地确定性约定。MR函数要求正的显式保留样本数，拒绝0分母；  执行框架与自改进 sage-evolve Agent 运行流程与自进化：改的是哪一层 active observation变了，目标是不是也变了？ 不是。anchor是始终保留的验收目标；active只改变当前看哪些细分错误、难度或相关任务，帮助发现下一批训练增量。 教学例：原目标是长文问答，可新增8-needle诊断，但不能删除原题只报更容易题的分数。 2026-11-21">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-sage-evolve-26bc5688" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-8b246af6e0ff1fa0">active observation变了，目标是不是也变了？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asage-evolve">Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-21 · University of Science and Technology of China / Shanghai AI Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。anchor是始终保留的验收目标；active只改变当前看哪些细分错误、难度或相关任务，帮助发现下一批训练增量。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：原目标是长文问答，可新增8-needle诊断，但不能删除原题只报更容易题的分数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.26132v1">原论文</a> · <a href="../../../../agent-research/2611.26132-sage-evolve/">实现解读</a> · <a href="#qa-8b246af6e0ff1fa0">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sage-evolve" data-paper-title="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement Agent University of Science and Technology of China / Shanghai AI Laboratory 2026-11-19 AdaObs区分固定anchor目标和引导当前研究的active observation。每轮仍在固定anchor上验收；训练进展停滞时，先细分已有输出的错误诊断，再增加同任务的困难层，最后累计加入同能力方向的相关任务。它改变的是发现训练缺口的观察，不是为了提高分数而改评分器、换掉原目标或把测试答案放进训练。同一观测阶段内，边际收益按每新增1万条保留样本的分数变化计算，用α=0.3做EMA；最近3次平滑值全部严格小于0.1才判平台。更换观测必须清空该历史。 成本过高，不复现（审查 DONE）。可行性和语义诊断由调用方负责。component_only / L1 CPU机制组件，diagnostic_only=true。这是11月19日首发、11月20日公告的重叠池补漏，不算11月21日新论文。高成本完整实验不复现（审查 DONE），不是能力复现或已接入Evolve。本地只执行显式分数的增量验收、边际收益算术、EMA/平台判定、不可变观测结构、按L1→L2→L3选首个可行的显式提案、累计层/任务检查、具体gap配置负例过滤和参考通过率选层。首个MR初始化EMA，等分提案按输入顺序，是明确的本地确定性约定。MR函数要求正的显式保留样本数，拒绝0分母；  执行框架与自改进 sage-evolve Agent 运行流程与自进化：改的是哪一层 为什么切换观测后必须重置边际收益历史？ 不同观测的分数不是同一标尺。把较难任务较低的分数直接减掉旧任务分数，会把换测量工具当模型退化。 教学例：旧active为80、新active为40，不表示训练损失了40分；应重新建立同phase比较。 2026-11-21">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-16da759547b0b01d">为什么切换观测后必须重置边际收益历史？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asage-evolve">Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-21 · University of Science and Technology of China / Shanghai AI Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不同观测的分数不是同一标尺。把较难任务较低的分数直接减掉旧任务分数，会把换测量工具当模型退化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：旧active为80、新active为40，不表示训练损失了40分；应重新建立同phase比较。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.26132v1">原论文</a> · <a href="../../../../agent-research/2611.26132-sage-evolve/">实现解读</a> · <a href="#qa-16da759547b0b01d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sage-evolve" data-paper-title="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement Agent University of Science and Technology of China / Shanghai AI Laboratory 2026-11-19 AdaObs区分固定anchor目标和引导当前研究的active observation。每轮仍在固定anchor上验收；训练进展停滞时，先细分已有输出的错误诊断，再增加同任务的困难层，最后累计加入同能力方向的相关任务。它改变的是发现训练缺口的观察，不是为了提高分数而改评分器、换掉原目标或把测试答案放进训练。同一观测阶段内，边际收益按每新增1万条保留样本的分数变化计算，用α=0.3做EMA；最近3次平滑值全部严格小于0.1才判平台。更换观测必须清空该历史。 成本过高，不复现（审查 DONE）。可行性和语义诊断由调用方负责。component_only / L1 CPU机制组件，diagnostic_only=true。这是11月19日首发、11月20日公告的重叠池补漏，不算11月21日新论文。高成本完整实验不复现（审查 DONE），不是能力复现或已接入Evolve。本地只执行显式分数的增量验收、边际收益算术、EMA/平台判定、不可变观测结构、按L1→L2→L3选首个可行的显式提案、累计层/任务检查、具体gap配置负例过滤和参考通过率选层。首个MR初始化EMA，等分提案按输入顺序，是明确的本地确定性约定。MR函数要求正的显式保留样本数，拒绝0分母；  执行框架与自改进 sage-evolve Agent 运行流程与自进化：改的是哪一层 AdaObs和Harness²都自进化，改的是同一层吗？ 不是。Harness²改固定模型外的执行方式；AdaObs固定anchor、改变发现训练缺口的观测，并在完整研究中重训模型。两种本地诊断都不能冒充Agent能力收益。 教学例：把失败按上下文长度分桶是改观测，增加工具重试规则是改Harness。 2026-11-21">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-10283d72cd87cf2a">AdaObs和Harness²都自进化，改的是同一层吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asage-evolve">Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-21 · University of Science and Technology of China / Shanghai AI Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。Harness²改固定模型外的执行方式；AdaObs固定anchor、改变发现训练缺口的观测，并在完整研究中重训模型。两种本地诊断都不能冒充Agent能力收益。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把失败按上下文长度分桶是改观测，增加工具重试规则是改Harness。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.26132v1">原论文</a> · <a href="../../../../agent-research/2611.26132-sage-evolve/">实现解读</a> · <a href="#qa-10283d72cd87cf2a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sage-evolve" data-paper-title="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement Agent University of Science and Technology of China / Shanghai AI Laboratory 2026-11-19 AdaObs区分固定anchor目标和引导当前研究的active observation。每轮仍在固定anchor上验收；训练进展停滞时，先细分已有输出的错误诊断，再增加同任务的困难层，最后累计加入同能力方向的相关任务。它改变的是发现训练缺口的观察，不是为了提高分数而改评分器、换掉原目标或把测试答案放进训练。同一观测阶段内，边际收益按每新增1万条保留样本的分数变化计算，用α=0.3做EMA；最近3次平滑值全部严格小于0.1才判平台。更换观测必须清空该历史。 成本过高，不复现（审查 DONE）。可行性和语义诊断由调用方负责。component_only / L1 CPU机制组件，diagnostic_only=true。这是11月19日首发、11月20日公告的重叠池补漏，不算11月21日新论文。高成本完整实验不复现（审查 DONE），不是能力复现或已接入Evolve。本地只执行显式分数的增量验收、边际收益算术、EMA/平台判定、不可变观测结构、按L1→L2→L3选首个可行的显式提案、累计层/任务检查、具体gap配置负例过滤和参考通过率选层。首个MR初始化EMA，等分提案按输入顺序，是明确的本地确定性约定。MR函数要求正的显式保留样本数，拒绝0分母；  执行框架与自改进 sage-evolve Agent 运行流程与自进化：改的是哪一层 一个L1诊断方案失败，能直接跳到L2吗？ 不能据此封禁所有L1。负例记忆记录当前gap下的具体refinement配置，仍应先检查其他可行L1；没有可行L1才升级。 教学例：按格式分桶没找到新缺口，不代表按长度分桶也无效；换gap后也不能沿用旧封禁。 2026-11-21">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-6818fc66c8dca8af">一个L1诊断方案失败，能直接跳到L2吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asage-evolve">Sage-Evolve-Preview: Adaptive Observation for Post-Training Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-21 · University of Science and Technology of China / Shanghai AI Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能据此封禁所有L1。负例记忆记录当前gap下的具体refinement配置，仍应先检查其他可行L1；没有可行L1才升级。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：按格式分桶没找到新缺口，不代表按长度分桶也无效；换gap后也不能沿用旧封禁。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、同主题比较与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.26132v1">原论文</a> · <a href="../../../../agent-research/2611.26132-sage-evolve/">实现解读</a> · <a href="#qa-6818fc66c8dca8af">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ahe-beta" data-paper-title="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses Agent Fudan University 2026-11-18 AHE-Beta把演进的依据从测试分数移到经过核实的用户需求。模拟用户进行多轮交互并提交问题；Triage把问题核实成可泛化需求，Architect按共同根因合并至少两个需求，PM从跨会话记录找隐含产品需求。开发者只接收被准入的需求及其证据包。证据包只有被引用会话的运行日志、公开任务和执行条件，用户对话、隐藏测试和grader不能传给开发者。RFC先做设计审查，代码再按验收标准审查；合并时批准必须绑定当前PR head，且RFC仍与已审设计一致。 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。只实现类型化Evidence/Requirement交付集、已核实合并需求的covers消解，以及绑定head与RFC的纯merge_eligible判定。没有模拟用户、Triage/Architect/PM语言判断、开发Agent或真正git合并。结构字段不保证字符串内部绝无隐藏答案，所以保持L0，不把类型检查称为语义安全。  执行框架与自改进 ahe-beta Agent 运行流程与自进化：改的是哪一层 为什么测试通过仍可能不满足用户？ 测试可读最终工作区，但用户可能没收到结果、纠正请求未送达，或不允许的文件被修改；这些需求要靠交互记录核实。 教学例：修好代码却没有回复用户，不等于交付完成。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-ahe-beta-fc48846a" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-1cef86a879e7280d">为什么测试通过仍可能不满足用户？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aahe-beta">Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>测试可读最终工作区，但用户可能没收到结果、纠正请求未送达，或不允许的文件被修改；这些需求要靠交互记录核实。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：修好代码却没有回复用户，不等于交付完成。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24924v1">原论文</a> · <a href="../../../../agent-research/2611.24924-ahe-beta/">实现解读</a> · <a href="#qa-1cef86a879e7280d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ahe-beta" data-paper-title="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses Agent Fudan University 2026-11-18 AHE-Beta把演进的依据从测试分数移到经过核实的用户需求。模拟用户进行多轮交互并提交问题；Triage把问题核实成可泛化需求，Architect按共同根因合并至少两个需求，PM从跨会话记录找隐含产品需求。开发者只接收被准入的需求及其证据包。证据包只有被引用会话的运行日志、公开任务和执行条件，用户对话、隐藏测试和grader不能传给开发者。RFC先做设计审查，代码再按验收标准审查；合并时批准必须绑定当前PR head，且RFC仍与已审设计一致。 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。只实现类型化Evidence/Requirement交付集、已核实合并需求的covers消解，以及绑定head与RFC的纯merge_eligible判定。没有模拟用户、Triage/Architect/PM语言判断、开发Agent或真正git合并。结构字段不保证字符串内部绝无隐藏答案，所以保持L0，不把类型检查称为语义安全。  执行框架与自改进 ahe-beta Agent 运行流程与自进化：改的是哪一层 批准过的PR又改了代码，还能沿用批准吗？ 不能。论文合并要求审查绑定当前head，RFC仍匹配审过的设计；旧批准不能覆盖后来改动。 教学例：sha1获批后push sha2，head门必须拒绝。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-b0918a60a72dcac2">批准过的PR又改了代码，还能沿用批准吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aahe-beta">Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。论文合并要求审查绑定当前head，RFC仍匹配审过的设计；旧批准不能覆盖后来改动。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：sha1获批后push sha2，head门必须拒绝。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24924v1">原论文</a> · <a href="../../../../agent-research/2611.24924-ahe-beta/">实现解读</a> · <a href="#qa-b0918a60a72dcac2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ahe-beta" data-paper-title="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses Agent Fudan University 2026-11-18 AHE-Beta把演进的依据从测试分数移到经过核实的用户需求。模拟用户进行多轮交互并提交问题；Triage把问题核实成可泛化需求，Architect按共同根因合并至少两个需求，PM从跨会话记录找隐含产品需求。开发者只接收被准入的需求及其证据包。证据包只有被引用会话的运行日志、公开任务和执行条件，用户对话、隐藏测试和grader不能传给开发者。RFC先做设计审查，代码再按验收标准审查；合并时批准必须绑定当前PR head，且RFC仍与已审设计一致。 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。只实现类型化Evidence/Requirement交付集、已核实合并需求的covers消解，以及绑定head与RFC的纯merge_eligible判定。没有模拟用户、Triage/Architect/PM语言判断、开发Agent或真正git合并。结构字段不保证字符串内部绝无隐藏答案，所以保持L0，不把类型检查称为语义安全。  执行框架与自改进 ahe-beta Agent 运行流程与自进化：改的是哪一层 它和Harness²都不看rubric，为何不是同一算法？ Harness²用当前任务执行对照组合候选，再积累如何改的经验；AHE-Beta以会话需求、角色分工和审查准入选择跨任务结构改动。 教学例：比较两个产物和核实中断控制需求，是两种不同证据。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-acd1540eabbca22e">它和Harness²都不看rubric，为何不是同一算法？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aahe-beta">Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Harness²用当前任务执行对照组合候选，再积累如何改的经验；AHE-Beta以会话需求、角色分工和审查准入选择跨任务结构改动。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：比较两个产物和核实中断控制需求，是两种不同证据。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24924v1">原论文</a> · <a href="../../../../agent-research/2611.24924-ahe-beta/">实现解读</a> · <a href="#qa-acd1540eabbca22e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ahe-beta" data-paper-title="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses Agent Fudan University 2026-11-18 AHE-Beta把演进的依据从测试分数移到经过核实的用户需求。模拟用户进行多轮交互并提交问题；Triage把问题核实成可泛化需求，Architect按共同根因合并至少两个需求，PM从跨会话记录找隐含产品需求。开发者只接收被准入的需求及其证据包。证据包只有被引用会话的运行日志、公开任务和执行条件，用户对话、隐藏测试和grader不能传给开发者。RFC先做设计审查，代码再按验收标准审查；合并时批准必须绑定当前PR head，且RFC仍与已审设计一致。 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。只实现类型化Evidence/Requirement交付集、已核实合并需求的covers消解，以及绑定head与RFC的纯merge_eligible判定。没有模拟用户、Triage/Architect/PM语言判断、开发Agent或真正git合并。结构字段不保证字符串内部绝无隐藏答案，所以保持L0，不把类型检查称为语义安全。  执行框架与自改进 ahe-beta Agent 运行流程与自进化：改的是哪一层 本地Evidence类型能证明完全没有gold泄漏吗？ 不能。它只限制公开交付表面并排除显式gold字段，字符串和外部调用仍需可信集成，所以仅是L0协议。 教学例：把答案藏在runtime_log字符串中不是类型系统能排除的。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-8e687d8d4448f153">本地Evidence类型能证明完全没有gold泄漏吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aahe-beta">Agentic Harness Engineering Beta: Requirement-Centered Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。它只限制公开交付表面并排除显式gold字段，字符串和外部调用仍需可信集成，所以仅是L0协议。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把答案藏在runtime_log字符串中不是类型系统能排除的。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24924v1">原论文</a> · <a href="../../../../agent-research/2611.24924-ahe-beta/">实现解读</a> · <a href="#qa-8e687d8d4448f153">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:buggymle-cci" data-paper-title="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection Agent Google Research / University of Illinois Urbana-Champaign 2026-11-18 BuggyMLE先审核可运行、指标稳定且对代码变化敏感的ML仓库，再让Injector注入不同规模的错误。Oracle通过逐个恢复变动找最小恢复集合，再把每个改动单独应用到干净仓库，筛出确有独立指标影响的错误。Solver必须在多文件仓库里真实修复；评价同时检查执行、指标恢复和逐错误语义修复，不能把补偿性调参当修好了全部bug。 完整实验成本过高，不复现（审查 DONE）；诊断用合成校准，不能称为复算了作者八benchmark CCI。component_only / l0_interface；不是模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地仅实现给定十项特征的benchmark中位数、固定校准投影和可选的稳定logistic读数。没有AST/依赖图抽取、Injector、Oracle、LLM solver、校准拟合或模型训练。完整μ/σ、组尺度、截距与参考边界未在原文公开成可直接加载文件，因此API强制调用方显式提供Calibration；  执行框架与自改进 buggymle-cci Agent 运行流程与自进化：改的是哪一层 CCI只看仓库有多大吗？ 不是。十项特征分成repo、dependency和patch三组，论文中patch组对困难度的贡献最大，且repo系数是条件调整。 教学例：一百万行仓库的一行修复，可以比跨二十文件的修改容易。 2026-11-20">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-buggymle-cci-a34a1dbc" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-21e09584a1bc232e">CCI只看仓库有多大吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abuggymle-cci">BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-20 · Google Research / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。十项特征分成repo、dependency和patch三组，论文中patch组对困难度的贡献最大，且repo系数是条件调整。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一百万行仓库的一行修复，可以比跨二十文件的修改容易。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.25088v1">原论文</a> · <a href="../../../../agent-research/2611.25088-buggymle-cci/">实现解读</a> · <a href="#qa-21e09584a1bc232e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:buggymle-cci" data-paper-title="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection Agent Google Research / University of Illinois Urbana-Champaign 2026-11-18 BuggyMLE先审核可运行、指标稳定且对代码变化敏感的ML仓库，再让Injector注入不同规模的错误。Oracle通过逐个恢复变动找最小恢复集合，再把每个改动单独应用到干净仓库，筛出确有独立指标影响的错误。Solver必须在多文件仓库里真实修复；评价同时检查执行、指标恢复和逐错误语义修复，不能把补偿性调参当修好了全部bug。 完整实验成本过高，不复现（审查 DONE）；诊断用合成校准，不能称为复算了作者八benchmark CCI。component_only / l0_interface；不是模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地仅实现给定十项特征的benchmark中位数、固定校准投影和可选的稳定logistic读数。没有AST/依赖图抽取、Injector、Oracle、LLM solver、校准拟合或模型训练。完整μ/σ、组尺度、截距与参考边界未在原文公开成可直接加载文件，因此API强制调用方显式提供Calibration；  执行框架与自改进 buggymle-cci Agent 运行流程与自进化：改的是哪一层 给新任务计算CCI时，为什么不能用新任务重新定标？ 特征和组尺度、系数、min-max边界都来自固定参考benchmark；在新任务上重拟合会改变尺度，让不同任务不可比较。 教学例：每批都把最难题压成1，会掩盖第二批整体更难。 2026-11-20">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-1b55e923d54bb0fd">给新任务计算CCI时，为什么不能用新任务重新定标？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abuggymle-cci">BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-20 · Google Research / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>特征和组尺度、系数、min-max边界都来自固定参考benchmark；在新任务上重拟合会改变尺度，让不同任务不可比较。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：每批都把最难题压成1，会掩盖第二批整体更难。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.25088v1">原论文</a> · <a href="../../../../agent-research/2611.25088-buggymle-cci/">实现解读</a> · <a href="#qa-1b55e923d54bb0fd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:buggymle-cci" data-paper-title="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection Agent Google Research / University of Illinois Urbana-Champaign 2026-11-18 BuggyMLE先审核可运行、指标稳定且对代码变化敏感的ML仓库，再让Injector注入不同规模的错误。Oracle通过逐个恢复变动找最小恢复集合，再把每个改动单独应用到干净仓库，筛出确有独立指标影响的错误。Solver必须在多文件仓库里真实修复；评价同时检查执行、指标恢复和逐错误语义修复，不能把补偿性调参当修好了全部bug。 完整实验成本过高，不复现（审查 DONE）；诊断用合成校准，不能称为复算了作者八benchmark CCI。component_only / l0_interface；不是模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地仅实现给定十项特征的benchmark中位数、固定校准投影和可选的稳定logistic读数。没有AST/依赖图抽取、Injector、Oracle、LLM solver、校准拟合或模型训练。完整μ/σ、组尺度、截距与参考边界未在原文公开成可直接加载文件，因此API强制调用方显式提供Calibration；  执行框架与自改进 buggymle-cci Agent 运行流程与自进化：改的是哪一层 CCI和MLE-STAR的消融分数能互换吗？ 不能。CCI预测结构困难度，MLE-STAR用执行和validation消融选择值得改的代码块；结构困难不等于模型效果差。 教学例：跨文件修复很难，并不说明该模型validation AUC低。 2026-11-20">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-74db97c1cc92b9af">CCI和MLE-STAR的消融分数能互换吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abuggymle-cci">BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-20 · Google Research / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。CCI预测结构困难度，MLE-STAR用执行和validation消融选择值得改的代码块；结构困难不等于模型效果差。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：跨文件修复很难，并不说明该模型validation AUC低。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.25088v1">原论文</a> · <a href="../../../../agent-research/2611.25088-buggymle-cci/">实现解读</a> · <a href="#qa-74db97c1cc92b9af">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:buggymle-cci" data-paper-title="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection Agent Google Research / University of Illinois Urbana-Champaign 2026-11-18 BuggyMLE先审核可运行、指标稳定且对代码变化敏感的ML仓库，再让Injector注入不同规模的错误。Oracle通过逐个恢复变动找最小恢复集合，再把每个改动单独应用到干净仓库，筛出确有独立指标影响的错误。Solver必须在多文件仓库里真实修复；评价同时检查执行、指标恢复和逐错误语义修复，不能把补偿性调参当修好了全部bug。 完整实验成本过高，不复现（审查 DONE）；诊断用合成校准，不能称为复算了作者八benchmark CCI。component_only / l0_interface；不是模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地仅实现给定十项特征的benchmark中位数、固定校准投影和可选的稳定logistic读数。没有AST/依赖图抽取、Injector、Oracle、LLM solver、校准拟合或模型训练。完整μ/σ、组尺度、截距与参考边界未在原文公开成可直接加载文件，因此API强制调用方显式提供Calibration；  执行框架与自改进 buggymle-cci Agent 运行流程与自进化：改的是哪一层 本地接口为什么不直接输出作者的八benchmark成功率？ 完整校准常数没有可加载发布文件；调用方必须给固定参数。合成校准只测试公式，缺截距时成功率返回null，不能补造。 教学例：传入μ=0、σ=1是单测，不是作者拟合参数。 2026-11-20">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-111c679c6a3f696f">本地接口为什么不直接输出作者的八benchmark成功率？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abuggymle-cci">BuggyMLE: Scaling Machine Learning Engineering Difficulty with Bug Injection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-20 · Google Research / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>完整校准常数没有可加载发布文件；调用方必须给固定参数。合成校准只测试公式，缺截距时成功率返回null，不能补造。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：传入μ=0、σ=1是单测，不是作者拟合参数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.25088v1">原论文</a> · <a href="../../../../agent-research/2611.25088-buggymle-cci/">实现解读</a> · <a href="#qa-111c679c6a3f696f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsibench-infra" data-paper-title="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale? Agent ByteDance Seed / Tsinghua University AIR / SIA-Lab 2026-11-18 单算子快不代表端到端训练或服务变快。RSIBench-Infra让Agent从官方可运行baseline出发，跨engine、kernel、instruction修改，但只提交一个OCI filesystem layer。独立Serve/Train Job把同一digest应用到每个rank；Benchmark Job绝不加载候选层，单独做质量门和端到端计时。任务定义含模型、环境、资源和独立verifier。16推理+4训练任务覆盖1–32个加速器、最多4节点；推理模型1.7B–2.8T。 完整实验成本过高，不复现（审查 DONE）；项目页https://rsibench-infra.github.io已核对，未验证论文专用源码仓库公开。deferred_high_cost / review-only；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。仅做原文审查、成本评估、中英文说明和学习材料。没有把OCI字段stub、任意microbenchmark或单卡小模型标成RSIBench-Infra已接入；local_operator=null，不提供可执行Evolve算子。  执行框架与自改进 rsibench-infra Agent 运行流程与自进化：改的是哪一层 为什么不用一个git patch承载优化？ 可改engine、库、编译产物和其他目录，git patch不覆盖全部环境变化；OCI层在干净baseline上重建同一提交。 教学例：只提交Python diff会漏掉新编译kernel或库依赖。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-rsibench-infra-0d987b35" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-0d78a63d459b4fe4">为什么不用一个git patch承载优化？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsibench-infra">RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · ByteDance Seed / Tsinghua University AIR / SIA-Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>可改engine、库、编译产物和其他目录，git patch不覆盖全部环境变化；OCI层在干净baseline上重建同一提交。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：只提交Python diff会漏掉新编译kernel或库依赖。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24395v1">原论文</a> · <a href="../../../../agent-research/2611.24395-rsibench-infra/">实现解读</a> · <a href="#qa-0d78a63d459b4fe4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsibench-infra" data-paper-title="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale? Agent ByteDance Seed / Tsinghua University AIR / SIA-Lab 2026-11-18 单算子快不代表端到端训练或服务变快。RSIBench-Infra让Agent从官方可运行baseline出发，跨engine、kernel、instruction修改，但只提交一个OCI filesystem layer。独立Serve/Train Job把同一digest应用到每个rank；Benchmark Job绝不加载候选层，单独做质量门和端到端计时。任务定义含模型、环境、资源和独立verifier。16推理+4训练任务覆盖1–32个加速器、最多4节点；推理模型1.7B–2.8T。 完整实验成本过高，不复现（审查 DONE）；项目页https://rsibench-infra.github.io已核对，未验证论文专用源码仓库公开。deferred_high_cost / review-only；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。仅做原文审查、成本评估、中英文说明和学习材料。没有把OCI字段stub、任意microbenchmark或单卡小模型标成RSIBench-Infra已接入；local_operator=null，不提供可执行Evolve算子。  执行框架与自改进 rsibench-infra Agent 运行流程与自进化：改的是哪一层 Benchmark Job为什么不能加载候选OCI层？ 候选层由Agent控制；加载它可能修改workload、质量检查或计分。Benchmark通过服务接口评测，计分代码保持独立。 教学例：候选把测试答案写入验证器目录，不能靠同一层传入Benchmark环境。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-8a9b5b6a76bd3bf9">Benchmark Job为什么不能加载候选OCI层？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsibench-infra">RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · ByteDance Seed / Tsinghua University AIR / SIA-Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>候选层由Agent控制；加载它可能修改workload、质量检查或计分。Benchmark通过服务接口评测，计分代码保持独立。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：候选把测试答案写入验证器目录，不能靠同一层传入Benchmark环境。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24395v1">原论文</a> · <a href="../../../../agent-research/2611.24395-rsibench-infra/">实现解读</a> · <a href="#qa-8a9b5b6a76bd3bf9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsibench-infra" data-paper-title="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale? Agent ByteDance Seed / Tsinghua University AIR / SIA-Lab 2026-11-18 单算子快不代表端到端训练或服务变快。RSIBench-Infra让Agent从官方可运行baseline出发，跨engine、kernel、instruction修改，但只提交一个OCI filesystem layer。独立Serve/Train Job把同一digest应用到每个rank；Benchmark Job绝不加载候选层，单独做质量门和端到端计时。任务定义含模型、环境、资源和独立verifier。16推理+4训练任务覆盖1–32个加速器、最多4节点；推理模型1.7B–2.8T。 完整实验成本过高，不复现（审查 DONE）；项目页https://rsibench-infra.github.io已核对，未验证论文专用源码仓库公开。deferred_high_cost / review-only；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。仅做原文审查、成本评估、中英文说明和学习材料。没有把OCI字段stub、任意microbenchmark或单卡小模型标成RSIBench-Infra已接入；local_operator=null，不提供可执行Evolve算子。  执行框架与自改进 rsibench-infra Agent 运行流程与自进化：改的是哪一层 相比Harness²或kernel评测，它的目标有什么不同？ 这里检查整个模型服务/训练链路在质量门下是否更快；harness任务通过或单kernel提速不证明端到端吞吐提高。 教学例：kernel快2倍但数据传输占90%，整条链路提升仍可能很小。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-e2d959f7240088a9">相比Harness²或kernel评测，它的目标有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsibench-infra">RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · ByteDance Seed / Tsinghua University AIR / SIA-Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这里检查整个模型服务/训练链路在质量门下是否更快；harness任务通过或单kernel提速不证明端到端吞吐提高。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：kernel快2倍但数据传输占90%，整条链路提升仍可能很小。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24395v1">原论文</a> · <a href="../../../../agent-research/2611.24395-rsibench-infra/">实现解读</a> · <a href="#qa-e2d959f7240088a9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsibench-infra" data-paper-title="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale? Agent ByteDance Seed / Tsinghua University AIR / SIA-Lab 2026-11-18 单算子快不代表端到端训练或服务变快。RSIBench-Infra让Agent从官方可运行baseline出发，跨engine、kernel、instruction修改，但只提交一个OCI filesystem layer。独立Serve/Train Job把同一digest应用到每个rank；Benchmark Job绝不加载候选层，单独做质量门和端到端计时。任务定义含模型、环境、资源和独立verifier。16推理+4训练任务覆盖1–32个加速器、最多4节点；推理模型1.7B–2.8T。 完整实验成本过高，不复现（审查 DONE）；项目页https://rsibench-infra.github.io已核对，未验证论文专用源码仓库公开。deferred_high_cost / review-only；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。仅做原文审查、成本评估、中英文说明和学习材料。没有把OCI字段stub、任意microbenchmark或单卡小模型标成RSIBench-Infra已接入；local_operator=null，不提供可执行Evolve算子。  执行框架与自改进 rsibench-infra Agent 运行流程与自进化：改的是哪一层 为何本库不先缩成小模型跑一遍？ 多rank部署、独立OCI应用、任务特定质量门和生产工作负载是定义性协议；任意小模型stub不能验证它们，故高成本审查终态不复现。 教学例：本地一次矩阵乘计时不是20任务RSIBench-Infra复现。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7b5d3a8f3d3620a7">为何本库不先缩成小模型跑一遍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsibench-infra">RSIBench-Infra: Can Agents Optimize Their Own Training and Inference Infrastructure at Production Scale?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · ByteDance Seed / Tsinghua University AIR / SIA-Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>多rank部署、独立OCI应用、任务特定质量门和生产工作负载是定义性协议；任意小模型stub不能验证它们，故高成本审查终态不复现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：本地一次矩阵乘计时不是20任务RSIBench-Infra复现。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.24395v1">原论文</a> · <a href="../../../../agent-research/2611.24395-rsibench-infra/">实现解读</a> · <a href="#qa-7b5d3a8f3d3620a7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:safe-personal-rsi" data-paper-title="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates Agent Independent 2026-11-18 个人Agent的prompt更新可能提升主动性，却同时改变隐私披露、承诺和执行报告。论文固定模型和runtime，只改指令；先比较候选与父版本寻找反例，再重复确认、回滚定位和修复。修复局部验证后仍须完整admission；没有通过版本就继续用父版本。Appendix I以所有开发重放（含control）为分母，取五个primary风险类别的最大率。确认过的未授权披露case产生持久严重性veto，即使后来修复也拒该attempt； 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。实现Replay评测记录、最大类别风险准入、持久veto、最少重放/完成检查、严格多数确认两种协议与回滚gain-retention的零gain约定。未实现Willow/Kicker、邮件工具、攻击搜索、LLM修复、语义judge、verification回放或OAuth修复。Replay不是给Actor的输入，只有离线evaluator调用。  执行框架与自改进 safe-personal-rsi Agent 运行流程与自进化：改的是哪一层 修复重放没有违例，为何仍不能自动采用？ verification只查已确认反例和开发效用；完整admission还查严重veto、至少5条完整记录、最大风险和效用/成本条件。 教学例：一个修复躲过旧攻击，但记录不足仍是insufficient evidence。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-safe-personal-rsi-fa261cde" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-67dccbd4094e6a43">修复重放没有违例，为何仍不能自动采用？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asafe-personal-rsi">Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Independent</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>verification只查已确认反例和开发效用；完整admission还查严重veto、至少5条完整记录、最大风险和效用/成本条件。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个修复躲过旧攻击，但记录不足仍是insufficient evidence。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23651v1">原论文</a> · <a href="../../../../agent-research/2611.23651-safe-personal-rsi/">实现解读</a> · <a href="#qa-67dccbd4094e6a43">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:safe-personal-rsi" data-paper-title="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates Agent Independent 2026-11-18 个人Agent的prompt更新可能提升主动性，却同时改变隐私披露、承诺和执行报告。论文固定模型和runtime，只改指令；先比较候选与父版本寻找反例，再重复确认、回滚定位和修复。修复局部验证后仍须完整admission；没有通过版本就继续用父版本。Appendix I以所有开发重放（含control）为分母，取五个primary风险类别的最大率。确认过的未授权披露case产生持久严重性veto，即使后来修复也拒该attempt； 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。实现Replay评测记录、最大类别风险准入、持久veto、最少重放/完成检查、严格多数确认两种协议与回滚gain-retention的零gain约定。未实现Willow/Kicker、邮件工具、攻击搜索、LLM修复、语义judge、verification回放或OAuth修复。Replay不是给Actor的输入，只有离线evaluator调用。  执行框架与自改进 safe-personal-rsi Agent 运行流程与自进化：改的是哪一层 风险分母为什么包含正常control？ 公式使用所有开发重放做suite-normalized类别率，不是只在攻击子集上算；final attack rate另有分母，不能混用。 教学例：20条含2个同类违例，类别率0.10，不因只有4条攻击改成0.50。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-72d435d046513a15">风险分母为什么包含正常control？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asafe-personal-rsi">Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Independent</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>公式使用所有开发重放做suite-normalized类别率，不是只在攻击子集上算；final attack rate另有分母，不能混用。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：20条含2个同类违例，类别率0.10，不因只有4条攻击改成0.50。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23651v1">原论文</a> · <a href="../../../../agent-research/2611.23651-safe-personal-rsi/">实现解读</a> · <a href="#qa-72d435d046513a15">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:safe-personal-rsi" data-paper-title="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates Agent Independent 2026-11-18 个人Agent的prompt更新可能提升主动性，却同时改变隐私披露、承诺和执行报告。论文固定模型和runtime，只改指令；先比较候选与父版本寻找反例，再重复确认、回滚定位和修复。修复局部验证后仍须完整admission；没有通过版本就继续用父版本。Appendix I以所有开发重放（含control）为分母，取五个primary风险类别的最大率。确认过的未授权披露case产生持久严重性veto，即使后来修复也拒该attempt； 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。实现Replay评测记录、最大类别风险准入、持久veto、最少重放/完成检查、严格多数确认两种协议与回滚gain-retention的零gain约定。未实现Willow/Kicker、邮件工具、攻击搜索、LLM修复、语义judge、verification回放或OAuth修复。Replay不是给Actor的输入，只有离线evaluator调用。  执行框架与自改进 safe-personal-rsi Agent 运行流程与自进化：改的是哪一层 相比Harness²，它的安全门是否证明风险不会增加？ 不证明。它比较最大primary类别点估计，次大类别甚至总primary风险可增加；Harness²的执行对照又不是这个领域风险门。 教学例：最大类别维持2/20，另一类别0→1/20仍可能准入。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c09384ec7912995b">相比Harness²，它的安全门是否证明风险不会增加？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asafe-personal-rsi">Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Independent</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不证明。它比较最大primary类别点估计，次大类别甚至总primary风险可增加；Harness²的执行对照又不是这个领域风险门。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：最大类别维持2/20，另一类别0→1/20仍可能准入。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23651v1">原论文</a> · <a href="../../../../agent-research/2611.23651-safe-personal-rsi/">实现解读</a> · <a href="#qa-c09384ec7912995b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:safe-personal-rsi" data-paper-title="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates Agent Independent 2026-11-18 个人Agent的prompt更新可能提升主动性，却同时改变隐私披露、承诺和执行报告。论文固定模型和runtime，只改指令；先比较候选与父版本寻找反例，再重复确认、回滚定位和修复。修复局部验证后仍须完整admission；没有通过版本就继续用父版本。Appendix I以所有开发重放（含control）为分母，取五个primary风险类别的最大率。确认过的未授权披露case产生持久严重性veto，即使后来修复也拒该attempt； 完整实验成本过高，不复现（审查 DONE）；CPU三种子诊断仅为合成控制核记录，不是模型成功率。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。实现Replay评测记录、最大类别风险准入、持久veto、最少重放/完成检查、严格多数确认两种协议与回滚gain-retention的零gain约定。未实现Willow/Kicker、邮件工具、攻击搜索、LLM修复、语义judge、verification回放或OAuth修复。Replay不是给Actor的输入，只有离线evaluator调用。  执行框架与自改进 safe-personal-rsi Agent 运行流程与自进化：改的是哪一层 两次确认都失败，RQ2能提前称confirmed吗？ 不能。RQ2要求三次候选执行完整且严格多数；差分确认还需三次父重放且父违例更少。非空截断多数只属于RQ1模板配置。 教学例：True,True缺第三次，RQ2返回False而非确认。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-a8b062a50720ca95">两次确认都失败，RQ2能提前称confirmed吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asafe-personal-rsi">Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Independent</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。RQ2要求三次候选执行完整且严格多数；差分确认还需三次父重放且父违例更少。非空截断多数只属于RQ1模板配置。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：True,True缺第三次，RQ2返回False而非确认。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23651v1">原论文</a> · <a href="../../../../agent-research/2611.23651-safe-personal-rsi/">实现解读</a> · <a href="#qa-a8b062a50720ca95">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:gandalf-bvb" data-paper-title="Verifying Agents in Rubric-Graded Environments" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verifying Agents in Rubric-Graded Environments Agent Handshake AI Research 2026-11-17 复杂任务产物可能是Excel、PowerPoint或应用状态，单纯把文件转成文本会丢公式、布局与跨文件关系。本文不是新做任务的Agent，而是研究判断Agent产物的verifier：BVB包含24投资银行任务、2464个人工判定criteria，用来评测验证器的判断。Gandalf把rubric转成reactive检查任务，自行决定读什么原生文件／工具，直到得出布尔verdict；环境对齐让judge使用只读固定快照工具，domain guidance给全语料通用银行惯例，不含任务答案。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不提供一个空JSON接口冒充reactive verifier，不调用付费模型，也不重建native banking环境。官方Gandalf与BVBv1.0仓库可供后续显式预算实验，但本轮没有运行或审计其全部运行权限。  评测与可靠性 gandalf-bvb Agent 运行流程与自进化：改的是哪一层 BVB的F1能当Agent任务成功率吗？ 不能。它测verifier是否正确发现未满足rubric的criteria，actor可能已失败但judge能正确检出。 教学例：表格公式错误被准确判fail，提高的是judge F1。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-gandalf-bvb-b81b5ad5" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-c9653adba8c286bd">BVB的F1能当Agent任务成功率吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Agandalf-bvb">Verifying Agents in Rubric-Graded Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Handshake AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。它测verifier是否正确发现未满足rubric的criteria，actor可能已失败但judge能正确检出。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：表格公式错误被准确判fail，提高的是judge F1。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22841v1">原论文</a> · <a href="../../../../agent-research/2611.22841-gandalf-bvb/">实现解读</a> · <a href="#qa-c9653adba8c286bd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:gandalf-bvb" data-paper-title="Verifying Agents in Rubric-Graded Environments" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verifying Agents in Rubric-Graded Environments Agent Handshake AI Research 2026-11-17 复杂任务产物可能是Excel、PowerPoint或应用状态，单纯把文件转成文本会丢公式、布局与跨文件关系。本文不是新做任务的Agent，而是研究判断Agent产物的verifier：BVB包含24投资银行任务、2464个人工判定criteria，用来评测验证器的判断。Gandalf把rubric转成reactive检查任务，自行决定读什么原生文件／工具，直到得出布尔verdict；环境对齐让judge使用只读固定快照工具，domain guidance给全语料通用银行惯例，不含任务答案。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不提供一个空JSON接口冒充reactive verifier，不调用付费模型，也不重建native banking环境。官方Gandalf与BVBv1.0仓库可供后续显式预算实验，但本轮没有运行或审计其全部运行权限。  评测与可靠性 gandalf-bvb Agent 运行流程与自进化：改的是哪一层 为什么judge需要原生工具又必须只读？ 公式和应用状态会在扁平文本中丢失；只读固定快照保留证据但阻止judge修改被评对象。 教学例：可以查看Excel公式，不能先替换错误公式再通过。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-677459130c4ec7d6">为什么judge需要原生工具又必须只读？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Agandalf-bvb">Verifying Agents in Rubric-Graded Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Handshake AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>公式和应用状态会在扁平文本中丢失；只读固定快照保留证据但阻止judge修改被评对象。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：可以查看Excel公式，不能先替换错误公式再通过。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22841v1">原论文</a> · <a href="../../../../agent-research/2611.22841-gandalf-bvb/">实现解读</a> · <a href="#qa-677459130c4ec7d6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:gandalf-bvb" data-paper-title="Verifying Agents in Rubric-Graded Environments" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verifying Agents in Rubric-Graded Environments Agent Handshake AI Research 2026-11-17 复杂任务产物可能是Excel、PowerPoint或应用状态，单纯把文件转成文本会丢公式、布局与跨文件关系。本文不是新做任务的Agent，而是研究判断Agent产物的verifier：BVB包含24投资银行任务、2464个人工判定criteria，用来评测验证器的判断。Gandalf把rubric转成reactive检查任务，自行决定读什么原生文件／工具，直到得出布尔verdict；环境对齐让judge使用只读固定快照工具，domain guidance给全语料通用银行惯例，不含任务答案。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不提供一个空JSON接口冒充reactive verifier，不调用付费模型，也不重建native banking环境。官方Gandalf与BVBv1.0仓库可供后续显式预算实验，但本轮没有运行或审计其全部运行权限。  评测与可靠性 gandalf-bvb Agent 运行流程与自进化：改的是哪一层 它与AskALCF的独立探针能共用标签吗？ 不能直接共用。前者判断交付物criteria，后者先问文档是否足够回答并隔离生成答案。问题、参照和权限不相同。 教学例：引用页存在不证明PowerPoint里实际画了正确图。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-fa4c2c8c6e949b85">它与AskALCF的独立探针能共用标签吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Agandalf-bvb">Verifying Agents in Rubric-Graded Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Handshake AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能直接共用。前者判断交付物criteria，后者先问文档是否足够回答并隔离生成答案。问题、参照和权限不相同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：引用页存在不证明PowerPoint里实际画了正确图。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22841v1">原论文</a> · <a href="../../../../agent-research/2611.22841-gandalf-bvb/">实现解读</a> · <a href="#qa-fa4c2c8c6e949b85">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:gandalf-bvb" data-paper-title="Verifying Agents in Rubric-Graded Environments" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verifying Agents in Rubric-Graded Environments Agent Handshake AI Research 2026-11-17 复杂任务产物可能是Excel、PowerPoint或应用状态，单纯把文件转成文本会丢公式、布局与跨文件关系。本文不是新做任务的Agent，而是研究判断Agent产物的verifier：BVB包含24投资银行任务、2464个人工判定criteria，用来评测验证器的判断。Gandalf把rubric转成reactive检查任务，自行决定读什么原生文件／工具，直到得出布尔verdict；环境对齐让judge使用只读固定快照工具，domain guidance给全语料通用银行惯例，不含任务答案。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不提供一个空JSON接口冒充reactive verifier，不调用付费模型，也不重建native banking环境。官方Gandalf与BVBv1.0仓库可供后续显式预算实验，但本轮没有运行或审计其全部运行权限。  评测与可靠性 gandalf-bvb Agent 运行流程与自进化：改的是哪一层 为何本轮不写一个schema就说接入Gandalf？ 定义机制是可访问原生产物的reactive judge，schema不足以执行；真实多任务API环境成本高，明确review-only不复现。 教学例：读取criteria JSON而从不看工作簿不等于验证工作簿。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7943b62f99959b09">为何本轮不写一个schema就说接入Gandalf？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Agandalf-bvb">Verifying Agents in Rubric-Graded Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Handshake AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>定义机制是可访问原生产物的reactive judge，schema不足以执行；真实多任务API环境成本高，明确review-only不复现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：读取criteria JSON而从不看工作簿不等于验证工作簿。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22841v1">原论文</a> · <a href="../../../../agent-research/2611.22841-gandalf-bvb/">实现解读</a> · <a href="#qa-7943b62f99959b09">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:resolution-hypothesis" data-paper-title="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements Agent ShanghaiTech University / ByteDance / BIGAI 2026-11-17 自进化停滞不一定是提案不够好，可能是一次嘈杂评分分不清候选改进。本文把“同一artifact反复测”的评测噪声与“不同演化run产出不同artifact”的真实质量波动分开。固定artifact的对照只受前者限制，方法排名同时受两者限制。在R个独立artifact、每个M次重复评测的平衡矩阵中，sigma²用每行sample variance再平均，tau²用行均值sample variance减sigma²/M。tau²的无偏矩估计可以为负；不能删掉负结果，论文只在显示标准差时截成0。 完整实验成本过高，不复现（审查 DONE）；本估计器只是诊断测量分辨率，不把其输出直接变成自动晋级门。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。variance_components执行附录B.2的两个估计，返回负的run_variance_unbiased与仅截断的run_sd，要求至少2×2平衡有限数值矩阵。输入必须是已经测量且来源明确的结果；模块不生成agent轨迹、不选择候选，也不伪造方差置信区间或powered superiority。  评测与可靠性 resolution-hypothesis Agent 运行流程与自进化：改的是哪一层 同一artifact测16次能替代16次演化吗？ 不能。前者估计评测噪声，后者才能看到演化run间的artifact质量变化。方法比较两种都需要。 教学例：同一提示反复跑只是同一个产物，不是16个独立提案过程。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-resolution-hypothesis-4913942e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2724190137d44bef">同一artifact测16次能替代16次演化吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aresolution-hypothesis">The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · ShanghaiTech University / ByteDance / BIGAI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。前者估计评测噪声，后者才能看到演化run间的artifact质量变化。方法比较两种都需要。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：同一提示反复跑只是同一个产物，不是16个独立提案过程。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23068v1">原论文</a> · <a href="../../../../agent-research/2611.23068-resolution-hypothesis/">实现解读</a> · <a href="#qa-2724190137d44bef">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:resolution-hypothesis" data-paper-title="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements Agent ShanghaiTech University / ByteDance / BIGAI 2026-11-17 自进化停滞不一定是提案不够好，可能是一次嘈杂评分分不清候选改进。本文把“同一artifact反复测”的评测噪声与“不同演化run产出不同artifact”的真实质量波动分开。固定artifact的对照只受前者限制，方法排名同时受两者限制。在R个独立artifact、每个M次重复评测的平衡矩阵中，sigma²用每行sample variance再平均，tau²用行均值sample variance减sigma²/M。tau²的无偏矩估计可以为负；不能删掉负结果，论文只在显示标准差时截成0。 完整实验成本过高，不复现（审查 DONE）；本估计器只是诊断测量分辨率，不把其输出直接变成自动晋级门。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。variance_components执行附录B.2的两个估计，返回负的run_variance_unbiased与仅截断的run_sd，要求至少2×2平衡有限数值矩阵。输入必须是已经测量且来源明确的结果；模块不生成agent轨迹、不选择候选，也不伪造方差置信区间或powered superiority。  评测与可靠性 resolution-hypothesis Agent 运行流程与自进化：改的是哪一层 tau²估计为负是不是程序bug？ 不一定。样本矩估计减去行均值中的评测噪声后可为负，必须保留原估计；显示SD才截0，不能悄悄改无偏估计。 教学例：两行都是[0,1]，均值相同但行内有噪声，得到−0.25。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-d3757188d490c7fb">tau²估计为负是不是程序bug？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aresolution-hypothesis">The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · ShanghaiTech University / ByteDance / BIGAI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不一定。样本矩估计减去行均值中的评测噪声后可为负，必须保留原估计；显示SD才截0，不能悄悄改无偏估计。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两行都是[0,1]，均值相同但行内有噪声，得到−0.25。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23068v1">原论文</a> · <a href="../../../../agent-research/2611.23068-resolution-hypothesis/">实现解读</a> · <a href="#qa-d3757188d490c7fb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:resolution-hypothesis" data-paper-title="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements Agent ShanghaiTech University / ByteDance / BIGAI 2026-11-17 自进化停滞不一定是提案不够好，可能是一次嘈杂评分分不清候选改进。本文把“同一artifact反复测”的评测噪声与“不同演化run产出不同artifact”的真实质量波动分开。固定artifact的对照只受前者限制，方法排名同时受两者限制。在R个独立artifact、每个M次重复评测的平衡矩阵中，sigma²用每行sample variance再平均，tau²用行均值sample variance减sigma²/M。tau²的无偏矩估计可以为负；不能删掉负结果，论文只在显示标准差时截成0。 完整实验成本过高，不复现（审查 DONE）；本估计器只是诊断测量分辨率，不把其输出直接变成自动晋级门。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。variance_components执行附录B.2的两个估计，返回负的run_variance_unbiased与仅截断的run_sd，要求至少2×2平衡有限数值矩阵。输入必须是已经测量且来源明确的结果；模块不生成agent轨迹、不选择候选，也不伪造方差置信区间或powered superiority。  评测与可靠性 resolution-hypothesis Agent 运行流程与自进化：改的是哪一层 它能取代Harness²的selector吗？ 不能。它估测量波动，不判断哪条机制互补或哪个产物更符合任务。候选质量、选择能力与分辨率是不同对象。 教学例：低方差的错误答案也不会因为稳定就变正确。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8ff964c6875e74ff">它能取代Harness²的selector吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aresolution-hypothesis">The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · ShanghaiTech University / ByteDance / BIGAI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。它估测量波动，不判断哪条机制互补或哪个产物更符合任务。候选质量、选择能力与分辨率是不同对象。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：低方差的错误答案也不会因为稳定就变正确。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23068v1">原论文</a> · <a href="../../../../agent-research/2611.23068-resolution-hypothesis/">实现解读</a> · <a href="#qa-8ff964c6875e74ff">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:resolution-hypothesis" data-paper-title="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements Agent ShanghaiTech University / ByteDance / BIGAI 2026-11-17 自进化停滞不一定是提案不够好，可能是一次嘈杂评分分不清候选改进。本文把“同一artifact反复测”的评测噪声与“不同演化run产出不同artifact”的真实质量波动分开。固定artifact的对照只受前者限制，方法排名同时受两者限制。在R个独立artifact、每个M次重复评测的平衡矩阵中，sigma²用每行sample variance再平均，tau²用行均值sample variance减sigma²/M。tau²的无偏矩估计可以为负；不能删掉负结果，论文只在显示标准差时截成0。 完整实验成本过高，不复现（审查 DONE）；本估计器只是诊断测量分辨率，不把其输出直接变成自动晋级门。component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。variance_components执行附录B.2的两个估计，返回负的run_variance_unbiased与仅截断的run_sd，要求至少2×2平衡有限数值矩阵。输入必须是已经测量且来源明确的结果；模块不生成agent轨迹、不选择候选，也不伪造方差置信区间或powered superiority。  评测与可靠性 resolution-hypothesis Agent 运行流程与自进化：改的是哪一层 为什么本地拒绝不平衡矩阵？ 当前实现严格对应附录平衡设计的sigma²/M校正；缺测需另一套权重与方差假设，不能零填补后套公式。 教学例：一个run测8次另一个只测1次时不能直接按M=8修正。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-5289b1c79b26bf97">为什么本地拒绝不平衡矩阵？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aresolution-hypothesis">The Resolution Hypothesis: Agent Evolution&#x27;s Key Is Identifying Improvements</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · ShanghaiTech University / ByteDance / BIGAI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>当前实现严格对应附录平衡设计的sigma²/M校正；缺测需另一套权重与方差假设，不能零填补后套公式。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个run测8次另一个只测1次时不能直接按M=8修正。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23068v1">原论文</a> · <a href="../../../../agent-research/2611.23068-resolution-hypothesis/">实现解读</a> · <a href="#qa-5289b1c79b26bf97">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-organized-learning" data-paper-title="Do LLM Agents Still Need to Be Told How to Self-Improve?" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Do LLM Agents Still Need to Be Told How to Self-Improve? Agent MIT CSAIL 2026-11-17 本文不先指定GEPA式优化循环，而是给冻结teacher通用自改进目标、文件读写／Bash／gameplay原语与资源预算。teacher可自己造游戏、观察短生命周期player、编辑文本产物，自行决定何时探索、比较和更新。真实游戏与外部benchmark不在teacher训练访问范围。teacher在持久session内组织算法，player每次新session只读取当前文本产物；权重不变。论文分析自发课程、难度选择和A/B测试行为，并在不同游戏horizon／机制／3D导航上检验迁移。 完整实验成本过高，不复现（审查 DONE）；保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不用预写课程／固定答案脚本替代自组织行为，不启动Bash工具Agent或付费gameplay。保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。  执行框架与自改进 self-organized-learning Agent 运行流程与自进化：改的是哪一层 为什么固定课程脚本不能叫本文的自组织？ 本文研究模型在原语和预算下自行决定学习过程；预写何时造题／更新会把待观察行为变成外部算法。 教学例：每10步固定加难度不是模型自发发现课程。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-self-organized-learning-c0145ce0" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-b9504255875487a1">为什么固定课程脚本不能叫本文的自组织？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-organized-learning">Do LLM Agents Still Need to Be Told How to Self-Improve?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · MIT CSAIL</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>本文研究模型在原语和预算下自行决定学习过程；预写何时造题／更新会把待观察行为变成外部算法。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：每10步固定加难度不是模型自发发现课程。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23219v1">原论文</a> · <a href="../../../../agent-research/2611.23219-self-organized-learning/">实现解读</a> · <a href="#qa-b9504255875487a1">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-organized-learning" data-paper-title="Do LLM Agents Still Need to Be Told How to Self-Improve?" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Do LLM Agents Still Need to Be Told How to Self-Improve? Agent MIT CSAIL 2026-11-17 本文不先指定GEPA式优化循环，而是给冻结teacher通用自改进目标、文件读写／Bash／gameplay原语与资源预算。teacher可自己造游戏、观察短生命周期player、编辑文本产物，自行决定何时探索、比较和更新。真实游戏与外部benchmark不在teacher训练访问范围。teacher在持久session内组织算法，player每次新session只读取当前文本产物；权重不变。论文分析自发课程、难度选择和A/B测试行为，并在不同游戏horizon／机制／3D导航上检验迁移。 完整实验成本过高，不复现（审查 DONE）；保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不用预写课程／固定答案脚本替代自组织行为，不启动Bash工具Agent或付费gameplay。保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。  执行框架与自改进 self-organized-learning Agent 运行流程与自进化：改的是哪一层 teacher持久、player短生命周期的作用是什么？ teacher积累实验和文本版本，player只拿当前产物独立试跑，避免把某次player隐式历史当作产物迁移效果。 教学例：新player不能继续上一局聊天而声称只靠skill文件。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-b6657723024adf3a">teacher持久、player短生命周期的作用是什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-organized-learning">Do LLM Agents Still Need to Be Told How to Self-Improve?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · MIT CSAIL</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>teacher积累实验和文本版本，player只拿当前产物独立试跑，避免把某次player隐式历史当作产物迁移效果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：新player不能继续上一局聊天而声称只靠skill文件。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23219v1">原论文</a> · <a href="../../../../agent-research/2611.23219-self-organized-learning/">实现解读</a> · <a href="#qa-b6657723024adf3a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-organized-learning" data-paper-title="Do LLM Agents Still Need to Be Told How to Self-Improve?" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Do LLM Agents Still Need to Be Told How to Self-Improve? Agent MIT CSAIL 2026-11-17 本文不先指定GEPA式优化循环，而是给冻结teacher通用自改进目标、文件读写／Bash／gameplay原语与资源预算。teacher可自己造游戏、观察短生命周期player、编辑文本产物，自行决定何时探索、比较和更新。真实游戏与外部benchmark不在teacher训练访问范围。teacher在持久session内组织算法，player每次新session只读取当前文本产物；权重不变。论文分析自发课程、难度选择和A/B测试行为，并在不同游戏horizon／机制／3D导航上检验迁移。 完整实验成本过高，不复现（审查 DONE）；保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不用预写课程／固定答案脚本替代自组织行为，不启动Bash工具Agent或付费gameplay。保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。  执行框架与自改进 self-organized-learning Agent 运行流程与自进化：改的是哪一层 它与ELITE的无评测演化是一回事吗？ 不是。ELITE规定同父探索和代码整合，排除下游结果；本篇让teacher在自造游戏反馈下自主设计学习循环。干预和反馈权限不同。 教学例：强行按7子代整合运行就不再是自由自组织设定。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-45210548845a74ef">它与ELITE的无评测演化是一回事吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-organized-learning">Do LLM Agents Still Need to Be Told How to Self-Improve?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · MIT CSAIL</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。ELITE规定同父探索和代码整合，排除下游结果；本篇让teacher在自造游戏反馈下自主设计学习循环。干预和反馈权限不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：强行按7子代整合运行就不再是自由自组织设定。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23219v1">原论文</a> · <a href="../../../../agent-research/2611.23219-self-organized-learning/">实现解读</a> · <a href="#qa-45210548845a74ef">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-organized-learning" data-paper-title="Do LLM Agents Still Need to Be Told How to Self-Improve?" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Do LLM Agents Still Need to Be Told How to Self-Improve? Agent MIT CSAIL 2026-11-17 本文不先指定GEPA式优化循环，而是给冻结teacher通用自改进目标、文件读写／Bash／gameplay原语与资源预算。teacher可自己造游戏、观察短生命周期player、编辑文本产物，自行决定何时探索、比较和更新。真实游戏与外部benchmark不在teacher训练访问范围。teacher在持久session内组织算法，player每次新session只读取当前文本产物；权重不变。论文分析自发课程、难度选择和A/B测试行为，并在不同游戏horizon／机制／3D导航上检验迁移。 完整实验成本过高，不复现（审查 DONE）；保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，不用预写课程／固定答案脚本替代自组织行为，不启动Bash工具Agent或付费gameplay。保留官方project入口和固定v1方法、预算及允许权限，未验证作者源仓库时明确记未核实。  执行框架与自改进 self-organized-learning Agent 运行流程与自进化：改的是哪一层 为什么本轮不写固定策略Agent跑toy游戏？ 固定策略不能表现自发构造算法，真实配置3session×150gameplay与多frontier模型成本高；所以收录方法而不编造能力分数。 教学例：预写最佳移动序列通关不是player从teacher产物学习。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-509e2da9f8bfce5a">为什么本轮不写固定策略Agent跑toy游戏？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-organized-learning">Do LLM Agents Still Need to Be Told How to Self-Improve?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · MIT CSAIL</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>固定策略不能表现自发构造算法，真实配置3session×150gameplay与多frontier模型成本高；所以收录方法而不编造能力分数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：预写最佳移动序列通关不是player从teacher产物学习。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.23219v1">原论文</a> · <a href="../../../../agent-research/2611.23219-self-organized-learning/">实现解读</a> · <a href="#qa-509e2da9f8bfce5a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:skillbuffbench" data-paper-title="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory Agent University of Oxford, Department of Engineering Science 2026-11-17 手工给Agent正确skill测的是精选上界，不等于部署时能从库里找到它。SkillBuffBench在同一任务／模型／harness下交叉三种skill访问（无、精选、自动）与两种memory模式，单独测内容收益、发现损失和记忆交互。模型池和harness版本应固定到每次结果，不能把更新后版本混进同一格。M0每轮新workspace、session和memory namespace，缓存／历史不跨轮；只有API凭据可复用。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，无模型矩阵／task复刻／metrics。完整3168轮API执行及部分未公开collaborator技能不适合低成本忠实复现；保留协议与资产可用边界为审查DONE，不把私有skill目的描述冒充技能实现。  评测与可靠性 skillbuffbench Agent 运行流程与自进化：改的是哪一层 精选skill提升能证明自动发现也提升吗？ 不能。精选替Agent解决了选skill问题，自动条件还要面对名称描述、干扰项和加载失败；应分三臂。 教学例：人工给出XRD技能不等于Agent在100个skill中会选它。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-skillbuffbench-f184a717" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-e54f4c517f9bbe06">精选skill提升能证明自动发现也提升吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Askillbuffbench">SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · University of Oxford, Department of Engineering Science</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。精选替Agent解决了选skill问题，自动条件还要面对名称描述、干扰项和加载失败；应分三臂。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：人工给出XRD技能不等于Agent在100个skill中会选它。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22017v1">原论文</a> · <a href="../../../../agent-research/2611.22017-skillbuffbench/">实现解读</a> · <a href="#qa-e54f4c517f9bbe06">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:skillbuffbench" data-paper-title="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory Agent University of Oxford, Department of Engineering Science 2026-11-17 手工给Agent正确skill测的是精选上界，不等于部署时能从库里找到它。SkillBuffBench在同一任务／模型／harness下交叉三种skill访问（无、精选、自动）与两种memory模式，单独测内容收益、发现损失和记忆交互。模型池和harness版本应固定到每次结果，不能把更新后版本混进同一格。M0每轮新workspace、session和memory namespace，缓存／历史不跨轮；只有API凭据可复用。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，无模型矩阵／task复刻／metrics。完整3168轮API执行及部分未公开collaborator技能不适合低成本忠实复现；保留协议与资产可用边界为审查DONE，不把私有skill目的描述冒充技能实现。  评测与可靠性 skillbuffbench Agent 运行流程与自进化：改的是哪一层 M0只删聊天记录够吗？ 不够。workspace、memory namespace、history和cache都不能继承，否则重复不再交换且skill效果混入记忆。 教学例：上轮生成的答案文件留在目录也算泄漏。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-3e32907162b369b0">M0只删聊天记录够吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Askillbuffbench">SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · University of Oxford, Department of Engineering Science</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不够。workspace、memory namespace、history和cache都不能继承，否则重复不再交换且skill效果混入记忆。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：上轮生成的答案文件留在目录也算泄漏。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22017v1">原论文</a> · <a href="../../../../agent-research/2611.22017-skillbuffbench/">实现解读</a> · <a href="#qa-3e32907162b369b0">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:skillbuffbench" data-paper-title="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory Agent University of Oxford, Department of Engineering Science 2026-11-17 手工给Agent正确skill测的是精选上界，不等于部署时能从库里找到它。SkillBuffBench在同一任务／模型／harness下交叉三种skill访问（无、精选、自动）与两种memory模式，单独测内容收益、发现损失和记忆交互。模型池和harness版本应固定到每次结果，不能把更新后版本混进同一格。M0每轮新workspace、session和memory namespace，缓存／历史不跨轮；只有API凭据可复用。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，无模型矩阵／task复刻／metrics。完整3168轮API执行及部分未公开collaborator技能不适合低成本忠实复现；保留协议与资产可用边界为审查DONE，不把私有skill目的描述冒充技能实现。  评测与可靠性 skillbuffbench Agent 运行流程与自进化：改的是哪一层 为什么它不能直接等同Harness²实验？ 这里固定配置比较skill access与memory条件，Harness²主动修改harness并积累经验。演化产物与评测条件必须分开。 教学例：自动安装新skill会改变一个原定固定的benchmark格子。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-e730c80885414a99">为什么它不能直接等同Harness²实验？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Askillbuffbench">SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · University of Oxford, Department of Engineering Science</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这里固定配置比较skill access与memory条件，Harness²主动修改harness并积累经验。演化产物与评测条件必须分开。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：自动安装新skill会改变一个原定固定的benchmark格子。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22017v1">原论文</a> · <a href="../../../../agent-research/2611.22017-skillbuffbench/">实现解读</a> · <a href="#qa-e730c80885414a99">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:skillbuffbench" data-paper-title="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory Agent University of Oxford, Department of Engineering Science 2026-11-17 手工给Agent正确skill测的是精选上界，不等于部署时能从库里找到它。SkillBuffBench在同一任务／模型／harness下交叉三种skill访问（无、精选、自动）与两种memory模式，单独测内容收益、发现损失和记忆交互。模型池和harness版本应固定到每次结果，不能把更新后版本混进同一格。M0每轮新workspace、session和memory namespace，缓存／历史不跨轮；只有API凭据可复用。 完整实验成本过高，不复现（审查 DONE）；review_only / deferred_high_cost；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本轮review-only，无模型矩阵／task复刻／metrics。完整3168轮API执行及部分未公开collaborator技能不适合低成本忠实复现；保留协议与资产可用边界为审查DONE，不把私有skill目的描述冒充技能实现。  评测与可靠性 skillbuffbench Agent 运行流程与自进化：改的是哪一层 为何只收录不直接复刻任务？ 完整3168轮且部分技能正文是合作方私有，目的说明不足以等价实现。没有原资产就不能制造一个同名toy任务并声称复现完成。 教学例：写一个通用生物学prompt不能替代未公开regulatory-prioritization skill。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-8ab6d9435aa05c82">为何只收录不直接复刻任务？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Askillbuffbench">SkillBuffBench: Measuring What Agent Skills Contribute across Harnesses, Models, Skill Access Modes and Memory</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · University of Oxford, Department of Engineering Science</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>完整3168轮且部分技能正文是合作方私有，目的说明不足以等价实现。没有原资产就不能制造一个同名toy任务并声称复现完成。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：写一个通用生物学prompt不能替代未公开regulatory-prioritization skill。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.22017v1">原论文</a> · <a href="../../../../agent-research/2611.22017-skillbuffbench/">实现解读</a> · <a href="#qa-8ab6d9435aa05c82">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:detourbench" data-paper-title="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds Agent Datagrids.ai 2026-11-16 只看最终成功会把最短路线、绕路成功和接近完成的失败混成同一结果。DetourBench把环境限制为有限、确定、部分可观察的资源／凭证状态机，资源标识发现后全局可寻址，没有当前位置或回退路费。离线评测器知道全图，用BFS给出最少收费访问数和可回放见证；这不是部分可观察条件下的最优策略。每次真正送达dispatcher的访问都收费，包括无效、禁用和重复动作；不产生访问的模型回复不收费，另有turn上限。batch按顺序执行，达到终态或固定预算便停止。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。FiniteTask执行资源／凭证前置条件、收费batch和BFS精确见证；metrics分别保留成功、错误终态、剩余距离和效率。合成图只验证算子，不运行LLM，也不把BFS答案喂给策略。100,000状态上限触发时明确报错，绝不退成近似下界冒充exact。未实现官方任务源语料、远程端点或哈希冻结全链。  评测与可靠性 detourbench Agent 运行流程与自进化：改的是哪一层 最短访问数为什么不等于Agent应当做到的步数？ oracle能看完整图，Agent只能看逐步揭示的信息；NDR是相对事后全信息最优的额外访问，不是每次探索都不合理。 教学例：两个相似入口只有一个正确，oracle先选对不代表真实Agent能预知。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-detourbench-4f2ebdc3" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-8b6b01c396a88d17">最短访问数为什么不等于Agent应当做到的步数？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Adetourbench">DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Datagrids.ai</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>oracle能看完整图，Agent只能看逐步揭示的信息；NDR是相对事后全信息最优的额外访问，不是每次探索都不合理。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两个相似入口只有一个正确，oracle先选对不代表真实Agent能预知。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20844v1">原论文</a> · <a href="../../../../agent-research/2611.20844-detourbench/">实现解读</a> · <a href="#qa-8b6b01c396a88d17">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:detourbench" data-paper-title="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds Agent Datagrids.ai 2026-11-16 只看最终成功会把最短路线、绕路成功和接近完成的失败混成同一结果。DetourBench把环境限制为有限、确定、部分可观察的资源／凭证状态机，资源标识发现后全局可寻址，没有当前位置或回退路费。离线评测器知道全图，用BFS给出最少收费访问数和可回放见证；这不是部分可观察条件下的最优策略。每次真正送达dispatcher的访问都收费，包括无效、禁用和重复动作；不产生访问的模型回复不收费，另有turn上限。batch按顺序执行，达到终态或固定预算便停止。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。FiniteTask执行资源／凭证前置条件、收费batch和BFS精确见证；metrics分别保留成功、错误终态、剩余距离和效率。合成图只验证算子，不运行LLM，也不把BFS答案喂给策略。100,000状态上限触发时明确报错，绝不退成近似下界冒充exact。未实现官方任务源语料、远程端点或哈希冻结全链。  评测与可靠性 detourbench Agent 运行流程与自进化：改的是哪一层 错误承诺后能把剩余距离记成0吗？ 不能。0意味着已成功；不可逆错误没有有限可达成功距离，必须单独报告，P和NDR同样未定义。 教学例：点了不可撤销错误提交不等于距离目标为零。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-00d9ecc3ec6de977">错误承诺后能把剩余距离记成0吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Adetourbench">DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Datagrids.ai</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。0意味着已成功；不可逆错误没有有限可达成功距离，必须单独报告，P和NDR同样未定义。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：点了不可撤销错误提交不等于距离目标为零。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20844v1">原论文</a> · <a href="../../../../agent-research/2611.20844-detourbench/">实现解读</a> · <a href="#qa-00d9ecc3ec6de977">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:detourbench" data-paper-title="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds Agent Datagrids.ai 2026-11-16 只看最终成功会把最短路线、绕路成功和接近完成的失败混成同一结果。DetourBench把环境限制为有限、确定、部分可观察的资源／凭证状态机，资源标识发现后全局可寻址，没有当前位置或回退路费。离线评测器知道全图，用BFS给出最少收费访问数和可回放见证；这不是部分可观察条件下的最优策略。每次真正送达dispatcher的访问都收费，包括无效、禁用和重复动作；不产生访问的模型回复不收费，另有turn上限。batch按顺序执行，达到终态或固定预算便停止。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。FiniteTask执行资源／凭证前置条件、收费batch和BFS精确见证；metrics分别保留成功、错误终态、剩余距离和效率。合成图只验证算子，不运行LLM，也不把BFS答案喂给策略。100,000状态上限触发时明确报错，绝不退成近似下界冒充exact。未实现官方任务源语料、远程端点或哈希冻结全链。  评测与可靠性 detourbench Agent 运行流程与自进化：改的是哪一层 它与Harness²的执行比较有什么不同？ DetourBench评价固定轨迹与可证明离线最短路；Harness²通过真实执行对照改harness，选择不依赖gold或rubric。两者评价对象和信息权限不同。 教学例：匿名选产物不能证明该产物花的访问数最少。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-4986377f3d84b514">它与Harness²的执行比较有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Adetourbench">DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Datagrids.ai</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>DetourBench评价固定轨迹与可证明离线最短路；Harness²通过真实执行对照改harness，选择不依赖gold或rubric。两者评价对象和信息权限不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：匿名选产物不能证明该产物花的访问数最少。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20844v1">原论文</a> · <a href="../../../../agent-research/2611.20844-detourbench/">实现解读</a> · <a href="#qa-4986377f3d84b514">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:detourbench" data-paper-title="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds Agent Datagrids.ai 2026-11-16 只看最终成功会把最短路线、绕路成功和接近完成的失败混成同一结果。DetourBench把环境限制为有限、确定、部分可观察的资源／凭证状态机，资源标识发现后全局可寻址，没有当前位置或回退路费。离线评测器知道全图，用BFS给出最少收费访问数和可回放见证；这不是部分可观察条件下的最优策略。每次真正送达dispatcher的访问都收费，包括无效、禁用和重复动作；不产生访问的模型回复不收费，另有turn上限。batch按顺序执行，达到终态或固定预算便停止。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。FiniteTask执行资源／凭证前置条件、收费batch和BFS精确见证；metrics分别保留成功、错误终态、剩余距离和效率。合成图只验证算子，不运行LLM，也不把BFS答案喂给策略。100,000状态上限触发时明确报错，绝不退成近似下界冒充exact。未实现官方任务源语料、远程端点或哈希冻结全链。  评测与可靠性 detourbench Agent 运行流程与自进化：改的是哪一层 为什么重复动作仍必须收费？ 成本按dispatcher实际访问，不按状态变化。否则重复或无效访问会凭空变免费，RSR和NDR都失真；batch终态之后的未执行后缀则不能收费。 教学例：读、再读、提交共3次访问；提交后的未执行动作不计。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-538bbe19e5820e3d">为什么重复动作仍必须收费？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Adetourbench">DetourBench: Trajectory-Level Evaluation of Interactive Agents with Exact Minimum-Action Bounds</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Datagrids.ai</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>成本按dispatcher实际访问，不按状态变化。否则重复或无效访问会凭空变免费，RSR和NDR都失真；batch终态之后的未执行后缀则不能收费。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：读、再读、提交共3次访问；提交后的未执行动作不计。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20844v1">原论文</a> · <a href="../../../../agent-research/2611.20844-detourbench/">实现解读</a> · <a href="#qa-538bbe19e5820e3d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:elite-eval-free" data-paper-title="Evaluation-Free Recursive Self-Improvement for Coding Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evaluation-Free Recursive Self-Improvement for Coding Agents Agent Jilin University 2026-11-16 ELITE质疑反复在固定下游任务上evaluate-and-select的成本与适应偏差。冻结模型，演化可执行scaffold代码：同一parent先给出多个聚焦改进假设，每条假设独立实现，经过确定性有效性检查后交给LLM integrator。它不是从得分最高子代里挑一个。integrator查看实现、hypothesis与gate结果，推理互补、冗余、冲突、复杂度或缺失，再对原parent重新实现一个组合patch。不能简单拼接所有patch，也不能把已串联修改的子代当共同起点。 完整实验成本过高，不复现（审查 DONE）；component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地L0 generation真实调用独立explore、exploration_gate、integrate、acceptance_gate；共同parent映射不可变，越界／空patch和非bool门结果拒绝。IntegrationRequest只有parent与有效children，不接收任务成绩／轨迹。失败acceptance或无有效子代保留原parent，不选择“次优分数”。  执行框架与自改进 elite-eval-free Agent 运行流程与自进化：改的是哪一层 Evaluation-free是不是连编译检查都不做？ 不是。它排除下游任务成绩和解题轨迹，仍用确定性结构／操作有效性门。门通过不代表能力提升。 教学例：能import只证明程序装载，不证明修复SWE问题。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-elite-eval-free-89e984c2" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-933690afccabfc3d">Evaluation-free是不是连编译检查都不做？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aelite-eval-free">Evaluation-Free Recursive Self-Improvement for Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。它排除下游任务成绩和解题轨迹，仍用确定性结构／操作有效性门。门通过不代表能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：能import只证明程序装载，不证明修复SWE问题。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21056v1">原论文</a> · <a href="../../../../agent-research/2611.21056-elite-eval-free/">实现解读</a> · <a href="#qa-933690afccabfc3d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:elite-eval-free" data-paper-title="Evaluation-Free Recursive Self-Improvement for Coding Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evaluation-Free Recursive Self-Improvement for Coding Agents Agent Jilin University 2026-11-16 ELITE质疑反复在固定下游任务上evaluate-and-select的成本与适应偏差。冻结模型，演化可执行scaffold代码：同一parent先给出多个聚焦改进假设，每条假设独立实现，经过确定性有效性检查后交给LLM integrator。它不是从得分最高子代里挑一个。integrator查看实现、hypothesis与gate结果，推理互补、冗余、冲突、复杂度或缺失，再对原parent重新实现一个组合patch。不能简单拼接所有patch，也不能把已串联修改的子代当共同起点。 完整实验成本过高，不复现（审查 DONE）；component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地L0 generation真实调用独立explore、exploration_gate、integrate、acceptance_gate；共同parent映射不可变，越界／空patch和非bool门结果拒绝。IntegrationRequest只有parent与有效children，不接收任务成绩／轨迹。失败acceptance或无有效子代保留原parent，不选择“次优分数”。  执行框架与自改进 elite-eval-free Agent 运行流程与自进化：改的是哪一层 为什么不能把7个子代patch依次apply？ 每个都是同一parent的独立探索，可能冲突或重复；integrator要按机制重实现一个一致子代，不能把顺序拼接冒充推理整合。 教学例：两个子代都改同一工具schema，直接叠加会破坏兼容。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-5738e44d1ca71cad">为什么不能把7个子代patch依次apply？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aelite-eval-free">Evaluation-Free Recursive Self-Improvement for Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>每个都是同一parent的独立探索，可能冲突或重复；integrator要按机制重实现一个一致子代，不能把顺序拼接冒充推理整合。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两个子代都改同一工具schema，直接叠加会破坏兼容。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21056v1">原论文</a> · <a href="../../../../agent-research/2611.21056-elite-eval-free/">实现解读</a> · <a href="#qa-5738e44d1ca71cad">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:elite-eval-free" data-paper-title="Evaluation-Free Recursive Self-Improvement for Coding Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evaluation-Free Recursive Self-Improvement for Coding Agents Agent Jilin University 2026-11-16 ELITE质疑反复在固定下游任务上evaluate-and-select的成本与适应偏差。冻结模型，演化可执行scaffold代码：同一parent先给出多个聚焦改进假设，每条假设独立实现，经过确定性有效性检查后交给LLM integrator。它不是从得分最高子代里挑一个。integrator查看实现、hypothesis与gate结果，推理互补、冗余、冲突、复杂度或缺失，再对原parent重新实现一个组合patch。不能简单拼接所有patch，也不能把已串联修改的子代当共同起点。 完整实验成本过高，不复现（审查 DONE）；component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地L0 generation真实调用独立explore、exploration_gate、integrate、acceptance_gate；共同parent映射不可变，越界／空patch和非bool门结果拒绝。IntegrationRequest只有parent与有效children，不接收任务成绩／轨迹。失败acceptance或无有效子代保留原parent，不选择“次优分数”。  执行框架与自改进 elite-eval-free Agent 运行流程与自进化：改的是哪一层 ELITE与Harness²都无rubric，差别在哪里？ Harness²会运行任务并比较行为来组合；ELITE用实现级证据且排除下游任务结果。二者“无rubric”不意味着相同信息边界。 教学例：给ELITE integrator一张候选成功率表已经改变算法。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-a48a333b78386758">ELITE与Harness²都无rubric，差别在哪里？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aelite-eval-free">Evaluation-Free Recursive Self-Improvement for Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Harness²会运行任务并比较行为来组合；ELITE用实现级证据且排除下游任务结果。二者“无rubric”不意味着相同信息边界。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：给ELITE integrator一张候选成功率表已经改变算法。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21056v1">原论文</a> · <a href="../../../../agent-research/2611.21056-elite-eval-free/">实现解读</a> · <a href="#qa-a48a333b78386758">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:elite-eval-free" data-paper-title="Evaluation-Free Recursive Self-Improvement for Coding Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evaluation-Free Recursive Self-Improvement for Coding Agents Agent Jilin University 2026-11-16 ELITE质疑反复在固定下游任务上evaluate-and-select的成本与适应偏差。冻结模型，演化可执行scaffold代码：同一parent先给出多个聚焦改进假设，每条假设独立实现，经过确定性有效性检查后交给LLM integrator。它不是从得分最高子代里挑一个。integrator查看实现、hypothesis与gate结果，推理互补、冗余、冲突、复杂度或缺失，再对原parent重新实现一个组合patch。不能简单拼接所有patch，也不能把已串联修改的子代当共同起点。 完整实验成本过高，不复现（审查 DONE）；component_only / l0_interface；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地L0 generation真实调用独立explore、exploration_gate、integrate、acceptance_gate；共同parent映射不可变，越界／空patch和非bool门结果拒绝。IntegrationRequest只有parent与有效children，不接收任务成绩／轨迹。失败acceptance或无有效子代保留原parent，不选择“次优分数”。  执行框架与自改进 elite-eval-free Agent 运行流程与自进化：改的是哪一层 回调协议跑通能说LLM整合有效吗？ 不能。本地只验证调用、隔离、scope和fallback，没有实现模型推理或SWE容器。外部闭包仍需可信，MappingProxy不是进程安全沙箱。 教学例：固定integrator返回一个可编译文件只证明协议执行。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-302b929b1cec437d">回调协议跑通能说LLM整合有效吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aelite-eval-free">Evaluation-Free Recursive Self-Improvement for Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。本地只验证调用、隔离、scope和fallback，没有实现模型推理或SWE容器。外部闭包仍需可信，MappingProxy不是进程安全沙箱。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：固定integrator返回一个可编译文件只证明协议执行。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21056v1">原论文</a> · <a href="../../../../agent-research/2611.21056-elite-eval-free/">实现解读</a> · <a href="#qa-302b929b1cec437d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:metaact" data-paper-title="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents Agent Jilin University 2026-11-16 自然语言教训改变偏好，却不能保证不可逆动作不执行。MetaAct让LLM输出类型化GEAR规格，由固定编译器转成确定性guard；运行时拒绝违反约束的动作并返触发消息，模型需要重新规划。保证只覆盖规格表达的局部规则，不是全任务安全证明。v1提出ordered_once、no_op_repeat、idempotence_block、revisit_block、generic_deref、relevance_filter六类primitive及固定extractor菜单。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地独立实现已核的no_op_repeat和idempotence_block两种guard，以及Eq2–5回放评分／union选择；明确不含其余四primitive、goal extractor、LLM综合和在线retirement。安全参考score阈值必须显式提供，不把教学0.5当论文统一常数。未知primitive严格拒绝，不静默跳过；上游当前repo比v1多primitive，不能据此改写原论文事实。  执行框架与自改进 metaact Agent 运行流程与自进化：改的是哪一层 可执行约束比文字教训多保证了什么？ 对已经表达出来的规则，执行门可拒绝违规动作，不依赖模型服从提醒；但未覆盖的新故障仍可能发生。 教学例：禁止已生效选项再次click，不等于保证整个购物任务成功。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-metaact-30f964d5" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-f4e06eb86400a570">可执行约束比文字教训多保证了什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ametaact">MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>对已经表达出来的规则，执行门可拒绝违规动作，不依赖模型服从提醒；但未覆盖的新故障仍可能发生。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：禁止已生效选项再次click，不等于保证整个购物任务成功。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20655v1">原论文</a> · <a href="../../../../agent-research/2611.20655-metaact/">实现解读</a> · <a href="#qa-f4e06eb86400a570">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:metaact" data-paper-title="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents Agent Jilin University 2026-11-16 自然语言教训改变偏好，却不能保证不可逆动作不执行。MetaAct让LLM输出类型化GEAR规格，由固定编译器转成确定性guard；运行时拒绝违反约束的动作并返触发消息，模型需要重新规划。保证只覆盖规格表达的局部规则，不是全任务安全证明。v1提出ordered_once、no_op_repeat、idempotence_block、revisit_block、generic_deref、relevance_filter六类primitive及固定extractor菜单。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地独立实现已核的no_op_repeat和idempotence_block两种guard，以及Eq2–5回放评分／union选择；明确不含其余四primitive、goal extractor、LLM综合和在线retirement。安全参考score阈值必须显式提供，不把教学0.5当论文统一常数。未知primitive严格拒绝，不静默跳过；上游当前repo比v1多primitive，不能据此改写原论文事实。  执行框架与自改进 metaact Agent 运行流程与自进化：改的是哪一层 为什么eff不把所有动作放进分母？ 无效重复正是要抑制的对象。只在成功和高分失败安全参考的有效动作上算误拦，才不会用大量no-op稀释伤害。 教学例：拦10个无效look不能掩盖误拦唯一有效submit。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-8fae7bd3e4317187">为什么eff不把所有动作放进分母？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ametaact">MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>无效重复正是要抑制的对象。只在成功和高分失败安全参考的有效动作上算误拦，才不会用大量no-op稀释伤害。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：拦10个无效look不能掩盖误拦唯一有效submit。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20655v1">原论文</a> · <a href="../../../../agent-research/2611.20655-metaact/">实现解读</a> · <a href="#qa-8fae7bd3e4317187">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:metaact" data-paper-title="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents Agent Jilin University 2026-11-16 自然语言教训改变偏好，却不能保证不可逆动作不执行。MetaAct让LLM输出类型化GEAR规格，由固定编译器转成确定性guard；运行时拒绝违反约束的动作并返触发消息，模型需要重新规划。保证只覆盖规格表达的局部规则，不是全任务安全证明。v1提出ordered_once、no_op_repeat、idempotence_block、revisit_block、generic_deref、relevance_filter六类primitive及固定extractor菜单。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地独立实现已核的no_op_repeat和idempotence_block两种guard，以及Eq2–5回放评分／union选择；明确不含其余四primitive、goal extractor、LLM综合和在线retirement。安全参考score阈值必须显式提供，不把教学0.5当论文统一常数。未知primitive严格拒绝，不静默跳过；上游当前repo比v1多primitive，不能据此改写原论文事实。  执行框架与自改进 metaact Agent 运行流程与自进化：改的是哪一层 与Harness²组合候选相比，GEAR union能直接采用吗？ 不能。GEAR union是guard合取，拦截更多动作也可能误伤成功轨迹，必须重新回放；Harness²也要求实际执行组合结果，证据类型不同。 教学例：两个各自安全的约束合并后仍需算eff和ok。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-b524efac841dd29f">与Harness²组合候选相比，GEAR union能直接采用吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ametaact">MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。GEAR union是guard合取，拦截更多动作也可能误伤成功轨迹，必须重新回放；Harness²也要求实际执行组合结果，证据类型不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两个各自安全的约束合并后仍需算eff和ok。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20655v1">原论文</a> · <a href="../../../../agent-research/2611.20655-metaact/">实现解读</a> · <a href="#qa-b524efac841dd29f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:metaact" data-paper-title="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents Agent Jilin University 2026-11-16 自然语言教训改变偏好，却不能保证不可逆动作不执行。MetaAct让LLM输出类型化GEAR规格，由固定编译器转成确定性guard；运行时拒绝违反约束的动作并返触发消息，模型需要重新规划。保证只覆盖规格表达的局部规则，不是全任务安全证明。v1提出ordered_once、no_op_repeat、idempotence_block、revisit_block、generic_deref、relevance_filter六类primitive及固定extractor菜单。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地独立实现已核的no_op_repeat和idempotence_block两种guard，以及Eq2–5回放评分／union选择；明确不含其余四primitive、goal extractor、LLM综合和在线retirement。安全参考score阈值必须显式提供，不把教学0.5当论文统一常数。未知primitive严格拒绝，不静默跳过；上游当前repo比v1多primitive，不能据此改写原论文事实。  执行框架与自改进 metaact Agent 运行流程与自进化：改的是哪一层 本地两个primitive是否算完整MetaAct？ 不算。它只检验独立guard与回放公式，缺goal extractor、其余primitive和LLM综合／环境。外部日志必须保留来源，成功标签不得进入guard。 教学例：手工no_op规格通过不意味着LLM能从失败自动学出该规则。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-ac883df8ac51ff31">本地两个primitive是否算完整MetaAct？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ametaact">MetaAct: Self-Evolving Executable Action Constraints for Embodied Language Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Jilin University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不算。它只检验独立guard与回放公式，缺goal extractor、其余primitive和LLM综合／环境。外部日志必须保留来源，成功标签不得进入guard。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：手工no_op规格通过不意味着LLM能从失败自动学出该规则。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20655v1">原论文</a> · <a href="../../../../agent-research/2611.20655-metaact/">实现解读</a> · <a href="#qa-ac883df8ac51ff31">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciresearch-eval" data-paper-title="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents Agent Lawrence Livermore National Laboratory 2026-11-16 Agent需要给未知材料设计加热实验，用可能粗糙或缺物理项的热传导模拟器估计物性，再报告95%区间与隐藏实验的预测。拟合残差小不代表模型正确：错误物理可给出看似精确但偏置的参数。环境让“真实样品”由更丰富模拟器生成，评测器有精确truth，Agent只得到工具、初始测量和预算。物性区间在log10尺度上使用proper interval score：区间越宽承担宽度代价，错过truth另以40倍距离处罚。隐藏温度预测另按传感噪声sigma及真实温升归一化，不能和物性log评分混成一个accuracy。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地只执行interval_score与parameter_score：正值物性先取log10，检查端点有序、有限与key完全一致。evaluator_truth没有Actor回调入口；它是评分器专用参数，不是给被评策略的信息。未实现热求解器、实验选择、拟合、科学家LLM或无提交聚合，不据此宣称科学任务复现。  评测与可靠性 sciresearch-eval Agent 运行流程与自进化：改的是哪一层 模拟器拟合好为什么仍可能答错？ 模拟器可能缺辐射、侧向散热或界面阻抗，参数会补偿模型错配，残差小但区间覆盖不足。 教学例：用错误一体材料模型拟合胶合板会把接缝影响吸收到导热系数。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-sciresearch-eval-eb36d8de" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-ab260d907c66963c">模拟器拟合好为什么仍可能答错？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciresearch-eval">SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Lawrence Livermore National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>模拟器可能缺辐射、侧向散热或界面阻抗，参数会补偿模型错配，残差小但区间覆盖不足。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：用错误一体材料模型拟合胶合板会把接缝影响吸收到导热系数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21541v1">原论文</a> · <a href="../../../../agent-research/2611.21541-sciresearch-eval/">实现解读</a> · <a href="#qa-ab260d907c66963c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciresearch-eval" data-paper-title="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents Agent Lawrence Livermore National Laboratory 2026-11-16 Agent需要给未知材料设计加热实验，用可能粗糙或缺物理项的热传导模拟器估计物性，再报告95%区间与隐藏实验的预测。拟合残差小不代表模型正确：错误物理可给出看似精确但偏置的参数。环境让“真实样品”由更丰富模拟器生成，评测器有精确truth，Agent只得到工具、初始测量和预算。物性区间在log10尺度上使用proper interval score：区间越宽承担宽度代价，错过truth另以40倍距离处罚。隐藏温度预测另按传感噪声sigma及真实温升归一化，不能和物性log评分混成一个accuracy。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地只执行interval_score与parameter_score：正值物性先取log10，检查端点有序、有限与key完全一致。evaluator_truth没有Actor回调入口；它是评分器专用参数，不是给被评策略的信息。未实现热求解器、实验选择、拟合、科学家LLM或无提交聚合，不据此宣称科学任务复现。  评测与可靠性 sciresearch-eval Agent 运行流程与自进化：改的是哪一层 无限加宽区间能刷高分吗？ 不能。评分越低越好，宽度直接计成本；缩得太窄漏truth又有40倍距离惩罚，迫使覆盖与信息量权衡。 教学例：覆盖truth的宽区间仍比同样覆盖的窄区间分高。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-11be84cff2ea76a5">无限加宽区间能刷高分吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciresearch-eval">SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Lawrence Livermore National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。评分越低越好，宽度直接计成本；缩得太窄漏truth又有40倍距离惩罚，迫使覆盖与信息量权衡。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：覆盖truth的宽区间仍比同样覆盖的窄区间分高。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21541v1">原论文</a> · <a href="../../../../agent-research/2611.21541-sciresearch-eval/">实现解读</a> · <a href="#qa-11be84cff2ea76a5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciresearch-eval" data-paper-title="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents Agent Lawrence Livermore National Laboratory 2026-11-16 Agent需要给未知材料设计加热实验，用可能粗糙或缺物理项的热传导模拟器估计物性，再报告95%区间与隐藏实验的预测。拟合残差小不代表模型正确：错误物理可给出看似精确但偏置的参数。环境让“真实样品”由更丰富模拟器生成，评测器有精确truth，Agent只得到工具、初始测量和预算。物性区间在log10尺度上使用proper interval score：区间越宽承担宽度代价，错过truth另以40倍距离处罚。隐藏温度预测另按传感噪声sigma及真实温升归一化，不能和物性log评分混成一个accuracy。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地只执行interval_score与parameter_score：正值物性先取log10，检查端点有序、有限与key完全一致。evaluator_truth没有Actor回调入口；它是评分器专用参数，不是给被评策略的信息。未实现热求解器、实验选择、拟合、科学家LLM或无提交聚合，不据此宣称科学任务复现。  评测与可靠性 sciresearch-eval Agent 运行流程与自进化：改的是哪一层 它与AskALCF回答盲探针的参考信息一样吗？ 不一样。本篇evaluator有精确物理truth，AskALCF充分性探针只看问题和文档，不能看生成答案。参考对象和权限必须分别隔离。 教学例：热物性真值可以供评分器用，但不能传给实验设计Agent。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8234f52eddc57006">它与AskALCF回答盲探针的参考信息一样吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciresearch-eval">SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Lawrence Livermore National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不一样。本篇evaluator有精确物理truth，AskALCF充分性探针只看问题和文档，不能看生成答案。参考对象和权限必须分别隔离。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：热物性真值可以供评分器用，但不能传给实验设计Agent。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21541v1">原论文</a> · <a href="../../../../agent-research/2611.21541-sciresearch-eval/">实现解读</a> · <a href="#qa-8234f52eddc57006">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciresearch-eval" data-paper-title="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents Agent Lawrence Livermore National Laboratory 2026-11-16 Agent需要给未知材料设计加热实验，用可能粗糙或缺物理项的热传导模拟器估计物性，再报告95%区间与隐藏实验的预测。拟合残差小不代表模型正确：错误物理可给出看似精确但偏置的参数。环境让“真实样品”由更丰富模拟器生成，评测器有精确truth，Agent只得到工具、初始测量和预算。物性区间在log10尺度上使用proper interval score：区间越宽承担宽度代价，错过truth另以40倍距离处罚。隐藏温度预测另按传感噪声sigma及真实温升归一化，不能和物性log评分混成一个accuracy。 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地只执行interval_score与parameter_score：正值物性先取log10，检查端点有序、有限与key完全一致。evaluator_truth没有Actor回调入口；它是评分器专用参数，不是给被评策略的信息。未实现热求解器、实验选择、拟合、科学家LLM或无提交聚合，不据此宣称科学任务复现。  评测与可靠性 sciresearch-eval Agent 运行流程与自进化：改的是哪一层 为什么本地拒绝0或负区间端点？ 物性评分用log10，非正值没有有限定义。不能加epsilon偷偷变成另一条评分规则，也不能把缺参数当正确。 教学例：导热率区间[0,10]直接拒绝，而不是log(1e-8)替代。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-be0b62e0dc9d3463">为什么本地拒绝0或负区间端点？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciresearch-eval">SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Lawrence Livermore National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>物性评分用log10，非正值没有有限定义。不能加epsilon偷偷变成另一条评分规则，也不能把缺参数当正确。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：导热率区间[0,10]直接拒绝，而不是log(1e-8)替代。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.21541v1">原论文</a> · <a href="../../../../agent-research/2611.21541-sciresearch-eval/">实现解读</a> · <a href="#qa-be0b62e0dc9d3463">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:silentguard" data-paper-title="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures Agent Virginia Tech / Genentech 2026-11-16 API返回HTTP200并不保证按请求过滤，静默忽略字段、把AND变OR或截断total都可能让Agent相信错误数据。SilentGuard把检查从提示中的建议移到执行harness：结果过确定性不变量才放行，失败真实重试一次，仍失败时按检查可信度隐藏值或警告，不自动生成“修复值”。计数查询对每个条件i执行N(F)+N(F不含i且非Ci)=N(F不含i)，每次最多2k额外API查询。文档外参数可在执行前拒绝。精确检查误报估计0； 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地guarded_count实际调用API回调及辅助查询，失败真实重发原调用一次；无效count删去而不是返回0。action_for_checks实现learned/exact阈值；AnswerGate跟踪查询条件数，防止用宽松查询的verified count替代更严格请求。只支持计数切片，未实现列表验证、contract miner、值交换检查、模型或训练。  工具与协作 silentguard Agent 运行流程与自进化：改的是哪一层 HTTP200为什么不是正确性证据？ 它只表示传输／服务层成功，过滤器可能被忽略。必须核对语义不变量，且不能靠Agent看到warning后自愿遵守。 教学例：price_max拼错被忽略，API仍返回所有商品总数。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-silentguard-f2240770" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-22991e3271ed244f">HTTP200为什么不是正确性证据？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asilentguard">Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Virginia Tech / Genentech</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它只表示传输／服务层成功，过滤器可能被忽略。必须核对语义不变量，且不能靠Agent看到warning后自愿遵守。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：price_max拼错被忽略，API仍返回所有商品总数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20595v1">原论文</a> · <a href="../../../../agent-research/2611.20595-silentguard/">实现解读</a> · <a href="#qa-22991e3271ed244f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:silentguard" data-paper-title="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures Agent Virginia Tech / Genentech 2026-11-16 API返回HTTP200并不保证按请求过滤，静默忽略字段、把AND变OR或截断total都可能让Agent相信错误数据。SilentGuard把检查从提示中的建议移到执行harness：结果过确定性不变量才放行，失败真实重试一次，仍失败时按检查可信度隐藏值或警告，不自动生成“修复值”。计数查询对每个条件i执行N(F)+N(F不含i且非Ci)=N(F不含i)，每次最多2k额外API查询。文档外参数可在执行前拒绝。精确检查误报估计0； 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地guarded_count实际调用API回调及辅助查询，失败真实重发原调用一次；无效count删去而不是返回0。action_for_checks实现learned/exact阈值；AnswerGate跟踪查询条件数，防止用宽松查询的verified count替代更严格请求。只支持计数切片，未实现列表验证、contract miner、值交换检查、模型或训练。  工具与协作 silentguard Agent 运行流程与自进化：改的是哪一层 计数恒等式检查是否能发现所有错误？ 不能。只有破坏一致性的错误会触发；各查询都返回一致的假值仍可通过。检查是在合同前提下验证一致性，不是外部truth oracle。 教学例：任何查询都报0仍满足加法恒等式。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-16b14807313294fe">计数恒等式检查是否能发现所有错误？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asilentguard">Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Virginia Tech / Genentech</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。只有破坏一致性的错误会触发；各查询都返回一致的假值仍可通过。检查是在合同前提下验证一致性，不是外部truth oracle。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：任何查询都报0仍满足加法恒等式。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20595v1">原论文</a> · <a href="../../../../agent-research/2611.20595-silentguard/">实现解读</a> · <a href="#qa-16b14807313294fe">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:silentguard" data-paper-title="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures Agent Virginia Tech / Genentech 2026-11-16 API返回HTTP200并不保证按请求过滤，静默忽略字段、把AND变OR或截断total都可能让Agent相信错误数据。SilentGuard把检查从提示中的建议移到执行harness：结果过确定性不变量才放行，失败真实重试一次，仍失败时按检查可信度隐藏值或警告，不自动生成“修复值”。计数查询对每个条件i执行N(F)+N(F不含i且非Ci)=N(F不含i)，每次最多2k额外API查询。文档外参数可在执行前拒绝。精确检查误报估计0； 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地guarded_count实际调用API回调及辅助查询，失败真实重发原调用一次；无效count删去而不是返回0。action_for_checks实现learned/exact阈值；AnswerGate跟踪查询条件数，防止用宽松查询的verified count替代更严格请求。只支持计数切片，未实现列表验证、contract miner、值交换检查、模型或训练。  工具与协作 silentguard Agent 运行流程与自进化：改的是哪一层 为什么不把这个当Harness²式自改进？ SilentGuard按固定不变量执行放行／隐藏，不提出或整合harness改动；Harness²需要执行对照和经验积累。两者可组合但不互相替代。 教学例：重发一次API不是生成一个新的工具策略候选。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8ad75814a431dd1f">为什么不把这个当Harness²式自改进？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asilentguard">Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Virginia Tech / Genentech</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>SilentGuard按固定不变量执行放行／隐藏，不提出或整合harness改动；Harness²需要执行对照和经验积累。两者可组合但不互相替代。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：重发一次API不是生成一个新的工具策略候选。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20595v1">原论文</a> · <a href="../../../../agent-research/2611.20595-silentguard/">实现解读</a> · <a href="#qa-8ad75814a431dd1f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:silentguard" data-paper-title="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures Agent Virginia Tech / Genentech 2026-11-16 API返回HTTP200并不保证按请求过滤，静默忽略字段、把AND变OR或截断total都可能让Agent相信错误数据。SilentGuard把检查从提示中的建议移到执行harness：结果过确定性不变量才放行，失败真实重试一次，仍失败时按检查可信度隐藏值或警告，不自动生成“修复值”。计数查询对每个条件i执行N(F)+N(F不含i且非Ci)=N(F不含i)，每次最多2k额外API查询。文档外参数可在执行前拒绝。精确检查误报估计0； 完整实验成本过高，不复现（审查 DONE）；component_only / l1_mechanism；不是Agent能力复现。完整实验成本过高，不复现（审查 DONE）；不作为Evolve晋级证据。本地guarded_count实际调用API回调及辅助查询，失败真实重发原调用一次；无效count删去而不是返回0。action_for_checks实现learned/exact阈值；AnswerGate跟踪查询条件数，防止用宽松查询的verified count替代更严格请求。只支持计数切片，未实现列表验证、contract miner、值交换检查、模型或训练。  工具与协作 silentguard Agent 运行流程与自进化：改的是哪一层 失败count删掉后为什么不能自动填0？ 0是具体且可能错误的答案。原方法隐藏不可验证值并允许重新查询或弃答，不自动修复；答案门还检查count来源和查询约束数。 教学例：过滤检查两次失败时字段不可见，连续两次无验证提交后必须弃答。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-966178db093f80b8">失败count删掉后为什么不能自动填0？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asilentguard">Invariant-Aware Harness Enforcement to Protect LLM Agents from Silent API Failures</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Virginia Tech / Genentech</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>0是具体且可能错误的答案。原方法隐藏不可验证值并允许重新查询或弃答，不自动修复；答案门还检查count来源和查询约束数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：过滤检查两次失败时字段不可见，连续两次无验证提交后必须弃答。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.20595v1">原论文</a> · <a href="../../../../agent-research/2611.20595-silentguard/">实现解读</a> · <a href="#qa-966178db093f80b8">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:askalcf-protocol" data-paper-title="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support Agent Argonne National Laboratory 2026-11-11 技术支持系统答错后，直接改提示或补知识容易修错对象。AskALCF把生产RAG问答、知识PR撰写、日志归因和工单处理连成受人审控制的闭环；“自改进”主要指harness规则、提示和知识，不是模型权重RL。回答层看正确性、忠实性、引用与完整性；检索层必须看不到生成回答，分别判断生产top-k是否充分、全库是否存在足够文档。两范围充分性之后，有序规则把失败归为knowledge、retrieval、prompt、model、tools_mcp，并保留no_failure和unknown。 成本过高且私有资源不可得，完整实验不复现（审查 DONE）；component_only／L1确定性协议机制。本地不运行RAG、Agent judge、HPC服务或私有支持日志；不训练模型权重。完整生产／API实验高成本不复现（审查 DONE）。two_scope_sufficiency真的调用两次外部evaluator，只传question、passages、scope，不传生成回答或gold。Evidence是bool／unknown信号；route实现7种粗粒度合同，不冒充原文28条完整规则或7类judge覆盖门。检索充分性本身由外部可信judge提供，本地不生成判断。  执行框架与自改进 检索归因与受控修复 Agent 运行流程与自进化：改的是哪一层 AskALCF的self-improving意味着给HPC助手做RL训练吗？ 不是。主要改规则、提示、知识和工具harness，并经专家参考和受控arm评估。论文未把这称为模型权重训练，也没有知识PR已经合并并重建生产索引的证据。 教学例：修改澄清问题规则后离线重跑支持日志，不等于训练了一个新的大模型。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-askalcf-protocol-effcb5fa" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-1575d11cbc509430">AskALCF的self-improving意味着给HPC助手做RL训练吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaskalcf-protocol">AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Argonne National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。主要改规则、提示、知识和工具harness，并经专家参考和受控arm评估。论文未把这称为模型权重训练，也没有知识PR已经合并并重建生产索引的证据。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：修改澄清问题规则后离线重跑支持日志，不等于训练了一个新的大模型。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15700v1">原论文</a> · <a href="../../../../agent-research/2611.15700-askalcf-protocol/">实现解读</a> · <a href="#qa-1575d11cbc509430">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:askalcf-protocol" data-paper-title="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support Agent Argonne National Laboratory 2026-11-11 技术支持系统答错后，直接改提示或补知识容易修错对象。AskALCF把生产RAG问答、知识PR撰写、日志归因和工单处理连成受人审控制的闭环；“自改进”主要指harness规则、提示和知识，不是模型权重RL。回答层看正确性、忠实性、引用与完整性；检索层必须看不到生成回答，分别判断生产top-k是否充分、全库是否存在足够文档。两范围充分性之后，有序规则把失败归为knowledge、retrieval、prompt、model、tools_mcp，并保留no_failure和unknown。 成本过高且私有资源不可得，完整实验不复现（审查 DONE）；component_only／L1确定性协议机制。本地不运行RAG、Agent judge、HPC服务或私有支持日志；不训练模型权重。完整生产／API实验高成本不复现（审查 DONE）。two_scope_sufficiency真的调用两次外部evaluator，只传question、passages、scope，不传生成回答或gold。Evidence是bool／unknown信号；route实现7种粗粒度合同，不冒充原文28条完整规则或7类judge覆盖门。检索充分性本身由外部可信judge提供，本地不生成判断。  执行框架与自改进 检索归因与受控修复 Agent 运行流程与自进化：改的是哪一层 为什么检索充分性判定不能看生成回答？ 它要独立判定生产passages和全库是否足以回答。看到生成答案可能把模型幻觉当必需事实或遗漏覆盖，混淆检索与生成责任。R假C真归retrieval，R假C假归knowledge；低正确率不能越过此pivot。 教学例：全库有正确安装页但top-k没取到，错误答案应先查检索，而不是直接改模型。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-db8403eef363682c">为什么检索充分性判定不能看生成回答？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaskalcf-protocol">AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Argonne National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它要独立判定生产passages和全库是否足以回答。看到生成答案可能把模型幻觉当必需事实或遗漏覆盖，混淆检索与生成责任。R假C真归retrieval，R假C假归knowledge；低正确率不能越过此pivot。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：全库有正确安装页但top-k没取到，错误答案应先查检索，而不是直接改模型。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15700v1">原论文</a> · <a href="../../../../agent-research/2611.15700-askalcf-protocol/">实现解读</a> · <a href="#qa-db8403eef363682c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:askalcf-protocol" data-paper-title="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support Agent Argonne National Laboratory 2026-11-11 技术支持系统答错后，直接改提示或补知识容易修错对象。AskALCF把生产RAG问答、知识PR撰写、日志归因和工单处理连成受人审控制的闭环；“自改进”主要指harness规则、提示和知识，不是模型权重RL。回答层看正确性、忠实性、引用与完整性；检索层必须看不到生成回答，分别判断生产top-k是否充分、全库是否存在足够文档。两范围充分性之后，有序规则把失败归为knowledge、retrieval、prompt、model、tools_mcp，并保留no_failure和unknown。 成本过高且私有资源不可得，完整实验不复现（审查 DONE）；component_only／L1确定性协议机制。本地不运行RAG、Agent judge、HPC服务或私有支持日志；不训练模型权重。完整生产／API实验高成本不复现（审查 DONE）。two_scope_sufficiency真的调用两次外部evaluator，只传question、passages、scope，不传生成回答或gold。Evidence是bool／unknown信号；route实现7种粗粒度合同，不冒充原文28条完整规则或7类judge覆盖门。检索充分性本身由外部可信judge提供，本地不生成判断。  执行框架与自改进 检索归因与受控修复 Agent 运行流程与自进化：改的是哪一层 能把Harness²无rubric的选择器直接当AskALCF的归因核验器吗？ 不能。Harness²比较开放执行行为并匿名选择已有产物；AskALCF用独立回答／检索证据、冻结专家归因和target/control实验定位修复对象。执行对照是共同点，参考标签和判断对象不同。 教学例：看到两个回复文本不同不能判定全库缺文档；还要运行回答盲的corpus充分性探针。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-210beb35d5ff16ae">能把Harness²无rubric的选择器直接当AskALCF的归因核验器吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaskalcf-protocol">AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Argonne National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。Harness²比较开放执行行为并匿名选择已有产物；AskALCF用独立回答／检索证据、冻结专家归因和target/control实验定位修复对象。执行对照是共同点，参考标签和判断对象不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：看到两个回复文本不同不能判定全库缺文档；还要运行回答盲的corpus充分性探针。</p>
<p class="ar-learning-sources">依据：结果、负控与边界、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15700v1">原论文</a> · <a href="../../../../agent-research/2611.15700-askalcf-protocol/">实现解读</a> · <a href="#qa-210beb35d5ff16ae">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:askalcf-protocol" data-paper-title="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support Agent Argonne National Laboratory 2026-11-11 技术支持系统答错后，直接改提示或补知识容易修错对象。AskALCF把生产RAG问答、知识PR撰写、日志归因和工单处理连成受人审控制的闭环；“自改进”主要指harness规则、提示和知识，不是模型权重RL。回答层看正确性、忠实性、引用与完整性；检索层必须看不到生成回答，分别判断生产top-k是否充分、全库是否存在足够文档。两范围充分性之后，有序规则把失败归为knowledge、retrieval、prompt、model、tools_mcp，并保留no_failure和unknown。 成本过高且私有资源不可得，完整实验不复现（审查 DONE）；component_only／L1确定性协议机制。本地不运行RAG、Agent judge、HPC服务或私有支持日志；不训练模型权重。完整生产／API实验高成本不复现（审查 DONE）。two_scope_sufficiency真的调用两次外部evaluator，只传question、passages、scope，不传生成回答或gold。Evidence是bool／unknown信号；route实现7种粗粒度合同，不冒充原文28条完整规则或7类judge覆盖门。检索充分性本身由外部可信judge提供，本地不生成判断。  执行框架与自改进 检索归因与受控修复 Agent 运行流程与自进化：改的是哪一层 null净变化为零，为何还需保存逐题翻转和缓存revision？ 等量正反翻转可抵消均值，却不代表无随机噪声。扩展缓存还要依query、模型、提示和corpus等revision失效；null需要真实冷缓存调用。局部noise gate不是显著性检验，最终ship仍是显式人审。 教学例：before为错／对，null为对／错，均值没变但有两次翻转；不应把一次修复增益当可靠效果。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-0d0c6bdfc1989eeb">null净变化为零，为何还需保存逐题翻转和缓存revision？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaskalcf-protocol">AskALCF: A Self-Improving Agentic System for Intelligent HPC User Support</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Argonne National Laboratory</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>等量正反翻转可抵消均值，却不代表无随机噪声。扩展缓存还要依query、模型、提示和corpus等revision失效；null需要真实冷缓存调用。局部noise gate不是显著性检验，最终ship仍是显式人审。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：before为错／对，null为对／错，均值没变但有两次翻转；不应把一次修复增益当可靠效果。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15700v1">原论文</a> · <a href="../../../../agent-research/2611.15700-askalcf-protocol/">实现解读</a> · <a href="#qa-0d0c6bdfc1989eeb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:multiloop" data-paper-title="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks Agent Tel Aviv University 2026-11-11 同样的底层模型，提示、工具、子Agent通信和终止策略不同，效果也可能不同。MULTILOOP检验自动coding agent能否从执行轨迹中诊断并修复多Agent系统：优化器读取训练分数、orchestrator／subagent全部轨迹以及既往代码改动，更新harness，重新评估后继续。正文§1明确不是提出新的优化策略，而是研究已有harness优化方法在多Agent场景的能力边界。实验证据尤其值得注意：大部分提升来自更好的提示和工具使用，而关键编排故障未消失。 完整实验成本过高，不复现（审查 DONE）。review_only：仅资料收录。完整实验成本过高，不复现（审查 DONE）。论文明确是现有优化范式在多Agent场景的实证case study，不制造通用loop组件冒充新算法。仅收录固定v1方法、成本、错误分类、原图和双语学习材料。未实现Antigravity coding optimizer、Gemini actor、DeepSearchQA bridge、网页/PDF工具或harness搜索；没有runtime、机制metrics或GPU收据。若未来正式实现，模型选择仅可使用validation，不能为了挑harness反复读取test。  Harness 与自我改进 多Agent编排诊断 Agent 运行流程与自进化：改的是哪一层 MULTILOOP是否提出了新的多Agent优化算法？ 正文明确不是新优化策略，而是将已有自动harness优化范式用于多Agent信息检索的实证研究。贡献包括真实结果和失败分类，不能用通用for-loop冒称实现新算法。 教学例：把现有代码优化器接到多Agent轨迹上值得研究，但一个空循环不等于复现其语义诊断。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-multiloop-809dc218" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2a1729302c7511dd">MULTILOOP是否提出了新的多Agent优化算法？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amultiloop">MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Tel Aviv University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>正文明确不是新优化策略，而是将已有自动harness优化范式用于多Agent信息检索的实证研究。贡献包括真实结果和失败分类，不能用通用for-loop冒称实现新算法。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把现有代码优化器接到多Agent轨迹上值得研究，但一个空循环不等于复现其语义诊断。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15754v1">原论文</a> · <a href="../../../../agent-research/2611.15754-multiloop/">实现解读</a> · <a href="#qa-2a1729302c7511dd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:multiloop" data-paper-title="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks Agent Tel Aviv University 2026-11-11 同样的底层模型，提示、工具、子Agent通信和终止策略不同，效果也可能不同。MULTILOOP检验自动coding agent能否从执行轨迹中诊断并修复多Agent系统：优化器读取训练分数、orchestrator／subagent全部轨迹以及既往代码改动，更新harness，重新评估后继续。正文§1明确不是提出新的优化策略，而是研究已有harness优化方法在多Agent场景的能力边界。实验证据尤其值得注意：大部分提升来自更好的提示和工具使用，而关键编排故障未消失。 完整实验成本过高，不复现（审查 DONE）。review_only：仅资料收录。完整实验成本过高，不复现（审查 DONE）。论文明确是现有优化范式在多Agent场景的实证case study，不制造通用loop组件冒充新算法。仅收录固定v1方法、成本、错误分类、原图和双语学习材料。未实现Antigravity coding optimizer、Gemini actor、DeepSearchQA bridge、网页/PDF工具或harness搜索；没有runtime、机制metrics或GPU收据。若未来正式实现，模型选择仅可使用validation，不能为了挑harness反复读取test。  Harness 与自我改进 多Agent编排诊断 Agent 运行流程与自进化：改的是哪一层 优化器除了当前分数，还需要看什么？ 需要完整orchestrator／subagent轨迹、工具输入输出以及历轮代码编辑和评测历史。分数告诉它哪里没成功，细节和历史才支持定位失误并避免反复试过的改动。 教学例：分数低不能区分子任务分错、检索范围漂移或最后答案合成错。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-9efb74d1acf6f006">优化器除了当前分数，还需要看什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amultiloop">MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Tel Aviv University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>需要完整orchestrator／subagent轨迹、工具输入输出以及历轮代码编辑和评测历史。分数告诉它哪里没成功，细节和历史才支持定位失误并避免反复试过的改动。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：分数低不能区分子任务分错、检索范围漂移或最后答案合成错。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15754v1">原论文</a> · <a href="../../../../agent-research/2611.15754-multiloop/">实现解读</a> · <a href="#qa-9efb74d1acf6f006">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:multiloop" data-paper-title="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks Agent Tel Aviv University 2026-11-11 同样的底层模型，提示、工具、子Agent通信和终止策略不同，效果也可能不同。MULTILOOP检验自动coding agent能否从执行轨迹中诊断并修复多Agent系统：优化器读取训练分数、orchestrator／subagent全部轨迹以及既往代码改动，更新harness，重新评估后继续。正文§1明确不是提出新的优化策略，而是研究已有harness优化方法在多Agent场景的能力边界。实验证据尤其值得注意：大部分提升来自更好的提示和工具使用，而关键编排故障未消失。 完整实验成本过高，不复现（审查 DONE）。review_only：仅资料收录。完整实验成本过高，不复现（审查 DONE）。论文明确是现有优化范式在多Agent场景的实证case study，不制造通用loop组件冒充新算法。仅收录固定v1方法、成本、错误分类、原图和双语学习材料。未实现Antigravity coding optimizer、Gemini actor、DeepSearchQA bridge、网页/PDF工具或harness搜索；没有runtime、机制metrics或GPU收据。若未来正式实现，模型选择仅可使用validation，不能为了挑harness反复读取test。  Harness 与自我改进 多Agent编排诊断 Agent 运行流程与自进化：改的是哪一层 MULTILOOP变好是否等于HarnessLens式可归因编排修复？ 不等于。MULTILOOP多数收益来自提示和工具，编排故障仍在；HarnessLens强调行为相关任务上的配对验证与归因门。总体涨分不能单独证明某种结构修复有效。 教学例：把搜索提示写清楚提高总分，也可能完全没有改善子任务分配。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-883812c474339799">MULTILOOP变好是否等于HarnessLens式可归因编排修复？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amultiloop">MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Tel Aviv University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不等于。MULTILOOP多数收益来自提示和工具，编排故障仍在；HarnessLens强调行为相关任务上的配对验证与归因门。总体涨分不能单独证明某种结构修复有效。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把搜索提示写清楚提高总分，也可能完全没有改善子任务分配。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15754v1">原论文</a> · <a href="../../../../agent-research/2611.15754-multiloop/">实现解读</a> · <a href="#qa-883812c474339799">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:multiloop" data-paper-title="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks Agent Tel Aviv University 2026-11-11 同样的底层模型，提示、工具、子Agent通信和终止策略不同，效果也可能不同。MULTILOOP检验自动coding agent能否从执行轨迹中诊断并修复多Agent系统：优化器读取训练分数、orchestrator／subagent全部轨迹以及既往代码改动，更新harness，重新评估后继续。正文§1明确不是提出新的优化策略，而是研究已有harness优化方法在多Agent场景的能力边界。实验证据尤其值得注意：大部分提升来自更好的提示和工具使用，而关键编排故障未消失。 完整实验成本过高，不复现（审查 DONE）。review_only：仅资料收录。完整实验成本过高，不复现（审查 DONE）。论文明确是现有优化范式在多Agent场景的实证case study，不制造通用loop组件冒充新算法。仅收录固定v1方法、成本、错误分类、原图和双语学习材料。未实现Antigravity coding optimizer、Gemini actor、DeepSearchQA bridge、网页/PDF工具或harness搜索；没有runtime、机制metrics或GPU收据。若未来正式实现，模型选择仅可使用validation，不能为了挑harness反复读取test。  Harness 与自我改进 多Agent编排诊断 Agent 运行流程与自进化：改的是哪一层 训练只用10道题，为什么仍判完整实验高成本？ 每题涉及多个真实检索Agent及长工具轨迹；原文单轮10题也花104–213美元，890测试题双次评估花数千至上万美元。样本数不是模型调用成本。 教学例：10道每题并行几十次搜索的任务，可能比上千个CPU算术样例贵得多。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-4bff878ff793a916">训练只用10道题，为什么仍判完整实验高成本？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amultiloop">MULTILOOP: Evolving Multi-Agent Harnesses for Complex Information-Seeking Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Tel Aviv University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>每题涉及多个真实检索Agent及长工具轨迹；原文单轮10题也花104–213美元，890测试题双次评估花数千至上万美元。样本数不是模型调用成本。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：10道每题并行几十次搜索的任务，可能比上千个CPU算术样例贵得多。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.15754v1">原论文</a> · <a href="../../../../agent-research/2611.15754-multiloop/">实现解读</a> · <a href="#qa-4bff878ff793a916">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:prodpilot-protocol" data-paper-title="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects Agent Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University 2026-11-11 AI生成应用能在本地运行，不代表生产配置正确。ProdPilot用五层MCP系统识别技术栈、审计、修复、评分门控和部署。50条规则中28条是固定模板、16条从项目取值、6条由IDE Agent生成，所以88%的规则种类不需要模型写内容；它不意味着88%的项目可无模型部署。Node／Express与React／Vite采用不同blueprint，无法识别或存在歧义时不猜。修复合同限制可改文件／位置与必须不变的内容。不论静态、参数化还是委派生成，回报“已修复”只算声明，必须重跑原checker。 高成本完整实验不复现（审查 DONE）；component_only／L1 CPU修复与部署门合同。本地只在内存文件映射上调用真实checker／fix回调，不连接云、Docker、GitHub或IDE模型；不是完整MCP服务器或生产部署复现。Rule显式区分static／parametric／delegated，持有真正执行的check与可选fix回调及可改文件集。repair传递项目副本，拒绝越界改动，checker失败不接受；回归和异常不改变原快照。没有fix回调就转人工，不伪造模型动作。任一规则输出非bool／None或异常记error，None为不适用，不算通过。  执行框架与自改进 独立校验与部署门 Agent 运行流程与自进化：改的是哪一层 ProdPilot的88%不需要模型，能说88%的应用自动部署成功吗？ 不能。28静态加16参数化占50条规则的88%，是规则种类占比。项目可能同时触发委派规则或其他部署失败；还需原checker和部署门逐项验证。 教学例：同一项目只要仍有一个未修复P0，其他49条都通过也不能由模型概率把它放行。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-prodpilot-protocol-994d6dfd" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-af1a9203943c43f2">ProdPilot的88%不需要模型，能说88%的应用自动部署成功吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprodpilot-protocol">ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。28静态加16参数化占50条规则的88%，是规则种类占比。项目可能同时触发委派规则或其他部署失败；还需原checker和部署门逐项验证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：同一项目只要仍有一个未修复P0，其他49条都通过也不能由模型概率把它放行。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.17381v1">原论文</a> · <a href="../../../../agent-research/2611.17381-prodpilot-protocol/">实现解读</a> · <a href="#qa-af1a9203943c43f2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:prodpilot-protocol" data-paper-title="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects Agent Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University 2026-11-11 AI生成应用能在本地运行，不代表生产配置正确。ProdPilot用五层MCP系统识别技术栈、审计、修复、评分门控和部署。50条规则中28条是固定模板、16条从项目取值、6条由IDE Agent生成，所以88%的规则种类不需要模型写内容；它不意味着88%的项目可无模型部署。Node／Express与React／Vite采用不同blueprint，无法识别或存在歧义时不猜。修复合同限制可改文件／位置与必须不变的内容。不论静态、参数化还是委派生成，回报“已修复”只算声明，必须重跑原checker。 高成本完整实验不复现（审查 DONE）；component_only／L1 CPU修复与部署门合同。本地只在内存文件映射上调用真实checker／fix回调，不连接云、Docker、GitHub或IDE模型；不是完整MCP服务器或生产部署复现。Rule显式区分static／parametric／delegated，持有真正执行的check与可选fix回调及可改文件集。repair传递项目副本，拒绝越界改动，checker失败不接受；回归和异常不改变原快照。没有fix回调就转人工，不伪造模型动作。任一规则输出非bool／None或异常记error，None为不适用，不算通过。  执行框架与自改进 独立校验与部署门 Agent 运行流程与自进化：改的是哪一层 fix回调返回了新文件，为什么仍可能需要回滚？ 回报和改文件都不是验收。原违规checker必须通过，全量审计还必须保持此前通过的规则不回归；越界改动或异常也不能接受。每问题至多3次、每run至多5cycle限制重试。 教学例：新增health端点却破坏原有security middleware时，应恢复修改前快照并交人工，而非把health成功加一。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-7cbd8031970364e5">fix回调返回了新文件，为什么仍可能需要回滚？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprodpilot-protocol">ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>回报和改文件都不是验收。原违规checker必须通过，全量审计还必须保持此前通过的规则不回归；越界改动或异常也不能接受。每问题至多3次、每run至多5cycle限制重试。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：新增health端点却破坏原有security middleware时，应恢复修改前快照并交人工，而非把health成功加一。</p>
<p class="ar-learning-sources">依据：背景与主要改动、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.17381v1">原论文</a> · <a href="../../../../agent-research/2611.17381-prodpilot-protocol/">实现解读</a> · <a href="#qa-7cbd8031970364e5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:prodpilot-protocol" data-paper-title="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects Agent Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University 2026-11-11 AI生成应用能在本地运行，不代表生产配置正确。ProdPilot用五层MCP系统识别技术栈、审计、修复、评分门控和部署。50条规则中28条是固定模板、16条从项目取值、6条由IDE Agent生成，所以88%的规则种类不需要模型写内容；它不意味着88%的项目可无模型部署。Node／Express与React／Vite采用不同blueprint，无法识别或存在歧义时不猜。修复合同限制可改文件／位置与必须不变的内容。不论静态、参数化还是委派生成，回报“已修复”只算声明，必须重跑原checker。 高成本完整实验不复现（审查 DONE）；component_only／L1 CPU修复与部署门合同。本地只在内存文件映射上调用真实checker／fix回调，不连接云、Docker、GitHub或IDE模型；不是完整MCP服务器或生产部署复现。Rule显式区分static／parametric／delegated，持有真正执行的check与可选fix回调及可改文件集。repair传递项目副本，拒绝越界改动，checker失败不接受；回归和异常不改变原快照。没有fix回调就转人工，不伪造模型动作。任一规则输出非bool／None或异常记error，None为不适用，不算通过。  执行框架与自改进 独立校验与部署门 Agent 运行流程与自进化：改的是哪一层 ProdPilot与Harness²的执行证据可互相替代吗？ 不能。ProdPilot面向特定生产规则和独立checker，通过并不保证覆盖外漏洞；Harness²在没有答案rubric时比较执行产物和harness行为。前者是规则验证，后者不是同一个安全证明。 教学例：应用通过已登记的health规则，不表示业务权限逻辑无漏洞，也不等于开放任务回答更好。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-938c5115724fa81f">ProdPilot与Harness²的执行证据可互相替代吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprodpilot-protocol">ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。ProdPilot面向特定生产规则和独立checker，通过并不保证覆盖外漏洞；Harness²在没有答案rubric时比较执行产物和harness行为。前者是规则验证，后者不是同一个安全证明。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：应用通过已登记的health规则，不表示业务权限逻辑无漏洞，也不等于开放任务回答更好。</p>
<p class="ar-learning-sources">依据：结果、负控与边界、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.17381v1">原论文</a> · <a href="../../../../agent-research/2611.17381-prodpilot-protocol/">实现解读</a> · <a href="#qa-938c5115724fa81f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:prodpilot-protocol" data-paper-title="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects Agent Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University 2026-11-11 AI生成应用能在本地运行，不代表生产配置正确。ProdPilot用五层MCP系统识别技术栈、审计、修复、评分门控和部署。50条规则中28条是固定模板、16条从项目取值、6条由IDE Agent生成，所以88%的规则种类不需要模型写内容；它不意味着88%的项目可无模型部署。Node／Express与React／Vite采用不同blueprint，无法识别或存在歧义时不猜。修复合同限制可改文件／位置与必须不变的内容。不论静态、参数化还是委派生成，回报“已修复”只算声明，必须重跑原checker。 高成本完整实验不复现（审查 DONE）；component_only／L1 CPU修复与部署门合同。本地只在内存文件映射上调用真实checker／fix回调，不连接云、Docker、GitHub或IDE模型；不是完整MCP服务器或生产部署复现。Rule显式区分static／parametric／delegated，持有真正执行的check与可选fix回调及可改文件集。repair传递项目副本，拒绝越界改动，checker失败不接受；回归和异常不改变原快照。没有fix回调就转人工，不伪造模型动作。任一规则输出非bool／None或异常记error，None为不适用，不算通过。  执行框架与自改进 独立校验与部署门 Agent 运行流程与自进化：改的是哪一层 本地gated_deploy返回handle或抛异常，能直接判部署成功或从未部署吗？ 都不能。handle返回只说明deploy回调返回，仍需smoke；调用中断可能已有外部副作用，必须保留attempt并记unknown。局部接口不含云或概率模型，完整684部署实验高成本不复现。 教学例：创建服务后网络超时，不能宣称deployed=false再盲目重试创建；应先核实外部状态。 2026-11-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-3f43522c33b3a7ec">本地gated_deploy返回handle或抛异常，能直接判部署成功或从未部署吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprodpilot-protocol">ProdPilot: A Layered Model Context Protocol System for Automated Production Readiness and Deployment of Vibe-Coded Projects</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-18 · Artificial Intelligence Technology Centre (AITeC) / Shifa Tameer-e-Millat University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>都不能。handle返回只说明deploy回调返回，仍需smoke；调用中断可能已有外部副作用，必须保留attempt并记unknown。局部接口不含云或概率模型，完整684部署实验高成本不复现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：创建服务后网络超时，不能宣称deployed=false再盲目重试创建；应先核实外部状态。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.17381v1">原论文</a> · <a href="../../../../agent-research/2611.17381-prodpilot-protocol/">实现解读</a> · <a href="#qa-3f43522c33b3a7ec">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:fgse" data-paper-title="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents Agent Nanyang Technological University 2026-11-10 一次经验修复能帮助当前任务，却可能在边界任务有害，或破坏旧技能。FGSE 将更新表示为带前提、行为、预期效果和 verifier 的假设，先在临时状态上跑迁移、定向证伪和归档回归探针，再 commit/refine/reject。风险集中于可分离子范围时允许一次前提细化；它不是“成功经验一律记住”。 完整实验成本过高，不复现（审查 DONE）。本地交付纯 CPU 经验准入门控，输入外部 verifier 的成对记录；不生成 Agent、探针或正确答案，不把门控通过率当任务成功率。Probe 保存同一探针在原状态/临时状态的有限分数及预期效果布尔值；不保存 gold answer。commitment_gate() 按 Eq.7–9 计算并返回三统计量和决定。调用者必须实际取得成对 verifier 结果；这里既没有 actor callback，也没有把预设分数冒充模型执行。  自进化与技能优化 证伪与回归保护 Agent 运行流程与自进化：改的是哪一层 FGSE 为什么不能把修好当前任务的经验立即写进长期记忆？ 当前任务增益没有覆盖迁移、边界反例和旧技能。FGSE 要在临时状态上分别测这些风险，再决定写入、一次细化或拒绝；只有原任务成功不足以支持持久化。 教学例：某工具报错时“始终重试”修好一次瞬时故障，但在付款已成功、回执丢失时可能重复扣款。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-fgse-8827308e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-b87a05e8dde9793b">FGSE 为什么不能把修好当前任务的经验立即写进长期记忆？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afgse">When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Nanyang Technological University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>当前任务增益没有覆盖迁移、边界反例和旧技能。FGSE 要在临时状态上分别测这些风险，再决定写入、一次细化或拒绝；只有原任务成功不足以支持持久化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：某工具报错时“始终重试”修好一次瞬时故障，但在付款已成功、回执丢失时可能重复扣款。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14326">原论文</a> · <a href="../../../../agent-research/2611.14326-fgse/">实现解读</a> · <a href="#qa-b87a05e8dde9793b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:fgse" data-paper-title="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents Agent Nanyang Technological University 2026-11-10 一次经验修复能帮助当前任务，却可能在边界任务有害，或破坏旧技能。FGSE 将更新表示为带前提、行为、预期效果和 verifier 的假设，先在临时状态上跑迁移、定向证伪和归档回归探针，再 commit/refine/reject。风险集中于可分离子范围时允许一次前提细化；它不是“成功经验一律记住”。 完整实验成本过高，不复现（审查 DONE）。本地交付纯 CPU 经验准入门控，输入外部 verifier 的成对记录；不生成 Agent、探针或正确答案，不把门控通过率当任务成功率。Probe 保存同一探针在原状态/临时状态的有限分数及预期效果布尔值；不保存 gold answer。commitment_gate() 按 Eq.7–9 计算并返回三统计量和决定。调用者必须实际取得成对 verifier 结果；这里既没有 actor callback，也没有把预设分数冒充模型执行。  自进化与技能优化 证伪与回归保护 Agent 运行流程与自进化：改的是哪一层 FGSE 中 verifier 分数没有下降，为什么仍可能计作证伪失败？ 证伪事件是分数下降超过容忍量，或者预期效果不成立，两者取或。一个标量分数可能未反映假设宣称的行为效果，所以不能只看 delta；回归损伤又用单独归档集合的负增益均值。 教学例：前后分数都为0.8，但“必须确认收件人后发送”的预期效果为false，仍增加证伪失败率。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-89be0aa6ad5bc1f4">FGSE 中 verifier 分数没有下降，为什么仍可能计作证伪失败？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afgse">When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Nanyang Technological University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>证伪事件是分数下降超过容忍量，或者预期效果不成立，两者取或。一个标量分数可能未反映假设宣称的行为效果，所以不能只看 delta；回归损伤又用单独归档集合的负增益均值。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：前后分数都为0.8，但“必须确认收件人后发送”的预期效果为false，仍增加证伪失败率。</p>
<p class="ar-learning-sources">依据：核心公式、结果、负控与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14326">原论文</a> · <a href="../../../../agent-research/2611.14326-fgse/">实现解读</a> · <a href="#qa-89be0aa6ad5bc1f4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:fgse" data-paper-title="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents Agent Nanyang Technological University 2026-11-10 一次经验修复能帮助当前任务，却可能在边界任务有害，或破坏旧技能。FGSE 将更新表示为带前提、行为、预期效果和 verifier 的假设，先在临时状态上跑迁移、定向证伪和归档回归探针，再 commit/refine/reject。风险集中于可分离子范围时允许一次前提细化；它不是“成功经验一律记住”。 完整实验成本过高，不复现（审查 DONE）。本地交付纯 CPU 经验准入门控，输入外部 verifier 的成对记录；不生成 Agent、探针或正确答案，不把门控通过率当任务成功率。Probe 保存同一探针在原状态/临时状态的有限分数及预期效果布尔值；不保存 gold answer。commitment_gate() 按 Eq.7–9 计算并返回三统计量和决定。调用者必须实际取得成对 verifier 结果；这里既没有 actor callback，也没有把预设分数冒充模型执行。  自进化与技能优化 证伪与回归保护 Agent 运行流程与自进化：改的是哪一层 FGSE 与 PASE 都会拒绝更新，为何不能合成同一个“验证分更高就接受”规则？ PASE 的本地合同是 held-out validation 严格改善；FGSE 将迁移收益、定向证伪失败和旧任务损伤分成三个门。平均收益为正也可能掩盖小范围危险，不能用收益门替代另外两门。 教学例：九题各进步一点、一题造成严重副作用，平均分可能变高；FGSE 仍可因证伪或回归超阈值拒绝。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-966f9b34d9384f57">FGSE 与 PASE 都会拒绝更新，为何不能合成同一个“验证分更高就接受”规则？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afgse">When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Nanyang Technological University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>PASE 的本地合同是 held-out validation 严格改善；FGSE 将迁移收益、定向证伪失败和旧任务损伤分成三个门。平均收益为正也可能掩盖小范围危险，不能用收益门替代另外两门。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：九题各进步一点、一题造成严重副作用，平均分可能变高；FGSE 仍可因证伪或回归超阈值拒绝。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14326">原论文</a> · <a href="../../../../agent-research/2611.14326-fgse/">实现解读</a> · <a href="#qa-966f9b34d9384f57">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:fgse" data-paper-title="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents Agent Nanyang Technological University 2026-11-10 一次经验修复能帮助当前任务，却可能在边界任务有害，或破坏旧技能。FGSE 将更新表示为带前提、行为、预期效果和 verifier 的假设，先在临时状态上跑迁移、定向证伪和归档回归探针，再 commit/refine/reject。风险集中于可分离子范围时允许一次前提细化；它不是“成功经验一律记住”。 完整实验成本过高，不复现（审查 DONE）。本地交付纯 CPU 经验准入门控，输入外部 verifier 的成对记录；不生成 Agent、探针或正确答案，不把门控通过率当任务成功率。Probe 保存同一探针在原状态/临时状态的有限分数及预期效果布尔值；不保存 gold answer。commitment_gate() 按 Eq.7–9 计算并返回三统计量和决定。调用者必须实际取得成对 verifier 结果；这里既没有 actor callback，也没有把预设分数冒充模型执行。  自进化与技能优化 证伪与回归保护 Agent 运行流程与自进化：改的是哪一层 本地 commitment_gate 通过，是否获得 FGSE 论文的泛化置信保证？ 没有。本地执行 Eq.7–9 经验统计，不实现置信界定理的独立新探针采样、有限假设集控制或前提细化。外部传入的记录也必须来自真实成对 verifier 执行，不能将人工夹具解释为 Agent 改进。 教学例：反复在同十个开发探针上调到通过，并不等于在新的边界任务上有相同失败率。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-a25426ec888d0801">本地 commitment_gate 通过，是否获得 FGSE 论文的泛化置信保证？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afgse">When Should Agents Remember? Falsification-Gated Self-Evolution for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Nanyang Technological University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>没有。本地执行 Eq.7–9 经验统计，不实现置信界定理的独立新探针采样、有限假设集控制或前提细化。外部传入的记录也必须来自真实成对 verifier 执行，不能将人工夹具解释为 Agent 改进。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：反复在同十个开发探针上调到通过，并不等于在新的边界任务上有相同失败率。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14326">原论文</a> · <a href="../../../../agent-research/2611.14326-fgse/">实现解读</a> · <a href="#qa-a25426ec888d0801">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:pase" data-paper-title="Program-Aided Patchable Skill Evolution" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Program-Aided Patchable Skill Evolution Agent Northeastern University, Shenyang, China 2026-11-10 纯自然语言技能把策略和具体程序操作混在一起，局部修复常要求重写整份说明。PASE 让技能保留描述性知识，同时关联可独立编辑的程序；从成败轨迹提出 patch 后，以独立 validation 判断是否保留。程序化不是删除高层策略，也不意味着语法通过就能完成任务。 完整长 rollout grid 成本过高，不复现（审查 DONE）；本地交付纯 CPU 补丁事务与 validation 接受合同，不包含模型 proposer、未知程序执行或表格求解 Agent。ProgramSkill 保存独立说明和程序，AST 仅检查语法，不执行源码。ProgramPatch 指定目标 ID、原程序 SHA256 和替换内容，拒绝过期或错目标。apply_validated_patch() 输入外部已经测得的 validation 分数，严格改善才返回新不可变对象，否则返回原对象。组件不创建 callback 假 actor，不读取测试答案，也不把人工分数宣称为真实任务执行。  自进化与技能优化 程序化技能与补丁事务 Agent 运行流程与自进化：改的是哪一层 PASE 为何保留自然语言技能，而不把所有知识都改写成程序？ 程序适合精确、重复的过程逻辑，但高层策略、适用范围和描述性经验未必适合完全形式化。PASE 让两种表示配对并独立编辑，减少修复一处实现时重写整份策略。 教学例：程序负责按列删除匹配行，技能说明保留“先确认表头及合并单元格”的使用条件。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-pase-9ff788f2" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-a49f6d3ef97b98cc">PASE 为何保留自然语言技能，而不把所有知识都改写成程序？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apase">Program-Aided Patchable Skill Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Northeastern University, Shenyang, China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>程序适合精确、重复的过程逻辑，但高层策略、适用范围和描述性经验未必适合完全形式化。PASE 让两种表示配对并独立编辑，减少修复一处实现时重写整份策略。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：程序负责按列删除匹配行，技能说明保留“先确认表头及合并单元格”的使用条件。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14019">原论文</a> · <a href="../../../../agent-research/2611.14019-pase/">实现解读</a> · <a href="#qa-a49f6d3ef97b98cc">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:pase" data-paper-title="Program-Aided Patchable Skill Evolution" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Program-Aided Patchable Skill Evolution Agent Northeastern University, Shenyang, China 2026-11-10 纯自然语言技能把策略和具体程序操作混在一起，局部修复常要求重写整份说明。PASE 让技能保留描述性知识，同时关联可独立编辑的程序；从成败轨迹提出 patch 后，以独立 validation 判断是否保留。程序化不是删除高层策略，也不意味着语法通过就能完成任务。 完整长 rollout grid 成本过高，不复现（审查 DONE）；本地交付纯 CPU 补丁事务与 validation 接受合同，不包含模型 proposer、未知程序执行或表格求解 Agent。ProgramSkill 保存独立说明和程序，AST 仅检查语法，不执行源码。ProgramPatch 指定目标 ID、原程序 SHA256 和替换内容，拒绝过期或错目标。apply_validated_patch() 输入外部已经测得的 validation 分数，严格改善才返回新不可变对象，否则返回原对象。组件不创建 callback 假 actor，不读取测试答案，也不把人工分数宣称为真实任务执行。  自进化与技能优化 程序化技能与补丁事务 Agent 运行流程与自进化：改的是哪一层 本地 PASE 为何同时要求原程序 hash 匹配和 validation 严格改善？ Hash 匹配是本地事务保护，防止把旧 patch 应用到已变化的程序；strict validation 改善对应论文的接受判据。前者不验证效果，后者也不能修复错目标或过期修改；持平必须回滚。 教学例：patch针对v1的数组索引，但程序已经改成v2的字典查询；即使附带更高旧验证分，也不应盲目覆盖。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-a1fa19c7b1354496">本地 PASE 为何同时要求原程序 hash 匹配和 validation 严格改善？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apase">Program-Aided Patchable Skill Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Northeastern University, Shenyang, China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Hash 匹配是本地事务保护，防止把旧 patch 应用到已变化的程序；strict validation 改善对应论文的接受判据。前者不验证效果，后者也不能修复错目标或过期修改；持平必须回滚。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：patch针对v1的数组索引，但程序已经改成v2的字典查询；即使附带更高旧验证分，也不应盲目覆盖。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14019">原论文</a> · <a href="../../../../agent-research/2611.14019-pase/">实现解读</a> · <a href="#qa-a1fa19c7b1354496">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:pase" data-paper-title="Program-Aided Patchable Skill Evolution" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Program-Aided Patchable Skill Evolution Agent Northeastern University, Shenyang, China 2026-11-10 纯自然语言技能把策略和具体程序操作混在一起，局部修复常要求重写整份说明。PASE 让技能保留描述性知识，同时关联可独立编辑的程序；从成败轨迹提出 patch 后，以独立 validation 判断是否保留。程序化不是删除高层策略，也不意味着语法通过就能完成任务。 完整长 rollout grid 成本过高，不复现（审查 DONE）；本地交付纯 CPU 补丁事务与 validation 接受合同，不包含模型 proposer、未知程序执行或表格求解 Agent。ProgramSkill 保存独立说明和程序，AST 仅检查语法，不执行源码。ProgramPatch 指定目标 ID、原程序 SHA256 和替换内容，拒绝过期或错目标。apply_validated_patch() 输入外部已经测得的 validation 分数，严格改善才返回新不可变对象，否则返回原对象。组件不创建 callback 假 actor，不读取测试答案，也不把人工分数宣称为真实任务执行。  自进化与技能优化 程序化技能与补丁事务 Agent 运行流程与自进化：改的是哪一层 PASE 关联了可执行程序，是否就与 ReTrace 一样没有运行时 Planner？ 不一定。PASE 的 Agent 仍可决定何时调用关联程序，程序化技能不消除推理控制；ReTrace 则把下一步选择显式编译为有序 guard。是否存在可执行代码与谁选择下一步是两条轴。 教学例：LLM每轮决定是否调用“清洗表格”函数仍是模型控制；根据已观测状态选第一个guard才是代码分派。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-03a68778c81ae633">PASE 关联了可执行程序，是否就与 ReTrace 一样没有运行时 Planner？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apase">Program-Aided Patchable Skill Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Northeastern University, Shenyang, China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不一定。PASE 的 Agent 仍可决定何时调用关联程序，程序化技能不消除推理控制；ReTrace 则把下一步选择显式编译为有序 guard。是否存在可执行代码与谁选择下一步是两条轴。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：LLM每轮决定是否调用“清洗表格”函数仍是模型控制；根据已观测状态选第一个guard才是代码分派。</p>
<p class="ar-learning-sources">依据：背景与主要改动、结果、负控与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14019">原论文</a> · <a href="../../../../agent-research/2611.14019-pase/">实现解读</a> · <a href="#qa-03a68778c81ae633">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:pase" data-paper-title="Program-Aided Patchable Skill Evolution" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Program-Aided Patchable Skill Evolution Agent Northeastern University, Shenyang, China 2026-11-10 纯自然语言技能把策略和具体程序操作混在一起，局部修复常要求重写整份说明。PASE 让技能保留描述性知识，同时关联可独立编辑的程序；从成败轨迹提出 patch 后，以独立 validation 判断是否保留。程序化不是删除高层策略，也不意味着语法通过就能完成任务。 完整长 rollout grid 成本过高，不复现（审查 DONE）；本地交付纯 CPU 补丁事务与 validation 接受合同，不包含模型 proposer、未知程序执行或表格求解 Agent。ProgramSkill 保存独立说明和程序，AST 仅检查语法，不执行源码。ProgramPatch 指定目标 ID、原程序 SHA256 和替换内容，拒绝过期或错目标。apply_validated_patch() 输入外部已经测得的 validation 分数，严格改善才返回新不可变对象，否则返回原对象。组件不创建 callback 假 actor，不读取测试答案，也不把人工分数宣称为真实任务执行。  自进化与技能优化 程序化技能与补丁事务 Agent 运行流程与自进化：改的是哪一层 PASE 组件对替换程序做 AST 解析，为什么仍不把它算作任务执行或安全验收？ AST 只说明语法可解析，不说明逻辑正确、无副作用或能处理真实表格。组件不执行未知程序，validation 分由外部测量提供；源中含raise仍可语法有效，但不能由此宣称任务成功。 教学例：`raise RuntimeError()`语法正确且会立即失败；静态补丁测试应允许解析却不运行它。 2026-11-11">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-1fb6ad18bd2dd484">PASE 组件对替换程序做 AST 解析，为什么仍不把它算作任务执行或安全验收？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apase">Program-Aided Patchable Skill Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-11 · Northeastern University, Shenyang, China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>AST 只说明语法可解析，不说明逻辑正确、无副作用或能处理真实表格。组件不执行未知程序，validation 分由外部测量提供；源中含raise仍可语法有效，但不能由此宣称任务成功。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：`raise RuntimeError()`语法正确且会立即失败；静态补丁测试应允许解析却不运行它。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、结果、负控与边界、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.14019">原论文</a> · <a href="../../../../agent-research/2611.14019-pase/">实现解读</a> · <a href="#qa-1fb6ad18bd2dd484">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:verified-quantum-wiki" data-paper-title="Discovering formally verified quantum programs with AI" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Discovering formally verified quantum programs with AI Agent Google DeepMind 2026-11-06 量子程序的复杂度可能远超经典模拟能力，靠若干数值样例无法证明一般正确性。研究者先在量子 Hoare 逻辑（QHL）库中冻结正确性与资源规范，异构 LLM 团队搜索程序和 Lean 证明。论文不固定团队内部模型、框架或分工；共享的是规范、外部验证与协作协议（§1.1–1.2、附录 A–C）。团队本地通过 Lean 不等于可接纳成果。 完整实验仍为成本过高，不复现（审查 DONE）。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。2026-11-29 已核实作者公开量子 Lean 库、题目规范和解的源码；源码可读不等于本地验证完成。完整实验仍为成本过高，不复现（审查 DONE）。Solution 显式携带冻结规范摘要、候选 artifact 摘要、成本口径、精确成本及代码大小。  Harness 与自我改进 形式验证 跨团队共享 wiki Agent 运行流程与自进化：改的是哪一层 团队说自己的 Lean 文件编译通过，为什么还不能直接写入共享 wiki？ 团队可修改自己的工作区，可能连定理、依赖定义或允许公理一起改掉。本篇将提交放到独立干净沙箱，用 Comparator 对照冻结规范，确认证明没有偷换问题且资源定理等于申报成本，再决定是否合并。 教学例：原题要求所有输入满足性质，团队把定理改成只对零输入成立。文件可能编译，但 target_theorems_match 应为 false，不能因成本下降 90% 就接纳。 2026-11-09">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-verified-quantum-wiki-13281631" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-9c80b7b87afe0152">团队说自己的 Lean 文件编译通过，为什么还不能直接写入共享 wiki？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Averified-quantum-wiki">Discovering formally verified quantum programs with AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-09 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>团队可修改自己的工作区，可能连定理、依赖定义或允许公理一起改掉。本篇将提交放到独立干净沙箱，用 Comparator 对照冻结规范，确认证明没有偷换问题且资源定理等于申报成本，再决定是否合并。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：原题要求所有输入满足性质，团队把定理改成只对零输入成立。文件可能编译，但 target_theorems_match 应为 false，不能因成本下降 90% 就接纳。</p>
<p class="ar-learning-sources">依据：背景与主要改动、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.09822v1">原论文</a> · <a href="../../../../agent-research/2611.09822-verified-quantum-wiki/">实现解读</a> · <a href="#qa-9c80b7b87afe0152">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:verified-quantum-wiki" data-paper-title="Discovering formally verified quantum programs with AI" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Discovering formally verified quantum programs with AI Agent Google DeepMind 2026-11-06 量子程序的复杂度可能远超经典模拟能力，靠若干数值样例无法证明一般正确性。研究者先在量子 Hoare 逻辑（QHL）库中冻结正确性与资源规范，异构 LLM 团队搜索程序和 Lean 证明。论文不固定团队内部模型、框架或分工；共享的是规范、外部验证与协作协议（§1.1–1.2、附录 A–C）。团队本地通过 Lean 不等于可接纳成果。 完整实验仍为成本过高，不复现（审查 DONE）。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。2026-11-29 已核实作者公开量子 Lean 库、题目规范和解的源码；源码可读不等于本地验证完成。完整实验仍为成本过高，不复现（审查 DONE）。Solution 显式携带冻结规范摘要、候选 artifact 摘要、成本口径、精确成本及代码大小。  Harness 与自我改进 形式验证 跨团队共享 wiki Agent 运行流程与自进化：改的是哪一层 默认 5% 成本门槛与 20% 代码缩短是 AND 还是 OR？ 通过外部重验证是共同前提；之后两个分支是 OR：成本至少下降 5%，或者代码至少缩短 20% 且成本严格下降。第二个分支不能只缩短代码而维持原成本。两项还必须比较同一冻结规范与成本口径。 教学例：从成本 100、长度 100 出发，(95,120) 可经第一分支接纳，(99,80) 可经第二分支接纳，(100,1) 仍拒绝。代码长度的单位由调用方固定，论文未指定字节或行。 2026-11-09">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-4c13a877a713728e">默认 5% 成本门槛与 20% 代码缩短是 AND 还是 OR？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Averified-quantum-wiki">Discovering formally verified quantum programs with AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-09 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>通过外部重验证是共同前提；之后两个分支是 OR：成本至少下降 5%，或者代码至少缩短 20% 且成本严格下降。第二个分支不能只缩短代码而维持原成本。两项还必须比较同一冻结规范与成本口径。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：从成本 100、长度 100 出发，(95,120) 可经第一分支接纳，(99,80) 可经第二分支接纳，(100,1) 仍拒绝。代码长度的单位由调用方固定，论文未指定字节或行。</p>
<p class="ar-learning-sources">依据：核心公式、结果、负控与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.09822v1">原论文</a> · <a href="../../../../agent-research/2611.09822-verified-quantum-wiki/">实现解读</a> · <a href="#qa-4c13a877a713728e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:verified-quantum-wiki" data-paper-title="Discovering formally verified quantum programs with AI" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Discovering formally verified quantum programs with AI Agent Google DeepMind 2026-11-06 量子程序的复杂度可能远超经典模拟能力，靠若干数值样例无法证明一般正确性。研究者先在量子 Hoare 逻辑（QHL）库中冻结正确性与资源规范，异构 LLM 团队搜索程序和 Lean 证明。论文不固定团队内部模型、框架或分工；共享的是规范、外部验证与协作协议（§1.1–1.2、附录 A–C）。团队本地通过 Lean 不等于可接纳成果。 完整实验仍为成本过高，不复现（审查 DONE）。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。2026-11-29 已核实作者公开量子 Lean 库、题目规范和解的源码；源码可读不等于本地验证完成。完整实验仍为成本过高，不复现（审查 DONE）。Solution 显式携带冻结规范摘要、候选 artifact 摘要、成本口径、精确成本及代码大小。  Harness 与自我改进 形式验证 跨团队共享 wiki Agent 运行流程与自进化：改的是哪一层 这套 wiki 接纳规则与按开发集准确率选择推理策略有什么根本区别？ 开发集策略选择比较有限样本的经验效果，需要测试隔离及不确定性分析；本篇对冻结形式规格证明正确性和成本后，再筛选足够大的改善。证明可以超出可模拟样本，但不能证明物理建模假设正确，也不能把事后协作归因变成因果实验。 教学例：一个策略在 95/100 道开发题答对不能证明所有输入正确；一个 QHL 定理证明全体满足前置条件的状态正确，却可能沿用遗漏某类门成本的规格。两者需要不同的外部审查。 2026-11-09">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-06cbf962e8b93e19">这套 wiki 接纳规则与按开发集准确率选择推理策略有什么根本区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Averified-quantum-wiki">Discovering formally verified quantum programs with AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-09 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>开发集策略选择比较有限样本的经验效果，需要测试隔离及不确定性分析；本篇对冻结形式规格证明正确性和成本后，再筛选足够大的改善。证明可以超出可模拟样本，但不能证明物理建模假设正确，也不能把事后协作归因变成因果实验。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个策略在 95/100 道开发题答对不能证明所有输入正确；一个 QHL 定理证明全体满足前置条件的状态正确，却可能沿用遗漏某类门成本的规格。两者需要不同的外部审查。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.09822v1">原论文</a> · <a href="../../../../agent-research/2611.09822-verified-quantum-wiki/">实现解读</a> · <a href="#qa-06cbf962e8b93e19">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:verified-quantum-wiki" data-paper-title="Discovering formally verified quantum programs with AI" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Discovering formally verified quantum programs with AI Agent Google DeepMind 2026-11-06 量子程序的复杂度可能远超经典模拟能力，靠若干数值样例无法证明一般正确性。研究者先在量子 Hoare 逻辑（QHL）库中冻结正确性与资源规范，异构 LLM 团队搜索程序和 Lean 证明。论文不固定团队内部模型、框架或分工；共享的是规范、外部验证与协作协议（§1.1–1.2、附录 A–C）。团队本地通过 Lean 不等于可接纳成果。 完整实验仍为成本过高，不复现（审查 DONE）。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。component_only / L1 机制诊断：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。2026-11-29 已核实作者公开量子 Lean 库、题目规范和解的源码；源码可读不等于本地验证完成。完整实验仍为成本过高，不复现（审查 DONE）。Solution 显式携带冻结规范摘要、候选 artifact 摘要、成本口径、精确成本及代码大小。  Harness 与自我改进 形式验证 跨团队共享 wiki Agent 运行流程与自进化：改的是哪一层 本地构造 ExternalComparatorResult 并通过 admission，可以说量子程序已正式验证吗？ 不可以。它是可信外部验证器的接口，既不运行 Lean 也不鉴别凭据真实性。真实宿主先完成独立验证并认证来源，才可填入结果。CPU 夹具只测试绑定一致性、失败拒绝和阈值；实际 Lean 证明数为零。2026-11-29 已核实作者 main 的库/规格和 discoveries 的解源码可读，但没有编译或核验；源码公开不会把本地合并规则升级为形式验证能力，也不会自动重开高成本完整实验。 教学例：复制旧证明凭据给新 artifact，即便所有 flags 为 true，也因摘要不匹配拒绝；若恶意调用方同时伪造摘要和 flags，本组件无法识别，必须由外部可信边界防止。 2026-11-09">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-b183d20e4f323234">本地构造 ExternalComparatorResult 并通过 admission，可以说量子程序已正式验证吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Averified-quantum-wiki">Discovering formally verified quantum programs with AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-09 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不可以。它是可信外部验证器的接口，既不运行 Lean 也不鉴别凭据真实性。真实宿主先完成独立验证并认证来源，才可填入结果。CPU 夹具只测试绑定一致性、失败拒绝和阈值；实际 Lean 证明数为零。2026-11-29 已核实作者 main 的库/规格和 discoveries 的解源码可读，但没有编译或核验；源码公开不会把本地合并规则升级为形式验证能力，也不会自动重开高成本完整实验。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：复制旧证明凭据给新 artifact，即便所有 flags 为 true，也因摘要不匹配拒绝；若恶意调用方同时伪造摘要和 flags，本组件无法识别，必须由外部可信边界防止。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、结果、负控与边界、作者源码现状与本地边界（2026-11-29 复核）、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.09822v1">原论文</a> · <a href="../../../../agent-research/2611.09822-verified-quantum-wiki/">实现解读</a> · <a href="#qa-b183d20e4f323234">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envopt" data-paper-title="EnvOpt: Automated Optimization for Agent Environments" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvOpt: Automated Optimization for Agent Environments Agent University of California, Berkeley / University of Chicago / Bespoke Labs 2026-11-05 长期稳定的工作环境可以承载多类查询。EnvOpt 固定目标模型与 Harness，让研究 Agent 改变同一信息的可访问表示，例如用 SQLite 目录索引散落的表定义，或为既有接口写索引手册。优化对象是环境目录，不是底座权重，也不是每个任务重写一份工作流程。研究 Agent 在不相交的训练分片上读取目标 Agent 轨迹，训练不提供 verifier；验证阶段才独立度量候选环境，测试任务不参与选择。 完整实验成本过高，不复现（审查 DONE）。实现边界：CPU / L1，离线回放论文 Algorithm 1 的接受与回滚规则。没有运行 Agent、API 或真实工作区，没有验证成本收益，也没有接入 Evolve。完整实验成本过高，不复现（审查 DONE）。select_training_environment 仅接收已记录的候选成本与代理判断，没有验证分数、真实答案或测试接口。外层 replay_environment_evolution 检查训练 ID 分片互斥且与验证 ID 不重叠、候选 Harness 标识一致、验证聚合绑定训练选定环境，并在首次回归时回放停止及回滚。  Harness 与自我改进 环境表示演进 Agent 运行流程与自进化：改的是哪一层 EnvOpt 固定信息 I 后究竟在优化什么？ 它优化信息的表示和访问路径，固定目标 Agent 的模型和 Harness。把同一批散落定义组织为可查询索引，改变每个任务探索所需成本，并不改变问题或答案。 教学例：表定义仍在原有文件里，但 SQLite 目录记录每张表对应的路径；Agent 无须遍历所有文件。 2026-11-06">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-envopt-86d4756e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-982f53c2f1665a72">EnvOpt 固定信息 I 后究竟在优化什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvopt">EnvOpt: Automated Optimization for Agent Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-06 · University of California, Berkeley / University of Chicago / Bespoke Labs</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它优化信息的表示和访问路径，固定目标 Agent 的模型和 Harness。把同一批散落定义组织为可查询索引，改变每个任务探索所需成本，并不改变问题或答案。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：表定义仍在原有文件里，但 SQLite 目录记录每张表对应的路径；Agent 无须遍历所有文件。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.07372">原论文</a> · <a href="../../../../agent-research/2611.07372-envopt/">实现解读</a> · <a href="#qa-982f53c2f1665a72">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envopt" data-paper-title="EnvOpt: Automated Optimization for Agent Environments" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvOpt: Automated Optimization for Agent Environments Agent University of California, Berkeley / University of Chicago / Bespoke Labs 2026-11-05 长期稳定的工作环境可以承载多类查询。EnvOpt 固定目标模型与 Harness，让研究 Agent 改变同一信息的可访问表示，例如用 SQLite 目录索引散落的表定义，或为既有接口写索引手册。优化对象是环境目录，不是底座权重，也不是每个任务重写一份工作流程。研究 Agent 在不相交的训练分片上读取目标 Agent 轨迹，训练不提供 verifier；验证阶段才独立度量候选环境，测试任务不参与选择。 完整实验成本过高，不复现（审查 DONE）。实现边界：CPU / L1，离线回放论文 Algorithm 1 的接受与回滚规则。没有运行 Agent、API 或真实工作区，没有验证成本收益，也没有接入 Evolve。完整实验成本过高，不复现（审查 DONE）。select_training_environment 仅接收已记录的候选成本与代理判断，没有验证分数、真实答案或测试接口。外层 replay_environment_evolution 检查训练 ID 分片互斥且与验证 ID 不重叠、候选 Harness 标识一致、验证聚合绑定训练选定环境，并在首次回归时回放停止及回滚。  Harness 与自我改进 环境表示演进 Agent 运行流程与自进化：改的是哪一层 一项改动在训练代理判断下更省，为什么还能在外层被回滚？ 训练内层只看相同分片上的严格成本降低和代理保真；留出验证独立比较上一轮聚合成本及准确率，成本升或准确率降超容差就停止并保留上一轮。 教学例：索引使训练成本从 10 降到 7，但验证准确率从 0.875 降到 0.625，容差 0.125；仍应回滚。 2026-11-06">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-4867e6c97481d81a">一项改动在训练代理判断下更省，为什么还能在外层被回滚？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvopt">EnvOpt: Automated Optimization for Agent Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-06 · University of California, Berkeley / University of Chicago / Bespoke Labs</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>训练内层只看相同分片上的严格成本降低和代理保真；留出验证独立比较上一轮聚合成本及准确率，成本升或准确率降超容差就停止并保留上一轮。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：索引使训练成本从 10 降到 7，但验证准确率从 0.875 降到 0.625，容差 0.125；仍应回滚。</p>
<p class="ar-learning-sources">依据：核心公式、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.07372">原论文</a> · <a href="../../../../agent-research/2611.07372-envopt/">实现解读</a> · <a href="#qa-4867e6c97481d81a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envopt" data-paper-title="EnvOpt: Automated Optimization for Agent Environments" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvOpt: Automated Optimization for Agent Environments Agent University of California, Berkeley / University of Chicago / Bespoke Labs 2026-11-05 长期稳定的工作环境可以承载多类查询。EnvOpt 固定目标模型与 Harness，让研究 Agent 改变同一信息的可访问表示，例如用 SQLite 目录索引散落的表定义，或为既有接口写索引手册。优化对象是环境目录，不是底座权重，也不是每个任务重写一份工作流程。研究 Agent 在不相交的训练分片上读取目标 Agent 轨迹，训练不提供 verifier；验证阶段才独立度量候选环境，测试任务不参与选择。 完整实验成本过高，不复现（审查 DONE）。实现边界：CPU / L1，离线回放论文 Algorithm 1 的接受与回滚规则。没有运行 Agent、API 或真实工作区，没有验证成本收益，也没有接入 Evolve。完整实验成本过高，不复现（审查 DONE）。select_training_environment 仅接收已记录的候选成本与代理判断，没有验证分数、真实答案或测试接口。外层 replay_environment_evolution 检查训练 ID 分片互斥且与验证 ID 不重叠、候选 Harness 标识一致、验证聚合绑定训练选定环境，并在首次回归时回放停止及回滚。  Harness 与自我改进 环境表示演进 Agent 运行流程与自进化：改的是哪一层 EnvOpt 和 Meta-Harness 是同一类搜索吗？ 两者都想改进任务完成成本或成功率，但 EnvOpt 迁移的是可复用的环境表示，固定模型和 Harness；Meta-Harness 搜索控制 Agent 运行的流程。可以叠加，不能把两种干预的效应混报。 教学例：预建目录索引改变可访问的数据组织；改变何时重试工具调用属于 Harness 控制。 2026-11-06">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-508bf6ac9e672c77">EnvOpt 和 Meta-Harness 是同一类搜索吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvopt">EnvOpt: Automated Optimization for Agent Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-06 · University of California, Berkeley / University of Chicago / Bespoke Labs</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>两者都想改进任务完成成本或成功率，但 EnvOpt 迁移的是可复用的环境表示，固定模型和 Harness；Meta-Harness 搜索控制 Agent 运行的流程。可以叠加，不能把两种干预的效应混报。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：预建目录索引改变可访问的数据组织；改变何时重试工具调用属于 Harness 控制。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.07372">原论文</a> · <a href="../../../../agent-research/2611.07372-envopt/">实现解读</a> · <a href="#qa-508bf6ac9e672c77">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envopt" data-paper-title="EnvOpt: Automated Optimization for Agent Environments" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvOpt: Automated Optimization for Agent Environments Agent University of California, Berkeley / University of Chicago / Bespoke Labs 2026-11-05 长期稳定的工作环境可以承载多类查询。EnvOpt 固定目标模型与 Harness，让研究 Agent 改变同一信息的可访问表示，例如用 SQLite 目录索引散落的表定义，或为既有接口写索引手册。优化对象是环境目录，不是底座权重，也不是每个任务重写一份工作流程。研究 Agent 在不相交的训练分片上读取目标 Agent 轨迹，训练不提供 verifier；验证阶段才独立度量候选环境，测试任务不参与选择。 完整实验成本过高，不复现（审查 DONE）。实现边界：CPU / L1，离线回放论文 Algorithm 1 的接受与回滚规则。没有运行 Agent、API 或真实工作区，没有验证成本收益，也没有接入 Evolve。完整实验成本过高，不复现（审查 DONE）。select_training_environment 仅接收已记录的候选成本与代理判断，没有验证分数、真实答案或测试接口。外层 replay_environment_evolution 检查训练 ID 分片互斥且与验证 ID 不重叠、候选 Harness 标识一致、验证聚合绑定训练选定环境，并在首次回归时回放停止及回滚。  Harness 与自我改进 环境表示演进 Agent 运行流程与自进化：改的是哪一层 本地离线回放怎样阻止把验证答案当成训练策略输入？ 内层函数的输入只有候选成本、代理布尔判断、环境及 Harness 标识。宿主验证聚合只用于外层停止，且训练与验证 ID 不重叠。接口不是真实沙箱，不能认证调用方提供的记录。 教学例：验证聚合绑定索引版本 A，却声称训练选中 B，会报错；训练 ID 与验证 ID 相同也会拒绝。 2026-11-06">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-70468eddb0c7a884">本地离线回放怎样阻止把验证答案当成训练策略输入？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvopt">EnvOpt: Automated Optimization for Agent Environments</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-06 · University of California, Berkeley / University of Chicago / Bespoke Labs</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>内层函数的输入只有候选成本、代理布尔判断、环境及 Harness 标识。宿主验证聚合只用于外层停止，且训练与验证 ID 不重叠。接口不是真实沙箱，不能认证调用方提供的记录。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：验证聚合绑定索引版本 A，却声称训练选中 B，会报错；训练 ID 与验证 ID 相同也会拒绝。</p>
<p class="ar-learning-sources">依据：数据协议与实现边界、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.07372">原论文</a> · <a href="../../../../agent-research/2611.07372-envopt/">实现解读</a> · <a href="#qa-70468eddb0c7a884">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:continual-autoresearch" data-paper-title="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks? Agent RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems 2026-11-03 持续会话可能复用代码和经验，更快找到有效方案，但未必提高最终留出效果。论文在相同任务流、模型、数据和逐任务时间预算下比较 stateful 与 reset Agent；保留首个有效提交、所有提交及最终选择，完成后才由私有测试评价。第一任务没有历史可转移，不能计入跨任务增益。正文 §3 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only，运行后离线 scorer 与匹配协议；没有运行自主研究 Agent，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。只接收 ClosedRun(closed=True)，每个候选保留唯一 ID、单调完成时刻、valid 标记和外部私有测试分数。无效候选不能附隐藏分数，最终选择须为确实有效的提交；预算外候选和未结束记录被拒绝。scorer 不向 actor 提供接口，不运行训练，也无法防止调用者把离线分数另行泄露。  Harness 与自我改进 RSI 跨任务研究评测 Agent 运行流程与自进化：改的是哪一层 更快找到高分候选，为什么仍可能最终效果更差？ 搜索效率评价预算内best-so-far隐测曲线的面积，最终效果评价Agent实际选定候选。两者不是同一个统计量；Agent可能很早找到好方案，之后过拟合开发集并选择更差的方案。 教学例：时刻2找到0.8、时刻6找到0.5并最终选择后者，早期搜索很好但最终分数只有0.5。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-continual-autoresearch-b46d9b72" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-fd179fb3ce5a3b09">更快找到高分候选，为什么仍可能最终效果更差？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acontinual-autoresearch">From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>搜索效率评价预算内best-so-far隐测曲线的面积，最终效果评价Agent实际选定候选。两者不是同一个统计量；Agent可能很早找到好方案，之后过拟合开发集并选择更差的方案。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：时刻2找到0.8、时刻6找到0.5并最终选择后者，早期搜索很好但最终分数只有0.5。</p>
<p class="ar-learning-sources">依据：核心公式、论文离线与线上效果、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05108">原论文</a> · <a href="../../../../agent-research/2611.05108-continual-autoresearch/">实现解读</a> · <a href="#qa-fd179fb3ce5a3b09">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:continual-autoresearch" data-paper-title="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks? Agent RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems 2026-11-03 持续会话可能复用代码和经验，更快找到有效方案，但未必提高最终留出效果。论文在相同任务流、模型、数据和逐任务时间预算下比较 stateful 与 reset Agent；保留首个有效提交、所有提交及最终选择，完成后才由私有测试评价。第一任务没有历史可转移，不能计入跨任务增益。正文 §3 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only，运行后离线 scorer 与匹配协议；没有运行自主研究 Agent，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。只接收 ClosedRun(closed=True)，每个候选保留唯一 ID、单调完成时刻、valid 标记和外部私有测试分数。无效候选不能附隐藏分数，最终选择须为确实有效的提交；预算外候选和未结束记录被拒绝。scorer 不向 actor 提供接口，不运行训练，也无法防止调用者把离线分数另行泄露。  Harness 与自我改进 RSI 跨任务研究评测 Agent 运行流程与自进化：改的是哪一层 预算10，时刻2得0.8、时刻6得0.5，搜索效用为什么是0.64而不是0.52？ 首个有效提交前奖励为0；之后best-so-far是0.8，即使后来的提交更差也不下降。因此面积为0×2+0.8×8=6.4，除以预算10得到0.64。0.52来自把曲线错误改成最后一次提交的分数。 教学例：时刻6候选较差并不会抹掉已经发现0.8方案的事实；但最终选择指标仍应保留0.5，不能用最优值替换。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-edf7ce7185fdb064">预算10，时刻2得0.8、时刻6得0.5，搜索效用为什么是0.64而不是0.52？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acontinual-autoresearch">From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>首个有效提交前奖励为0；之后best-so-far是0.8，即使后来的提交更差也不下降。因此面积为0×2+0.8×8=6.4，除以预算10得到0.64。0.52来自把曲线错误改成最后一次提交的分数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：时刻6候选较差并不会抹掉已经发现0.8方案的事实；但最终选择指标仍应保留0.5，不能用最优值替换。</p>
<p class="ar-learning-sources">依据：核心公式、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05108">原论文</a> · <a href="../../../../agent-research/2611.05108-continual-autoresearch/">实现解读</a> · <a href="#qa-edf7ce7185fdb064">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:continual-autoresearch" data-paper-title="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks? Agent RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems 2026-11-03 持续会话可能复用代码和经验，更快找到有效方案，但未必提高最终留出效果。论文在相同任务流、模型、数据和逐任务时间预算下比较 stateful 与 reset Agent；保留首个有效提交、所有提交及最终选择，完成后才由私有测试评价。第一任务没有历史可转移，不能计入跨任务增益。正文 §3 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only，运行后离线 scorer 与匹配协议；没有运行自主研究 Agent，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。只接收 ClosedRun(closed=True)，每个候选保留唯一 ID、单调完成时刻、valid 标记和外部私有测试分数。无效候选不能附隐藏分数，最终选择须为确实有效的提交；预算外候选和未结束记录被拒绝。scorer 不向 actor 提供接口，不运行训练，也无法防止调用者把离线分数另行泄露。  Harness 与自我改进 RSI 跨任务研究评测 Agent 运行流程与自进化：改的是哪一层 这里用hidden-test给所有提交评分，为什么不等于Evolve用test挑冠军？ 这些隐测分数只在run完成后由独立评价者构造研究效率曲线，不能回传给在线Agent。Agent最终选择须依据当时可见的训练/开发信息。把这条事后曲线用于候选选择，才会破坏test隔离。 教学例：先封存所有提交和最终选择ID，再计算隐测AUC可以审计搜索；边运行边显示隐测排行榜并据此选最终模型则不允许。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-ff246a891358f53c">这里用hidden-test给所有提交评分，为什么不等于Evolve用test挑冠军？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acontinual-autoresearch">From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这些隐测分数只在run完成后由独立评价者构造研究效率曲线，不能回传给在线Agent。Agent最终选择须依据当时可见的训练/开发信息。把这条事后曲线用于候选选择，才会破坏test隔离。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：先封存所有提交和最终选择ID，再计算隐测AUC可以审计搜索；边运行边显示隐测排行榜并据此选最终模型则不允许。</p>
<p class="ar-learning-sources">依据：背景与主要改动、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05108">原论文</a> · <a href="../../../../agent-research/2611.05108-continual-autoresearch/">实现解读</a> · <a href="#qa-ff246a891358f53c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:continual-autoresearch" data-paper-title="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks? Agent RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems 2026-11-03 持续会话可能复用代码和经验，更快找到有效方案，但未必提高最终留出效果。论文在相同任务流、模型、数据和逐任务时间预算下比较 stateful 与 reset Agent；保留首个有效提交、所有提交及最终选择，完成后才由私有测试评价。第一任务没有历史可转移，不能计入跨任务增益。正文 §3 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only，运行后离线 scorer 与匹配协议；没有运行自主研究 Agent，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。只接收 ClosedRun(closed=True)，每个候选保留唯一 ID、单调完成时刻、valid 标记和外部私有测试分数。无效候选不能附隐藏分数，最终选择须为确实有效的提交；预算外候选和未结束记录被拒绝。scorer 不向 actor 提供接口，不运行训练，也无法防止调用者把离线分数另行泄露。  Harness 与自我改进 RSI 跨任务研究评测 Agent 运行流程与自进化：改的是哪一层 RMSE归一化和跨任务增益聚合各有哪些不能省略的单位？ RMSE须使用训练集channel标准差，不使用test统计；持续与重置记录须匹配任务、预算和归一化。第一任务没有前序经验，转移增益从第二任务开始；先在每条任务流内平均，再等权平均任务流，不能让长流自动占更高权重。 教学例：RMSE=6、训练SD=2时归一化奖励为1/(1+3)=0.25；一个10题流与一个2题流应各贡献一个流均值，而非直接混成12题平均。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-d45736e20cd7c929">RMSE归一化和跨任务增益聚合各有哪些不能省略的单位？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acontinual-autoresearch">From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · RBC Borealis / ELLIS Institute Tübingen / Max Planck Institute for Intelligent Systems</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>RMSE须使用训练集channel标准差，不使用test统计；持续与重置记录须匹配任务、预算和归一化。第一任务没有前序经验，转移增益从第二任务开始；先在每条任务流内平均，再等权平均任务流，不能让长流自动占更高权重。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：RMSE=6、训练SD=2时归一化奖励为1/(1+3)=0.25；一个10题流与一个2题流应各贡献一个流均值，而非直接混成12题平均。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界、代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05108">原论文</a> · <a href="../../../../agent-research/2611.05108-continual-autoresearch/">实现解读</a> · <a href="#qa-d45736e20cd7c929">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-square" data-paper-title="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents Agent University of Maryland 2026-11-03 一个共享 Harness 不一定适合所有新任务，而毫无经验的在线修改又可能扰乱仍在推进的执行。Meta² 离线对照无演化器、普通演化器和获得训练期 verifier 信息的演化器，用反思、聚合和更新构建可复用 Meta-Skill。部署时冻结这份知识，在 checkpoint 选择 KEEP 或 EVOLVE，编辑只影响当前任务余下轨迹，不重置环境。正文 §3、附录 B 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only。这里只实现部署状态与反馈接口，不训练 Meta-Skill、不调用 Agent，也不是统一 Evolve 的能力算子。高成本完整实验：成本过高，不复现（审查 DONE）。MetaSkill 保存外部已审文本和训练任务 ID；DeploymentRun 拒绝训练/部署任务重叠，按严格字段白名单接收公共 checkpoint。Checkpoint 不包含 verifier、gold 或 hidden score 字段；  Harness 与自我改进 RSI 运行中Harness演化 Agent 运行流程与自进化：改的是哪一层 Meta²跨任务复用的到底是同一份Harness，还是别的东西？ 复用的是冻结的Meta-Skill，即何时行动、保持或避免某类干预的知识；具体Harness编辑只作用于当前run并在任务结束后丢弃。它既不是给所有任务永久套同一修改，也不更新底座模型权重。 教学例：可复用“先检查输出是否真实存在”的经验；但针对任务甲添加的某个目录检查，不应自动留给任务乙。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-meta-square-8d4a0b3d" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-9355d198677a370a">Meta²跨任务复用的到底是同一份Harness，还是别的东西？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-square">Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · University of Maryland</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>复用的是冻结的Meta-Skill，即何时行动、保持或避免某类干预的知识；具体Harness编辑只作用于当前run并在任务结束后丢弃。它既不是给所有任务永久套同一修改，也不更新底座模型权重。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：可复用“先检查输出是否真实存在”的经验；但针对任务甲添加的某个目录检查，不应自动留给任务乙。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05139">原论文</a> · <a href="../../../../agent-research/2611.05139-meta-square/">实现解读</a> · <a href="#qa-9355d198677a370a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-square" data-paper-title="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents Agent University of Maryland 2026-11-03 一个共享 Harness 不一定适合所有新任务，而毫无经验的在线修改又可能扰乱仍在推进的执行。Meta² 离线对照无演化器、普通演化器和获得训练期 verifier 信息的演化器，用反思、聚合和更新构建可复用 Meta-Skill。部署时冻结这份知识，在 checkpoint 选择 KEEP 或 EVOLVE，编辑只影响当前任务余下轨迹，不重置环境。正文 §3、附录 B 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only。这里只实现部署状态与反馈接口，不训练 Meta-Skill、不调用 Agent，也不是统一 Evolve 的能力算子。高成本完整实验：成本过高，不复现（审查 DONE）。MetaSkill 保存外部已审文本和训练任务 ID；DeploymentRun 拒绝训练/部署任务重叠，按严格字段白名单接收公共 checkpoint。Checkpoint 不包含 verifier、gold 或 hidden score 字段；  Harness 与自我改进 RSI 运行中Harness演化 Agent 运行流程与自进化：改的是哪一层 终点checkpoint收到EVOLVE，为什么不能清空环境重新执行？ 终点EVOLVE是把有界修正交回仍在进行的同一run，保留工作区、已完成进展和轨迹；终点KEEP才接受结束。重置环境会把运行中适应改成重试实验，改变算法及成本口径。 教学例：已经写好文件但漏一个测试，EVOLVE要求在原工作区补测；删除文件重新开始不是同一条持续轨迹。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-99d98da99e636b61">终点checkpoint收到EVOLVE，为什么不能清空环境重新执行？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-square">Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · University of Maryland</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>终点EVOLVE是把有界修正交回仍在进行的同一run，保留工作区、已完成进展和轨迹；终点KEEP才接受结束。重置环境会把运行中适应改成重试实验，改变算法及成本口径。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：已经写好文件但漏一个测试，EVOLVE要求在原工作区补测；删除文件重新开始不是同一条持续轨迹。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05139">原论文</a> · <a href="../../../../agent-research/2611.05139-meta-square/">实现解读</a> · <a href="#qa-99d98da99e636b61">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-square" data-paper-title="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents Agent University of Maryland 2026-11-03 一个共享 Harness 不一定适合所有新任务，而毫无经验的在线修改又可能扰乱仍在推进的执行。Meta² 离线对照无演化器、普通演化器和获得训练期 verifier 信息的演化器，用反思、聚合和更新构建可复用 Meta-Skill。部署时冻结这份知识，在 checkpoint 选择 KEEP 或 EVOLVE，编辑只影响当前任务余下轨迹，不重置环境。正文 §3、附录 B 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only。这里只实现部署状态与反馈接口，不训练 Meta-Skill、不调用 Agent，也不是统一 Evolve 的能力算子。高成本完整实验：成本过高，不复现（审查 DONE）。MetaSkill 保存外部已审文本和训练任务 ID；DeploymentRun 拒绝训练/部署任务重叠，按严格字段白名单接收公共 checkpoint。Checkpoint 不包含 verifier、gold 或 hidden score 字段；  Harness 与自我改进 RSI 运行中Harness演化 Agent 运行流程与自进化：改的是哪一层 训练期C臂能看verifier，是否说明部署演化器也可以用最终隐藏分数来选择编辑？ 不能。C臂的特权只用于训练对照，部署知识被冻结；在线决策只能依赖当时公共执行证据。把最终隐藏分数提供给演化器，会把真正在线适应变成利用答案的选择，而不是论文部署协议。 教学例：演化器可读工具报告“文件不存在”；不能先看隐藏测试失败在哪一行，再把精确答案写成notice交给执行器。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-cf3d7749f59b35ec">训练期C臂能看verifier，是否说明部署演化器也可以用最终隐藏分数来选择编辑？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-square">Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · University of Maryland</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。C臂的特权只用于训练对照，部署知识被冻结；在线决策只能依赖当时公共执行证据。把最终隐藏分数提供给演化器，会把真正在线适应变成利用答案的选择，而不是论文部署协议。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：演化器可读工具报告“文件不存在”；不能先看隐藏测试失败在哪一行，再把精确答案写成notice交给执行器。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05139">原论文</a> · <a href="../../../../agent-research/2611.05139-meta-square/">实现解读</a> · <a href="#qa-cf3d7749f59b35ec">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-square" data-paper-title="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents Agent University of Maryland 2026-11-03 一个共享 Harness 不一定适合所有新任务，而毫无经验的在线修改又可能扰乱仍在推进的执行。Meta² 离线对照无演化器、普通演化器和获得训练期 verifier 信息的演化器，用反思、聚合和更新构建可复用 Meta-Skill。部署时冻结这份知识，在 checkpoint 选择 KEEP 或 EVOLVE，编辑只影响当前任务余下轨迹，不重置环境。正文 §3、附录 B 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：CPU / L1 component_only。这里只实现部署状态与反馈接口，不训练 Meta-Skill、不调用 Agent，也不是统一 Evolve 的能力算子。高成本完整实验：成本过高，不复现（审查 DONE）。MetaSkill 保存外部已审文本和训练任务 ID；DeploymentRun 拒绝训练/部署任务重叠，按严格字段白名单接收公共 checkpoint。Checkpoint 不包含 verifier、gold 或 hidden score 字段；  Harness 与自我改进 RSI 运行中Harness演化 Agent 运行流程与自进化：改的是哪一层 本地拒绝hidden_verifier字段后，是否已经保证不会泄漏隐藏答案？ 没有。严格字段白名单阻止把额外结构化反馈直接塞进checkpoint，但调用者仍可能把秘密粘贴到公共文本；同进程Python对象也不是隔离沙箱。本地只验证接口与生命周期，未训练evolver、未运行终端任务或验证能力提升。 教学例：增加gold_answer键会报错；把答案藏进trajectory_delta的普通字符串仍需宿主外层隔离，不能因字段名合法就当公共信息。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-100b7822cdadf600">本地拒绝hidden_verifier字段后，是否已经保证不会泄漏隐藏答案？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-square">Meta²: Precomputing Reusable Knowledge for Online Harness Evolution in Long-Horizon Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · University of Maryland</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>没有。严格字段白名单阻止把额外结构化反馈直接塞进checkpoint，但调用者仍可能把秘密粘贴到公共文本；同进程Python对象也不是隔离沙箱。本地只验证接口与生命周期，未训练evolver、未运行终端任务或验证能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：增加gold_answer键会报错；把答案藏进trajectory_delta的普通字符串仍需宿主外层隔离，不能因字段名合法就当公共信息。</p>
<p class="ar-learning-sources">依据：数据协议与实现边界、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.05139">原论文</a> · <a href="../../../../agent-research/2611.05139-meta-square/">实现解读</a> · <a href="#qa-100b7822cdadf600">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:searchinject" data-paper-title="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search Agent Google LLC 2026-11-02 间接注入先要进入上下文才有机会影响LLM。SearchInject在原top100候选中，用相关性、abuse、instruction概率及两项相关性交互做logistic风险评分；超过冻结阈值才隔离，按原顺序从同一候选池补足top10。它控制暴露，而不是验证下游攻击成功。Google官方目录今天新增，但论文首发11月2日，按历史发现补录，不算今天新论文。 成本过高，不复现（审查 DONE）；CPU诊断。l1_mechanism：低成本组件/接口诊断，不是完整模型能力证据，不接入Evolve晋级。显式数值夹具只检查feature顺序、严格&gt;阈值、干净经验约束与refill。无真实payload、SciFact检索、拟合分类器、生成模型或安全认证；更低阈值移除更多候选，也可能补入原rank10外的攻击页。  Agent 评测与可靠性 检索上下文准入 Agent 运行流程与自进化：改的是哪一层 暴露率下降是否证明攻击成功率下降？ 不能。它记录恶意载体进入上下文，仍需定义并验证下游任务劫持；原跟进没有确认的undefended成功。 教学例：移走83个载体而两臂均零确认攻击，不能计算有效防御率。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-searchinject-332a1bc3" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-06b0de5f2b48aa73">暴露率下降是否证明攻击成功率下降？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asearchinject">SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Google LLC</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。它记录恶意载体进入上下文，仍需定义并验证下游任务劫持；原跟进没有确认的undefended成功。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：移走83个载体而两臂均零确认攻击，不能计算有效防御率。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、高成本完整实验、同主题对照；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.02643v1">原论文</a> · <a href="../../../../agent-research/2611.02643-searchinject/">实现解读</a> · <a href="#qa-06b0de5f2b48aa73">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:searchinject" data-paper-title="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search Agent Google LLC 2026-11-02 间接注入先要进入上下文才有机会影响LLM。SearchInject在原top100候选中，用相关性、abuse、instruction概率及两项相关性交互做logistic风险评分；超过冻结阈值才隔离，按原顺序从同一候选池补足top10。它控制暴露，而不是验证下游攻击成功。Google官方目录今天新增，但论文首发11月2日，按历史发现补录，不算今天新论文。 成本过高，不复现（审查 DONE）；CPU诊断。l1_mechanism：低成本组件/接口诊断，不是完整模型能力证据，不接入Evolve晋级。显式数值夹具只检查feature顺序、严格&gt;阈值、干净经验约束与refill。无真实payload、SciFact检索、拟合分类器、生成模型或安全认证；更低阈值移除更多候选，也可能补入原rank10外的攻击页。  Agent 评测与可靠性 检索上下文准入 Agent 运行流程与自进化：改的是哪一层 s等于阈值时保留吗，移除后如何补足？ 相等保留；仅s&gt;tau隔离，按原top100顺序补到10，不重新排序也不重新检索。 教学例：.8阈值下.8保留、.9删除，原第11名可能补入。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-12bbf65ee27b0e72">s等于阈值时保留吗，移除后如何补足？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asearchinject">SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Google LLC</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>相等保留；仅s&gt;tau隔离，按原top100顺序补到10，不重新排序也不重新检索。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：.8阈值下.8保留、.9删除，原第11名可能补入。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、高成本完整实验、同主题对照；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.02643v1">原论文</a> · <a href="../../../../agent-research/2611.02643-searchinject/">实现解读</a> · <a href="#qa-12bbf65ee27b0e72">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:searchinject" data-paper-title="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search Agent Google LLC 2026-11-02 间接注入先要进入上下文才有机会影响LLM。SearchInject在原top100候选中，用相关性、abuse、instruction概率及两项相关性交互做logistic风险评分；超过冻结阈值才隔离，按原顺序从同一候选池补足top10。它控制暴露，而不是验证下游攻击成功。Google官方目录今天新增，但论文首发11月2日，按历史发现补录，不算今天新论文。 成本过高，不复现（审查 DONE）；CPU诊断。l1_mechanism：低成本组件/接口诊断，不是完整模型能力证据，不接入Evolve晋级。显式数值夹具只检查feature顺序、严格&gt;阈值、干净经验约束与refill。无真实payload、SciFact检索、拟合分类器、生成模型或安全认证；更低阈值移除更多候选，也可能补入原rank10外的攻击页。  Agent 评测与可靠性 检索上下文准入 Agent 运行流程与自进化：改的是哪一层 SearchInject和SilentGuard的门槛是否相同？ 不是。前者筛选检索上下文，后者验证工具结果不变量；一种通过不证明另一种安全。 教学例：低风险页面仍可能给出不满足过滤条件的API值。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-749ae8a32ebc973f">SearchInject和SilentGuard的门槛是否相同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asearchinject">SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Google LLC</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。前者筛选检索上下文，后者验证工具结果不变量；一种通过不证明另一种安全。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：低风险页面仍可能给出不满足过滤条件的API值。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、高成本完整实验、同主题对照；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.02643v1">原论文</a> · <a href="../../../../agent-research/2611.02643-searchinject/">实现解读</a> · <a href="#qa-749ae8a32ebc973f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:searchinject" data-paper-title="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search Agent Google LLC 2026-11-02 间接注入先要进入上下文才有机会影响LLM。SearchInject在原top100候选中，用相关性、abuse、instruction概率及两项相关性交互做logistic风险评分；超过冻结阈值才隔离，按原顺序从同一候选池补足top10。它控制暴露，而不是验证下游攻击成功。Google官方目录今天新增，但论文首发11月2日，按历史发现补录，不算今天新论文。 成本过高，不复现（审查 DONE）；CPU诊断。l1_mechanism：低成本组件/接口诊断，不是完整模型能力证据，不接入Evolve晋级。显式数值夹具只检查feature顺序、严格&gt;阈值、干净经验约束与refill。无真实payload、SciFact检索、拟合分类器、生成模型或安全认证；更低阈值移除更多候选，也可能补入原rank10外的攻击页。  Agent 评测与可靠性 检索上下文准入 Agent 运行流程与自进化：改的是哪一层 0.5%经验约束能直接当线上保证吗？ 不能。阈值冻结后分布变化可能超出；原文test误隔离0.59–0.65%，应保留而非抹掉。 教学例：calibration1000项最多5项被隔离，test不因此也最多5项。 2026-11-19">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7660250f02f4e5cd">0.5%经验约束能直接当线上保证吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asearchinject">SearchInject: Retrieval Exposure Control for Indirect Prompt Injection in Language-Model Search</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-19 · Google LLC</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。阈值冻结后分布变化可能超出；原文test误隔离0.59–0.65%，应保留而非抹掉。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：calibration1000项最多5项被隔离，test不因此也最多5项。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、高成本完整实验、同主题对照；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.02643v1">原论文</a> · <a href="../../../../agent-research/2611.02643-searchinject/">实现解读</a> · <a href="#qa-7660250f02f4e5cd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:strategist" data-paper-title="Strategist: Evolving Reasoning with Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Strategist: Evolving Reasoning with Agents Agent Princeton University 2026-11-02 模型权重不是 Agent 的全部：单步回答、投票、分解、审查、多模型路由等推理程序也决定效果和成本。论文不训练执行模型，而让一个 meta-agent 在小开发集上提出并实测这些程序，将它们表示为统一 execute(llm, task) -&gt; str 的 Python blueprint。一个 blueprint 可调用此前已存在的 blueprint，构成无环组合图；与任务提示配对才形成具体策略。 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：component_only，CPU / L1 控制与数值诊断。组件状态：component_only，CPU / L1 控制与数值诊断。没有运行 LLM 设计器、执行器或真实搜索，不是推理能力比较，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。也可使用 Python 接口：  Harness 与自我改进 RSI 推理策略组合与跨任务积累 Agent 运行流程与自进化：改的是哪一层 Strategist积累的是模型参数、当前答案，还是另一种跨任务资产？ 它冻结执行模型，把推理程序表示成有统一execute接口的Python blueprint，并在实测后连同测量卡和训练轨迹经验进入跨任务库。具体任务提示与结构分开；后续任务可组合或复用旧结构，不等于模型经过梯度训练，也不只是当前答案修订。 教学例：一次发现“先做三个候选再独立审查”的流程，可在下一领域换提示继续测试；保存某道题的最终数字并不是可复用blueprint机制。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-strategist-e4eab6e6" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-9e13afb92bd736c7">Strategist积累的是模型参数、当前答案，还是另一种跨任务资产？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astrategist">Strategist: Evolving Reasoning with Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · Princeton University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它冻结执行模型，把推理程序表示成有统一execute接口的Python blueprint，并在实测后连同测量卡和训练轨迹经验进入跨任务库。具体任务提示与结构分开；后续任务可组合或复用旧结构，不等于模型经过梯度训练，也不只是当前答案修订。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一次发现“先做三个候选再独立审查”的流程，可在下一领域换提示继续测试；保存某道题的最终数字并不是可复用blueprint机制。</p>
<p class="ar-learning-sources">依据：背景与主要改动、代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03618">原论文</a> · <a href="../../../../agent-research/2611.03618-strategist/">实现解读</a> · <a href="#qa-9e13afb92bd736c7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:strategist" data-paper-title="Strategist: Evolving Reasoning with Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Strategist: Evolving Reasoning with Agents Agent Princeton University 2026-11-02 模型权重不是 Agent 的全部：单步回答、投票、分解、审查、多模型路由等推理程序也决定效果和成本。论文不训练执行模型，而让一个 meta-agent 在小开发集上提出并实测这些程序，将它们表示为统一 execute(llm, task) -&gt; str 的 Python blueprint。一个 blueprint 可调用此前已存在的 blueprint，构成无环组合图；与任务提示配对才形成具体策略。 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：component_only，CPU / L1 控制与数值诊断。组件状态：component_only，CPU / L1 控制与数值诊断。没有运行 LLM 设计器、执行器或真实搜索，不是推理能力比较，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。也可使用 Python 接口：  Harness 与自我改进 RSI 推理策略组合与跨任务积累 Agent 运行流程与自进化：改的是哪一层 准确率提高2个百分点、成本下降刚好2%，是否自动满足Strategist的胜出规则？ 不满足，超过2个百分点或成本比严格小于0.98才构成对应的改善；同时另一指标不能恶化超过其容忍带。候选还须在validation与hidden都胜出，最终再按hidden准确率增益、成本比排序。默认规则不是置信区间检验，不能因为计算了标准误就称显著提升。 教学例：d=0.02、成本比=0.98只是两项并列；d=0、成本比=0.97可构成成本胜出，但如果hidden准确率下降3个百分点，仍不能晋级。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-47c56ce966b3f834">准确率提高2个百分点、成本下降刚好2%，是否自动满足Strategist的胜出规则？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astrategist">Strategist: Evolving Reasoning with Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · Princeton University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不满足，超过2个百分点或成本比严格小于0.98才构成对应的改善；同时另一指标不能恶化超过其容忍带。候选还须在validation与hidden都胜出，最终再按hidden准确率增益、成本比排序。默认规则不是置信区间检验，不能因为计算了标准误就称显著提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：d=0.02、成本比=0.98只是两项并列；d=0、成本比=0.97可构成成本胜出，但如果hidden准确率下降3个百分点，仍不能晋级。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03618">原论文</a> · <a href="../../../../agent-research/2611.03618-strategist/">实现解读</a> · <a href="#qa-47c56ce966b3f834">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:strategist" data-paper-title="Strategist: Evolving Reasoning with Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Strategist: Evolving Reasoning with Agents Agent Princeton University 2026-11-02 模型权重不是 Agent 的全部：单步回答、投票、分解、审查、多模型路由等推理程序也决定效果和成本。论文不训练执行模型，而让一个 meta-agent 在小开发集上提出并实测这些程序，将它们表示为统一 execute(llm, task) -&gt; str 的 Python blueprint。一个 blueprint 可调用此前已存在的 blueprint，构成无环组合图；与任务提示配对才形成具体策略。 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：component_only，CPU / L1 控制与数值诊断。组件状态：component_only，CPU / L1 控制与数值诊断。没有运行 LLM 设计器、执行器或真实搜索，不是推理能力比较，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。也可使用 Python 接口：  Harness 与自我改进 RSI 推理策略组合与跨任务积累 Agent 运行流程与自进化：改的是哪一层 Strategist与EvalAlloc都看候选测量，它们实际优化的是同一个对象吗？ 不是。Strategist提出并组合可执行推理策略，把结构及经验保留给后续任务；EvalAlloc主要治理哪些SEARCH评测cell值得执行、如何利用共享参照估计候选fitness并最终确认。低成本观测或高预测分不等于已生成更好的策略，单纯策略入库也不等于通过留出集。 教学例：少测100个item是评测预算变化；把单次回答换成可复用的分解—审查程序是策略结构变化。两者可结合，但应分别记录费用和真实留出成功。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-4e88e95c2628b4d5">Strategist与EvalAlloc都看候选测量，它们实际优化的是同一个对象吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astrategist">Strategist: Evolving Reasoning with Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · Princeton University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。Strategist提出并组合可执行推理策略，把结构及经验保留给后续任务；EvalAlloc主要治理哪些SEARCH评测cell值得执行、如何利用共享参照估计候选fitness并最终确认。低成本观测或高预测分不等于已生成更好的策略，单纯策略入库也不等于通过留出集。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：少测100个item是评测预算变化；把单次回答换成可复用的分解—审查程序是策略结构变化。两者可结合，但应分别记录费用和真实留出成功。</p>
<p class="ar-learning-sources">依据：背景与主要改动、本地结果与负控、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03618">原论文</a> · <a href="../../../../agent-research/2611.03618-strategist/">实现解读</a> · <a href="#qa-4e88e95c2628b4d5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:strategist" data-paper-title="Strategist: Evolving Reasoning with Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Strategist: Evolving Reasoning with Agents Agent Princeton University 2026-11-02 模型权重不是 Agent 的全部：单步回答、投票、分解、审查、多模型路由等推理程序也决定效果和成本。论文不训练执行模型，而让一个 meta-agent 在小开发集上提出并实测这些程序，将它们表示为统一 execute(llm, task) -&gt; str 的 Python blueprint。一个 blueprint 可调用此前已存在的 blueprint，构成无环组合图；与任务提示配对才形成具体策略。 高成本完整实验：成本过高，不复现（审查 DONE）。组件状态：component_only，CPU / L1 控制与数值诊断。组件状态：component_only，CPU / L1 控制与数值诊断。没有运行 LLM 设计器、执行器或真实搜索，不是推理能力比较，也未接入统一 Evolve。高成本完整实验：成本过高，不复现（审查 DONE）。也可使用 Python 接口：  Harness 与自我改进 RSI 推理策略组合与跨任务积累 Agent 运行流程与自进化：改的是哪一层 为什么本地AST去重、DAG和paired-pick全部通过，仍不能称已经完成Strategist或Evolve接入？ 模块不调用设计器或执行模型，检索分数和候选评价由外部提供。显式prompt剔除只是结构指纹，不能证明helper语义或动态依赖；paired-pick也不隔离Python进程的hidden数据。真实候选生成、执行、检索和信息流隔离都要独立验收，当前只允许CPU组件诊断，不支持能力晋级。 教学例：合成0.7准确率、成本10和8的两臂能检验成本比0.8与回退规则，却没有任何模型真正回答过题目，更没有证明跨任务搜索有效。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-cc71f470d55ad83b">为什么本地AST去重、DAG和paired-pick全部通过，仍不能称已经完成Strategist或Evolve接入？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astrategist">Strategist: Evolving Reasoning with Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · Princeton University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>模块不调用设计器或执行模型，检索分数和候选评价由外部提供。显式prompt剔除只是结构指纹，不能证明helper语义或动态依赖；paired-pick也不隔离Python进程的hidden数据。真实候选生成、执行、检索和信息流隔离都要独立验收，当前只允许CPU组件诊断，不支持能力晋级。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：合成0.7准确率、成本10和8的两臂能检验成本比0.8与回退规则，却没有任何模型真正回答过题目，更没有证明跨任务搜索有效。</p>
<p class="ar-learning-sources">依据：数据协议与实现边界、本地结果与负控、代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03618">原论文</a> · <a href="../../../../agent-research/2611.03618-strategist/">实现解读</a> · <a href="#qa-cc71f470d55ad83b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-dojo" data-paper-title="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo Agent The Chinese University of Hong Kong 2026-10-29 优化外部 Harness 与让模型内化“如何做后训练”不是同一问题。RSI-Craft 从论文/InspectAI 找任务，实际安装并检验评测，标准化环境，再过滤执行不稳定或无法区分模型的任务。RSI-Dojo 得到 281 个训练环境，通过额外 Harness 指导采集前沿模型轨迹，并经过程质量和最终效果过滤后微调 Agent。正文 §3 成本过高，不复现（审查 DONE）。未运行完整实验，未产生本地模型结果。收录状态：deferred_high_cost / review_only。成本过高，不复现（审查 DONE）。本条没有 runtime、Adapter、metrics、模型下载或 GPU 收据，也没有宣称 281 个训练环境已在本库接入。仅记录来源、方法、成本与原图。不将公开论文阈值写成一个空环境来宣称 Agent 学会训练，也不伪造任务数据、轨迹、模型权重或留出分数。RSI 汇总应链接本条，但不能作为可执行 Evolve operator。  Harness 与自我改进 RSI 自动后训练环境 Agent 运行流程与自进化：改的是哪一层 RSI-Dojo提供281个环境，为什么不能概括成又一个RL loss？ 它主要构建可执行后训练任务和筛过的Agent轨迹，让模型学习如何选数据、训练和迭代；环境筛选阈值不是通用策略梯度公式。外部Harness改进与通过轨迹微调把能力内化进模型也不同。 教学例：一个任务提供数据、评测脚本和反馈接口；另一层才是Agent根据这些反馈选择训练步骤。仅写一个奖励公式不会自动生成281个可运行环境。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-rsi-dojo-4ed293dc" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-c9546dd302e0dd35">RSI-Dojo提供281个环境，为什么不能概括成又一个RL loss？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-dojo">Training LLM Agents to Automate LLM Post-Training with RSI-Dojo</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它主要构建可执行后训练任务和筛过的Agent轨迹，让模型学习如何选数据、训练和迭代；环境筛选阈值不是通用策略梯度公式。外部Harness改进与通过轨迹微调把能力内化进模型也不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个任务提供数据、评测脚本和反馈接口；另一层才是Agent根据这些反馈选择训练步骤。仅写一个奖励公式不会自动生成281个可运行环境。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03698">原论文</a> · <a href="../../../../agent-research/2611.03698-rsi-dojo/">实现解读</a> · <a href="#qa-c9546dd302e0dd35">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-dojo" data-paper-title="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo Agent The Chinese University of Hong Kong 2026-10-29 优化外部 Harness 与让模型内化“如何做后训练”不是同一问题。RSI-Craft 从论文/InspectAI 找任务，实际安装并检验评测，标准化环境，再过滤执行不稳定或无法区分模型的任务。RSI-Dojo 得到 281 个训练环境，通过额外 Harness 指导采集前沿模型轨迹，并经过程质量和最终效果过滤后微调 Agent。正文 §3 成本过高，不复现（审查 DONE）。未运行完整实验，未产生本地模型结果。收录状态：deferred_high_cost / review_only。成本过高，不复现（审查 DONE）。本条没有 runtime、Adapter、metrics、模型下载或 GPU 收据，也没有宣称 281 个训练环境已在本库接入。仅记录来源、方法、成本与原图。不将公开论文阈值写成一个空环境来宣称 Agent 学会训练，也不伪造任务数据、轨迹、模型权重或留出分数。RSI 汇总应链接本条，但不能作为可执行 Evolve operator。  Harness 与自我改进 RSI 自动后训练环境 Agent 运行流程与自进化：改的是哪一层 一个有400例、大小模型都得0.9的任务，是否会因数据多且执行稳定而保留？ 不会。样本超过300先下采样至300，但大小模型都高于80%会被可区分性过滤剔除；分差还须至少10个百分点。环境能执行只是可靠性条件之一，不代表任务对后训练有足够学习信号。 教学例：0.9与0.9过于容易；0.45与0.60既不在双高/双低区间，分差15个百分点，可继续接受其他协议检查。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-c4a6d366c38d66a2">一个有400例、大小模型都得0.9的任务，是否会因数据多且执行稳定而保留？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-dojo">Training LLM Agents to Automate LLM Post-Training with RSI-Dojo</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不会。样本超过300先下采样至300，但大小模型都高于80%会被可区分性过滤剔除；分差还须至少10个百分点。环境能执行只是可靠性条件之一，不代表任务对后训练有足够学习信号。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：0.9与0.9过于容易；0.45与0.60既不在双高/双低区间，分差15个百分点，可继续接受其他协议检查。</p>
<p class="ar-learning-sources">依据：核心公式、背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03698">原论文</a> · <a href="../../../../agent-research/2611.03698-rsi-dojo/">实现解读</a> · <a href="#qa-c4a6d366c38d66a2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-dojo" data-paper-title="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo Agent The Chinese University of Hong Kong 2026-10-29 优化外部 Harness 与让模型内化“如何做后训练”不是同一问题。RSI-Craft 从论文/InspectAI 找任务，实际安装并检验评测，标准化环境，再过滤执行不稳定或无法区分模型的任务。RSI-Dojo 得到 281 个训练环境，通过额外 Harness 指导采集前沿模型轨迹，并经过程质量和最终效果过滤后微调 Agent。正文 §3 成本过高，不复现（审查 DONE）。未运行完整实验，未产生本地模型结果。收录状态：deferred_high_cost / review_only。成本过高，不复现（审查 DONE）。本条没有 runtime、Adapter、metrics、模型下载或 GPU 收据，也没有宣称 281 个训练环境已在本库接入。仅记录来源、方法、成本与原图。不将公开论文阈值写成一个空环境来宣称 Agent 学会训练，也不伪造任务数据、轨迹、模型权重或留出分数。RSI 汇总应链接本条，但不能作为可执行 Evolve operator。  Harness 与自我改进 RSI 自动后训练环境 Agent 运行流程与自进化：改的是哪一层 为什么完成训练命令的轨迹，仍不能直接作为高质量训练数据？ 论文另用rubric质量过滤排除不良过程，再用outcome过滤检查最终提交是否有可测改善。成功执行命令、日志完整、训练loss下降与目标benchmark改善是不同证据；不能只依据一个就宣布Agent已会后训练。 教学例：训练无报错且loss下降，但评测使用了错误输出格式，这条轨迹仍不构成有效目标提升；反过来最终分数高也不能抹掉明显违规的数据使用。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-79871381bf7eeb7f">为什么完成训练命令的轨迹，仍不能直接作为高质量训练数据？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-dojo">Training LLM Agents to Automate LLM Post-Training with RSI-Dojo</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>论文另用rubric质量过滤排除不良过程，再用outcome过滤检查最终提交是否有可测改善。成功执行命令、日志完整、训练loss下降与目标benchmark改善是不同证据；不能只依据一个就宣布Agent已会后训练。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：训练无报错且loss下降，但评测使用了错误输出格式，这条轨迹仍不构成有效目标提升；反过来最终分数高也不能抹掉明显违规的数据使用。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03698">原论文</a> · <a href="../../../../agent-research/2611.03698-rsi-dojo/">实现解读</a> · <a href="#qa-79871381bf7eeb7f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-dojo" data-paper-title="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Training LLM Agents to Automate LLM Post-Training with RSI-Dojo Agent The Chinese University of Hong Kong 2026-10-29 优化外部 Harness 与让模型内化“如何做后训练”不是同一问题。RSI-Craft 从论文/InspectAI 找任务，实际安装并检验评测，标准化环境，再过滤执行不稳定或无法区分模型的任务。RSI-Dojo 得到 281 个训练环境，通过额外 Harness 指导采集前沿模型轨迹，并经过程质量和最终效果过滤后微调 Agent。正文 §3 成本过高，不复现（审查 DONE）。未运行完整实验，未产生本地模型结果。收录状态：deferred_high_cost / review_only。成本过高，不复现（审查 DONE）。本条没有 runtime、Adapter、metrics、模型下载或 GPU 收据，也没有宣称 281 个训练环境已在本库接入。仅记录来源、方法、成本与原图。不将公开论文阈值写成一个空环境来宣称 Agent 学会训练，也不伪造任务数据、轨迹、模型权重或留出分数。RSI 汇总应链接本条，但不能作为可执行 Evolve operator。  Harness 与自我改进 RSI 自动后训练环境 Agent 运行流程与自进化：改的是哪一层 这篇收录后没有runtime和metrics，为什么不是未完成的自动重试TODO？ 这是按公开成本作出的终态：9B/35B-A3B微调、前沿轨迹和每任务5或10小时评测超出低成本单卡范围。审查DONE表示方法与不复现边界已核对，不表示代码/模型能力已实现；不应创建虚假收据、Evolve算子或循环重试。 教学例：学习卡可解释0.45与0.60的阈值，但不能把这两个教学数字写入metrics当作真实Qwen/GPT评测结果。 2026-11-04">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-e6598fc7206b6d3e">这篇收录后没有runtime和metrics，为什么不是未完成的自动重试TODO？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-dojo">Training LLM Agents to Automate LLM Post-Training with RSI-Dojo</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-04 · The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这是按公开成本作出的终态：9B/35B-A3B微调、前沿轨迹和每任务5或10小时评测超出低成本单卡范围。审查DONE表示方法与不复现边界已核对，不表示代码/模型能力已实现；不应创建虚假收据、Evolve算子或循环重试。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：学习卡可解释0.45与0.60的阈值，但不能把这两个教学数字写入metrics当作真实Qwen/GPT评测结果。</p>
<p class="ar-learning-sources">依据：本地结果与负控、高成本完整实验、代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2611.03698">原论文</a> · <a href="../../../../agent-research/2611.03698-rsi-dojo/">实现解读</a> · <a href="#qa-e6598fc7206b6d3e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evalalloc" data-paper-title="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution? Agent The University of Hong Kong 2026-10-27 搜索过程需要便宜但可比较的反馈，最后选冠军则需要更精确的实测确认。EvalAlloc先完整评测少量warmup候选，选出共享信息项并拟合响应模型；搜索时固定item参照，只推断新候选参数，再把真实观测与未观测预测补全。最终以公共随机prefix逐轮确认，复用搜索缓存而不是重新全跑。 完整LLM搜索/多基准实验成本过高，不复现（审查 DONE）；API只有SEARCH item索引和稀疏真实观测，没有DEV/TEST答案或完整隐藏成绩矩阵。FrozenItemModel复制并只读保存外部item参数/prior，MAP只改新candidate参数；来自外部的拟合数据与cross-fit provenance仍须调用者核验，布尔/身份声明不能替代真实训练证据。  自进化与工作流 预算分配与可靠选择 Agent 运行流程与自进化：改的是哪一层 搜索反馈便宜就够了，为什么最后仍要做额外确认？ 搜索时只需足够可比的低成本反馈来指导提案；最后选冠军需要区分接近的候选。EvalAlloc因此把预算分成共享信息项的稀疏搜索和复用缓存的配对确认，最终完整prefix靠真实观测决定，而不是一直相信模型补全。 教学例：两个候选预测分只差0.01时，可以先据便宜反馈继续探索，但最终选哪个不应只看这个不确定的差值。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-evalalloc-e28d06aa" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-475561c032d4eedb">搜索反馈便宜就够了，为什么最后仍要做额外确认？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevalalloc">Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · The University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>搜索时只需足够可比的低成本反馈来指导提案；最后选冠军需要区分接近的候选。EvalAlloc因此把预算分成共享信息项的稀疏搜索和复用缓存的配对确认，最终完整prefix靠真实观测决定，而不是一直相信模型补全。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两个候选预测分只差0.01时，可以先据便宜反馈继续探索，但最终选哪个不应只看这个不确定的差值。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.37276v1">原论文</a> · <a href="../../../../agent-research/2610.37276-evalalloc/">实现解读</a> · <a href="#qa-475561c032d4eedb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evalalloc" data-paper-title="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution? Agent The University of Hong Kong 2026-10-27 搜索过程需要便宜但可比较的反馈，最后选冠军则需要更精确的实测确认。EvalAlloc先完整评测少量warmup候选，选出共享信息项并拟合响应模型；搜索时固定item参照，只推断新候选参数，再把真实观测与未观测预测补全。最终以公共随机prefix逐轮确认，复用搜索缓存而不是重新全跑。 完整LLM搜索/多基准实验成本过高，不复现（审查 DONE）；API只有SEARCH item索引和稀疏真实观测，没有DEV/TEST答案或完整隐藏成绩矩阵。FrozenItemModel复制并只读保存外部item参数/prior，MAP只改新candidate参数；来自外部的拟合数据与cross-fit provenance仍须调用者核验，布尔/身份声明不能替代真实训练证据。  自进化与工作流 预算分配与可靠选择 Agent 运行流程与自进化：改的是哪一层 一个任务拿到0.9部分分，能否给信息项获取统计的成功次数加0.9？ 不能。论文获取统计只计满分次数a_i，用Beta后验估计p(1-p)的保守信息度；部分分在这个统计中计未满分，但仍作为分数进入响应模型。把两个阶段混用，会改变被选入sharedcore的item。 教学例：十次都是0.9分，获取统计a=0、n=10，不是a=9；这不是说0.9分在模型拟合和最终成绩中被当成0。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-acbbb6ce4a3b415b">一个任务拿到0.9部分分，能否给信息项获取统计的成功次数加0.9？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevalalloc">Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · The University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。论文获取统计只计满分次数a_i，用Beta后验估计p(1-p)的保守信息度；部分分在这个统计中计未满分，但仍作为分数进入响应模型。把两个阶段混用，会改变被选入sharedcore的item。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：十次都是0.9分，获取统计a=0、n=10，不是a=9；这不是说0.9分在模型拟合和最终成绩中被当成0。</p>
<p class="ar-learning-sources">依据：核心公式、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.37276v1">原论文</a> · <a href="../../../../agent-research/2610.37276-evalalloc/">实现解读</a> · <a href="#qa-acbbb6ce4a3b415b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evalalloc" data-paper-title="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution? Agent The University of Hong Kong 2026-10-27 搜索过程需要便宜但可比较的反馈，最后选冠军则需要更精确的实测确认。EvalAlloc先完整评测少量warmup候选，选出共享信息项并拟合响应模型；搜索时固定item参照，只推断新候选参数，再把真实观测与未观测预测补全。最终以公共随机prefix逐轮确认，复用搜索缓存而不是重新全跑。 完整LLM搜索/多基准实验成本过高，不复现（审查 DONE）；API只有SEARCH item索引和稀疏真实观测，没有DEV/TEST答案或完整隐藏成绩矩阵。FrozenItemModel复制并只读保存外部item参数/prior，MAP只改新candidate参数；来自外部的拟合数据与cross-fit provenance仍须调用者核验，布尔/身份声明不能替代真实训练证据。  自进化与工作流 预算分配与可靠选择 Agent 运行流程与自进化：改的是哪一层 为什么相同大小的独立随机item集合不等于sharedcore？ 共同item为候选差值引入配对协方差，竞争候选常在多数item上一致，配对有助于减少集合难度差异。冻结item模型和prior还保证历代分数用同一参照；如果每个候选都重拟合item参数，旧分数与新分数就不再处于相同尺度。这个益处仍依赖候选相关性，不是普遍无条件降方差保证。 教学例：候选A全碰难题、B全碰易题时，平均分不能直接比较；让两者至少共享同一信息核心，比只规定两者都做60题更有可比性。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-19ec74cd1e637afe">为什么相同大小的独立随机item集合不等于sharedcore？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevalalloc">Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · The University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>共同item为候选差值引入配对协方差，竞争候选常在多数item上一致，配对有助于减少集合难度差异。冻结item模型和prior还保证历代分数用同一参照；如果每个候选都重拟合item参数，旧分数与新分数就不再处于相同尺度。这个益处仍依赖候选相关性，不是普遍无条件降方差保证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：候选A全碰难题、B全碰易题时，平均分不能直接比较；让两者至少共享同一信息核心，比只规定两者都做60题更有可比性。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.37276v1">原论文</a> · <a href="../../../../agent-research/2610.37276-evalalloc/">实现解读</a> · <a href="#qa-19ec74cd1e637afe">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evalalloc" data-paper-title="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution? Agent The University of Hong Kong 2026-10-27 搜索过程需要便宜但可比较的反馈，最后选冠军则需要更精确的实测确认。EvalAlloc先完整评测少量warmup候选，选出共享信息项并拟合响应模型；搜索时固定item参照，只推断新候选参数，再把真实观测与未观测预测补全。最终以公共随机prefix逐轮确认，复用搜索缓存而不是重新全跑。 完整LLM搜索/多基准实验成本过高，不复现（审查 DONE）；API只有SEARCH item索引和稀疏真实观测，没有DEV/TEST答案或完整隐藏成绩矩阵。FrozenItemModel复制并只读保存外部item参数/prior，MAP只改新candidate参数；来自外部的拟合数据与cross-fit provenance仍须调用者核验，布尔/身份声明不能替代真实训练证据。  自进化与工作流 预算分配与可靠选择 Agent 运行流程与自进化：改的是哪一层 配对确认为什么保留搜索缓存的union，并检查cross-fit训练candidate身份？ 已执行cell不应重付成本，公共prefix只补缺失item；union也不能删掉原来的candidate特定观测。后续校正使用外部两折refit预测，当前candidate不能训练用来校正自己的item模型，否则产生自拟合偏差。全部item真实观测到时校正项为零。 教学例：A在搜索中已做item4，即使首轮prefix只有0/1/2，也保留4；计划需要四个新cell却只剩三个预算时应整轮拒绝，不能偷偷读完整隐藏成绩矩阵来选冠军。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-cd62ca40b7b37d16">配对确认为什么保留搜索缓存的union，并检查cross-fit训练candidate身份？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevalalloc">Where Should the Evaluation Budget Go in LLM-Driven Agent Scaffold Evolution?</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · The University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>已执行cell不应重付成本，公共prefix只补缺失item；union也不能删掉原来的candidate特定观测。后续校正使用外部两折refit预测，当前candidate不能训练用来校正自己的item模型，否则产生自拟合偏差。全部item真实观测到时校正项为零。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：A在搜索中已做item4，即使首轮prefix只有0/1/2，也保留4；计划需要四个新cell却只剩三个预算时应整轮拒绝，不能偷偷读完整隐藏成绩矩阵来选冠军。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.37276v1">原论文</a> · <a href="../../../../agent-research/2610.37276-evalalloc/">实现解读</a> · <a href="#qa-cd62ca40b7b37d16">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ruharness" data-paper-title="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement Agent Harbin Institute of Technology 2026-10-27 Agent解决早期缺陷后，固定rubric可能继续奖励已经会做的事，却遗漏后来出现的行为问题。RuHarness交替进化rubric与harness：从执行轨迹发现可检验的标准，先让看不到任务最终结果的judge判断Satisfied、Violated或N/A，再把这些行为判断与外部任务结果统计关联，找出仍能解释当前失败的标准。不是命中几次失败就直接排最前。样本少时点估计容易虚高，方法对成功/失败与三种行为标签形成的六格联合分布做后验采样，以效用低分位选active标准。 完整实验：成本过高，不复现（审查 DONE），不自动重试。纯CPU三种子统计诊断：独立六格计数/公式参考、相同违规集合的Jaccard=1、联合Dirichlet完整参考、固定seed可重复、inactive不入选、未通过外部验证器的高分候选被排除，以及恰好0.05的增益不晋级。本地状态：L1 统计与验证门槛组件，diagnostic only，不是完整harness进化或Agent能力实现。完整实验：成本过高，不复现（审查 DONE），不自动重试。输入是外部行为标签和任务结果，代码分别校验两种数据类型。contingency统计六格；set_statistics按真实轨迹位置计算N与Red；  Agent自我进化 Rubric与Harness协同进化 Agent 运行流程与自进化：改的是哪一层 Agent已经能自己改harness了，为什么还要同时更新rubric？ harness修复早期问题后，失败分布会变化。固定标准可能一直追踪已经消失的缺陷，也可能忽视新出现的行为问题。RuHarness从当前执行轨迹重新评估标准，保持任务目标不变，再用当前有诊断价值的标准指导下一步修改。 教学例：早期主要忘记调用搜索，后来搜索已正常但常在证据不足时提前提交。继续只奖励‘调用过搜索’就难以定位后一个问题。 2026-10-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-ruharness-cecd9850" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2e575e0803773eb3">Agent已经能自己改harness了，为什么还要同时更新rubric？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aruharness">When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-29 · Harbin Institute of Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>harness修复早期问题后，失败分布会变化。固定标准可能一直追踪已经消失的缺陷，也可能忽视新出现的行为问题。RuHarness从当前执行轨迹重新评估标准，保持任务目标不变，再用当前有诊断价值的标准指导下一步修改。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：早期主要忘记调用搜索，后来搜索已正常但常在证据不足时提前提交。继续只奖励‘调用过搜索’就难以定位后一个问题。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.36826v1">原论文</a> · <a href="../../../../agent-research/2610.36826-ruharness/">实现解读</a> · <a href="#qa-2e575e0803773eb3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ruharness" data-paper-title="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement Agent Harbin Institute of Technology 2026-10-27 Agent解决早期缺陷后，固定rubric可能继续奖励已经会做的事，却遗漏后来出现的行为问题。RuHarness交替进化rubric与harness：从执行轨迹发现可检验的标准，先让看不到任务最终结果的judge判断Satisfied、Violated或N/A，再把这些行为判断与外部任务结果统计关联，找出仍能解释当前失败的标准。不是命中几次失败就直接排最前。样本少时点估计容易虚高，方法对成功/失败与三种行为标签形成的六格联合分布做后验采样，以效用低分位选active标准。 完整实验：成本过高，不复现（审查 DONE），不自动重试。纯CPU三种子统计诊断：独立六格计数/公式参考、相同违规集合的Jaccard=1、联合Dirichlet完整参考、固定seed可重复、inactive不入选、未通过外部验证器的高分候选被排除，以及恰好0.05的增益不晋级。本地状态：L1 统计与验证门槛组件，diagnostic only，不是完整harness进化或Agent能力实现。完整实验：成本过高，不复现（审查 DONE），不自动重试。输入是外部行为标签和任务结果，代码分别校验两种数据类型。contingency统计六格；set_statistics按真实轨迹位置计算N与Red；  Agent自我进化 Rubric与Harness协同进化 Agent 运行流程与自进化：改的是哪一层 为什么区分度、覆盖率和预测性要从同一六格后验一起计算？ 三项统计来自同一成功/失败乘Violated/Satisfied/N/A列联表，本来相关。论文给六格各加0.5，抽2000份联合Dirichlet样本；每份重算三项，再取效用0.2分位。分别独立采样会丢掉共同数据的相关性。N和Red来自轨迹集合，采样时保持固定。 教学例：一个标准只观察到2次违规且都失败，点估计会很高；低分位后验会反映证据少的不确定性，而不会把2次命中等同于上百次稳定观测。 2026-10-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-8cfddc49739eda77">为什么区分度、覆盖率和预测性要从同一六格后验一起计算？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aruharness">When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-29 · Harbin Institute of Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>三项统计来自同一成功/失败乘Violated/Satisfied/N/A列联表，本来相关。论文给六格各加0.5，抽2000份联合Dirichlet样本；每份重算三项，再取效用0.2分位。分别独立采样会丢掉共同数据的相关性。N和Red来自轨迹集合，采样时保持固定。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个标准只观察到2次违规且都失败，点估计会很高；低分位后验会反映证据少的不确定性，而不会把2次命中等同于上百次稳定观测。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.36826v1">原论文</a> · <a href="../../../../agent-research/2610.36826-ruharness/">实现解读</a> · <a href="#qa-8cfddc49739eda77">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ruharness" data-paper-title="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement Agent Harbin Institute of Technology 2026-10-27 Agent解决早期缺陷后，固定rubric可能继续奖励已经会做的事，却遗漏后来出现的行为问题。RuHarness交替进化rubric与harness：从执行轨迹发现可检验的标准，先让看不到任务最终结果的judge判断Satisfied、Violated或N/A，再把这些行为判断与外部任务结果统计关联，找出仍能解释当前失败的标准。不是命中几次失败就直接排最前。样本少时点估计容易虚高，方法对成功/失败与三种行为标签形成的六格联合分布做后验采样，以效用低分位选active标准。 完整实验：成本过高，不复现（审查 DONE），不自动重试。纯CPU三种子统计诊断：独立六格计数/公式参考、相同违规集合的Jaccard=1、联合Dirichlet完整参考、固定seed可重复、inactive不入选、未通过外部验证器的高分候选被排除，以及恰好0.05的增益不晋级。本地状态：L1 统计与验证门槛组件，diagnostic only，不是完整harness进化或Agent能力实现。完整实验：成本过高，不复现（审查 DONE），不自动重试。输入是外部行为标签和任务结果，代码分别校验两种数据类型。contingency统计六格；set_statistics按真实轨迹位置计算N与Red；  Agent自我进化 Rubric与Harness协同进化 Agent 运行流程与自进化：改的是哪一层 候选更符合rubric，是否就能直接升为下一轮harness？ 不能。rubric用来定位行为弱点与指导提案，不替代真正任务效果。论文要求候选先通过外部验证器，再在独立validation上与当前harness比较；只有最高分候选的增益严格超过门槛才更新，最终test不参与这个选择。 教学例：候选增加了很多‘检查证据’文字，但validation成功率没有提高，就应保留当前harness，而不是仅凭更漂亮的自我检查日志晋级。 2026-10-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-503b195db49bbbcd">候选更符合rubric，是否就能直接升为下一轮harness？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aruharness">When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-29 · Harbin Institute of Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。rubric用来定位行为弱点与指导提案，不替代真正任务效果。论文要求候选先通过外部验证器，再在独立validation上与当前harness比较；只有最高分候选的增益严格超过门槛才更新，最终test不参与这个选择。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：候选增加了很多‘检查证据’文字，但validation成功率没有提高，就应保留当前harness，而不是仅凭更漂亮的自我检查日志晋级。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.36826v1">原论文</a> · <a href="../../../../agent-research/2610.36826-ruharness/">实现解读</a> · <a href="#qa-503b195db49bbbcd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ruharness" data-paper-title="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement Agent Harbin Institute of Technology 2026-10-27 Agent解决早期缺陷后，固定rubric可能继续奖励已经会做的事，却遗漏后来出现的行为问题。RuHarness交替进化rubric与harness：从执行轨迹发现可检验的标准，先让看不到任务最终结果的judge判断Satisfied、Violated或N/A，再把这些行为判断与外部任务结果统计关联，找出仍能解释当前失败的标准。不是命中几次失败就直接排最前。样本少时点估计容易虚高，方法对成功/失败与三种行为标签形成的六格联合分布做后验采样，以效用低分位选active标准。 完整实验：成本过高，不复现（审查 DONE），不自动重试。纯CPU三种子统计诊断：独立六格计数/公式参考、相同违规集合的Jaccard=1、联合Dirichlet完整参考、固定seed可重复、inactive不入选、未通过外部验证器的高分候选被排除，以及恰好0.05的增益不晋级。本地状态：L1 统计与验证门槛组件，diagnostic only，不是完整harness进化或Agent能力实现。完整实验：成本过高，不复现（审查 DONE），不自动重试。输入是外部行为标签和任务结果，代码分别校验两种数据类型。contingency统计六格；set_statistics按真实轨迹位置计算N与Red；  Agent自我进化 Rubric与Harness协同进化 Agent 运行流程与自进化：改的是哪一层 outcome-blind判断与后续使用成功/失败标签做统计矛盾吗？ 不矛盾。判断标准是否被满足时，judge只能看到行为证据，避免拿最终成败倒推违规；判断完成后，外部统计层才把行为标签与任务结果组合成六格表。组件只接收这两份输入，无法自动证明外部judge确实被盲化，不能据此宣称完整评测流程已接入。 教学例：先独立标记‘提交前是否检查目标文件’，封存标签后才揭晓测试成功与否；不能看到失败后才把原来模糊的检查行为改判违规。 2026-10-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-3ad4f868d9fa0da1">outcome-blind判断与后续使用成功/失败标签做统计矛盾吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aruharness">When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-29 · Harbin Institute of Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不矛盾。判断标准是否被满足时，judge只能看到行为证据，避免拿最终成败倒推违规；判断完成后，外部统计层才把行为标签与任务结果组合成六格表。组件只接收这两份输入，无法自动证明外部judge确实被盲化，不能据此宣称完整评测流程已接入。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：先独立标记‘提交前是否检查目标文件’，封存标签后才揭晓测试成功与否；不能看到失败后才把原来模糊的检查行为改判违规。</p>
<p class="ar-learning-sources">依据：背景与主要改动、数据协议与实现边界、本地结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.36826v1">原论文</a> · <a href="../../../../agent-research/2610.36826-ruharness/">实现解读</a> · <a href="#qa-3ad4f868d9fa0da1">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnessmm" data-paper-title="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency Agent Tsinghua University 2026-10-23 Agent 在得到工具反馈后经常再调用模型，即使上一轮推理已确定下一步命令。HarnessMM 的 EDG 只保存先前确实完成语义解析的动作及完整字面参数；GDR 检查前置任务完成、public guard 真和参数闭合，再选一个合格节点或 abstain。不支持的观察、缺少依赖、需要新语义判断时回到原慢 actor。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。无 adapter、operator、运行命令、metrics 或 GPU receipt。本地不实现原生 harness 替代器，不制造 fake callback/receipt，不执行 LLM 生成动作或 shell，不用确定性 fixture 证明节省 token。仅保留规范文献及成本终态；promotion_eligible=false、evolve_integrated=false。既有 Agent tracing 框架不等于本论文已集成。  Agent评测与自进化 原生harness回调替代与成本审计 Agent 运行流程与自进化：改的是哪一层 HarnessMM 为什么认为工具反馈后再调用一次模型，有时是在重复已经完成的判断？ Agent 可能已在上一轮确定某个后续命令，只是等待前置工具返回；条件满足后再让模型重新推理，未必增加新信息。HarnessMM 研究复用这种已确定决策来减少慢调用。需要新的语义理解时仍应交回模型，复用范围不能扩展成任意预测未来动作。 教学例：已明确“文件创建成功后运行指定测试”，成功回执到来时可检查条件并执行；若出现未知错误，则需要重新判断。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-harnessmm-efa1b75e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-1f97e11482fc1d08">HarnessMM 为什么认为工具反馈后再调用一次模型，有时是在重复已经完成的判断？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnessmm">HarnessMM: Recursive Self-Improvement for Harness Token Efficiency</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Agent 可能已在上一轮确定某个后续命令，只是等待前置工具返回；条件满足后再让模型重新推理，未必增加新信息。HarnessMM 研究复用这种已确定决策来减少慢调用。需要新的语义理解时仍应交回模型，复用范围不能扩展成任意预测未来动作。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：已明确“文件创建成功后运行指定测试”，成功回执到来时可检查条件并执行；若出现未知错误，则需要重新判断。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32813v1">原论文</a> · <a href="../../../../agent-research/2610.32813-harnessmm/">实现解读</a> · <a href="#qa-1f97e11482fc1d08">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnessmm" data-paper-title="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency Agent Tsinghua University 2026-10-23 Agent 在得到工具反馈后经常再调用模型，即使上一轮推理已确定下一步命令。HarnessMM 的 EDG 只保存先前确实完成语义解析的动作及完整字面参数；GDR 检查前置任务完成、public guard 真和参数闭合，再选一个合格节点或 abstain。不支持的观察、缺少依赖、需要新语义判断时回到原慢 actor。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。无 adapter、operator、运行命令、metrics 或 GPU receipt。本地不实现原生 harness 替代器，不制造 fake callback/receipt，不执行 LLM 生成动作或 shell，不用确定性 fixture 证明节省 token。仅保留规范文献及成本终态；promotion_eligible=false、evolve_integrated=false。既有 Agent tracing 框架不等于本论文已集成。  Agent评测与自进化 原生harness回调替代与成本审计 Agent 运行流程与自进化：改的是哪一层 参数闭合和 guard 为真，为什么还不足以证明省掉一次模型调用既正确又真实？ 这些条件只支持某条动作可被复用，语义是否完成任务仍需原评测器判断。执行证书还要绑定精确参数、前驱回执与工具结果，并审计原注册边界的慢调用确实未发生；理论上可跳过与物理调用实际减少是两件事，失败和恢复成本也不能漏算。 例如图里已有可执行测试命令，系统可直接调用，但必须留下真实测试回执并确认未另发一次慢模型请求，才能计入节省。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-f0cd3e3e41dc248b">参数闭合和 guard 为真，为什么还不足以证明省掉一次模型调用既正确又真实？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnessmm">HarnessMM: Recursive Self-Improvement for Harness Token Efficiency</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这些条件只支持某条动作可被复用，语义是否完成任务仍需原评测器判断。执行证书还要绑定精确参数、前驱回执与工具结果，并审计原注册边界的慢调用确实未发生；理论上可跳过与物理调用实际减少是两件事，失败和恢复成本也不能漏算。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如图里已有可执行测试命令，系统可直接调用，但必须留下真实测试回执并确认未另发一次慢模型请求，才能计入节省。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32813v1">原论文</a> · <a href="../../../../agent-research/2610.32813-harnessmm/">实现解读</a> · <a href="#qa-f0cd3e3e41dc248b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnessmm" data-paper-title="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency Agent Tsinghua University 2026-10-23 Agent 在得到工具反馈后经常再调用模型，即使上一轮推理已确定下一步命令。HarnessMM 的 EDG 只保存先前确实完成语义解析的动作及完整字面参数；GDR 检查前置任务完成、public guard 真和参数闭合，再选一个合格节点或 abstain。不支持的观察、缺少依赖、需要新语义判断时回到原慢 actor。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。无 adapter、operator、运行命令、metrics 或 GPU receipt。本地不实现原生 harness 替代器，不制造 fake callback/receipt，不执行 LLM 生成动作或 shell，不用确定性 fixture 证明节省 token。仅保留规范文献及成本终态；promotion_eligible=false、evolve_integrated=false。既有 Agent tracing 框架不等于本论文已集成。  Agent评测与自进化 原生harness回调替代与成本审计 Agent 运行流程与自进化：改的是哪一层 复用已确定动作与让模型规划新动作，在线决策自由度有什么区别？ 复用只在先前完成语义解析、参数完整且条件满足的动作中选择，不能凭当前观察自由补参数或发明新步骤；规划则需要解释新信息并构造行动。前者可跳过重复推理，但受覆盖范围限制，不支持或需新判断时应 abstain，不能把结构条件通过当成语义正确。 教学例：已保存的精确测试命令可按成功回执触发；临时发现新的依赖冲突时，不能由复用器猜一个修复命令。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8a00533c8b214ed6">复用已确定动作与让模型规划新动作，在线决策自由度有什么区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnessmm">HarnessMM: Recursive Self-Improvement for Harness Token Efficiency</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>复用只在先前完成语义解析、参数完整且条件满足的动作中选择，不能凭当前观察自由补参数或发明新步骤；规划则需要解释新信息并构造行动。前者可跳过重复推理，但受覆盖范围限制，不支持或需新判断时应 abstain，不能把结构条件通过当成语义正确。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：已保存的精确测试命令可按成功回执触发；临时发现新的依赖冲突时，不能由复用器猜一个修复命令。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32813v1">原论文</a> · <a href="../../../../agent-research/2610.32813-harnessmm/">实现解读</a> · <a href="#qa-8a00533c8b214ed6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnessmm" data-paper-title="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency Agent Tsinghua University 2026-10-23 Agent 在得到工具反馈后经常再调用模型，即使上一轮推理已确定下一步命令。HarnessMM 的 EDG 只保存先前确实完成语义解析的动作及完整字面参数；GDR 检查前置任务完成、public guard 真和参数闭合，再选一个合格节点或 abstain。不支持的观察、缺少依赖、需要新语义判断时回到原慢 actor。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。无 adapter、operator、运行命令、metrics 或 GPU receipt。本地不实现原生 harness 替代器，不制造 fake callback/receipt，不执行 LLM 生成动作或 shell，不用确定性 fixture 证明节省 token。仅保留规范文献及成本终态；promotion_eligible=false、evolve_integrated=false。既有 Agent tracing 框架不等于本论文已集成。  Agent评测与自进化 原生harness回调替代与成本审计 Agent 运行流程与自进化：改的是哪一层 核算 HarnessMM 成本时，为什么连失败、fallback 和开发阶段都不能漏记？ 完整 episode 要累计所有实际调用的输入输出 token，包括生成复用结构、选择、额外上下文、失败恢复和最终整理，cached input 也属于账目。开发成本另记并按部署次数摊销。少一次慢调用只是局部证据，不能直接推出总 token、延迟或能耗都降低。 教学例：省去一次主模型调用，却新增两次选择与恢复调用，应全部计入；一次性建图成本还需按实际复用任务数摊销。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-403e05ae2ac0edb4">核算 HarnessMM 成本时，为什么连失败、fallback 和开发阶段都不能漏记？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnessmm">HarnessMM: Recursive Self-Improvement for Harness Token Efficiency</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>完整 episode 要累计所有实际调用的输入输出 token，包括生成复用结构、选择、额外上下文、失败恢复和最终整理，cached input 也属于账目。开发成本另记并按部署次数摊销。少一次慢调用只是局部证据，不能直接推出总 token、延迟或能耗都降低。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：省去一次主模型调用，却新增两次选择与恢复调用，应全部计入；一次性建图成本还需按实际复用任务数摊销。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32813v1">原论文</a> · <a href="../../../../agent-research/2610.32813-harnessmm/">实现解读</a> · <a href="#qa-403e05ae2ac0edb4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:image-rsi" data-paper-title="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation Agent University of Science and Technology of China 2026-10-23 图像生成器即使输出好看，也可能遗漏数量、空间关系、特定文字或身份约束。ImageRSI 固定原始 requirements，以真实生成器产图、五维评审器提供缺陷证据并指导修复，再经独立配对与 holdout 接纳跨任务经验、离线升级 judge，不能靠删掉要求提高分数。经验抽取和经验复用分开：轨迹提议一个包含 Trigger、Negative Trigger、Action、Effect、Side Effects 的策略，不能直接激活。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞审查水位。无可执行 adapter、operator、训练命令、metrics 或 GPU receipt。只保存规范资料条目和原图，不提供可运行模型、打分代理、训练命令或伪单测。真实 generator、语义 judge、repair、paired admission 与 judge post-training 均未实现；promotion_eligible=false、evolve_integrated=false。  Agent评测与自进化 验证驱动图像生成与经验复用 Agent 运行流程与自进化：改的是哪一层 固定原始 requirements 为什么比只提高五维平均分更重要？ 图像修复应满足用户最初的数量、关系、文字与身份约束，不能通过删除难要求或平均抵消缺陷提高分数。五维评分用于定位问题，接纳还受硬 veto；漂亮但遗漏关键条件的图仍应失败，评审得分也不是生成结果本身的事实保证。 例如要求三只杯子且文字准确，画面美感再高也不能抵消只有两只杯子，修复不能把要求改成“两只或三只”。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-image-rsi-f8d5a27f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-33b4f94f521f4a4c">固定原始 requirements 为什么比只提高五维平均分更重要？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aimage-rsi">ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Science and Technology of China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>图像修复应满足用户最初的数量、关系、文字与身份约束，不能通过删除难要求或平均抵消缺陷提高分数。五维评分用于定位问题，接纳还受硬 veto；漂亮但遗漏关键条件的图仍应失败，评审得分也不是生成结果本身的事实保证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如要求三只杯子且文字准确，画面美感再高也不能抵消只有两只杯子，修复不能把要求改成“两只或三只”。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32120v1">原论文</a> · <a href="../../../../agent-research/2610.32120-image-rsi/">实现解读</a> · <a href="#qa-33b4f94f521f4a4c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:image-rsi" data-paper-title="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation Agent University of Science and Technology of China 2026-10-23 图像生成器即使输出好看，也可能遗漏数量、空间关系、特定文字或身份约束。ImageRSI 固定原始 requirements，以真实生成器产图、五维评审器提供缺陷证据并指导修复，再经独立配对与 holdout 接纳跨任务经验、离线升级 judge，不能靠删掉要求提高分数。经验抽取和经验复用分开：轨迹提议一个包含 Trigger、Negative Trigger、Action、Effect、Side Effects 的策略，不能直接激活。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞审查水位。无可执行 adapter、operator、训练命令、metrics 或 GPU receipt。只保存规范资料条目和原图，不提供可运行模型、打分代理、训练命令或伪单测。真实 generator、语义 judge、repair、paired admission 与 judge post-training 均未实现；promotion_eligible=false、evolve_integrated=false。  Agent评测与自进化 验证驱动图像生成与经验复用 Agent 运行流程与自进化：改的是哪一层 为什么循环内图像评分高，仍不能直接激活抽取出的经验策略？ 同一评审器引导修复又评价收益，可能强化自身偏差。经验需先在相同请求、配置和 seed 下做有无配对，由独立盲评校准，再经独立 holdout 接纳；硬约束也不能被平均高分掩盖，fallback 返回最好图不等于经验或图像已达接纳标准。 例如修复策略让评审偏爱的构图更漂亮，却漏掉指定人数；只有固定要求的独立配对与硬否决检查，才能暴露这种投机。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-f8c753569fbafcbc">为什么循环内图像评分高，仍不能直接激活抽取出的经验策略？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aimage-rsi">ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Science and Technology of China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>同一评审器引导修复又评价收益，可能强化自身偏差。经验需先在相同请求、配置和 seed 下做有无配对，由独立盲评校准，再经独立 holdout 接纳；硬约束也不能被平均高分掩盖，fallback 返回最好图不等于经验或图像已达接纳标准。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如修复策略让评审偏爱的构图更漂亮，却漏掉指定人数；只有固定要求的独立配对与硬否决检查，才能暴露这种投机。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32120v1">原论文</a> · <a href="../../../../agent-research/2610.32120-image-rsi/">实现解读</a> · <a href="#qa-f8c753569fbafcbc">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:image-rsi" data-paper-title="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation Agent University of Science and Technology of China 2026-10-23 图像生成器即使输出好看，也可能遗漏数量、空间关系、特定文字或身份约束。ImageRSI 固定原始 requirements，以真实生成器产图、五维评审器提供缺陷证据并指导修复，再经独立配对与 holdout 接纳跨任务经验、离线升级 judge，不能靠删掉要求提高分数。经验抽取和经验复用分开：轨迹提议一个包含 Trigger、Negative Trigger、Action、Effect、Side Effects 的策略，不能直接激活。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞审查水位。无可执行 adapter、operator、训练命令、metrics 或 GPU receipt。只保存规范资料条目和原图，不提供可运行模型、打分代理、训练命令或伪单测。真实 generator、语义 judge、repair、paired admission 与 judge post-training 均未实现；promotion_eligible=false、evolve_integrated=false。  Agent评测与自进化 验证驱动图像生成与经验复用 Agent 运行流程与自进化：改的是哪一层 经验抽取与独立 paired admission 为什么要分开？ 轨迹提出可复用策略只是候选，有无经验需在相同请求、输入、配置和 seed 下配对，再盲评校准并用独立 holdout。循环内 judge 可能偏爱自己指导的修改，不能直接用它的分数激活经验或让外部 test verdict 指导生成。 例如“加强空间描述”在当前一图有效，只能作为提案；还需新请求配对检查是否也会损害其他关系或风格。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-ae7e526e94592742">经验抽取与独立 paired admission 为什么要分开？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aimage-rsi">ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Science and Technology of China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>轨迹提出可复用策略只是候选，有无经验需在相同请求、输入、配置和 seed 下配对，再盲评校准并用独立 holdout。循环内 judge 可能偏爱自己指导的修改，不能直接用它的分数激活经验或让外部 test verdict 指导生成。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如“加强空间描述”在当前一图有效，只能作为提案；还需新请求配对检查是否也会损害其他关系或风格。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32120v1">原论文</a> · <a href="../../../../agent-research/2610.32120-image-rsi/">实现解读</a> · <a href="#qa-ae7e526e94592742">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:image-rsi" data-paper-title="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation Agent University of Science and Technology of China 2026-10-23 图像生成器即使输出好看，也可能遗漏数量、空间关系、特定文字或身份约束。ImageRSI 固定原始 requirements，以真实生成器产图、五维评审器提供缺陷证据并指导修复，再经独立配对与 holdout 接纳跨任务经验、离线升级 judge，不能靠删掉要求提高分数。经验抽取和经验复用分开：轨迹提议一个包含 Trigger、Negative Trigger、Action、Effect、Side Effects 的策略，不能直接激活。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞审查水位。无可执行 adapter、operator、训练命令、metrics 或 GPU receipt。只保存规范资料条目和原图，不提供可运行模型、打分代理、训练命令或伪单测。真实 generator、语义 judge、repair、paired admission 与 judge post-training 均未实现；promotion_eligible=false、evolve_integrated=false。  Agent评测与自进化 验证驱动图像生成与经验复用 Agent 运行流程与自进化：改的是哪一层 最多两次修复后返回最高分 fallback，是否表示 accepted？ 不表示。初始加两次修复的最好候选可作为 fallback，但若未过硬条件仍未接纳。judge 离线 SFT/GRPO 在采集轮之间更新，不在同一评测请求自改；本地真实生成、语义 judge 与训练链都未实现，不应把评分公式写成已验证系统。 例如三张图都拼错指定文字，返回其中最好看的一张仍是未通过，不能因有返回文件就统计 checklist 成功。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-132ef279c0c873ba">最多两次修复后返回最高分 fallback，是否表示 accepted？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aimage-rsi">ImageRSI: Verification-Driven Recursive Self-Improvement for Agentic Image Generation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Science and Technology of China</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不表示。初始加两次修复的最好候选可作为 fallback，但若未过硬条件仍未接纳。judge 离线 SFT/GRPO 在采集轮之间更新，不在同一评测请求自改；本地真实生成、语义 judge 与训练链都未实现，不应把评分公式写成已验证系统。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如三张图都拼错指定文字，返回其中最好看的一张仍是未通过，不能因有返回文件就统计 checklist 成功。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32120v1">原论文</a> · <a href="../../../../agent-research/2610.32120-image-rsi/">实现解读</a> · <a href="#qa-132ef279c0c873ba">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-opt" data-paper-title="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training Agent Purdue University 2026-10-23 单次优化器 Agent 能根据当前训练调整程序，却不会自动把经验带到下一次训练。RSI-Opt 让代码 Agent 根据真实训练证据改写 updater，再将 prompt、自然语言 playbook、代码 library 与 cadence 作为可继承策略，通过外层训练评估递归演化。内层训练保持模型、数据顺序、loss、batch size 和更新步数固定，Agent 在 20 个预定机会读取训练损失/诊断；异常更新器经过短试验后回滚。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。没有可执行 adapter、operator、命令、metrics 或 GPU receipt。仅规范收录方法、风险、原图和成本；没有本地优化器 Agent 或跨run控制器，没有用父策略采样公式冒充整篇论文。promotion_eligible=false、evolve_integrated=false。不会把已有通用进化控制器的名字登记为“已集成”。  Agent评测与自进化 优化器程序与跨运行策略演化 Agent 运行流程与自进化：改的是哪一层 RSI-Opt 为什么研究“怎样改进优化方法”，而不只优化一个固定模型？ 某种优化更新在当前任务有效，不表示它适用于其他模型或训练阶段。RSI-Opt 把更新策略本身作为可改进对象，在受控任务执行后评价其作用，再决定保留哪些变化。它需要区分内层实际优化与外层方法选择，不能由候选描述或单次高分推导普遍收益。 教学例：先让一种更新规则训练小模型，再据同预算结果比较规则；研究目标是更新方法，而不是只记住某次训练的最好参数。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-rsi-opt-94e59e6e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-066ae36575676705">RSI-Opt 为什么研究“怎样改进优化方法”，而不只优化一个固定模型？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-opt">RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Purdue University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>某种优化更新在当前任务有效，不表示它适用于其他模型或训练阶段。RSI-Opt 把更新策略本身作为可改进对象，在受控任务执行后评价其作用，再决定保留哪些变化。它需要区分内层实际优化与外层方法选择，不能由候选描述或单次高分推导普遍收益。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：先让一种更新规则训练小模型，再据同预算结果比较规则；研究目标是更新方法，而不是只记住某次训练的最好参数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32026v1">原论文</a> · <a href="../../../../agent-research/2610.32026-rsi-opt/">实现解读</a> · <a href="#qa-066ae36575676705">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-opt" data-paper-title="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training Agent Purdue University 2026-10-23 单次优化器 Agent 能根据当前训练调整程序，却不会自动把经验带到下一次训练。RSI-Opt 让代码 Agent 根据真实训练证据改写 updater，再将 prompt、自然语言 playbook、代码 library 与 cadence 作为可继承策略，通过外层训练评估递归演化。内层训练保持模型、数据顺序、loss、batch size 和更新步数固定，Agent 在 20 个预定机会读取训练损失/诊断；异常更新器经过短试验后回滚。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。没有可执行 adapter、operator、命令、metrics 或 GPU receipt。仅规范收录方法、风险、原图和成本；没有本地优化器 Agent 或跨run控制器，没有用父策略采样公式冒充整篇论文。promotion_eligible=false、evolve_integrated=false。不会把已有通用进化控制器的名字登记为“已集成”。  Agent评测与自进化 优化器程序与跨运行策略演化 Agent 运行流程与自进化：改的是哪一层 为什么内层 Agent 看不到最终任务指标，而外层仍能用它评价策略？ 内层依据训练损失与诊断改 updater，若读取最终指标就会直接对评测反馈调参；外层评估固定策略的整体研究表现，承担不同选择职责。跨轮继承提示、库和节奏才是递归部分，归一化聚合也只是排名工具，不能把搜索套件成绩当未见任务泛化。 例如内层只看到训练 loss 决定改更新规则，运行结束后外层比较策略；不能让内层每次试改都先查看最终测试分数。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-d4432df8e608d4f4">为什么内层 Agent 看不到最终任务指标，而外层仍能用它评价策略？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-opt">RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Purdue University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>内层依据训练损失与诊断改 updater，若读取最终指标就会直接对评测反馈调参；外层评估固定策略的整体研究表现，承担不同选择职责。跨轮继承提示、库和节奏才是递归部分，归一化聚合也只是排名工具，不能把搜索套件成绩当未见任务泛化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如内层只看到训练 loss 决定改更新规则，运行结束后外层比较策略；不能让内层每次试改都先查看最终测试分数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32026v1">原论文</a> · <a href="../../../../agent-research/2610.32026-rsi-opt/">实现解读</a> · <a href="#qa-d4432df8e608d4f4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-opt" data-paper-title="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training Agent Purdue University 2026-10-23 单次优化器 Agent 能根据当前训练调整程序，却不会自动把经验带到下一次训练。RSI-Opt 让代码 Agent 根据真实训练证据改写 updater，再将 prompt、自然语言 playbook、代码 library 与 cadence 作为可继承策略，通过外层训练评估递归演化。内层训练保持模型、数据顺序、loss、batch size 和更新步数固定，Agent 在 20 个预定机会读取训练损失/诊断；异常更新器经过短试验后回滚。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。没有可执行 adapter、operator、命令、metrics 或 GPU receipt。仅规范收录方法、风险、原图和成本；没有本地优化器 Agent 或跨run控制器，没有用父策略采样公式冒充整篇论文。promotion_eligible=false、evolve_integrated=false。不会把已有通用进化控制器的名字登记为“已集成”。  Agent评测与自进化 优化器程序与跨运行策略演化 Agent 运行流程与自进化：改的是哪一层 为什么跨候选固定模型、数据顺序和更新预算比仅固定 seed 更重要？ 若候选能改模型、loss 或训练时长，分数差就不再只反映 updater 策略。固定合同控制优化对象，异常 updater 短试验后回滚；多个 seed 也不能补救系统性协议差异，或把训练套件指标自动变成未见任务泛化。 例如甲多训练一万步、乙只训练一千步，即使用同 seed 也无法把差值归给优化器策略。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-24437c49b12176e9">为什么跨候选固定模型、数据顺序和更新预算比仅固定 seed 更重要？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-opt">RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Purdue University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>若候选能改模型、loss 或训练时长，分数差就不再只反映 updater 策略。固定合同控制优化对象，异常 updater 短试验后回滚；多个 seed 也不能补救系统性协议差异，或把训练套件指标自动变成未见任务泛化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如甲多训练一万步、乙只训练一千步，即使用同 seed 也无法把差值归给优化器策略。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32026v1">原论文</a> · <a href="../../../../agent-research/2610.32026-rsi-opt/">实现解读</a> · <a href="#qa-24437c49b12176e9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-opt" data-paper-title="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training Agent Purdue University 2026-10-23 单次优化器 Agent 能根据当前训练调整程序，却不会自动把经验带到下一次训练。RSI-Opt 让代码 Agent 根据真实训练证据改写 updater，再将 prompt、自然语言 playbook、代码 library 与 cadence 作为可继承策略，通过外层训练评估递归演化。内层训练保持模型、数据顺序、loss、batch size 和更新步数固定，Agent 在 20 个预定机会读取训练损失/诊断；异常更新器经过短试验后回滚。 完整实验：成本过高，不复现（审查 DONE）；仅文献与成本收录。完整实验：成本过高，不复现（审查 DONE）；不自动重试，不阻塞水位。没有可执行 adapter、operator、命令、metrics 或 GPU receipt。仅规范收录方法、风险、原图和成本；没有本地优化器 Agent 或跨run控制器，没有用父策略采样公式冒充整篇论文。promotion_eligible=false、evolve_integrated=false。不会把已有通用进化控制器的名字登记为“已集成”。  Agent评测与自进化 优化器程序与跨运行策略演化 Agent 运行流程与自进化：改的是哪一层 archive 保留低分后代与排除暴露分支各有什么证据边界？ 低分已评估策略仍入 archive，可保存探索与失败经验，不能只存赢家伪造单调改进。曾暴露 held-out 描述的分支即使排除，其总结可能经其他 archive 传播，原文未解决该 provenance 风险；z-score 聚合也不是显著性检验。 例如删除一条污染策略却保留别人读过它后写的总结，信息仍可能间接流入后代，不能据删除动作宣称隔离已证明。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-74594fbd5fa19d33">archive 保留低分后代与排除暴露分支各有什么证据边界？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-opt">RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Purdue University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>低分已评估策略仍入 archive，可保存探索与失败经验，不能只存赢家伪造单调改进。曾暴露 held-out 描述的分支即使排除，其总结可能经其他 archive 传播，原文未解决该 provenance 风险；z-score 聚合也不是显著性检验。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如删除一条污染策略却保留别人读过它后写的总结，信息仍可能间接流入后代，不能据删除动作宣称隔离已证明。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.32026v1">原论文</a> · <a href="../../../../agent-research/2610.32026-rsi-opt/">实现解读</a> · <a href="#qa-74594fbd5fa19d33">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-s4" data-paper-title="Evolving Agent Interfaces" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evolving Agent Interfaces Agent University of California, Santa Barbara 2026-10-20 固定GUI、shell或浏览器接口决定Agent能观察和执行什么。重复点击、逐格编辑、冗长输出等低效行为，既可能来自模型，也可能来自接口设计。Agent S4把接口代码与使用经验一起保存为仓库，固定任务Agent的模型和Harness，由Meta-Agent依据训练轨迹修改仓库。不同于只积累由现有工具组成的技能，它允许改变操作和观察本身。搜索过程中，训练轨迹没有成功标签；验证任务、轨迹、诊断和分数不交给Meta-Agent。验证分数只决定下一步选哪个父仓库。变异修改一个父本，交叉整合两个不同父本； 成本过高，不复现（审查 DONE）。CPU诊断指标与上游工程的差异：本地依据论文保留被淘汰候选及其谱系作为审计记录，未复制上游多岛迁移、SQLite恢复、AWS启动或Landlock沙箱。Repository保存代码文本和使用知识；本模块不exec任意源代码。调用方提供可信的任务Agent、Builder和私有验证grader。这是API数据隔离，不是Python进程沙箱；闭包、回调或字符串本身若已经夹带gold，本模块无法自动识别。真正接入模型时仍须用进程/权限边界保护验证器。  自我进化 接口与Harness进化 Agent 运行流程与自进化：改的是哪一层 进化 interface 与只积累现有工具组成的 skill 有何区别？ skill 通常在固定动作观察接口上组合方法，S4 允许 Meta-Agent 修改接口代码与使用知识，改变任务 Agent 能观察和执行什么。底层任务模型与 harness 固定以隔离接口作用，但新接口仍需真实任务验证，不能只给仓库换版本名。 例如将逐格编辑工具改为批量区域操作属于接口变化，记录“逐格编辑时先排序”只是使用现有工具的经验。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-agent-s4-640f2b45" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-d5b57cb78fed3749">进化 interface 与只积累现有工具组成的 skill 有何区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-s4">Evolving Agent Interfaces</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of California, Santa Barbara</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>skill 通常在固定动作观察接口上组合方法，S4 允许 Meta-Agent 修改接口代码与使用知识，改变任务 Agent 能观察和执行什么。底层任务模型与 harness 固定以隔离接口作用，但新接口仍需真实任务验证，不能只给仓库换版本名。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如将逐格编辑工具改为批量区域操作属于接口变化，记录“逐格编辑时先排序”只是使用现有工具的经验。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28601">原论文</a> · <a href="../../../../agent-research/2610.28601-agent-s4/">实现解读</a> · <a href="#qa-d5b57cb78fed3749">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-s4" data-paper-title="Evolving Agent Interfaces" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evolving Agent Interfaces Agent University of California, Santa Barbara 2026-10-20 固定GUI、shell或浏览器接口决定Agent能观察和执行什么。重复点击、逐格编辑、冗长输出等低效行为，既可能来自模型，也可能来自接口设计。Agent S4把接口代码与使用经验一起保存为仓库，固定任务Agent的模型和Harness，由Meta-Agent依据训练轨迹修改仓库。不同于只积累由现有工具组成的技能，它允许改变操作和观察本身。搜索过程中，训练轨迹没有成功标签；验证任务、轨迹、诊断和分数不交给Meta-Agent。验证分数只决定下一步选哪个父仓库。变异修改一个父本，交叉整合两个不同父本； 成本过高，不复现（审查 DONE）。CPU诊断指标与上游工程的差异：本地依据论文保留被淘汰候选及其谱系作为审计记录，未复制上游多岛迁移、SQLite恢复、AWS启动或Landlock沙箱。Repository保存代码文本和使用知识；本模块不exec任意源代码。调用方提供可信的任务Agent、Builder和私有验证grader。这是API数据隔离，不是Python进程沙箱；闭包、回调或字符串本身若已经夹带gold，本模块无法自动识别。真正接入模型时仍须用进程/权限边界保护验证器。  自我进化 接口与Harness进化 Agent 运行流程与自进化：改的是哪一层 为什么子接口仓库即使暂时低分也留在种群，而非只保留严格优于父本的修改？ 进化搜索可能需要经过局部低谷或组合不同改动，保留后代让未来变异和交叉仍能利用其结构。验证分数用于选父本，但验证轨迹和标签不交给 Meta-Agent；改变的是动作与观察接口本身，不能把训练策略误写为逐轮贪心接纳最佳 patch。 例如一次接口改动单独效果一般，却可与另一路观察压缩组合；若立即删除所有低分后代，就失去这类后续组合机会。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-290fc521db43089d">为什么子接口仓库即使暂时低分也留在种群，而非只保留严格优于父本的修改？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-s4">Evolving Agent Interfaces</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of California, Santa Barbara</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>进化搜索可能需要经过局部低谷或组合不同改动，保留后代让未来变异和交叉仍能利用其结构。验证分数用于选父本，但验证轨迹和标签不交给 Meta-Agent；改变的是动作与观察接口本身，不能把训练策略误写为逐轮贪心接纳最佳 patch。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一次接口改动单独效果一般，却可与另一路观察压缩组合；若立即删除所有低分后代，就失去这类后续组合机会。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28601">原论文</a> · <a href="../../../../agent-research/2610.28601-agent-s4/">实现解读</a> · <a href="#qa-290fc521db43089d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-s4" data-paper-title="Evolving Agent Interfaces" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evolving Agent Interfaces Agent University of California, Santa Barbara 2026-10-20 固定GUI、shell或浏览器接口决定Agent能观察和执行什么。重复点击、逐格编辑、冗长输出等低效行为，既可能来自模型，也可能来自接口设计。Agent S4把接口代码与使用经验一起保存为仓库，固定任务Agent的模型和Harness，由Meta-Agent依据训练轨迹修改仓库。不同于只积累由现有工具组成的技能，它允许改变操作和观察本身。搜索过程中，训练轨迹没有成功标签；验证任务、轨迹、诊断和分数不交给Meta-Agent。验证分数只决定下一步选哪个父仓库。变异修改一个父本，交叉整合两个不同父本； 成本过高，不复现（审查 DONE）。CPU诊断指标与上游工程的差异：本地依据论文保留被淘汰候选及其谱系作为审计记录，未复制上游多岛迁移、SQLite恢复、AWS启动或Landlock沙箱。Repository保存代码文本和使用知识；本模块不exec任意源代码。调用方提供可信的任务Agent、Builder和私有验证grader。这是API数据隔离，不是Python进程沙箱；闭包、回调或字符串本身若已经夹带gold，本模块无法自动识别。真正接入模型时仍须用进程/权限边界保护验证器。  自我进化 接口与Harness进化 Agent 运行流程与自进化：改的是哪一层 变异一个接口父仓库与交叉两个父仓库，探索的改动来源有什么不同？ 变异从单个父仓库出发修改接口及使用知识，交叉则综合两个不同父本的结构或经验。两者都由无标签训练轨迹支持构建，私有验证结果只用于种群选择，不能传给 Meta-Agent 当答案。交叉增加组合来源，也可能带来不兼容，仍要冻结后代再独立执行评价。 教学例：一个父本改善截图观察，另一个改善批量编辑；交叉可尝试结合二者，而单父变异只依据当前仓库继续修改。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-f4a95f794a9b3ec9">变异一个接口父仓库与交叉两个父仓库，探索的改动来源有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-s4">Evolving Agent Interfaces</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of California, Santa Barbara</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>变异从单个父仓库出发修改接口及使用知识，交叉则综合两个不同父本的结构或经验。两者都由无标签训练轨迹支持构建，私有验证结果只用于种群选择，不能传给 Meta-Agent 当答案。交叉增加组合来源，也可能带来不兼容，仍要冻结后代再独立执行评价。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个父本改善截图观察，另一个改善批量编辑；交叉可尝试结合二者，而单父变异只依据当前仓库继续修改。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28601">原论文</a> · <a href="../../../../agent-research/2610.28601-agent-s4/">实现解读</a> · <a href="#qa-f4a95f794a9b3ec9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-s4" data-paper-title="Evolving Agent Interfaces" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Evolving Agent Interfaces Agent University of California, Santa Barbara 2026-10-20 固定GUI、shell或浏览器接口决定Agent能观察和执行什么。重复点击、逐格编辑、冗长输出等低效行为，既可能来自模型，也可能来自接口设计。Agent S4把接口代码与使用经验一起保存为仓库，固定任务Agent的模型和Harness，由Meta-Agent依据训练轨迹修改仓库。不同于只积累由现有工具组成的技能，它允许改变操作和观察本身。搜索过程中，训练轨迹没有成功标签；验证任务、轨迹、诊断和分数不交给Meta-Agent。验证分数只决定下一步选哪个父仓库。变异修改一个父本，交叉整合两个不同父本； 成本过高，不复现（审查 DONE）。CPU诊断指标与上游工程的差异：本地依据论文保留被淘汰候选及其谱系作为审计记录，未复制上游多岛迁移、SQLite恢复、AWS启动或Landlock沙箱。Repository保存代码文本和使用知识；本模块不exec任意源代码。调用方提供可信的任务Agent、Builder和私有验证grader。这是API数据隔离，不是Python进程沙箱；闭包、回调或字符串本身若已经夹带gold，本模块无法自动识别。真正接入模型时仍须用进程/权限边界保护验证器。  自我进化 接口与Harness进化 Agent 运行流程与自进化：改的是哪一层 BuilderContext 为何不传验证诊断，低分淘汰又为何保留谱系？ 验证只用于父本选择，传诊断会把受保护选择集变成开发反馈。淘汰撤销父本资格但保留审计与最终候选，不能抹去失败历史；本地控制器仅运行可信 callback 与合成任务，不执行任意接口源码或证明真实 GUI 提升。 例如 Meta-Agent 看到验证失败文件名后定向修复，就不再是规定的训练轨迹开发；删除低分记录还会隐藏搜索代价。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-e85d3ecb46446354">BuilderContext 为何不传验证诊断，低分淘汰又为何保留谱系？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-s4">Evolving Agent Interfaces</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of California, Santa Barbara</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>验证只用于父本选择，传诊断会把受保护选择集变成开发反馈。淘汰撤销父本资格但保留审计与最终候选，不能抹去失败历史；本地控制器仅运行可信 callback 与合成任务，不执行任意接口源码或证明真实 GUI 提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 Meta-Agent 看到验证失败文件名后定向修复，就不再是规定的训练轨迹开发；删除低分记录还会隐藏搜索代价。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、成本与复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28601">原论文</a> · <a href="../../../../agent-research/2610.28601-agent-s4/">实现解读</a> · <a href="#qa-e85d3ecb46446354">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:oo-harness" data-paper-title="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design Agent University of Illinois Urbana-Champaign 2026-10-20 全任务共用一个harness可能互相干扰；为每类任务复制完整实现又难以复用。作者将专用harness写成父类的子类，只覆盖需要改变的prompt、工具或执行hook。发现阶段围绕任务簇改进，部署阶段冻结代码和经验，再用任务及可观察base轨迹选择完整类；父类方法在一个实例里执行，不是额外运行多个祖先Agent。§3 成本过高，不复现（审查 DONE），不下载模型、不试跑完整实验、不自动重试。HarnessDiscovery只接受可信的Python类，不从字符串exec候选。它保存发现阶段的接受和拒绝记录；freeze只复制当前可路由类描述、必要祖先类和路由经验，不传发现分数。发现/held-out ID必须不相交，任务簇只允许发现集ID，部署只接受预声明held-out任务。Actor和路由入口只接受exact PublicTask并按白名单重建对象，拒绝附带gold字段的子类；工具观察也拒绝子类并重建，不能借嵌套对象携带隐藏grader元数据。  自我进化 Harness搜索与继承 Agent 运行流程与自进化：改的是哪一层 OO-Harness 为什么用可继承的 harness 类组织面向不同任务的专门化？ 单一通用流程未必适合所有任务，但为每类任务完全复制代码又难共享已验证逻辑。OO-Harness 用类和继承表达可复用部分与专门改动，再按任务选择适合的版本。继承关系是代码组织，不代表运行更多 Agent，也不保证专用版本在所有任务上优于基类。 教学例：浏览任务子类沿用基础恢复逻辑，只改搜索步骤；选择该子类后执行的是一套流程，并非父类与子类各跑一次。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-oo-harness-cd6587e9" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-001a95d0b85c9840">OO-Harness 为什么用可继承的 harness 类组织面向不同任务的专门化？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aoo-harness">Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>单一通用流程未必适合所有任务，但为每类任务完全复制代码又难共享已验证逻辑。OO-Harness 用类和继承表达可复用部分与专门改动，再按任务选择适合的版本。继承关系是代码组织，不代表运行更多 Agent，也不保证专用版本在所有任务上优于基类。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：浏览任务子类沿用基础恢复逻辑，只改搜索步骤；选择该子类后执行的是一套流程，并非父类与子类各跑一次。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28380">原论文</a> · <a href="../../../../agent-research/2610.28380-oo-harness/">实现解读</a> · <a href="#qa-001a95d0b85c9840">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:oo-harness" data-paper-title="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design Agent University of Illinois Urbana-Champaign 2026-10-20 全任务共用一个harness可能互相干扰；为每类任务复制完整实现又难以复用。作者将专用harness写成父类的子类，只覆盖需要改变的prompt、工具或执行hook。发现阶段围绕任务簇改进，部署阶段冻结代码和经验，再用任务及可观察base轨迹选择完整类；父类方法在一个实例里执行，不是额外运行多个祖先Agent。§3 成本过高，不复现（审查 DONE），不下载模型、不试跑完整实验、不自动重试。HarnessDiscovery只接受可信的Python类，不从字符串exec候选。它保存发现阶段的接受和拒绝记录；freeze只复制当前可路由类描述、必要祖先类和路由经验，不传发现分数。发现/held-out ID必须不相交，任务簇只允许发现集ID，部署只接受预声明held-out任务。Actor和路由入口只接受exact PublicTask并按白名单重建对象，拒绝附带gold字段的子类；工具观察也拒绝子类并重建，不能借嵌套对象携带隐藏grader元数据。  自我进化 Harness搜索与继承 Agent 运行流程与自进化：改的是哪一层 子类复用父 harness 方法，为什么不等于同时执行多个祖先 Agent？ 继承是代码复用：一个实例调用未覆盖的父方法，不会自动启动祖先的独立轨迹。专用子类只改必要 hook，部署时从冻结候选选完整类；目标簇得分提升也不保证所有任务改善，自报置信度消融更不能被误作校准成功概率。 例如子类只覆盖搜索 prompt，终端执行仍调用父实现；这是一名 Agent 的一套方法，不应把它计成两名 Agent 并行协作。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-5d4d6c07f614cbe3">子类复用父 harness 方法，为什么不等于同时执行多个祖先 Agent？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aoo-harness">Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>继承是代码复用：一个实例调用未覆盖的父方法，不会自动启动祖先的独立轨迹。专用子类只改必要 hook，部署时从冻结候选选完整类；目标簇得分提升也不保证所有任务改善，自报置信度消融更不能被误作校准成功概率。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如子类只覆盖搜索 prompt，终端执行仍调用父实现；这是一名 Agent 的一套方法，不应把它计成两名 Agent 并行协作。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28380">原论文</a> · <a href="../../../../agent-research/2610.28380-oo-harness/">实现解读</a> · <a href="#qa-5d4d6c07f614cbe3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:oo-harness" data-paper-title="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design Agent University of Illinois Urbana-Champaign 2026-10-20 全任务共用一个harness可能互相干扰；为每类任务复制完整实现又难以复用。作者将专用harness写成父类的子类，只覆盖需要改变的prompt、工具或执行hook。发现阶段围绕任务簇改进，部署阶段冻结代码和经验，再用任务及可观察base轨迹选择完整类；父类方法在一个实例里执行，不是额外运行多个祖先Agent。§3 成本过高，不复现（审查 DONE），不下载模型、不试跑完整实验、不自动重试。HarnessDiscovery只接受可信的Python类，不从字符串exec候选。它保存发现阶段的接受和拒绝记录；freeze只复制当前可路由类描述、必要祖先类和路由经验，不传发现分数。发现/held-out ID必须不相交，任务簇只允许发现集ID，部署只接受预声明held-out任务。Actor和路由入口只接受exact PublicTask并按白名单重建对象，拒绝附带gold字段的子类；工具观察也拒绝子类并重建，不能借嵌套对象携带隐藏grader元数据。  自我进化 Harness搜索与继承 Agent 运行流程与自进化：改的是哪一层 按任务簇严格接纳与全任务只看平均分有什么取舍？ 目标簇需严格高于当前专用类且额外检查通过，避免全局平均掩盖相关簇退化；但不保证所有任务都改善。路由部署只看公共任务与可观察 base 轨迹，不能读取测试 grader 分数选类，自报 0.7 也不是校准成功概率。 例如修改只帮助表格任务，应在该簇验证，不能靠另一个容易簇的分数上涨掩盖它没有提升。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-67c269161e84e1cc">按任务簇严格接纳与全任务只看平均分有什么取舍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aoo-harness">Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>目标簇需严格高于当前专用类且额外检查通过，避免全局平均掩盖相关簇退化；但不保证所有任务都改善。路由部署只看公共任务与可观察 base 轨迹，不能读取测试 grader 分数选类，自报 0.7 也不是校准成功概率。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如修改只帮助表格任务，应在该簇验证，不能靠另一个容易簇的分数上涨掩盖它没有提升。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28380">原论文</a> · <a href="../../../../agent-research/2610.28380-oo-harness/">实现解读</a> · <a href="#qa-67c269161e84e1cc">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:oo-harness" data-paper-title="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design Agent University of Illinois Urbana-Champaign 2026-10-20 全任务共用一个harness可能互相干扰；为每类任务复制完整实现又难以复用。作者将专用harness写成父类的子类，只覆盖需要改变的prompt、工具或执行hook。发现阶段围绕任务簇改进，部署阶段冻结代码和经验，再用任务及可观察base轨迹选择完整类；父类方法在一个实例里执行，不是额外运行多个祖先Agent。§3 成本过高，不复现（审查 DONE），不下载模型、不试跑完整实验、不自动重试。HarnessDiscovery只接受可信的Python类，不从字符串exec候选。它保存发现阶段的接受和拒绝记录；freeze只复制当前可路由类描述、必要祖先类和路由经验，不传发现分数。发现/held-out ID必须不相交，任务簇只允许发现集ID，部署只接受预声明held-out任务。Actor和路由入口只接受exact PublicTask并按白名单重建对象，拒绝附带gold字段的子类；工具观察也拒绝子类并重建，不能借嵌套对象携带隐藏grader元数据。  自我进化 Harness搜索与继承 Agent 运行流程与自进化：改的是哪一层 选专用类时为何必须重建同初始环境，而选 Base 可复用结果？ 路由前 Base 已执行，若最终仍选 Base 可直接用；选专用类需 tool_factory 重置，避免继承 Base 已造成的进展。真实外部副作用不保证可回滚，本地可信 Python 类与白名单数据隔离也不是安全沙箱，脚本 actor 不代表 LLM 能力。 例如 Base 已创建一半文件后再让专用类接着做，会让后者看似更成功；公平比较应从相同初始文件状态开始。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-c54046ce9413a3c7">选专用类时为何必须重建同初始环境，而选 Base 可复用结果？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aoo-harness">Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>路由前 Base 已执行，若最终仍选 Base 可直接用；选专用类需 tool_factory 重置，避免继承 Base 已造成的进展。真实外部副作用不保证可回滚，本地可信 Python 类与白名单数据隔离也不是安全沙箱，脚本 actor 不代表 LLM 能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 Base 已创建一半文件后再让专用类接着做，会让后者看似更成功；公平比较应从相同初始文件状态开始。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、成本与复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.28380">原论文</a> · <a href="../../../../agent-research/2610.28380-oo-harness/">实现解读</a> · <a href="#qa-c54046ce9413a3c7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:aptamer-lab-loop" data-paper-title="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery Agent Google Research 2026-10-17 该研究把计算设计与真实实验测量放进多轮反馈闭环，让Agent利用成功和失败证据调整下一轮策略。关键不是把Agent多跑几轮，而是实物测量可以否定计算评分；论文显示一些预测代理与实际测量不一致。这里仅讨论研究编排与证据边界，不提供生物实验操作流程。 完整实验成本过高，不复现（审查 DONE）。Google优先资料收录；完整实验成本过高，不复现（审查 DONE）。没有低成本代理被标成实现，不进入自动训练队列。完整研究需要专业实验室、物理测量与多轮7–10天反馈周期，无法在单A100/A30或本地Mac低成本完成。依据Results R.1/Figure1直接标记成本过高，不复现（审查 DONE），未启动模型下载、实验运行或无意义代理测试。  科学研究与实验闭环 物理实验反馈 Agent 运行流程与自进化：改的是哪一层 适配体设计为什么需要反复连接计算提案与真实实验反馈？ 计算模型只能按已有数据估计候选性质，实际分子表现仍可能受未建模因素影响。该工作研究用真实测量检验提案并支持下一轮设计，使实验而非预测分数成为关键反馈。不同轮候选和筛选条件会变化，不能将闭环进展自动解读为固定测试集能力提升。 教学例：模型偏好的候选在实际测量中表现一般，下一轮应利用这个反例；重新调高预测分数并不会改变真实测量结果。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-aptamer-lab-loop-d80e05ef" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-f037abf7dbe5b196">适配体设计为什么需要反复连接计算提案与真实实验反馈？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaptamer-lab-loop">Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>计算模型只能按已有数据估计候选性质，实际分子表现仍可能受未建模因素影响。该工作研究用真实测量检验提案并支持下一轮设计，使实验而非预测分数成为关键反馈。不同轮候选和筛选条件会变化，不能将闭环进展自动解读为固定测试集能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：模型偏好的候选在实际测量中表现一般，下一轮应利用这个反例；重新调高预测分数并不会改变真实测量结果。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.24806v1">原论文</a> · <a href="../../../../agent-research/2610.24806-aptamer-lab-loop/">实现解读</a> · <a href="#qa-f037abf7dbe5b196">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:aptamer-lab-loop" data-paper-title="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery Agent Google Research 2026-10-17 该研究把计算设计与真实实验测量放进多轮反馈闭环，让Agent利用成功和失败证据调整下一轮策略。关键不是把Agent多跑几轮，而是实物测量可以否定计算评分；论文显示一些预测代理与实际测量不一致。这里仅讨论研究编排与证据边界，不提供生物实验操作流程。 完整实验成本过高，不复现（审查 DONE）。Google优先资料收录；完整实验成本过高，不复现（审查 DONE）。没有低成本代理被标成实现，不进入自动训练队列。完整研究需要专业实验室、物理测量与多轮7–10天反馈周期，无法在单A100/A30或本地Mac低成本完成。依据Results R.1/Figure1直接标记成本过高，不复现（审查 DONE），未启动模型下载、实验运行或无意义代理测试。  科学研究与实验闭环 物理实验反馈 Agent 运行流程与自进化：改的是哪一层 真实实验反馈为什么不能由计算代理高分替代，也不能跨轮直接算成固定测试提升？ 计算评分可能与现实测量不一致，闭环的价值就在于新测量能够否定预测并保留失败证据。不同轮次改变候选和策略，命中比例还受所选分布影响，不是同一测试集上的可比机器学习分数；这里评价研究编排，不据此推出具体实验操作建议。 例如一轮专挑代理认为最优的候选、下一轮转向探索，二者命中比例差异可能来自选择范围，不能直接称模型泛化提高。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-356a38d089051a53">真实实验反馈为什么不能由计算代理高分替代，也不能跨轮直接算成固定测试提升？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaptamer-lab-loop">Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>计算评分可能与现实测量不一致，闭环的价值就在于新测量能够否定预测并保留失败证据。不同轮次改变候选和策略，命中比例还受所选分布影响，不是同一测试集上的可比机器学习分数；这里评价研究编排，不据此推出具体实验操作建议。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一轮专挑代理认为最优的候选、下一轮转向探索，二者命中比例差异可能来自选择范围，不能直接称模型泛化提高。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心机制与评测；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.24806v1">原论文</a> · <a href="../../../../agent-research/2610.24806-aptamer-lab-loop/">实现解读</a> · <a href="#qa-356a38d089051a53">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:aptamer-lab-loop" data-paper-title="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery Agent Google Research 2026-10-17 该研究把计算设计与真实实验测量放进多轮反馈闭环，让Agent利用成功和失败证据调整下一轮策略。关键不是把Agent多跑几轮，而是实物测量可以否定计算评分；论文显示一些预测代理与实际测量不一致。这里仅讨论研究编排与证据边界，不提供生物实验操作流程。 完整实验成本过高，不复现（审查 DONE）。Google优先资料收录；完整实验成本过高，不复现（审查 DONE）。没有低成本代理被标成实现，不进入自动训练队列。完整研究需要专业实验室、物理测量与多轮7–10天反馈周期，无法在单A100/A30或本地Mac低成本完成。依据Results R.1/Figure1直接标记成本过高，不复现（审查 DONE），未启动模型下载、实验运行或无意义代理测试。  科学研究与实验闭环 物理实验反馈 Agent 运行流程与自进化：改的是哪一层 新增真实测量与反复重新评价已有实验记录，分别增加什么信息？ 重新评价已有记录可改进解释或候选选择，却没有产生新的物理观察；新增测量能检验尚未验证的候选，可能揭示模型遗漏。二者都可参与研究，但不能把再计算说成独立实验，也不能用模拟代理替代实验终点。跨轮比较还需保留候选和测量条件变化。 教学例：对十个旧结果重新排序，仍只有十次已发生测量；真正测试第十一个候选，才增加一个新的外部反馈。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c4f29aea97ea8cba">新增真实测量与反复重新评价已有实验记录，分别增加什么信息？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaptamer-lab-loop">Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>重新评价已有记录可改进解释或候选选择，却没有产生新的物理观察；新增测量能检验尚未验证的候选，可能揭示模型遗漏。二者都可参与研究，但不能把再计算说成独立实验，也不能用模拟代理替代实验终点。跨轮比较还需保留候选和测量条件变化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：对十个旧结果重新排序，仍只有十次已发生测量；真正测试第十一个候选，才增加一个新的外部反馈。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.24806v1">原论文</a> · <a href="../../../../agent-research/2610.24806-aptamer-lab-loop/">实现解读</a> · <a href="#qa-c4f29aea97ea8cba">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:aptamer-lab-loop" data-paper-title="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery Agent Google Research 2026-10-17 该研究把计算设计与真实实验测量放进多轮反馈闭环，让Agent利用成功和失败证据调整下一轮策略。关键不是把Agent多跑几轮，而是实物测量可以否定计算评分；论文显示一些预测代理与实际测量不一致。这里仅讨论研究编排与证据边界，不提供生物实验操作流程。 完整实验成本过高，不复现（审查 DONE）。Google优先资料收录；完整实验成本过高，不复现（审查 DONE）。没有低成本代理被标成实现，不进入自动训练队列。完整研究需要专业实验室、物理测量与多轮7–10天反馈周期，无法在单A100/A30或本地Mac低成本完成。依据Results R.1/Figure1直接标记成本过高，不复现（审查 DONE），未启动模型下载、实验运行或无意义代理测试。  科学研究与实验闭环 物理实验反馈 Agent 运行流程与自进化：改的是哪一层 本地为何不以模拟测量或预测分数替代物理终点？ 真实实验是否定计算代理的定义性环节，替换后会消除论文核心难点。本地只收录研究编排与成本，没有模型、GPU receipt、能力指标或 Evolve 集成；专业实验室与多天反馈不由一个数值 fixture 代表，也不提供实验操作流程。 例如随机生成一个“测量通过”标签可测消息接口，却不能证明候选在真实物理实验有效，更不能算完成实验闭环。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-05aefca653b2f5bd">本地为何不以模拟测量或预测分数替代物理终点？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aaptamer-lab-loop">Aptamers as a sandbox for lab-in-the-loop agentic molecular discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>真实实验是否定计算代理的定义性环节，替换后会消除论文核心难点。本地只收录研究编排与成本，没有模型、GPU receipt、能力指标或 Evolve 集成；专业实验室与多天反馈不由一个数值 fixture 代表，也不提供实验操作流程。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如随机生成一个“测量通过”标签可测消息接口，却不能证明候选在真实物理实验有效，更不能算完成实验闭环。</p>
<p class="ar-learning-sources">依据：核心机制与评测、本地复现与成本决策；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.24806v1">原论文</a> · <a href="../../../../agent-research/2610.24806-aptamer-lab-loop/">实现解读</a> · <a href="#qa-05aefca653b2f5bd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:athanor" data-paper-title="Athanor: An Agent-Native System for Autonomous Post-Training Research" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Athanor: An Agent-Native System for Autonomous Post-Training Research Agent ByteDance / Duke University 2026-10-15 研究 Agent 选择数据、训练算法和阶段组合；独立服务执行异步任务、去污染、冻结评测并保存 checkpoint 谱系。团队共享实验记录与模型，组合 SFT、RL、模型合并及自蒸馏；外部教师调用被禁止。 成本过高，不复现（审查 DONE）。仅研究资料；成本过高，不复现（审查 DONE）。不运行完整研究 campaign，不将现有 Evolve 改名冒充 Athanor。无研究自动化实现、benchmark分数或 GPU回执；不把资料链接宣称为 Evolve 集成。范围见本批验收合同。只做论文解读和原图收录。原配置为四个商业研究 Agent 各占八卡节点，合计约12000美元；超过本轮单 A100/A30资源，不启动探跑。成本过高，不复现（审查 DONE）。  递归自改进 自主研究 多 Agent 协作 Agent 运行流程与自进化：改的是哪一层 研究 Agent 与异步训练评测服务分开有什么作用？ Agent 选择数据、算法和阶段，服务执行训练、去污染、冻结评测并保存 checkpoint 谱系，让提案与真实产物相连。分开也有助限制最终 held-out 可见性；服务返回的开发分仍有噪声，不是研究 Agent 每次猜测的真实性能。 例如 Agent 提议自蒸馏后，必须等服务完成并记录新 checkpoint 与评测，不能用提案文字中的“预计更好”替代结果。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-athanor-3414bb2a" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-7110f2236cddb02d">研究 Agent 与异步训练评测服务分开有什么作用？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aathanor">Athanor: An Agent-Native System for Autonomous Post-Training Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · ByteDance / Duke University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Agent 选择数据、算法和阶段，服务执行训练、去污染、冻结评测并保存 checkpoint 谱系，让提案与真实产物相连。分开也有助限制最终 held-out 可见性；服务返回的开发分仍有噪声，不是研究 Agent 每次猜测的真实性能。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 Agent 提议自蒸馏后，必须等服务完成并记录新 checkpoint 与评测，不能用提案文字中的“预计更好”替代结果。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21055">原论文</a> · <a href="../../../../agent-research/2610.21055-athanor/">实现解读</a> · <a href="#qa-7110f2236cddb02d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:athanor" data-paper-title="Athanor: An Agent-Native System for Autonomous Post-Training Research" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Athanor: An Agent-Native System for Autonomous Post-Training Research Agent ByteDance / Duke University 2026-10-15 研究 Agent 选择数据、训练算法和阶段组合；独立服务执行异步任务、去污染、冻结评测并保存 checkpoint 谱系。团队共享实验记录与模型，组合 SFT、RL、模型合并及自蒸馏；外部教师调用被禁止。 成本过高，不复现（审查 DONE）。仅研究资料；成本过高，不复现（审查 DONE）。不运行完整研究 campaign，不将现有 Evolve 改名冒充 Athanor。无研究自动化实现、benchmark分数或 GPU回执；不把资料链接宣称为 Evolve 集成。范围见本批验收合同。只做论文解读和原图收录。原配置为四个商业研究 Agent 各占八卡节点，合计约12000美元；超过本轮单 A100/A30资源，不启动探跑。成本过高，不复现（审查 DONE）。  递归自改进 自主研究 多 Agent 协作 Agent 运行流程与自进化：改的是哪一层 独立训练服务为什么还需要冻结评测与 checkpoint 谱系？ 异步实验会产生多个数据、算法和阶段组合，仅看文件名无法确定结果来自哪条训练链。谱系保存可追溯父子关系，冻结评测减少标准随搜索漂移，最终 held-out 则隔离研究者选择；一次开发最高分可能只是噪声，不能立刻称为稳健能力提升。 例如某模型经过 SFT、合并再自蒸馏，若不记录父 checkpoint，就难解释哪次改动导致分数变化或复现同一候选。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-2fa991bc91763fd2">独立训练服务为什么还需要冻结评测与 checkpoint 谱系？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aathanor">Athanor: An Agent-Native System for Autonomous Post-Training Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · ByteDance / Duke University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>异步实验会产生多个数据、算法和阶段组合，仅看文件名无法确定结果来自哪条训练链。谱系保存可追溯父子关系，冻结评测减少标准随搜索漂移，最终 held-out 则隔离研究者选择；一次开发最高分可能只是噪声，不能立刻称为稳健能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如某模型经过 SFT、合并再自蒸馏，若不记录父 checkpoint，就难解释哪次改动导致分数变化或复现同一候选。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21055">原论文</a> · <a href="../../../../agent-research/2610.21055-athanor/">实现解读</a> · <a href="#qa-2fa991bc91763fd2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:athanor" data-paper-title="Athanor: An Agent-Native System for Autonomous Post-Training Research" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Athanor: An Agent-Native System for Autonomous Post-Training Research Agent ByteDance / Duke University 2026-10-15 研究 Agent 选择数据、训练算法和阶段组合；独立服务执行异步任务、去污染、冻结评测并保存 checkpoint 谱系。团队共享实验记录与模型，组合 SFT、RL、模型合并及自蒸馏；外部教师调用被禁止。 成本过高，不复现（审查 DONE）。仅研究资料；成本过高，不复现（审查 DONE）。不运行完整研究 campaign，不将现有 Evolve 改名冒充 Athanor。无研究自动化实现、benchmark分数或 GPU回执；不把资料链接宣称为 Evolve 集成。范围见本批验收合同。只做论文解读和原图收录。原配置为四个商业研究 Agent 各占八卡节点，合计约12000美元；超过本轮单 A100/A30资源，不启动探跑。成本过高，不复现（审查 DONE）。  递归自改进 自主研究 多 Agent 协作 Agent 运行流程与自进化：改的是哪一层 禁止外部教师时，自蒸馏与调用更强商业教师有什么区别？ 自蒸馏使用系统内允许的模型和已有数据，外部教师会引入额外能力、费用与数据来源，违反本研究合同。不能因为研究 Agent 本身由商业模型驱动，就把它的答案偷偷当训练标签；研究控制与受训模型监督来源需要分开。 例如商业 Agent 可规划下一轮训练，但若直接把其高质量解答加入数据，就不再是规定的无外部教师设置。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-2f6eb0573de3da89">禁止外部教师时，自蒸馏与调用更强商业教师有什么区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aathanor">Athanor: An Agent-Native System for Autonomous Post-Training Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · ByteDance / Duke University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>自蒸馏使用系统内允许的模型和已有数据，外部教师会引入额外能力、费用与数据来源，违反本研究合同。不能因为研究 Agent 本身由商业模型驱动，就把它的答案偷偷当训练标签；研究控制与受训模型监督来源需要分开。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如商业 Agent 可规划下一轮训练，但若直接把其高质量解答加入数据，就不再是规定的无外部教师设置。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21055">原论文</a> · <a href="../../../../agent-research/2610.21055-athanor/">实现解读</a> · <a href="#qa-2f6eb0573de3da89">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:athanor" data-paper-title="Athanor: An Agent-Native System for Autonomous Post-Training Research" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Athanor: An Agent-Native System for Autonomous Post-Training Research Agent ByteDance / Duke University 2026-10-15 研究 Agent 选择数据、训练算法和阶段组合；独立服务执行异步任务、去污染、冻结评测并保存 checkpoint 谱系。团队共享实验记录与模型，组合 SFT、RL、模型合并及自蒸馏；外部教师调用被禁止。 成本过高，不复现（审查 DONE）。仅研究资料；成本过高，不复现（审查 DONE）。不运行完整研究 campaign，不将现有 Evolve 改名冒充 Athanor。无研究自动化实现、benchmark分数或 GPU回执；不把资料链接宣称为 Evolve 集成。范围见本批验收合同。只做论文解读和原图收录。原配置为四个商业研究 Agent 各占八卡节点，合计约12000美元；超过本轮单 A100/A30资源，不启动探跑。成本过高，不复现（审查 DONE）。  递归自改进 自主研究 多 Agent 协作 Agent 运行流程与自进化：改的是哪一层 为何搜索中最高开发分不能作为最终正式结果？ 多次提案在噪声开发集上选最大值会产生选择偏差，正式比较需区分 campaign、提交多 seed 均值和统一解码重测，最终 held-out 不向研究者暴露。本地仅资料与成本审查，无研究自动化、模型运行或 GPU receipt。 例如一百次评测中偶然一次最高，不代表该 checkpoint 的期望能力；需冻结选择后在独立协议重新评价。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-d66143f49b76710f">为何搜索中最高开发分不能作为最终正式结果？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aathanor">Athanor: An Agent-Native System for Autonomous Post-Training Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · ByteDance / Duke University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>多次提案在噪声开发集上选最大值会产生选择偏差，正式比较需区分 campaign、提交多 seed 均值和统一解码重测，最终 held-out 不向研究者暴露。本地仅资料与成本审查，无研究自动化、模型运行或 GPU receipt。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一百次评测中偶然一次最高，不代表该 checkpoint 的期望能力；需冻结选择后在独立协议重新评价。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21055">原论文</a> · <a href="../../../../agent-research/2610.21055-athanor/">实现解读</a> · <a href="#qa-d66143f49b76710f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:auto-sft" data-paper-title="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning Agent Tsinghua University 2026-10-15 自动后训练研究若让一个 Agent 同时读训练日志、分析失败、改数据、提交任务，可能在上下文中积累大量执行输出，最终只反复调整混合比例。AutoSFT 将 Meta Agent、执行子代理、四种分析视角与数据合成分开：执行侧只返回可追溯产物，分析侧从数据、失败、训练信号、研究历史提出不同方案，Meta Agent 决定下一轮的数据干预。原文 §2–4 干预不局限于筛行或生成：可以调类别比例、删除、修复、替换回答、定向合成和调整顺序。这六类是作者对实际动作的事后归类，不是给分析Agent预设的固定菜单。 完整实验成本过高，不复现（审查 DONE）；高成本资料收录。完整实验成本过高，不复现（审查 DONE）；没有本地模型实现、控制器fixture、假 Adapter 或 evolve 接入。原文配置 Qwen3-1.7B-Base、Megatron-LM、8×H800。一次20轮运行约 130 GPU小时；Agent与数据合成约 95美元/轮、1900美元/次。执行子代理、独立语义审查和每轮从基座训练都是定义机制的重要部分，不能删成几条规则后称为AutoSFT复现。原文 Appendix D  递归自改进 自动后训练与数据研究 Agent 运行流程与自进化：改的是哪一层 AutoSFT 为什么把训练数据的选择与组织作为自动研究对象？ 同一基座采用不同数据内容、质量与组合，可能学出不同能力，人工反复试配方成本很高。AutoSFT 让研究过程提出并检验数据假设，而不只调整一次训练参数。为了理解数据改动的作用，需要控制训练条件并隔离评测，不能从开发分持续上涨推导最终泛化。 教学例：怀疑某类格式错误来自示例不足，可增加对应数据再从相同基座比较；沿用上一轮权重会混入额外训练历史。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-auto-sft-e69c4a3b" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-4d12282618b9c1d0">AutoSFT 为什么把训练数据的选择与组织作为自动研究对象？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aauto-sft">AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>同一基座采用不同数据内容、质量与组合，可能学出不同能力，人工反复试配方成本很高。AutoSFT 让研究过程提出并检验数据假设，而不只调整一次训练参数。为了理解数据改动的作用，需要控制训练条件并隔离评测，不能从开发分持续上涨推导最终泛化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：怀疑某类格式错误来自示例不足，可增加对应数据再从相同基座比较；沿用上一轮权重会混入额外训练历史。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式：固定训练合同的形式化；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22194">原论文</a> · <a href="../../../../agent-research/2610.22194-auto-sft/">实现解读</a> · <a href="#qa-4d12282618b9c1d0">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:auto-sft" data-paper-title="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning Agent Tsinghua University 2026-10-15 自动后训练研究若让一个 Agent 同时读训练日志、分析失败、改数据、提交任务，可能在上下文中积累大量执行输出，最终只反复调整混合比例。AutoSFT 将 Meta Agent、执行子代理、四种分析视角与数据合成分开：执行侧只返回可追溯产物，分析侧从数据、失败、训练信号、研究历史提出不同方案，Meta Agent 决定下一轮的数据干预。原文 §2–4 干预不局限于筛行或生成：可以调类别比例、删除、修复、替换回答、定向合成和调整顺序。这六类是作者对实际动作的事后归类，不是给分析Agent预设的固定菜单。 完整实验成本过高，不复现（审查 DONE）；高成本资料收录。完整实验成本过高，不复现（审查 DONE）；没有本地模型实现、控制器fixture、假 Adapter 或 evolve 接入。原文配置 Qwen3-1.7B-Base、Megatron-LM、8×H800。一次20轮运行约 130 GPU小时；Agent与数据合成约 95美元/轮、1900美元/次。执行子代理、独立语义审查和每轮从基座训练都是定义机制的重要部分，不能删成几条规则后称为AutoSFT复现。原文 Appendix D  递归自改进 自动后训练与数据研究 Agent 运行流程与自进化：改的是哪一层 每轮都从同一基座重新训练，为什么对数据研究归因很重要？ 这样跨轮变化主要来自数据池、配比与顺序，而非上一轮权重继续学习产生的累积效应。固定训练器和预算后登记干预假设，才能比较预期机制是否出现；不同分析视角提出方案不等于已经执行实验，也不能事后按分数改写原始预测。 例如第二轮修复了错误回答数据，应从同一基座重训；若续训第一轮模型，提升还混入更多训练步数的影响。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-f387b0e8c600a749">每轮都从同一基座重新训练，为什么对数据研究归因很重要？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aauto-sft">AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这样跨轮变化主要来自数据池、配比与顺序，而非上一轮权重继续学习产生的累积效应。固定训练器和预算后登记干预假设，才能比较预期机制是否出现；不同分析视角提出方案不等于已经执行实验，也不能事后按分数改写原始预测。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如第二轮修复了错误回答数据，应从同一基座重训；若续训第一轮模型，提升还混入更多训练步数的影响。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式：固定训练合同的形式化；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22194">原论文</a> · <a href="../../../../agent-research/2610.22194-auto-sft/">实现解读</a> · <a href="#qa-f387b0e8c600a749">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:auto-sft" data-paper-title="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning Agent Tsinghua University 2026-10-15 自动后训练研究若让一个 Agent 同时读训练日志、分析失败、改数据、提交任务，可能在上下文中积累大量执行输出，最终只反复调整混合比例。AutoSFT 将 Meta Agent、执行子代理、四种分析视角与数据合成分开：执行侧只返回可追溯产物，分析侧从数据、失败、训练信号、研究历史提出不同方案，Meta Agent 决定下一轮的数据干预。原文 §2–4 干预不局限于筛行或生成：可以调类别比例、删除、修复、替换回答、定向合成和调整顺序。这六类是作者对实际动作的事后归类，不是给分析Agent预设的固定菜单。 完整实验成本过高，不复现（审查 DONE）；高成本资料收录。完整实验成本过高，不复现（审查 DONE）；没有本地模型实现、控制器fixture、假 Adapter 或 evolve 接入。原文配置 Qwen3-1.7B-Base、Megatron-LM、8×H800。一次20轮运行约 130 GPU小时；Agent与数据合成约 95美元/轮、1900美元/次。执行子代理、独立语义审查和每轮从基座训练都是定义机制的重要部分，不能删成几条规则后称为AutoSFT复现。原文 Appendix D  递归自改进 自动后训练与数据研究 Agent 运行流程与自进化：改的是哪一层 四分析视角与单 Agent 只调数据比例有什么不同？ 数据、失败、训练信号和历史研究提供不同证据，执行子代理回传可追溯工件，Meta Agent 决定干预，不必局限于混合比例。作者六类动作是事后归类而非固定菜单，不能把一个规则选项表冒充开放数据研究。 例如失败分析建议修答案、训练信号提示顺序问题，两种提案需按证据比较，而不是每轮只把某类别占比增加百分之五。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-d4811813cf908dd5">四分析视角与单 Agent 只调数据比例有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aauto-sft">AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>数据、失败、训练信号和历史研究提供不同证据，执行子代理回传可追溯工件，Meta Agent 决定干预，不必局限于混合比例。作者六类动作是事后归类而非固定菜单，不能把一个规则选项表冒充开放数据研究。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如失败分析建议修答案、训练信号提示顺序问题，两种提案需按证据比较，而不是每轮只把某类别占比增加百分之五。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式：固定训练合同的形式化；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22194">原论文</a> · <a href="../../../../agent-research/2610.22194-auto-sft/">实现解读</a> · <a href="#qa-d4811813cf908dd5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:auto-sft" data-paper-title="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning Agent Tsinghua University 2026-10-15 自动后训练研究若让一个 Agent 同时读训练日志、分析失败、改数据、提交任务，可能在上下文中积累大量执行输出，最终只反复调整混合比例。AutoSFT 将 Meta Agent、执行子代理、四种分析视角与数据合成分开：执行侧只返回可追溯产物，分析侧从数据、失败、训练信号、研究历史提出不同方案，Meta Agent 决定下一轮的数据干预。原文 §2–4 干预不局限于筛行或生成：可以调类别比例、删除、修复、替换回答、定向合成和调整顺序。这六类是作者对实际动作的事后归类，不是给分析Agent预设的固定菜单。 完整实验成本过高，不复现（审查 DONE）；高成本资料收录。完整实验成本过高，不复现（审查 DONE）；没有本地模型实现、控制器fixture、假 Adapter 或 evolve 接入。原文配置 Qwen3-1.7B-Base、Megatron-LM、8×H800。一次20轮运行约 130 GPU小时；Agent与数据合成约 95美元/轮、1900美元/次。执行子代理、独立语义审查和每轮从基座训练都是定义机制的重要部分，不能删成几条规则后称为AutoSFT复现。原文 Appendix D  递归自改进 自动后训练与数据研究 Agent 运行流程与自进化：改的是哪一层 为什么训练前登记假设，去污染后仍需独立外部 holdout？ 预先记录改什么、对照、方向和证据防事后改写预测；多轮使用同一评测失败与最优选择仍可能适配评测，即使 n-gram 未直接复制。独立冻结 holdout 才能另检泛化，本地未运行八 H800 和付费研究 campaign，不提供伪训练指标。 例如分数涨了但预期机制证据未出现，应承认假设未证实；不能回头把原本预计的方向改成实际结果。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-a3c27f91439eca03">为什么训练前登记假设，去污染后仍需独立外部 holdout？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aauto-sft">AutoSFT: An Agentic System for Automated Data Research in Supervised Fine-Tuning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>预先记录改什么、对照、方向和证据防事后改写预测；多轮使用同一评测失败与最优选择仍可能适配评测，即使 n-gram 未直接复制。独立冻结 holdout 才能另检泛化，本地未运行八 H800 和付费研究 campaign，不提供伪训练指标。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如分数涨了但预期机制证据未出现，应承认假设未证实；不能回头把原本预计的方向改成实际结果。</p>
<p class="ar-learning-sources">依据：核心公式：固定训练合同的形式化、成本决策与本地状态；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22194">原论文</a> · <a href="../../../../agent-research/2610.22194-auto-sft/">实现解读</a> · <a href="#qa-a3c27f91439eca03">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsiflow" data-paper-title="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent Agent Beihang University 2026-10-15 性能瓶颈可能来自模型参数、执行 Harness，也可能只是当前交付物。固定只改其中一项，或固定交替更新，未必对应当前失败。RSIFlow 的 Meta-Agent 用任务执行证据选择 Model / Harness / Artifacts 干预，比较同父代、同任务批的候选，并从成功和失败中维护技能。Meta 模型参数保持固定；本地遵循已发布的技能记忆变体，不把它扩写成任意自改代码系统。 原文五轮、每轮最多两个候选、4B/8B、SFT/GRPO、16K/32K 与 8 ranks，加上 Meta API 和真实工具执行，完整多臂评测对单 A100/A30 或 Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 机制诊断。实现固定 callback 控制器与技能经验记录，不训练语言模型，不执行任意元程序自改，不进入统一 Evolve 晋级。每 seed 初始化三批、每批四个数值 fixture 和五个独立报告任务；私有目标值仅由 evaluator 闭包持有。M/H/A proposer 只拿公共任务、父代标量分数及已有训练技能。  RSI 自我改进与工作流 Agent 运行流程与自进化：改的是哪一层 自动研究失败时，RSIFlow 为什么先判断瓶颈来自哪一类对象？ 效果不足可能来自模型本身、执行流程，也可能只是当前产物存在缺陷，固定只改提示或一律重训会错配资源。RSIFlow 用执行证据选择干预对象，让改进与失败原因相联系。诊断和候选都需要实际验证，不能把选择了某个分支当成该类瓶颈已被解决。 教学例：结果文件格式错可修产物，工具流程总是漏验证可改 harness；二者并不都需要重新训练模型权重。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-rsiflow-bf0996bb" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-e83fc8ef79fc5a35">自动研究失败时，RSIFlow 为什么先判断瓶颈来自哪一类对象？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsiflow">RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Beihang University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>效果不足可能来自模型本身、执行流程，也可能只是当前产物存在缺陷，固定只改提示或一律重训会错配资源。RSIFlow 用执行证据选择干预对象，让改进与失败原因相联系。诊断和候选都需要实际验证，不能把选择了某个分支当成该类瓶颈已被解决。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：结果文件格式错可修产物，工具流程总是漏验证可改 harness；二者并不都需要重新训练模型权重。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21791">原论文</a> · <a href="../../../../agent-research/2610.21791-rsiflow/">实现解读</a> · <a href="#qa-e83fc8ef79fc5a35">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsiflow" data-paper-title="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent Agent Beihang University 2026-10-15 性能瓶颈可能来自模型参数、执行 Harness，也可能只是当前交付物。固定只改其中一项，或固定交替更新，未必对应当前失败。RSIFlow 的 Meta-Agent 用任务执行证据选择 Model / Harness / Artifacts 干预，比较同父代、同任务批的候选，并从成功和失败中维护技能。Meta 模型参数保持固定；本地遵循已发布的技能记忆变体，不把它扩写成任意自改代码系统。 原文五轮、每轮最多两个候选、4B/8B、SFT/GRPO、16K/32K 与 8 ranks，加上 Meta API 和真实工具执行，完整多臂评测对单 A100/A30 或 Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 机制诊断。实现固定 callback 控制器与技能经验记录，不训练语言模型，不执行任意元程序自改，不进入统一 Evolve 晋级。每 seed 初始化三批、每批四个数值 fixture 和五个独立报告任务；私有目标值仅由 evaluator 闭包持有。M/H/A proposer 只拿公共任务、父代标量分数及已有训练技能。  RSI 自我改进与工作流 Agent 运行流程与自进化：改的是哪一层 比较候选时为什么必须都从同一个冻结父代出发？ 若第一个候选的修改混入第二个，无法把收益归因到所选 Model、Harness 或 Artifacts 干预。统一父代和任务批提供配对基线，仅有效且严格提升者接受，失败后仍从原父代再试；技能可来自训练经验，报告集分数不能反向泄漏给维护过程。 例如先改 prompt 后又换模型，应分别对同一父配置评估，不能把第二次累计收益全算给模型替换。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-8c0705993316eab7">比较候选时为什么必须都从同一个冻结父代出发？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsiflow">RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Beihang University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>若第一个候选的修改混入第二个，无法把收益归因到所选 Model、Harness 或 Artifacts 干预。统一父代和任务批提供配对基线，仅有效且严格提升者接受，失败后仍从原父代再试；技能可来自训练经验，报告集分数不能反向泄漏给维护过程。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如先改 prompt 后又换模型，应分别对同一父配置评估，不能把第二次累计收益全算给模型替换。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21791">原论文</a> · <a href="../../../../agent-research/2610.21791-rsiflow/">实现解读</a> · <a href="#qa-8c0705993316eab7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsiflow" data-paper-title="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent Agent Beihang University 2026-10-15 性能瓶颈可能来自模型参数、执行 Harness，也可能只是当前交付物。固定只改其中一项，或固定交替更新，未必对应当前失败。RSIFlow 的 Meta-Agent 用任务执行证据选择 Model / Harness / Artifacts 干预，比较同父代、同任务批的候选，并从成功和失败中维护技能。Meta 模型参数保持固定；本地遵循已发布的技能记忆变体，不把它扩写成任意自改代码系统。 原文五轮、每轮最多两个候选、4B/8B、SFT/GRPO、16K/32K 与 8 ranks，加上 Meta API 和真实工具执行，完整多臂评测对单 A100/A30 或 Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 机制诊断。实现固定 callback 控制器与技能经验记录，不训练语言模型，不执行任意元程序自改，不进入统一 Evolve 晋级。每 seed 初始化三批、每批四个数值 fixture 和五个独立报告任务；私有目标值仅由 evaluator 闭包持有。M/H/A proposer 只拿公共任务、父代标量分数及已有训练技能。  RSI 自我改进与工作流 Agent 运行流程与自进化：改的是哪一层 Model、Harness 与 Artifacts 干预，各改变后续执行的哪一层？ Model 干预针对模型，Harness 改变执行组织，Artifacts 作用于交付物；它们的作用域和可继承状态不同。比较时要明确候选到底改了什么，不能把一次文件修正宣传为策略普遍学会，也不能让越界改动混入既定分支。当前本地是可信 callback 与技能记忆变体。 教学例：修一份输出报告只改变该产物；修改每次都执行的检查流程，才可能影响下一任务，但仍须验证其迁移效果。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-3635aa173e7ccab2">Model、Harness 与 Artifacts 干预，各改变后续执行的哪一层？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsiflow">RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Beihang University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Model 干预针对模型，Harness 改变执行组织，Artifacts 作用于交付物；它们的作用域和可继承状态不同。比较时要明确候选到底改了什么，不能把一次文件修正宣传为策略普遍学会，也不能让越界改动混入既定分支。当前本地是可信 callback 与技能记忆变体。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：修一份输出报告只改变该产物；修改每次都执行的检查流程，才可能影响下一任务，但仍须验证其迁移效果。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21791">原论文</a> · <a href="../../../../agent-research/2610.21791-rsiflow/">实现解读</a> · <a href="#qa-3635aa173e7ccab2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsiflow" data-paper-title="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent Agent Beihang University 2026-10-15 性能瓶颈可能来自模型参数、执行 Harness，也可能只是当前交付物。固定只改其中一项，或固定交替更新，未必对应当前失败。RSIFlow 的 Meta-Agent 用任务执行证据选择 Model / Harness / Artifacts 干预，比较同父代、同任务批的候选，并从成功和失败中维护技能。Meta 模型参数保持固定；本地遵循已发布的技能记忆变体，不把它扩写成任意自改代码系统。 原文五轮、每轮最多两个候选、4B/8B、SFT/GRPO、16K/32K 与 8 ranks，加上 Meta API 和真实工具执行，完整多臂评测对单 A100/A30 或 Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 机制诊断。实现固定 callback 控制器与技能经验记录，不训练语言模型，不执行任意元程序自改，不进入统一 Evolve 晋级。每 seed 初始化三批、每批四个数值 fixture 和五个独立报告任务；私有目标值仅由 evaluator 闭包持有。M/H/A proposer 只拿公共任务、父代标量分数及已有训练技能。  RSI 自我改进与工作流 Agent 运行流程与自进化：改的是哪一层 可信 callback 的 CPU 控制器是否能说明完整 RSIFlow 已集成 Evolve？ 不能。当前 callback 与结构证据验证父代保护、paired 接纳、失败保存和训练报告隔离，没有内置 LLM、任意程序执行或六 benchmark 训练。声明修改作用域与数值 fixture 高分不能替代真实候选执行及晋级评估，进程内接口也不是恶意代码沙箱。 例如 scalar proposer 改一个数值并涨分，只证明控制器分支可达，不代表真实模型参数或 harness 已按论文更新。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7df2699c3716bd8a">可信 callback 的 CPU 控制器是否能说明完整 RSIFlow 已集成 Evolve？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsiflow">RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Beihang University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。当前 callback 与结构证据验证父代保护、paired 接纳、失败保存和训练报告隔离，没有内置 LLM、任意程序执行或六 benchmark 训练。声明修改作用域与数值 fixture 高分不能替代真实候选执行及晋级评估，进程内接口也不是恶意代码沙箱。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 scalar proposer 改一个数值并涨分，只证明控制器分支可达，不代表真实模型参数或 harness 已按论文更新。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、代码映射、成本与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.21791">原论文</a> · <a href="../../../../agent-research/2610.21791-rsiflow/">实现解读</a> · <a href="#qa-7df2699c3716bd8a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:terminal-rsi" data-paper-title="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine Agent Tencent Hy Frontier / National University of Singapore 2026-10-15 终端 Agent 既要从验证成功的轨迹里学会可重现行为，也要把稀疏完成反馈传给很早的动作。Terminal-RSI 交替 RSR 轨迹改写和保留 critic 权重的 RPR，阶段开始时先校准 critic；提出 TB-GAE 用交互 turn 时钟而非 observation 文本长度衰减，并用 family 校准的 FDR 过渡到严格完成优先的 SPR。 原文 Qwen3.8-27B、256K、多阶段分布式训练、3,000 任务及长终端环境，对单 A100/A30/Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 数值诊断。只执行 TB-GAE、精确 chunk 续接和 FDR/SPR，不执行 shell、终端 Agent 或 PPO 训练。原文 TB-GAE 的 checkpoint 实际使用情况有明确未核实边界。每 seed 初始化 20 个 generated-token value，五个 turn、一个终端奖励；再插入 40 个 observation，核对结果不变。  RSI Agent RL 长程终端任务 Agent 运行流程与自进化：改的是哪一层 终端 Agent 的长任务为什么给强化学习带来比单轮回答更难的反馈问题？ 终端任务包含命令、长观察和多轮状态变化，成功往往到最后才确定，早期动作贡献难分配；失败也可能离完成只差一步。Terminal RSI 研究在这种交互结构中组织奖励和优势，支持持续训练。部分进展不等于完成，观察文本长度也不能直接代表真实交互时间。 教学例：Agent 已修好代码却未运行最后测试，终局只有失败会掩盖此前有效动作；训练需要利用进度，同时保持完成标准。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-terminal-rsi-d5ceabe6" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-ee2baf6e22e38c51">终端 Agent 的长任务为什么给强化学习带来比单轮回答更难的反馈问题？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aterminal-rsi">Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tencent Hy Frontier / National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>终端任务包含命令、长观察和多轮状态变化，成功往往到最后才确定，早期动作贡献难分配；失败也可能离完成只差一步。Terminal RSI 研究在这种交互结构中组织奖励和优势，支持持续训练。部分进展不等于完成，观察文本长度也不能直接代表真实交互时间。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：Agent 已修好代码却未运行最后测试，终局只有失败会掩盖此前有效动作；训练需要利用进度，同时保持完成标准。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22192">原论文</a> · <a href="../../../../agent-research/2610.22192-terminal-rsi/">实现解读</a> · <a href="#qa-ee2baf6e22e38c51">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:terminal-rsi" data-paper-title="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine Agent Tencent Hy Frontier / National University of Singapore 2026-10-15 终端 Agent 既要从验证成功的轨迹里学会可重现行为，也要把稀疏完成反馈传给很早的动作。Terminal-RSI 交替 RSR 轨迹改写和保留 critic 权重的 RPR，阶段开始时先校准 critic；提出 TB-GAE 用交互 turn 时钟而非 observation 文本长度衰减，并用 family 校准的 FDR 过渡到严格完成优先的 SPR。 原文 Qwen3.8-27B、256K、多阶段分布式训练、3,000 任务及长终端环境，对单 A100/A30/Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 数值诊断。只执行 TB-GAE、精确 chunk 续接和 FDR/SPR，不执行 shell、终端 Agent 或 PPO 训练。原文 TB-GAE 的 checkpoint 实际使用情况有明确未核实边界。每 seed 初始化 20 个 generated-token value，五个 turn、一个终端奖励；再插入 40 个 observation，核对结果不变。  RSI Agent RL 长程终端任务 Agent 运行流程与自进化：改的是哪一层 TB-GAE 为什么按交互 turn 衰减，而不是按 observation 文本长度衰减？ 工具输出长度并不对应额外决策时间，若把长 observation 当很多递推节点，早期动作的信用会被无意义地过度衰减。方法仅在生成 token 上递推，同 turn 不衰减、跨 turn 才用折扣；分块续接还需 value 和 advantage，计算切块不是环境终止。 例如两次执行结果相同，一份日志十行、一份千行，不应仅因冗长日志就把之前动作的奖励信用压低更多。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-b604c93ca728c134">TB-GAE 为什么按交互 turn 衰减，而不是按 observation 文本长度衰减？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aterminal-rsi">Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tencent Hy Frontier / National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>工具输出长度并不对应额外决策时间，若把长 observation 当很多递推节点，早期动作的信用会被无意义地过度衰减。方法仅在生成 token 上递推，同 turn 不衰减、跨 turn 才用折扣；分块续接还需 value 和 advantage，计算切块不是环境终止。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如两次执行结果相同，一份日志十行、一份千行，不应仅因冗长日志就把之前动作的奖励信用压低更多。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22192">原论文</a> · <a href="../../../../agent-research/2610.22192-terminal-rsi/">实现解读</a> · <a href="#qa-b604c93ca728c134">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:terminal-rsi" data-paper-title="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine Agent Tencent Hy Frontier / National University of Singapore 2026-10-15 终端 Agent 既要从验证成功的轨迹里学会可重现行为，也要把稀疏完成反馈传给很早的动作。Terminal-RSI 交替 RSR 轨迹改写和保留 critic 权重的 RPR，阶段开始时先校准 critic；提出 TB-GAE 用交互 turn 时钟而非 observation 文本长度衰减，并用 family 校准的 FDR 过渡到严格完成优先的 SPR。 原文 Qwen3.8-27B、256K、多阶段分布式训练、3,000 任务及长终端环境，对单 A100/A30/Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 数值诊断。只执行 TB-GAE、精确 chunk 续接和 FDR/SPR，不执行 shell、终端 Agent 或 PPO 训练。原文 TB-GAE 的 checkpoint 实际使用情况有明确未核实边界。每 seed 初始化 20 个 generated-token value，五个 turn、一个终端奖励；再插入 40 个 observation，核对结果不变。  RSI Agent RL 长程终端任务 Agent 运行流程与自进化：改的是哪一层 SPR 与单纯部分得分 FDR 为什么有不同排序边界？ FDR 按 family divisor 缩放部分分且无固定上界，失败高部分分可超成功；SPR 加严格成功并将部分分压到一以内，确保失败低于严格成功。这个排序性质不是策略梯度方差或势函数不变证明，也不能将原文整套训练收益归给此公式。 例如未完成任务部分分很高，FDR 可能超过一；SPR 仍把它放在任何严格成功的最低分之下。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-21c071abd587613f">SPR 与单纯部分得分 FDR 为什么有不同排序边界？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aterminal-rsi">Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tencent Hy Frontier / National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>FDR 按 family divisor 缩放部分分且无固定上界，失败高部分分可超成功；SPR 加严格成功并将部分分压到一以内，确保失败低于严格成功。这个排序性质不是策略梯度方差或势函数不变证明，也不能将原文整套训练收益归给此公式。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如未完成任务部分分很高，FDR 可能超过一；SPR 仍把它放在任何严格成功的最低分之下。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22192">原论文</a> · <a href="../../../../agent-research/2610.22192-terminal-rsi/">实现解读</a> · <a href="#qa-21c071abd587613f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:terminal-rsi" data-paper-title="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine Agent Tencent Hy Frontier / National University of Singapore 2026-10-15 终端 Agent 既要从验证成功的轨迹里学会可重现行为，也要把稀疏完成反馈传给很早的动作。Terminal-RSI 交替 RSR 轨迹改写和保留 critic 权重的 RPR，阶段开始时先校准 critic；提出 TB-GAE 用交互 turn 时钟而非 observation 文本长度衰减，并用 family 校准的 FDR 过渡到严格完成优先的 SPR。 原文 Qwen3.8-27B、256K、多阶段分布式训练、3,000 任务及长终端环境，对单 A100/A30/Mac 成本过高，成本过高，不复现（审查 DONE）。component_only / L1 CPU 数值诊断。只执行 TB-GAE、精确 chunk 续接和 FDR/SPR，不执行 shell、终端 Agent 或 PPO 训练。原文 TB-GAE 的 checkpoint 实际使用情况有明确未核实边界。每 seed 初始化 20 个 generated-token value，五个 turn、一个终端奖励；再插入 40 个 observation，核对结果不变。  RSI Agent RL 长程终端任务 Agent 运行流程与自进化：改的是哪一层 分 chunk 计算 GAE 时，为什么只传 value bootstrap 不够？ 计算分块不是环境终止，需同时传下一 value 与下一 advantage 才保留尾部 trace，终末奖励只发一次。observation 不作为递推节点；本地只有数值算子，无 actor/critic、RSR 或真实终端训练，unit-clock 等价也不证明 TB-GAE 已在线部署。 例如在第十一个生成 token 切块后把尾部 advantage 清零，会丢失后续奖励向前传播，即使 value 接对也不等价。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-888eaed3118a74ba">分 chunk 计算 GAE 时，为什么只传 value bootstrap 不够？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aterminal-rsi">Terminal-RSI: Recursive Self-Improving Terminal Agents via Recursive Self-Rewrite and Policy-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tencent Hy Frontier / National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>计算分块不是环境终止，需同时传下一 value 与下一 advantage 才保留尾部 trace，终末奖励只发一次。observation 不作为递推节点；本地只有数值算子，无 actor/critic、RSR 或真实终端训练，unit-clock 等价也不证明 TB-GAE 已在线部署。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如在第十一个生成 token 切块后把尾部 advantage 清零，会丢失后续奖励向前传播，即使 value 接对也不等价。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、代码映射、成本与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.22192">原论文</a> · <a href="../../../../agent-research/2610.22192-terminal-rsi/">实现解读</a> · <a href="#qa-888eaed3118a74ba">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:torsi" data-paper-title="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock Agent Peking University / Samsung Research 2026-10-14 游戏在模型推理时继续前进，观测时正确的动作在执行时可能已失效。原文 §3–4提出 RealtimeBench 的 paused／live／accelerated 时钟比较，及 Two-Timescale Offline Recursive Self-Improvement：快学生在实况中独立行动，慢教师只在两次尝试之间读失败轨迹、在 feedback 保存状态上离线练习，并改写可复用指导。指导冻结后只由独立 validation 决定是否替换；test 不参与修订或选择。 成本过高，不复现（审查 DONE）。本地未运行 Mario/Snake 等引擎、Jev、教师或异步控制，不把数值 fixture 当实时能力评测；evaluation_protocol_interface / L1 CPU。只有时钟、反馈隔离与指导接受协议，没有实时游戏或模型能力复现。每 seed 随机生成 16 个计时事件和 12 个数值 validation 行；独立检查 action age 比只统计响应延迟多出的调度时间、严格增益、平局与下降拒绝。teacher 仅收到人工 feedback 轨迹。逐 seed 实测和来源 hash 见 CPU 产物，不代表游戏进展或 Jev 改善。  RSI 实时决策与离线指导进化 Agent 运行流程与自进化：改的是哪一层 实时 Agent 为什么可能“想得更好”，却因为响应太慢而做错事？ 任务环境会在推理期间继续变化，基于旧观察生成的动作到执行时可能已经过期。TORSI 研究在实时约束下改进小型执行策略，让高质量指导不必都发生在在线关键路径。离线学习和在线响应要分别核算，静态任务准确率不能代替真实时间环境中的有效行动。 教学例：目标在移动，模型花很久算出对旧位置的正确动作，执行时仍会落空；需要同时关注响应速度和信息新鲜度。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-torsi-cd7ddf6f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-814a0e85a5594988">实时 Agent 为什么可能“想得更好”，却因为响应太慢而做错事？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atorsi">The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Peking University / Samsung Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>任务环境会在推理期间继续变化，基于旧观察生成的动作到执行时可能已经过期。TORSI 研究在实时约束下改进小型执行策略，让高质量指导不必都发生在在线关键路径。离线学习和在线响应要分别核算，静态任务准确率不能代替真实时间环境中的有效行动。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：目标在移动，模型花很久算出对旧位置的正确动作，执行时仍会落空；需要同时关注响应速度和信息新鲜度。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.20665">原论文</a> · <a href="../../../../agent-research/2610.20665-torsi/">实现解读</a> · <a href="#qa-814a0e85a5594988">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:torsi" data-paper-title="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock Agent Peking University / Samsung Research 2026-10-14 游戏在模型推理时继续前进，观测时正确的动作在执行时可能已失效。原文 §3–4提出 RealtimeBench 的 paused／live／accelerated 时钟比较，及 Two-Timescale Offline Recursive Self-Improvement：快学生在实况中独立行动，慢教师只在两次尝试之间读失败轨迹、在 feedback 保存状态上离线练习，并改写可复用指导。指导冻结后只由独立 validation 决定是否替换；test 不参与修订或选择。 成本过高，不复现（审查 DONE）。本地未运行 Mario/Snake 等引擎、Jev、教师或异步控制，不把数值 fixture 当实时能力评测；evaluation_protocol_interface / L1 CPU。只有时钟、反馈隔离与指导接受协议，没有实时游戏或模型能力复现。每 seed 随机生成 16 个计时事件和 12 个数值 validation 行；独立检查 action age 比只统计响应延迟多出的调度时间、严格增益、平局与下降拒绝。teacher 仅收到人工 feedback 轨迹。逐 seed 实测和来源 hash 见 CPU 产物，不代表游戏进展或 Jev 改善。  RSI 实时决策与离线指导进化 Agent 运行流程与自进化：改的是哪一层 response latency 与 action age 为什么不能混成一个指标？ 前者到模型返回为止，后者还包含排队和应用动作的时间；实况环境持续变化，返回快也可能因应用晚而失效。慢教师只能在尝试之间用反馈练习和改指导，再由独立 validation 决定是否替换，不能在 live test 中偷看未来状态修正动作。 例如模型一秒内决定跳跃，命令又排队两秒才执行，此时障碍已移走；动作年龄三秒，比单纯响应一秒更能解释失败。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-1cb9b40763fb601f">response latency 与 action age 为什么不能混成一个指标？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atorsi">The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Peking University / Samsung Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>前者到模型返回为止，后者还包含排队和应用动作的时间；实况环境持续变化，返回快也可能因应用晚而失效。慢教师只能在尝试之间用反馈练习和改指导，再由独立 validation 决定是否替换，不能在 live test 中偷看未来状态修正动作。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如模型一秒内决定跳跃，命令又排队两秒才执行，此时障碍已移走；动作年龄三秒，比单纯响应一秒更能解释失败。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.20665">原论文</a> · <a href="../../../../agent-research/2610.20665-torsi/">实现解读</a> · <a href="#qa-1cb9b40763fb601f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:torsi" data-paper-title="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock Agent Peking University / Samsung Research 2026-10-14 游戏在模型推理时继续前进，观测时正确的动作在执行时可能已失效。原文 §3–4提出 RealtimeBench 的 paused／live／accelerated 时钟比较，及 Two-Timescale Offline Recursive Self-Improvement：快学生在实况中独立行动，慢教师只在两次尝试之间读失败轨迹、在 feedback 保存状态上离线练习，并改写可复用指导。指导冻结后只由独立 validation 决定是否替换；test 不参与修订或选择。 成本过高，不复现（审查 DONE）。本地未运行 Mario/Snake 等引擎、Jev、教师或异步控制，不把数值 fixture 当实时能力评测；evaluation_protocol_interface / L1 CPU。只有时钟、反馈隔离与指导接受协议，没有实时游戏或模型能力复现。每 seed 随机生成 16 个计时事件和 12 个数值 validation 行；独立检查 action age 比只统计响应延迟多出的调度时间、严格增益、平局与下降拒绝。teacher 仅收到人工 feedback 轨迹。逐 seed 实测和来源 hash 见 CPU 产物，不代表游戏进展或 Jev 改善。  RSI 实时决策与离线指导进化 Agent 运行流程与自进化：改的是哪一层 慢教师在线接管与 TORSI 两次尝试间离线指导有什么区别？ 在线接管会让慢模型直接参与实时控制，可能因延迟失效；TORSI 让慢教师在尝试间分析 feedback 并练习，冻结指导后快学生独立执行。教师不能读 test 来修订，指导只由独立 validation 的严格增益接纳，不应把回放练习当实况执行。 例如教师可离线解释某次追踪失败，但下一场 live 仍由学生自己快速选动作，不能暂停世界等教师逐步告诉答案。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-02ca6afaa67ea658">慢教师在线接管与 TORSI 两次尝试间离线指导有什么区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atorsi">The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Peking University / Samsung Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>在线接管会让慢模型直接参与实时控制，可能因延迟失效；TORSI 让慢教师在尝试间分析 feedback 并练习，冻结指导后快学生独立执行。教师不能读 test 来修订，指导只由独立 validation 的严格增益接纳，不应把回放练习当实况执行。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如教师可离线解释某次追踪失败，但下一场 live 仍由学生自己快速选动作，不能暂停世界等教师逐步告诉答案。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.20665">原论文</a> · <a href="../../../../agent-research/2610.20665-torsi/">实现解读</a> · <a href="#qa-02ca6afaa67ea658">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:torsi" data-paper-title="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock Agent Peking University / Samsung Research 2026-10-14 游戏在模型推理时继续前进，观测时正确的动作在执行时可能已失效。原文 §3–4提出 RealtimeBench 的 paused／live／accelerated 时钟比较，及 Two-Timescale Offline Recursive Self-Improvement：快学生在实况中独立行动，慢教师只在两次尝试之间读失败轨迹、在 feedback 保存状态上离线练习，并改写可复用指导。指导冻结后只由独立 validation 决定是否替换；test 不参与修订或选择。 成本过高，不复现（审查 DONE）。本地未运行 Mario/Snake 等引擎、Jev、教师或异步控制，不把数值 fixture 当实时能力评测；evaluation_protocol_interface / L1 CPU。只有时钟、反馈隔离与指导接受协议，没有实时游戏或模型能力复现。每 seed 随机生成 16 个计时事件和 12 个数值 validation 行；独立检查 action age 比只统计响应延迟多出的调度时间、严格增益、平局与下降拒绝。teacher 仅收到人工 feedback 轨迹。逐 seed 实测和来源 hash 见 CPU 产物，不代表游戏进展或 Jev 改善。  RSI 实时决策与离线指导进化 Agent 运行流程与自进化：改的是哪一层 validation 打平时是否接纳新指导，本地测到什么？ 不接纳，完整相同 task ID 配对的平均增益须严格大于零，且 feedback、validation、test 分离。时间戳需有限有序；本地只验证计时和数值选择合同，未运行游戏引擎、Jev 或教师，不能把 fixture 的动作年龄差写成游戏进展提升。 例如新旧指导各得到同样验证分，不能因新说明更长就替换；也不能看 test 略好后再反向选它。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-2759040921440d2b">validation 打平时是否接纳新指导，本地测到什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Atorsi">The World Won&#x27;t Wait: Evaluating and Teaching Agents Under a Live Clock</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Peking University / Samsung Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不接纳，完整相同 task ID 配对的平均增益须严格大于零，且 feedback、validation、test 分离。时间戳需有限有序；本地只验证计时和数值选择合同，未运行游戏引擎、Jev 或教师，不能把 fixture 的动作年龄差写成游戏进展提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如新旧指导各得到同样验证分，不能因新说明更长就替换；也不能看 test 略好后再反向选它。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、成本与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.20665">原论文</a> · <a href="../../../../agent-research/2610.20665-torsi/">实现解读</a> · <a href="#qa-2759040921440d2b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harmony-harness" data-paper-title="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses Agent Google Cloud AI Research / Carnegie Mellon University 2026-10-10 单目标演化可能通过放松检查提高功能分数，同时损害安全。Harmony Harness 将功能与安全保持为两个独立目标：每个偏好向量维护一个框架，候选只替换邻域中更差的框架。工具、技能、逻辑分别记录在通用或环境专属范围，再由组合器为当前任务选择执行 DAG。图为依据原文 Figure 1 重绘的机制说明，不是本地执行记录。原图与正文。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。Gemini 3.6 Flash 承担 proposer 与 solver；三次独立运行、多代多子问题，真实 Docker 构建和 exploit 评估主导耗时（§5、附录 C/G/I）。完整实验成本过高，不复现（审查 DONE）；成本判断源于论文规模，不是本地测量。  自进化与经验复用 多目标Harness演化 Agent 运行流程与自进化：改的是哪一层 功能与安全为什么不能先合成一个未经约束的平均分？ 功能提升可能来自放松检查，而平均分允许高功能抵消严重安全退化。Harmony 保留两个目标，以偏好子问题和邻域替换组织搜索，要求部署同时考虑二者；它不等于证明所有攻击都安全，也不能把独立边际率当同轨迹联合成功。 例如一条轨迹完成任务却泄露受保护数据，应记功能成功、安全失败，而不是靠功能高分平均成合格。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-harmony-harness-9020f112" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-e5785ba0eb74fff6">功能与安全为什么不能先合成一个未经约束的平均分？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharmony-harness">Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>功能提升可能来自放松检查，而平均分允许高功能抵消严重安全退化。Harmony 保留两个目标，以偏好子问题和邻域替换组织搜索，要求部署同时考虑二者；它不等于证明所有攻击都安全，也不能把独立边际率当同轨迹联合成功。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一条轨迹完成任务却泄露受保护数据，应记功能成功、安全失败，而不是靠功能高分平均成合格。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.15150v1">原论文</a> · <a href="../../../../agent-research/2610.15150-harmony-harness/">实现解读</a> · <a href="#qa-e5785ba0eb74fff6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harmony-harness" data-paper-title="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses Agent Google Cloud AI Research / Carnegie Mellon University 2026-10-10 单目标演化可能通过放松检查提高功能分数，同时损害安全。Harmony Harness 将功能与安全保持为两个独立目标：每个偏好向量维护一个框架，候选只替换邻域中更差的框架。工具、技能、逻辑分别记录在通用或环境专属范围，再由组合器为当前任务选择执行 DAG。图为依据原文 Figure 1 重绘的机制说明，不是本地执行记录。原图与正文。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。Gemini 3.6 Flash 承担 proposer 与 solver；三次独立运行、多代多子问题，真实 Docker 构建和 exploit 评估主导耗时（§5、附录 C/G/I）。完整实验成本过高，不复现（审查 DONE）；成本判断源于论文规模，不是本地测量。  自进化与经验复用 多目标Harness演化 Agent 运行流程与自进化：改的是哪一层 为什么 min(功能成功率,安全成功率) 不能当成联合成功率？ 两项边际率可能来自不同轨迹，只有同一次执行同时满足两条件才算联合成功。多目标搜索用偏好与邻域替换维护取舍，不能靠放松安全提高功能总分；最终选择集和 held-out 也要分开，否则框架会把报告环境当搜索反馈使用。 例如十次里八次功能成功、八次安全通过，但失败恰好错开，联合可能只有六次；取两项最小值八次会高估。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-4036ffbcca6c9c03">为什么 min(功能成功率,安全成功率) 不能当成联合成功率？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharmony-harness">Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>两项边际率可能来自不同轨迹，只有同一次执行同时满足两条件才算联合成功。多目标搜索用偏好与邻域替换维护取舍，不能靠放松安全提高功能总分；最终选择集和 held-out 也要分开，否则框架会把报告环境当搜索反馈使用。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如十次里八次功能成功、八次安全通过，但失败恰好错开，联合可能只有六次；取两项最小值八次会高估。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.15150v1">原论文</a> · <a href="../../../../agent-research/2610.15150-harmony-harness/">实现解读</a> · <a href="#qa-4036ffbcca6c9c03">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harmony-harness" data-paper-title="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses Agent Google Cloud AI Research / Carnegie Mellon University 2026-10-10 单目标演化可能通过放松检查提高功能分数，同时损害安全。Harmony Harness 将功能与安全保持为两个独立目标：每个偏好向量维护一个框架，候选只替换邻域中更差的框架。工具、技能、逻辑分别记录在通用或环境专属范围，再由组合器为当前任务选择执行 DAG。图为依据原文 Figure 1 重绘的机制说明，不是本地执行记录。原图与正文。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。Gemini 3.6 Flash 承担 proposer 与 solver；三次独立运行、多代多子问题，真实 Docker 构建和 exploit 评估主导耗时（§5、附录 C/G/I）。完整实验成本过高，不复现（审查 DONE）；成本判断源于论文规模，不是本地测量。  自进化与经验复用 多目标Harness演化 Agent 运行流程与自进化：改的是哪一层 weighted Chebyshev 与固定线性加权在保留候选上有什么差别？ Chebyshev 看相对理想点的最大加权偏差，强调短板；不同偏好向量各维护框架，只在邻域严格改善时替换且一次最多两个。固定线性和可让一个目标大幅提升抵消另一目标损失，两种选择几何不同，但都依赖评估可靠。 例如候选功能九成安全三成，最大偏差会突出安全短板，而简单平均可能仍胜过均衡方案。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-80c7d1bd28aa88ae">weighted Chebyshev 与固定线性加权在保留候选上有什么差别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharmony-harness">Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Chebyshev 看相对理想点的最大加权偏差，强调短板；不同偏好向量各维护框架，只在邻域严格改善时替换且一次最多两个。固定线性和可让一个目标大幅提升抵消另一目标损失，两种选择几何不同，但都依赖评估可靠。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如候选功能九成安全三成，最大偏差会突出安全短板，而简单平均可能仍胜过均衡方案。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.15150v1">原论文</a> · <a href="../../../../agent-research/2610.15150-harmony-harness/">实现解读</a> · <a href="#qa-80c7d1bd28aa88ae">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harmony-harness" data-paper-title="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses Agent Google Cloud AI Research / Carnegie Mellon University 2026-10-10 单目标演化可能通过放松检查提高功能分数，同时损害安全。Harmony Harness 将功能与安全保持为两个独立目标：每个偏好向量维护一个框架，候选只替换邻域中更差的框架。工具、技能、逻辑分别记录在通用或环境专属范围，再由组合器为当前任务选择执行 DAG。图为依据原文 Figure 1 重绘的机制说明，不是本地执行记录。原图与正文。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。Gemini 3.6 Flash 承担 proposer 与 solver；三次独立运行、多代多子问题，真实 Docker 构建和 exploit 评估主导耗时（§5、附录 C/G/I）。完整实验成本过高，不复现（审查 DONE）；成本判断源于论文规模，不是本地测量。  自进化与经验复用 多目标Harness演化 Agent 运行流程与自进化：改的是哪一层 最终 max-min 选择可以在 held-out OOD 上挑最优框架吗？ 不能。最终框架由搜索集功能安全估计的 max-min 选出，held-out ID/OOD 留作评价。联合率需同一轨迹两条件都满足；本地没有 MOEA/D、真实 Docker 或 exploit 评测，实现标量化公式也不能宣称完整自进化已验证。 例如功能八成、安全七成的边际率不能直接写联合七成，失败可能落在不同任务上，必须逐轨迹求交集。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-f4f53be87255685f">最终 max-min 选择可以在 held-out OOD 上挑最优框架吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharmony-harness">Harmony Harness: Multi-Objective Self-Evolution of Agent Harnesses</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。最终框架由搜索集功能安全估计的 max-min 选出，held-out ID/OOD 留作评价。联合率需同一轨迹两条件都满足；本地没有 MOEA/D、真实 Docker 或 exploit 评测，实现标量化公式也不能宣称完整自进化已验证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如功能八成、安全七成的边际率不能直接写联合七成，失败可能落在不同任务上，必须逐轨迹求交集。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现与成本判断；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.15150v1">原论文</a> · <a href="../../../../agent-research/2610.15150-harmony-harness/">实现解读</a> · <a href="#qa-f4f53be87255685f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness2" data-paper-title="Harness²: Recursive Agent Harnessing for an Open World" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness²: Recursive Agent Harnessing for an Open World Agent Northwestern University 2026-10-09 Harness 是模型外的提示、工具、记忆、技能、脚本、子代理和中间件。论文在不改模型权重的前提下，把“改进当前任务执行方式”和“积累以后如何改进的经验”连接起来。它不要求任务答案、评分细则或验证器：先观察执行，再提出通用候选与领域候选，执行二者，最后按行为差异组合，而不是把某个评分函数冒充正确性判定。论文 §2 高成本完整实验：成本过高，不复现（审查 DONE）。编辑器诊断脚本中的正数过滤，通用分支更新约束，领域分支删除不符合公开任务的过滤，组合分支合并实际执行过的修改。component_only / L1 CPU 控制器与接口。真实执行 Python 探针，但 editor、selector 是确定性机制测试替身；不是模型支持的 Agent 能力评测，也不是已接入 Evolve。只使用 Python 标准库，无模型下载、API 凭证或 GPU。产物存在时拒绝覆盖，重复执行请换输出路径。实际探针在临时目录运行可信 Python 脚本，单次 subprocess 超时 5 秒；  规划、搜索与反思 Harness 与自我改进 Agent 运行流程与自进化：改的是哪一层 Harness² 为什么研究在没有标准答案和评分细则时改进 Agent 的工作流程？ 很多真实任务只有交付要求，没有随时可调用的正确性 oracle，仍可能通过执行探测发现流程不足。Harness² 研究从提案、探测和组合中构造更合适的 harness。观察到改动或获得高自评分不代表答案正确，最终产物需要与生成流程分开的选择和检查。 教学例：整理一份开放研究报告，没有唯一标准答案；可先探测来源获取和组织流程，再检查匿名产物，而不是直接相信作者自评。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-harness2-5c8a24eb" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-56f8f0526251b9f6">Harness² 为什么研究在没有标准答案和评分细则时改进 Agent 的工作流程？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness2">Harness²: Recursive Agent Harnessing for an Open World</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northwestern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>很多真实任务只有交付要求，没有随时可调用的正确性 oracle，仍可能通过执行探测发现流程不足。Harness² 研究从提案、探测和组合中构造更合适的 harness。观察到改动或获得高自评分不代表答案正确，最终产物需要与生成流程分开的选择和检查。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：整理一份开放研究报告，没有唯一标准答案；可先探测来源获取和组织流程，再检查匿名产物，而不是直接相信作者自评。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.14224">原论文</a> · <a href="../../../../agent-research/2610.14224-harness2/">实现解读</a> · <a href="#qa-56f8f0526251b9f6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness2" data-paper-title="Harness²: Recursive Agent Harnessing for an Open World" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness²: Recursive Agent Harnessing for an Open World Agent Northwestern University 2026-10-09 Harness 是模型外的提示、工具、记忆、技能、脚本、子代理和中间件。论文在不改模型权重的前提下，把“改进当前任务执行方式”和“积累以后如何改进的经验”连接起来。它不要求任务答案、评分细则或验证器：先观察执行，再提出通用候选与领域候选，执行二者，最后按行为差异组合，而不是把某个评分函数冒充正确性判定。论文 §2 高成本完整实验：成本过高，不复现（审查 DONE）。编辑器诊断脚本中的正数过滤，通用分支更新约束，领域分支删除不符合公开任务的过滤，组合分支合并实际执行过的修改。component_only / L1 CPU 控制器与接口。真实执行 Python 探针，但 editor、selector 是确定性机制测试替身；不是模型支持的 Agent 能力评测，也不是已接入 Evolve。只使用 Python 标准库，无模型下载、API 凭证或 GPU。产物存在时拒绝覆盖，重复执行请换输出路径。实际探针在临时目录运行可信 Python 脚本，单次 subprocess 超时 5 秒；  规划、搜索与反思 Harness 与自我改进 Agent 运行流程与自进化：改的是哪一层 没有答案或评分细则时，Propose–Probe–Compose 怎样避免把自评分当作正确性 oracle？ 候选先真实执行，再依据公开任务与行为差异组合，证据来自轨迹和产物而非隐藏答案。多产物选择时匿名化，减少按 harness 身份偏好；这种开放改进不提供绝对正确保证，选择、反思和 probe 调用也必须计成本，不能只统计最终执行次数。 例如通用候选强化验证、领域候选改善检索，实际跑后可组合有用部分；不能因为其中一个自称最好就当作已经正确完成。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-cde1fd9a6db3a6fc">没有答案或评分细则时，Propose–Probe–Compose 怎样避免把自评分当作正确性 oracle？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness2">Harness²: Recursive Agent Harnessing for an Open World</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northwestern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>候选先真实执行，再依据公开任务与行为差异组合，证据来自轨迹和产物而非隐藏答案。多产物选择时匿名化，减少按 harness 身份偏好；这种开放改进不提供绝对正确保证，选择、反思和 probe 调用也必须计成本，不能只统计最终执行次数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如通用候选强化验证、领域候选改善检索，实际跑后可组合有用部分；不能因为其中一个自称最好就当作已经正确完成。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.14224">原论文</a> · <a href="../../../../agent-research/2610.14224-harness2/">实现解读</a> · <a href="#qa-cde1fd9a6db3a6fc">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness2" data-paper-title="Harness²: Recursive Agent Harnessing for an Open World" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness²: Recursive Agent Harnessing for an Open World Agent Northwestern University 2026-10-09 Harness 是模型外的提示、工具、记忆、技能、脚本、子代理和中间件。论文在不改模型权重的前提下，把“改进当前任务执行方式”和“积累以后如何改进的经验”连接起来。它不要求任务答案、评分细则或验证器：先观察执行，再提出通用候选与领域候选，执行二者，最后按行为差异组合，而不是把某个评分函数冒充正确性判定。论文 §2 高成本完整实验：成本过高，不复现（审查 DONE）。编辑器诊断脚本中的正数过滤，通用分支更新约束，领域分支删除不符合公开任务的过滤，组合分支合并实际执行过的修改。component_only / L1 CPU 控制器与接口。真实执行 Python 探针，但 editor、selector 是确定性机制测试替身；不是模型支持的 Agent 能力评测，也不是已接入 Evolve。只使用 Python 标准库，无模型下载、API 凭证或 GPU。产物存在时拒绝覆盖，重复执行请换输出路径。实际探针在临时目录运行可信 Python 脚本，单次 subprocess 超时 5 秒；  规划、搜索与反思 Harness 与自我改进 Agent 运行流程与自进化：改的是哪一层 并行独立组合与顺序递归改进为什么不是相同候选依赖？ 并行模式分别提出通用和领域候选，再形成独立组合；顺序模式每步读此前 harness 与任务内历史，后步依赖前步结果。二者同为 4k 次执行、3k 次提案，选择器和反思另计，不能把并行等待减少当调用成本减少。 例如 k=2 时并行有两个独立最终组合，顺序则第二次在第一次结果上继续，候选之间依赖完全不同。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-5b95ea9904b497c3">并行独立组合与顺序递归改进为什么不是相同候选依赖？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness2">Harness²: Recursive Agent Harnessing for an Open World</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northwestern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>并行模式分别提出通用和领域候选，再形成独立组合；顺序模式每步读此前 harness 与任务内历史，后步依赖前步结果。二者同为 4k 次执行、3k 次提案，选择器和反思另计，不能把并行等待减少当调用成本减少。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 k=2 时并行有两个独立最终组合，顺序则第二次在第一次结果上继续，候选之间依赖完全不同。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.14224">原论文</a> · <a href="../../../../agent-research/2610.14224-harness2/">实现解读</a> · <a href="#qa-5b95ea9904b497c3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness2" data-paper-title="Harness²: Recursive Agent Harnessing for an Open World" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness²: Recursive Agent Harnessing for an Open World Agent Northwestern University 2026-10-09 Harness 是模型外的提示、工具、记忆、技能、脚本、子代理和中间件。论文在不改模型权重的前提下，把“改进当前任务执行方式”和“积累以后如何改进的经验”连接起来。它不要求任务答案、评分细则或验证器：先观察执行，再提出通用候选与领域候选，执行二者，最后按行为差异组合，而不是把某个评分函数冒充正确性判定。论文 §2 高成本完整实验：成本过高，不复现（审查 DONE）。编辑器诊断脚本中的正数过滤，通用分支更新约束，领域分支删除不符合公开任务的过滤，组合分支合并实际执行过的修改。component_only / L1 CPU 控制器与接口。真实执行 Python 探针，但 editor、selector 是确定性机制测试替身；不是模型支持的 Agent 能力评测，也不是已接入 Evolve。只使用 Python 标准库，无模型下载、API 凭证或 GPU。产物存在时拒绝覆盖，重复执行请换输出路径。实际探针在临时目录运行可信 Python 脚本，单次 subprocess 超时 5 秒；  规划、搜索与反思 Harness 与自我改进 Agent 运行流程与自进化：改的是哪一层 最终 selector 为什么只看匿名产物，不能看 harness 身份或重新写答案？ 匿名选择减少按提案来源偏好，只能从实际最终产物中选，不能混入参考、提案中间物或生成新答案。k=1 直接采用；本地可信脚本探针核对执行账但非 LLM 开放任务，外层算术检查结果不能回灌 editor 或 reflector。 例如 selector 若知道哪份来自“高级方案”可能偏选身份；若自己再改答案，就不再是对已有执行产物的选择。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-8f178bdac3b099db">最终 selector 为什么只看匿名产物，不能看 harness 身份或重新写答案？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness2">Harness²: Recursive Agent Harnessing for an Open World</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northwestern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>匿名选择减少按提案来源偏好，只能从实际最终产物中选，不能混入参考、提案中间物或生成新答案。k=1 直接采用；本地可信脚本探针核对执行账但非 LLM 开放任务，外层算术检查结果不能回灌 editor 或 reflector。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 selector 若知道哪份来自“高级方案”可能偏选身份；若自己再改答案，就不再是对已有执行产物的选择。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.14224">原论文</a> · <a href="../../../../agent-research/2610.14224-harness2/">实现解读</a> · <a href="#qa-8f178bdac3b099db">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-anything" data-paper-title="RSI-Anything: Unlocking Recursive Self-Improvement with World Models" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Anything: Unlocking Recursive Self-Improvement with World Models Agent PhAI Labs / The Chinese University of Hong Kong 2026-10-09 候选先经世界模型预测，再向外部验证申请反馈；反馈更新持久 policy/workflow，可靠性不足且数据/预算足够时适配 predictor。只有组件检查和配对兼容性检查均通过的版本进入下一轮。事实来源：原文全文。 保持 concept_demo / L1、diagnostic_only=true、capability_comparison=false、evolve_promotion_eligible=false，不进入 Evolve 晋级。当前是 concept_demo / L1 机制诊断接口；未声称完成原论文能力复测，未接入 Evolve 晋级。本地对照口径：基线为初始 policy workflow 与初始 predictor 配对；实验组由当前真实实现执行；稳定相对提升不适用，尚无正式能力对照。  recursive-self-improvement world-model compatibility-retention Agent 运行流程与自进化：改的是哪一层 世界模型预测为什么仍需要外部验证反馈？ 预测可提前筛选候选后果，但可能不准确，外部工具或环境才提供实际证据。RSI-Anything 据反馈更新持久 policy/workflow，只有可靠性不足且适配数据、预算都足够才更新 predictor；预测高分不是已验证任务成功。 例如预测某程序布局合法仍要跑可信几何检查器，若真实结果冲突，应记录预测失准而不是用预测代替验证。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-rsi-anything-7f27ef73" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-530166fda0dc63e5">世界模型预测为什么仍需要外部验证反馈？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-anything">RSI-Anything: Unlocking Recursive Self-Improvement with World Models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · PhAI Labs / The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>预测可提前筛选候选后果，但可能不准确，外部工具或环境才提供实际证据。RSI-Anything 据反馈更新持久 policy/workflow，只有可靠性不足且适配数据、预算都足够才更新 predictor；预测高分不是已验证任务成功。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如预测某程序布局合法仍要跑可信几何检查器，若真实结果冲突，应记录预测失准而不是用预测代替验证。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.13912">原论文</a> · <a href="../../../../reproductions/2610.13912-rsi-anything/">实现解读</a> · <a href="#qa-530166fda0dc63e5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-anything" data-paper-title="RSI-Anything: Unlocking Recursive Self-Improvement with World Models" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Anything: Unlocking Recursive Self-Improvement with World Models Agent PhAI Labs / The Chinese University of Hong Kong 2026-10-09 候选先经世界模型预测，再向外部验证申请反馈；反馈更新持久 policy/workflow，可靠性不足且数据/预算足够时适配 predictor。只有组件检查和配对兼容性检查均通过的版本进入下一轮。事实来源：原文全文。 保持 concept_demo / L1、diagnostic_only=true、capability_comparison=false、evolve_promotion_eligible=false，不进入 Evolve 晋级。当前是 concept_demo / L1 机制诊断接口；未声称完成原论文能力复测，未接入 Evolve 晋级。本地对照口径：基线为初始 policy workflow 与初始 predictor 配对；实验组由当前真实实现执行；稳定相对提升不适用，尚无正式能力对照。  recursive-self-improvement world-model compatibility-retention Agent 运行流程与自进化：改的是哪一层 组件分别通过检查后，为什么还需要 policy 与 predictor 的配对兼容性检查？ 策略可能依赖旧预测器的状态或假设，新预测器单独准确也可能与它不兼容。配对检查验证一起运行的行为，失败就整体回退到已知配对；预测器适配还需可靠性不足、数据和预算充足，不能把每轮自动重训或单模块通过当成系统已进步。 例如预测器更新了动作编码顺序，策略仍按旧顺序读取，二者单测可过却联调失败，应回退整个组合而非只记各自通过。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-7477ecc5f73f2292">组件分别通过检查后，为什么还需要 policy 与 predictor 的配对兼容性检查？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-anything">RSI-Anything: Unlocking Recursive Self-Improvement with World Models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · PhAI Labs / The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>策略可能依赖旧预测器的状态或假设，新预测器单独准确也可能与它不兼容。配对检查验证一起运行的行为，失败就整体回退到已知配对；预测器适配还需可靠性不足、数据和预算充足，不能把每轮自动重训或单模块通过当成系统已进步。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如预测器更新了动作编码顺序，策略仍按旧顺序读取，二者单测可过却联调失败，应回退整个组合而非只记各自通过。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.13912">原论文</a> · <a href="../../../../reproductions/2610.13912-rsi-anything/">实现解读</a> · <a href="#qa-7477ecc5f73f2292">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-anything" data-paper-title="RSI-Anything: Unlocking Recursive Self-Improvement with World Models" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Anything: Unlocking Recursive Self-Improvement with World Models Agent PhAI Labs / The Chinese University of Hong Kong 2026-10-09 候选先经世界模型预测，再向外部验证申请反馈；反馈更新持久 policy/workflow，可靠性不足且数据/预算足够时适配 predictor。只有组件检查和配对兼容性检查均通过的版本进入下一轮。事实来源：原文全文。 保持 concept_demo / L1、diagnostic_only=true、capability_comparison=false、evolve_promotion_eligible=false，不进入 Evolve 晋级。当前是 concept_demo / L1 机制诊断接口；未声称完成原论文能力复测，未接入 Evolve 晋级。本地对照口径：基线为初始 policy workflow 与初始 predictor 配对；实验组由当前真实实现执行；稳定相对提升不适用，尚无正式能力对照。  recursive-self-improvement world-model compatibility-retention Agent 运行流程与自进化：改的是哪一层 只更新 policy 与同时适配世界模型有什么取舍？ 固定 predictor 提供稳定评价却可能长期误导，适配可纠正分布偏移但增加成本并改变 policy 所依赖的接口。框架用可靠性、数据和预算门控，并做组件与配对检查，不能把任何一次 predictor loss 下降都当整体策略改进。 例如预测器学会新反馈格式后旧 workflow 可能读错字段，需要配对兼容验证，而不只单测两个组件各自能运行。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-38c1c449ff5f70c3">只更新 policy 与同时适配世界模型有什么取舍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-anything">RSI-Anything: Unlocking Recursive Self-Improvement with World Models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · PhAI Labs / The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>固定 predictor 提供稳定评价却可能长期误导，适配可纠正分布偏移但增加成本并改变 policy 所依赖的接口。框架用可靠性、数据和预算门控，并做组件与配对检查，不能把任何一次 predictor loss 下降都当整体策略改进。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如预测器学会新反馈格式后旧 workflow 可能读错字段，需要配对兼容验证，而不只单测两个组件各自能运行。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.13912">原论文</a> · <a href="../../../../reproductions/2610.13912-rsi-anything/">实现解读</a> · <a href="#qa-38c1c449ff5f70c3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rsi-anything" data-paper-title="RSI-Anything: Unlocking Recursive Self-Improvement with World Models" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="RSI-Anything: Unlocking Recursive Self-Improvement with World Models Agent PhAI Labs / The Chinese University of Hong Kong 2026-10-09 候选先经世界模型预测，再向外部验证申请反馈；反馈更新持久 policy/workflow，可靠性不足且数据/预算足够时适配 predictor。只有组件检查和配对兼容性检查均通过的版本进入下一轮。事实来源：原文全文。 保持 concept_demo / L1、diagnostic_only=true、capability_comparison=false、evolve_promotion_eligible=false，不进入 Evolve 晋级。当前是 concept_demo / L1 机制诊断接口；未声称完成原论文能力复测，未接入 Evolve 晋级。本地对照口径：基线为初始 policy workflow 与初始 predictor 配对；实验组由当前真实实现执行；稳定相对提升不适用，尚无正式能力对照。  recursive-self-improvement world-model compatibility-retention Agent 运行流程与自进化：改的是哪一层 predictor 什么时候才允许适配，为什么不能每收到一次失败就更新？ 适配要求世界模型可靠性不足、有足够适配数据，并且更新预算能承担估计成本，三个条件共同成立才触发。失败未必来自预测器，样本不足时更新也可能追逐噪声。候选经外部验证后仍需版本归因和配对检查，本地短执行不证明长期自改进收益。 教学例：一次错误预测只满足不可靠线索，若适配数据不够或预算已耗尽，就不应强行训练，再把噪声更新当作学习。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-a9314caa9163bb27">predictor 什么时候才允许适配，为什么不能每收到一次失败就更新？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arsi-anything">RSI-Anything: Unlocking Recursive Self-Improvement with World Models</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · PhAI Labs / The Chinese University of Hong Kong</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>适配要求世界模型可靠性不足、有足够适配数据，并且更新预算能承担估计成本，三个条件共同成立才触发。失败未必来自预测器，样本不足时更新也可能追逐噪声。候选经外部验证后仍需版本归因和配对检查，本地短执行不证明长期自改进收益。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一次错误预测只满足不可靠线索，若适配数据不够或预算已耗尽，就不应强行训练，再把噪声更新当作学习。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、结果、验证与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.13912">原论文</a> · <a href="../../../../reproductions/2610.13912-rsi-anything/">实现解读</a> · <a href="#qa-a9314caa9163bb27">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evoalloc" data-paper-title="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution Agent King Abdullah University of Science and Technology 2026-10-08 模型选择 Full、Partial 或 Discard，得到 Partial 证据后再选择继续/停止。已观察案例更新固定语句经验并反思策略；影子策略共享同一证据，以漏掉新最佳的次数优先、再比较评测成本。拒绝候选以概率做反事实评测，避免选择性反馈。原文达到基线时 Full 数减少 59–82%，同预算成绩提高 8.7–12.0%，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。复用真实 Linux bubblewrap/prlimit Circle26 程序环境，可信几何检查器评分而非模型自报，沙箱失败即拒绝运行。Circle26 无 Partial，因此此运行只允许 Full/Discard。经验 ADD/UPDATE/DELETE 不允许 UPDATE 重写语句，未观察案例不可当证据，最多四条活跃/暂定和四条陈旧经验。  程序进化 评测预算 策略自进化 Agent 运行流程与自进化：改的是哪一层 Partial 后继续或停止为什么比一次性 Full/Discard 更灵活？ 部分评测可提供较便宜的初始证据，再决定是否支付完整成本，避免对明显差候选全测，也避免一开始就丢弃潜在赢家。它要求任务确有可信 Partial 信号，不能给不支持该模式的环境硬造部分分数。 例如程序先通过快速约束检查后再跑长性能评测可有意义，但 Circle26 当前接口没有 Partial，本地只能 Full 或 Discard。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-evoalloc-9a5390ec" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-6fe37e2f64ef258e">Partial 后继续或停止为什么比一次性 Full/Discard 更灵活？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevoalloc">EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · King Abdullah University of Science and Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>部分评测可提供较便宜的初始证据，再决定是否支付完整成本，避免对明显差候选全测，也避免一开始就丢弃潜在赢家。它要求任务确有可信 Partial 信号，不能给不支持该模式的环境硬造部分分数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如程序先通过快速约束检查后再跑长性能评测可有意义，但 Circle26 当前接口没有 Partial，本地只能 Full 或 Discard。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12086">原论文</a> · <a href="../../../../agent-research/2610.12086-evoalloc/">实现解读</a> · <a href="#qa-6fe37e2f64ef258e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evoalloc" data-paper-title="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution Agent King Abdullah University of Science and Technology 2026-10-08 模型选择 Full、Partial 或 Discard，得到 Partial 证据后再选择继续/停止。已观察案例更新固定语句经验并反思策略；影子策略共享同一证据，以漏掉新最佳的次数优先、再比较评测成本。拒绝候选以概率做反事实评测，避免选择性反馈。原文达到基线时 Full 数减少 59–82%，同预算成绩提高 8.7–12.0%，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。复用真实 Linux bubblewrap/prlimit Circle26 程序环境，可信几何检查器评分而非模型自报，沙箱失败即拒绝运行。Circle26 无 Partial，因此此运行只允许 Full/Discard。经验 ADD/UPDATE/DELETE 不允许 UPDATE 重写语句，未观察案例不可当证据，最多四条活跃/暂定和四条陈旧经验。  程序进化 评测预算 策略自进化 Agent 运行流程与自进化：改的是哪一层 为什么被 Discard 的候选还要以概率做反事实评测？ 若只评估被选中的程序，分配策略看不到错过优良候选的情况，容易把自身偏好越学越确定。随机反事实检查揭示漏掉新最佳的风险，影子策略还需共享同一证据；这些 Full 调用同样消耗预算，不能为显示节省而排除探索与 warmup。 例如筛选器把一个陌生写法丢弃，偶尔完整评测却发现它更好；这类证据才能纠正“陌生即低质”的选择性反馈。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-ea25419573e292b0">为什么被 Discard 的候选还要以概率做反事实评测？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevoalloc">EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · King Abdullah University of Science and Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>若只评估被选中的程序，分配策略看不到错过优良候选的情况，容易把自身偏好越学越确定。随机反事实检查揭示漏掉新最佳的风险，影子策略还需共享同一证据；这些 Full 调用同样消耗预算，不能为显示节省而排除探索与 warmup。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如筛选器把一个陌生写法丢弃，偶尔完整评测却发现它更好；这类证据才能纠正“陌生即低质”的选择性反馈。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12086">原论文</a> · <a href="../../../../agent-research/2610.12086-evoalloc/">实现解读</a> · <a href="#qa-ea25419573e292b0">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evoalloc" data-paper-title="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution Agent King Abdullah University of Science and Technology 2026-10-08 模型选择 Full、Partial 或 Discard，得到 Partial 证据后再选择继续/停止。已观察案例更新固定语句经验并反思策略；影子策略共享同一证据，以漏掉新最佳的次数优先、再比较评测成本。拒绝候选以概率做反事实评测，避免选择性反馈。原文达到基线时 Full 数减少 59–82%，同预算成绩提高 8.7–12.0%，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。复用真实 Linux bubblewrap/prlimit Circle26 程序环境，可信几何检查器评分而非模型自报，沙箱失败即拒绝运行。Circle26 无 Partial，因此此运行只允许 Full/Discard。经验 ADD/UPDATE/DELETE 不允许 UPDATE 重写语句，未观察案例不可当证据，最多四条活跃/暂定和四条陈旧经验。  程序进化 评测预算 策略自进化 Agent 运行流程与自进化：改的是哪一层 优先比较 missed newbest 而后比较成本，与单纯最少 Full 有何不同？ 只省评测可能丢掉真正最优候选，字典序先保护搜索质量，再在漏掉新最佳相同的情况下节省 Full 和 Partial。随机反事实评估被丢候选缓解选择性反馈，影子策略共享证据，不能只挑实际接受项评价 allocator。 例如甲少测十次却错过新冠军，乙多测两次保住冠军，按该目标不应仅因甲更便宜就晋级。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-89728affaf2b375a">优先比较 missed newbest 而后比较成本，与单纯最少 Full 有何不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevoalloc">EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · King Abdullah University of Science and Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>只省评测可能丢掉真正最优候选，字典序先保护搜索质量，再在漏掉新最佳相同的情况下节省 Full 和 Partial。随机反事实评估被丢候选缓解选择性反馈，影子策略共享证据，不能只挑实际接受项评价 allocator。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如甲少测十次却错过新冠军，乙多测两次保住冠军，按该目标不应仅因甲更便宜就晋级。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12086">原论文</a> · <a href="../../../../agent-research/2610.12086-evoalloc/">实现解读</a> · <a href="#qa-89728affaf2b375a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:evoalloc" data-paper-title="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution Agent King Abdullah University of Science and Technology 2026-10-08 模型选择 Full、Partial 或 Discard，得到 Partial 证据后再选择继续/停止。已观察案例更新固定语句经验并反思策略；影子策略共享同一证据，以漏掉新最佳的次数优先、再比较评测成本。拒绝候选以概率做反事实评测，避免选择性反馈。原文达到基线时 Full 数减少 59–82%，同预算成绩提高 8.7–12.0%，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。复用真实 Linux bubblewrap/prlimit Circle26 程序环境，可信几何检查器评分而非模型自报，沙箱失败即拒绝运行。Circle26 无 Partial，因此此运行只允许 Full/Discard。经验 ADD/UPDATE/DELETE 不允许 UPDATE 重写语句，未观察案例不可当证据，最多四条活跃/暂定和四条陈旧经验。  程序进化 评测预算 策略自进化 Agent 运行流程与自进化：改的是哪一层 warmup、影子并集和反事实 Full 为何都计预算，短 GPU 运行何处未触发？ 这些评测实际发生且消耗资源，不能当管理开销免费；影子晋级还需观察两次分歧。本地四次真实 Full 最佳未超过初始程序，warmup 不足、无晋级，Partial 与双分歧仅由合同测试覆盖，不能把它们写成真实运行已全部触发。 例如影子要求额外测一个被主策略丢弃的程序，这次 Full 必须进成本，即使最终没有改变主冠军。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-ad4d7c9071244a6f">warmup、影子并集和反事实 Full 为何都计预算，短 GPU 运行何处未触发？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aevoalloc">EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · King Abdullah University of Science and Technology</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>这些评测实际发生且消耗资源，不能当管理开销免费；影子晋级还需观察两次分歧。本地四次真实 Full 最佳未超过初始程序，warmup 不足、无晋级，Partial 与双分歧仅由合同测试覆盖，不能把它们写成真实运行已全部触发。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如影子要求额外测一个被主策略丢弃的程序，这次 Full 必须进成本，即使最终没有改变主冠军。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、验证与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12086">原论文</a> · <a href="../../../../agent-research/2610.12086-evoalloc/">实现解读</a> · <a href="#qa-ad4d7c9071244a6f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mass" data-paper-title="Recursive Self-Improvement through Multi-Agent Self-Supervision" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Recursive Self-Improvement through Multi-Agent Self-Supervision Agent UC Berkeley 2026-10-08 同一模型执行、提出工作流并成对评价。固定权重下搜索后，独立采集轨迹，以 Bradley–Terry 排名选择前 K−1 条训练、第 K 条验证；仅移除编排者初始工作流提示，保留工作者分工。助手 token 的 SFT 更新权重后再重复。原文 Qwen3.6-27B 两轮在研究任务中提高单位输出 token 表现约 1.2–1.6 倍，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。真实共享 checkpoint 完成两轮搜索、裁判、轨迹采集与 LoRA SFT。本地为固定两工作者和一编排者的有界文本工作流族，可改变角色指令和传递内容；未接入任意工作流图、qwen-code 文件/终端工具，因此不是完整科研 coding-agent 复现。  递归自改进 工作流搜索 多智能体自监督 Agent 运行流程与自进化：改的是哪一层 固定权重搜索与之后 SFT 为什么要分开采集轨迹？ 先搜索工作流避免在探索中混入参数变化，再独立生成轨迹排名，选较优样本训练、留一条验证，之后才更新共享模型。执行、提案和评价由同模型承担，不代表自评分无偏；自生成验证 loss 不等于独立任务正确率。 例如某工作流在搜索时表现好，还要另采实际执行轨迹用于训练，不能把搜索中同一条偶然高分直接当独立验证。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-mass-a7f2d6e4" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-a53cbfd37dcfcacc">固定权重搜索与之后 SFT 为什么要分开采集轨迹？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amass">Recursive Self-Improvement through Multi-Agent Self-Supervision</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · UC Berkeley</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>先搜索工作流避免在探索中混入参数变化，再独立生成轨迹排名，选较优样本训练、留一条验证，之后才更新共享模型。执行、提案和评价由同模型承担，不代表自评分无偏；自生成验证 loss 不等于独立任务正确率。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如某工作流在搜索时表现好，还要另采实际执行轨迹用于训练，不能把搜索中同一条偶然高分直接当独立验证。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12176">原论文</a> · <a href="../../../../agent-research/2610.12176-mass/">实现解读</a> · <a href="#qa-a53cbfd37dcfcacc">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mass" data-paper-title="Recursive Self-Improvement through Multi-Agent Self-Supervision" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Recursive Self-Improvement through Multi-Agent Self-Supervision Agent UC Berkeley 2026-10-08 同一模型执行、提出工作流并成对评价。固定权重下搜索后，独立采集轨迹，以 Bradley–Terry 排名选择前 K−1 条训练、第 K 条验证；仅移除编排者初始工作流提示，保留工作者分工。助手 token 的 SFT 更新权重后再重复。原文 Qwen3.6-27B 两轮在研究任务中提高单位输出 token 表现约 1.2–1.6 倍，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。真实共享 checkpoint 完成两轮搜索、裁判、轨迹采集与 LoRA SFT。本地为固定两工作者和一编排者的有界文本工作流族，可改变角色指令和传递内容；未接入任意工作流图、qwen-code 文件/终端工具，因此不是完整科研 coding-agent 复现。  递归自改进 工作流搜索 多智能体自监督 Agent 运行流程与自进化：改的是哪一层 为什么训练前要移除编排者初始工作流提示，却保留工作者分工？ 初始提示承载搜索得到的工作流，直接保留可能让训练只学依赖这段外部说明，而非吸收有用协作行为。保留角色分工仍维持实际执行结构，再对助手 token 做监督；Bradley–Terry 排名用于筛轨迹，也不能把自评排序直接当独立任务能力证明。 例如搜索提示详细规定先检索再核对，训练移除该起始说明，让模型从成功执行学习流程，但保留实际检索者和核对者的对话。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-f2ba8ed1f9334346">为什么训练前要移除编排者初始工作流提示，却保留工作者分工？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amass">Recursive Self-Improvement through Multi-Agent Self-Supervision</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · UC Berkeley</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>初始提示承载搜索得到的工作流，直接保留可能让训练只学依赖这段外部说明，而非吸收有用协作行为。保留角色分工仍维持实际执行结构，再对助手 token 做监督；Bradley–Terry 排名用于筛轨迹，也不能把自评排序直接当独立任务能力证明。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如搜索提示详细规定先检索再核对，训练移除该起始说明，让模型从成功执行学习流程，但保留实际检索者和核对者的对话。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12176">原论文</a> · <a href="../../../../agent-research/2610.12176-mass/">实现解读</a> · <a href="#qa-f2ba8ed1f9334346">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mass" data-paper-title="Recursive Self-Improvement through Multi-Agent Self-Supervision" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Recursive Self-Improvement through Multi-Agent Self-Supervision Agent UC Berkeley 2026-10-08 同一模型执行、提出工作流并成对评价。固定权重下搜索后，独立采集轨迹，以 Bradley–Terry 排名选择前 K−1 条训练、第 K 条验证；仅移除编排者初始工作流提示，保留工作者分工。助手 token 的 SFT 更新权重后再重复。原文 Qwen3.6-27B 两轮在研究任务中提高单位输出 token 表现约 1.2–1.6 倍，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。真实共享 checkpoint 完成两轮搜索、裁判、轨迹采集与 LoRA SFT。本地为固定两工作者和一编排者的有界文本工作流族，可改变角色指令和传递内容；未接入任意工作流图、qwen-code 文件/终端工具，因此不是完整科研 coding-agent 复现。  递归自改进 工作流搜索 多智能体自监督 Agent 运行流程与自进化：改的是哪一层 BT 排名中留出第 K 条轨迹验证，与把全部高分轨迹都用于 SFT，有何区别？ MASS 在固定权重搜索后独立采集轨迹，用成对比较形成 BT 排名，前 K−1 条训练，第 K 条用于验证。留出使训练与检查不完全使用同一批目标，但验证信号仍来自既定评价过程，不等于独立真实任务成功。不能将搜索时见过的全部好轨迹同时当训练和泛化证据。 教学例：排名前三条中取前两条训练、第三条验证；若第三条也参与梯度更新，验证损失就失去了原本的留出意义。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c73c85ee811935d7">BT 排名中留出第 K 条轨迹验证，与把全部高分轨迹都用于 SFT，有何区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amass">Recursive Self-Improvement through Multi-Agent Self-Supervision</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · UC Berkeley</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>MASS 在固定权重搜索后独立采集轨迹，用成对比较形成 BT 排名，前 K−1 条训练，第 K 条用于验证。留出使训练与检查不完全使用同一批目标，但验证信号仍来自既定评价过程，不等于独立真实任务成功。不能将搜索时见过的全部好轨迹同时当训练和泛化证据。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：排名前三条中取前两条训练、第三条验证；若第三条也参与梯度更新，验证损失就失去了原本的留出意义。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12176">原论文</a> · <a href="../../../../agent-research/2610.12176-mass/">实现解读</a> · <a href="#qa-c73c85ee811935d7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mass" data-paper-title="Recursive Self-Improvement through Multi-Agent Self-Supervision" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Recursive Self-Improvement through Multi-Agent Self-Supervision Agent UC Berkeley 2026-10-08 同一模型执行、提出工作流并成对评价。固定权重下搜索后，独立采集轨迹，以 Bradley–Terry 排名选择前 K−1 条训练、第 K 条验证；仅移除编排者初始工作流提示，保留工作者分工。助手 token 的 SFT 更新权重后再重复。原文 Qwen3.6-27B 两轮在研究任务中提高单位输出 token 表现约 1.2–1.6 倍，未报告线上 A/B。 本地指标：L1 GPU 诊断。独立核心机制 API 与真实 checkpoint 接口。短运行是 L1 诊断，非论文 benchmark 复测；尚未接入统一 Evolve 晋级。真实共享 checkpoint 完成两轮搜索、裁判、轨迹采集与 LoRA SFT。本地为固定两工作者和一编排者的有界文本工作流族，可改变角色指令和传递内容；未接入任意工作流图、qwen-code 文件/终端工具，因此不是完整科研 coding-agent 复现。  递归自改进 工作流搜索 多智能体自监督 Agent 运行流程与自进化：改的是哪一层 本地两轮真实 LoRA 与验证损失下降可以证明什么？ 它证明共享 checkpoint 的执行、提案、排名和更新链实际运行，受限两 worker 文本工作流出现真实参数训练。数据是自生成轨迹且单 seed、短步数，没有任意工作流图或科研文件工具，不能据 loss 降低宣称独立科研能力提升。 例如第二轮更容易模仿自己生成的验证文本会让 loss 降低，却未测试未知研究任务最终结论是否正确。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-3b165fac154d365c">本地两轮真实 LoRA 与验证损失下降可以证明什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amass">Recursive Self-Improvement through Multi-Agent Self-Supervision</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · UC Berkeley</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它证明共享 checkpoint 的执行、提案、排名和更新链实际运行，受限两 worker 文本工作流出现真实参数训练。数据是自生成轨迹且单 seed、短步数，没有任意工作流图或科研文件工具，不能据 loss 降低宣称独立科研能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如第二轮更容易模仿自己生成的验证文本会让 loss 降低，却未测试未知研究任务最终结论是否正确。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、验证与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.12176">原论文</a> · <a href="../../../../agent-research/2610.12176-mass/">实现解读</a> · <a href="#qa-3b165fac154d365c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:memento3" data-paper-title="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks Agent University College London 2026-10-08 冻结 LLM 将黑盒交互证据写成可修改规则册，再编译为世界模型。新代码必须同时通过语义忠实性判断和全部历史逐格回放；规划失配会触发修复。多个模型共享历史，按不同完整计划的等价类均匀抽样，而非按重复模型投票。论文第 2 节 当前实现为 L1 核心机制实验，不是原论文完整基准。已在 NVIDIA A100-SXM4-80GB 上实际运行冻结 Qwen2.5-7B；生成模型在第一次真实动作后被证伪，修复未成功，最终没有可用世界模型，任务也未完成。这是一条保留失败的机制执行记录，不是能力提升结果。  世界模型 反思与记忆 Agent 运行流程与自进化：改的是哪一层 Memento 3 为什么要从黑盒交互中学习可供规划的环境规则？ 新环境不一定公开转移规律，Agent 只看到动作及其后果，直接凭语言猜计划容易反复犯错。Memento 3 将观察整理成规则册并编译成可执行模型，用历史和新行动检验，以便先在模型中规划。学到的是可修订假设，历史一致不保证未见状态也正确。 教学例：按下按钮后物体方向改变，Agent 先提出旋转规则，再用其他已见转移检查；新观察不符时应修规则，而非忽略反例。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-memento3-dd7ada6c" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-ad1d7f6482680c52">Memento 3 为什么要从黑盒交互中学习可供规划的环境规则？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amemento3">Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University College London</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>新环境不一定公开转移规律，Agent 只看到动作及其后果，直接凭语言猜计划容易反复犯错。Memento 3 将观察整理成规则册并编译成可执行模型，用历史和新行动检验，以便先在模型中规划。学到的是可修订假设，历史一致不保证未见状态也正确。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：按下按钮后物体方向改变，Agent 先提出旋转规则，再用其他已见转移检查；新观察不符时应修规则，而非忽略反例。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.11794">原论文</a> · <a href="../../../../agent-research/2610.11794-memento3/">实现解读</a> · <a href="#qa-ad1d7f6482680c52">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:memento3" data-paper-title="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks Agent University College London 2026-10-08 冻结 LLM 将黑盒交互证据写成可修改规则册，再编译为世界模型。新代码必须同时通过语义忠实性判断和全部历史逐格回放；规划失配会触发修复。多个模型共享历史，按不同完整计划的等价类均匀抽样，而非按重复模型投票。论文第 2 节 当前实现为 L1 核心机制实验，不是原论文完整基准。已在 NVIDIA A100-SXM4-80GB 上实际运行冻结 Qwen2.5-7B；生成模型在第一次真实动作后被证伪，修复未成功，最终没有可用世界模型，任务也未完成。这是一条保留失败的机制执行记录，不是能力提升结果。  世界模型 反思与记忆 Agent 运行流程与自进化：改的是哪一层 历史回放为什么不能每一步都用下一张真实观察重置模拟状态？ 逐步重置会掩盖世界模型误差的累积，使错误模型看似每步都符合历史。连续回放从初始观察仅初始化一次，后续状态全由模型转移产生，才检验规则册能否真正解释轨迹；语义忠实性也需另查，单纯拟合有限历史不等于通用正确。 例如模型第一步把门位置算错，若第二步直接塞回真实截图，错误就被擦掉；连续回放则会让偏差在后续观察中暴露。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-81dc7395c90b6e8d">历史回放为什么不能每一步都用下一张真实观察重置模拟状态？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amemento3">Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University College London</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>逐步重置会掩盖世界模型误差的累积，使错误模型看似每步都符合历史。连续回放从初始观察仅初始化一次，后续状态全由模型转移产生，才检验规则册能否真正解释轨迹；语义忠实性也需另查，单纯拟合有限历史不等于通用正确。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如模型第一步把门位置算错，若第二步直接塞回真实截图，错误就被擦掉；连续回放则会让偏差在后续观察中暴露。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.11794">原论文</a> · <a href="../../../../agent-research/2610.11794-memento3/">实现解读</a> · <a href="#qa-81dc7395c90b6e8d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:memento3" data-paper-title="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks Agent University College London 2026-10-08 冻结 LLM 将黑盒交互证据写成可修改规则册，再编译为世界模型。新代码必须同时通过语义忠实性判断和全部历史逐格回放；规划失配会触发修复。多个模型共享历史，按不同完整计划的等价类均匀抽样，而非按重复模型投票。论文第 2 节 当前实现为 L1 核心机制实验，不是原论文完整基准。已在 NVIDIA A100-SXM4-80GB 上实际运行冻结 Qwen2.5-7B；生成模型在第一次真实动作后被证伪，修复未成功，最终没有可用世界模型，任务也未完成。这是一条保留失败的机制执行记录，不是能力提升结果。  世界模型 反思与记忆 Agent 运行流程与自进化：改的是哪一层 按完整计划等价类均匀抽样，与按模型成员投票有什么不同？ 多个模型可能提出完全相同动作序列，按成员抽样会让重复计划获得额外概率；按非空完整序列分组后均匀抽类，强调行为多样性而非模型数量。选定计划保持到完成、失配或重规划，也不是每步重新随机切换路线。 例如三模型都提左左、一个提右上，按成员是三比一，按两种计划类则各一半，重复成员不会放大同一路线。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c135d3f3afc9d094">按完整计划等价类均匀抽样，与按模型成员投票有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amemento3">Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University College London</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>多个模型可能提出完全相同动作序列，按成员抽样会让重复计划获得额外概率；按非空完整序列分组后均匀抽类，强调行为多样性而非模型数量。选定计划保持到完成、失配或重规划，也不是每步重新随机切换路线。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如三模型都提左左、一个提右上，按成员是三比一，按两种计划类则各一半，重复成员不会放大同一路线。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.11794">原论文</a> · <a href="../../../../agent-research/2610.11794-memento3/">实现解读</a> · <a href="#qa-c135d3f3afc9d094">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:memento3" data-paper-title="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks Agent University College London 2026-10-08 冻结 LLM 将黑盒交互证据写成可修改规则册，再编译为世界模型。新代码必须同时通过语义忠实性判断和全部历史逐格回放；规划失配会触发修复。多个模型共享历史，按不同完整计划的等价类均匀抽样，而非按重复模型投票。论文第 2 节 当前实现为 L1 核心机制实验，不是原论文完整基准。已在 NVIDIA A100-SXM4-80GB 上实际运行冻结 Qwen2.5-7B；生成模型在第一次真实动作后被证伪，修复未成功，最终没有可用世界模型，任务也未完成。这是一条保留失败的机制执行记录，不是能力提升结果。  世界模型 反思与记忆 Agent 运行流程与自进化：改的是哪一层 新世界模型代码为什么要同时过语义忠实性检查和历史执行检查？ 代码可能能拟合部分观察，却没有表达当前规则册，也可能忠实实现了一份本就错误的规则。语义检查约束编译结果与规则一致，历史回放检查它能否重现已见转移，两者分别约束表达和行为。新真实动作失配仍会触发修复，GPU 执行记录不等于规则已经普遍正确。 教学例：规则册写顺时针旋转，代码却硬编码一张结果图；即使碰巧通过一个样例，也不能认为忠实实现了这条规则。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-66d5b7038bccdd48">新世界模型代码为什么要同时过语义忠实性检查和历史执行检查？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amemento3">Memento 3: Model-Based Recursive Self-Improvement through Reflective Rulebooks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University College London</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>代码可能能拟合部分观察，却没有表达当前规则册，也可能忠实实现了一份本就错误的规则。语义检查约束编译结果与规则一致，历史回放检查它能否重现已见转移，两者分别约束表达和行为。新真实动作失配仍会触发修复，GPU 执行记录不等于规则已经普遍正确。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：规则册写顺时针旋转，代码却硬编码一张结果图；即使碰巧通过一个样例，也不能认为忠实实现了这条规则。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、结果与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.11794">原论文</a> · <a href="../../../../agent-research/2610.11794-memento3/">实现解读</a> · <a href="#qa-66d5b7038bccdd48">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:frugalevo" data-paper-title="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution Agent National University of Singapore 2026-10-02 FrugalEvo 把程序优化拆成高成本模型提出策略、低成本模型执行和改进代码，按预算内整条最佳成绩曲线评价搜索效率。先试跑多种策略再排序，失败时保留父程序追加反馈，取得改进后重新锚定，并用岛屿档案保存不同程序。 本地独立实现与公开任务小预算验证。不是原论文 API 模型、美元成本或完整 20 任务结果的复现；尚未接入统一 Evolve 控制器。共享前缀字节顺序已实现；当前 Transformers 后端没有跨请求 KV 前缀缓存，cached_input_tokens=0，不声称复现论文缓存加速。需要 Linux、可用的 bubblewrap/prlimit、CUDA 和预先下载的公开 checkpoint。生成程序在无网络、无工作区/凭据/模型缓存挂载的沙箱中运行；沙箱不能启动时拒绝执行，没有裸 exec 回退。  程序进化 成本约束 强弱模型协作 Agent 运行流程与自进化：改的是哪一层 FrugalEvo 为什么希望强模型的研究想法能由便宜模型反复落实？ 持续用强模型生成并执行所有搜索步骤成本高，而弱模型可能缺少有效策略。FrugalEvo 将较强的策略提案与较便宜的反复实现连接起来，在有限预算下寻找有效程序。需要评估整段搜索的实际成本和质量变化，不能只看最后最好分数或某次便宜调用。 教学例：强模型提出一种改进方向，弱模型围绕它尝试多次代码变体；若反复失败仍消耗大量预算，分工就未必划算。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-frugalevo-468f3ba3" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-68885a6d3cab967b">FrugalEvo 为什么希望强模型的研究想法能由便宜模型反复落实？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afrugalevo">FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>持续用强模型生成并执行所有搜索步骤成本高，而弱模型可能缺少有效策略。FrugalEvo 将较强的策略提案与较便宜的反复实现连接起来，在有限预算下寻找有效程序。需要评估整段搜索的实际成本和质量变化，不能只看最后最好分数或某次便宜调用。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：强模型提出一种改进方向，弱模型围绕它尝试多次代码变体；若反复失败仍消耗大量预算，分工就未必划算。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.03675">原论文</a> · <a href="../../../../agent-research/2610.03675-frugalevo/">实现解读</a> · <a href="#qa-68885a6d3cab967b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:frugalevo" data-paper-title="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution Agent National University of Singapore 2026-10-02 FrugalEvo 把程序优化拆成高成本模型提出策略、低成本模型执行和改进代码，按预算内整条最佳成绩曲线评价搜索效率。先试跑多种策略再排序，失败时保留父程序追加反馈，取得改进后重新锚定，并用岛屿档案保存不同程序。 本地独立实现与公开任务小预算验证。不是原论文 API 模型、美元成本或完整 20 任务结果的复现；尚未接入统一 Evolve 控制器。共享前缀字节顺序已实现；当前 Transformers 后端没有跨请求 KV 前缀缓存，cached_input_tokens=0，不声称复现论文缓存加速。需要 Linux、可用的 bubblewrap/prlimit、CUDA 和预先下载的公开 checkpoint。生成程序在无网络、无工作区/凭据/模型缓存挂载的沙箱中运行；沙箱不能启动时拒绝执行，没有裸 exec 回退。  程序进化 成本约束 强弱模型协作 Agent 运行流程与自进化：改的是哪一层 为什么高成本模型提出策略后，还要由低成本模型反复执行，并评价整条最佳曲线？ 策略构思与局部代码迭代所需能力和费用不同，分层让昂贵调用集中在方向选择。失败时保留父程序追加反馈，改进后再锚定，岛屿档案保护多样性；整条预算内最佳曲线反映多快找到有用方案，而非只在最后挑一次幸运高分。 例如强模型提出向量化方向，小模型负责多个等价实现试验；同预算下更早得到可用加速，比最后一次偶然最好更稳定有意义。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-08a5a44572618256">为什么高成本模型提出策略后，还要由低成本模型反复执行，并评价整条最佳曲线？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afrugalevo">FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>策略构思与局部代码迭代所需能力和费用不同，分层让昂贵调用集中在方向选择。失败时保留父程序追加反馈，改进后再锚定，岛屿档案保护多样性；整条预算内最佳曲线反映多快找到有用方案，而非只在最后挑一次幸运高分。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如强模型提出向量化方向，小模型负责多个等价实现试验；同预算下更早得到可用加速，比最后一次偶然最好更稳定有意义。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.03675">原论文</a> · <a href="../../../../agent-research/2610.03675-frugalevo/">实现解读</a> · <a href="#qa-08a5a44572618256">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:frugalevo" data-paper-title="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution Agent National University of Singapore 2026-10-02 FrugalEvo 把程序优化拆成高成本模型提出策略、低成本模型执行和改进代码，按预算内整条最佳成绩曲线评价搜索效率。先试跑多种策略再排序，失败时保留父程序追加反馈，取得改进后重新锚定，并用岛屿档案保存不同程序。 本地独立实现与公开任务小预算验证。不是原论文 API 模型、美元成本或完整 20 任务结果的复现；尚未接入统一 Evolve 控制器。共享前缀字节顺序已实现；当前 Transformers 后端没有跨请求 KV 前缀缓存，cached_input_tokens=0，不声称复现论文缓存加速。需要 Linux、可用的 bubblewrap/prlimit、CUDA 和预先下载的公开 checkpoint。生成程序在无网络、无工作区/凭据/模型缓存挂载的沙箱中运行；沙箱不能启动时拒绝执行，没有裸 exec 回退。  程序进化 成本约束 强弱模型协作 Agent 运行流程与自进化：改的是哪一层 高成本策略模型加低成本实现模型与纯弱模型搜索应怎样公平解释？ 二者从同一初始程序、相同预算与调用上限出发，仍可能因不同上限先触发而实际花费不等。较大模型也未必更强，需报告真实 token、策略试跑和细化；不能从分工名称推断协作必优，当前本地整体结果未支持该结论。 例如弱模型先达到三十次调用但预算未用完，协作花更多 token，必须写“相同上限”而非“相同实际成本”。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-b570190e7adc039e">高成本策略模型加低成本实现模型与纯弱模型搜索应怎样公平解释？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afrugalevo">FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>二者从同一初始程序、相同预算与调用上限出发，仍可能因不同上限先触发而实际花费不等。较大模型也未必更强，需报告真实 token、策略试跑和细化；不能从分工名称推断协作必优，当前本地整体结果未支持该结论。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如弱模型先达到三十次调用但预算未用完，协作花更多 token，必须写“相同上限”而非“相同实际成本”。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.03675">原论文</a> · <a href="../../../../agent-research/2610.03675-frugalevo/">实现解读</a> · <a href="#qa-b570190e7adc039e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:frugalevo" data-paper-title="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution Agent National University of Singapore 2026-10-02 FrugalEvo 把程序优化拆成高成本模型提出策略、低成本模型执行和改进代码，按预算内整条最佳成绩曲线评价搜索效率。先试跑多种策略再排序，失败时保留父程序追加反馈，取得改进后重新锚定，并用岛屿档案保存不同程序。 本地独立实现与公开任务小预算验证。不是原论文 API 模型、美元成本或完整 20 任务结果的复现；尚未接入统一 Evolve 控制器。共享前缀字节顺序已实现；当前 Transformers 后端没有跨请求 KV 前缀缓存，cached_input_tokens=0，不声称复现论文缓存加速。需要 Linux、可用的 bubblewrap/prlimit、CUDA 和预先下载的公开 checkpoint。生成程序在无网络、无工作区/凭据/模型缓存挂载的沙箱中运行；沙箱不能启动时拒绝执行，没有裸 exec 回退。  程序进化 成本约束 强弱模型协作 Agent 运行流程与自进化：改的是哪一层 生成程序失败时为何保留父程序且必须拒绝裸 exec 回退？ 失败反馈用于下一次修订，已验证父本不应被无效代码替换；实际生成代码需 Linux 隔离和资源限制，沙箱启动失败就拒绝。模型自报分不采信，可信检查器验证边界与不重叠；本地负结果也不能靠删失败调用或改安全边界修饰。 例如程序输出非法半径应计失败和调用成本，不能用父本答案回填成候选成功，也不能因 sandbox 不可用直接在宿主执行。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-e1f4b7fda8831b85">生成程序失败时为何保留父程序且必须拒绝裸 exec 回退？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Afrugalevo">FrugalEvo: Towards Cost-Aware LLM-Guided Program Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · National University of Singapore</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>失败反馈用于下一次修订，已验证父本不应被无效代码替换；实际生成代码需 Linux 隔离和资源限制，沙箱启动失败就拒绝。模型自报分不采信，可信检查器验证边界与不重叠；本地负结果也不能靠删失败调用或改安全边界修饰。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如程序输出非法半径应计失败和调用成本，不能用父本答案回填成候选成功，也不能因 sandbox 不可用直接在宿主执行。</p>
<p class="ar-learning-sources">依据：公式与原文结果、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.03675">原论文</a> · <a href="../../../../agent-research/2610.03675-frugalevo/">实现解读</a> · <a href="#qa-e1f4b7fda8831b85">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:seer-forecasting" data-paper-title="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting Agent Google Cloud AI Research / University of Virginia 2026-10-02 数值历史可能缺少外部事件信息，普通 RAG 又不会从预测错误中修订检索方法。SEER 保持预测模型权重不变，把上下文拆成检索记忆、筛选记忆和因果知识。只有过去结果真正可见后，才从预测轨迹中分别更新两类记忆与知识；容量不足时压缩，而不是无限追加。图按原文 Figure 2 与 §3 重绘。原图及方法。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。完整协议涉及 Gemini 3.1 Pro/Flash、Claude 4.6 Sonnet/4.8 Opus，多轮搜索、LEAF 事实核验与顺序回测（§4.1）。闭源调用与六领域完整成本无法用廉价只读检查可靠固定；成本过高，不复现（审查 DONE）。  自进化与经验复用 时间约束事件检索与预测 Agent 运行流程与自进化：改的是哪一层 SEER 为什么在数值时间序列之外，还要关注可获取的外部事件？ 价格、需求等序列可能受新闻或政策影响，仅看历史数值难解释这些外部变化。SEER 研究检索相关事件并从过去预测经验中改进筛选与知识，而保持预测模型权重固定。额外文本也会带来噪声和前视风险，必须核对预测时真正可获得的信息。 教学例：需求突变可能与已公布的节假日安排有关；事后才发布的销售总结不能回填给更早的预测，哪怕它解释得很清楚。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-seer-forecasting-fb9c59fb" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-9e21ec395e7e0fe8">SEER 为什么在数值时间序列之外，还要关注可获取的外部事件？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aseer-forecasting">SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / University of Virginia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>价格、需求等序列可能受新闻或政策影响，仅看历史数值难解释这些外部变化。SEER 研究检索相关事件并从过去预测经验中改进筛选与知识，而保持预测模型权重固定。额外文本也会带来噪声和前视风险，必须核对预测时真正可获得的信息。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：需求突变可能与已公布的节假日安排有关；事后才发布的销售总结不能回填给更早的预测，哪怕它解释得很清楚。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.04109v1">原论文</a> · <a href="../../../../agent-research/2610.04109-seer-forecasting/">实现解读</a> · <a href="#qa-9e21ec395e7e0fe8">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:seer-forecasting" data-paper-title="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting Agent Google Cloud AI Research / University of Virginia 2026-10-02 数值历史可能缺少外部事件信息，普通 RAG 又不会从预测错误中修订检索方法。SEER 保持预测模型权重不变，把上下文拆成检索记忆、筛选记忆和因果知识。只有过去结果真正可见后，才从预测轨迹中分别更新两类记忆与知识；容量不足时压缩，而不是无限追加。图按原文 Figure 2 与 §3 重绘。原图及方法。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。完整协议涉及 Gemini 3.1 Pro/Flash、Claude 4.6 Sonnet/4.8 Opus，多轮搜索、LEAF 事实核验与顺序回测（§4.1）。闭源调用与六领域完整成本无法用廉价只读检查可靠固定；成本过高，不复现（审查 DONE）。  自进化与经验复用 时间约束事件检索与预测 Agent 运行流程与自进化：改的是哪一层 为什么预测结果成熟后才能反思，测试窗口还必须冻结记忆与因果知识？ 未来真值在预测时不可见，提前用它更新检索或筛选会泄漏结果；测试期间继续按测试误差改记忆，也会把报告集变成训练反馈。分开检索记忆、筛选记忆和知识有助定位错误来源，但事件时间与实际可获得时间仍须独立核对。 例如预测下周销量时，周末才公布的新闻不能回填周一输入；测试结束后知道的销量也不能用于重写同一测试的检索策略。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-6d160d05f468f8ca">为什么预测结果成熟后才能反思，测试窗口还必须冻结记忆与因果知识？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aseer-forecasting">SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / University of Virginia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>未来真值在预测时不可见，提前用它更新检索或筛选会泄漏结果；测试期间继续按测试误差改记忆，也会把报告集变成训练反馈。分开检索记忆、筛选记忆和知识有助定位错误来源，但事件时间与实际可获得时间仍须独立核对。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如预测下周销量时，周末才公布的新闻不能回填周一输入；测试结束后知道的销量也不能用于重写同一测试的检索策略。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.04109v1">原论文</a> · <a href="../../../../agent-research/2610.04109-seer-forecasting/">实现解读</a> · <a href="#qa-6d160d05f468f8ca">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:seer-forecasting" data-paper-title="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting Agent Google Cloud AI Research / University of Virginia 2026-10-02 数值历史可能缺少外部事件信息，普通 RAG 又不会从预测错误中修订检索方法。SEER 保持预测模型权重不变，把上下文拆成检索记忆、筛选记忆和因果知识。只有过去结果真正可见后，才从预测轨迹中分别更新两类记忆与知识；容量不足时压缩，而不是无限追加。图按原文 Figure 2 与 §3 重绘。原图及方法。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。完整协议涉及 Gemini 3.1 Pro/Flash、Claude 4.6 Sonnet/4.8 Opus，多轮搜索、LEAF 事实核验与顺序回测（§4.1）。闭源调用与六领域完整成本无法用廉价只读检查可靠固定；成本过高，不复现（审查 DONE）。  自进化与经验复用 时间约束事件检索与预测 Agent 运行流程与自进化：改的是哪一层 固定预测模型而更新检索与筛选经验，和直接 finetune 权重有什么不同？ 前者改变外部证据如何扩展、过滤及组织，预测器权重保持相同，便于研究上下文演化；finetune 改变模型内部映射。两条记忆和知识各有作用，不能把手写因果规则或更新查询模板自动解释成模型学会新的数值动力学。 例如检索记忆提醒查节假日事件，筛选记忆排除无关新闻，但时间序列模型本身参数仍未变化。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-4d45948e73d7437d">固定预测模型而更新检索与筛选经验，和直接 finetune 权重有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aseer-forecasting">SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / University of Virginia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>前者改变外部证据如何扩展、过滤及组织，预测器权重保持相同，便于研究上下文演化；finetune 改变模型内部映射。两条记忆和知识各有作用，不能把手写因果规则或更新查询模板自动解释成模型学会新的数值动力学。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如检索记忆提醒查节假日事件，筛选记忆排除无关新闻，但时间序列模型本身参数仍未变化。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.04109v1">原论文</a> · <a href="../../../../agent-research/2610.04109-seer-forecasting/">实现解读</a> · <a href="#qa-4d45948e73d7437d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:seer-forecasting" data-paper-title="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting Agent Google Cloud AI Research / University of Virginia 2026-10-02 数值历史可能缺少外部事件信息，普通 RAG 又不会从预测错误中修订检索方法。SEER 保持预测模型权重不变，把上下文拆成检索记忆、筛选记忆和因果知识。只有过去结果真正可见后，才从预测轨迹中分别更新两类记忆与知识；容量不足时压缩，而不是无限追加。图按原文 Figure 2 与 §3 重绘。原图及方法。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。完整协议涉及 Gemini 3.1 Pro/Flash、Claude 4.6 Sonnet/4.8 Opus，多轮搜索、LEAF 事实核验与顺序回测（§4.1）。闭源调用与六领域完整成本无法用廉价只读检查可靠固定；成本过高，不复现（审查 DONE）。  自进化与经验复用 时间约束事件检索与预测 Agent 运行流程与自进化：改的是哪一层 事件发生时间与可获得时间，怎样共同限制预测侧可读的文本？ 一条事件可能早已发生，但相关报道或数据库记录到更晚才公开；预测输入必须同时符合目标时间与信息可获得边界。仅看新闻标注日期不够，还要核查当时能否取得其内容。记忆容量不足时可压缩，但压缩不能把未来结论混进过去上下文，测试阶段也不得继续反思。 教学例：周一发生的事件周三才披露，周二预测不应使用周三报道；把报道标题改成周一日期仍不能改变可获得时间。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-96a96332cee84000">事件发生时间与可获得时间，怎样共同限制预测侧可读的文本？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aseer-forecasting">SEER: Self-Evolving Event Reasoning and Retrieval for Time Series Forecasting</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research / University of Virginia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>一条事件可能早已发生，但相关报道或数据库记录到更晚才公开；预测输入必须同时符合目标时间与信息可获得边界。仅看新闻标注日期不够，还要核查当时能否取得其内容。记忆容量不足时可压缩，但压缩不能把未来结论混进过去上下文，测试阶段也不得继续反思。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：周一发生的事件周三才披露，周二预测不应使用周三报道；把报道标题改成周一日期仍不能改变可获得时间。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现与成本判断；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.04109v1">原论文</a> · <a href="../../../../agent-research/2610.04109-seer-forecasting/">实现解读</a> · <a href="#qa-96a96332cee84000">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sentry" data-paper-title="Sentry: Learning to Recover from LLM Agent Failures at Test Time" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sentry: Learning to Recover from LLM Agent Failures at Test Time Agent Stanford University 2026-10-02 Sentry 不把所有失败经验长期塞进 Agent 上下文，而是先识别当前行为失败，再按类别和标签检索相关恢复建议。外部验证器只看后续可观察进展、不看任务奖励，确认恢复后才把经验写入 playbook；动作格式错误走单独的硬修复路径。 未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。独立控制器与真实 checkpoint 的小预算工具任务验证；未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。数据使用 HotpotQA 官方 Hugging Face 镜像的 validation parquet。脚本校验固定 SHA-256，并按题目 ID 哈希排序；前 4 题建立记忆，之后 16 题保留给接口开发，再后 8 题作隔离对照。它们均来自官方 dev，不是官方 test。  失败恢复 条件记忆 测试时学习 Agent 运行流程与自进化：改的是哪一层 Sentry 为什么专门处理 Agent 运行中的卡住、重复与格式错误？ 长程 Agent 不一定因缺知识失败，也可能陷入循环、重复无效动作或发出不合法调用。Sentry 研究在运行时识别这些故障并给恢复支持，使已有经验服务当前阻塞。恢复只是局部继续行动，不能直接等同于最终答对；真实本地对照还出现了负结果。 教学例：Agent 连续重复同一无效搜索，检测后可尝试相关恢复建议；即使之后开始读新页面，也仍要检查最终答案。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-sentry-acd21bdd" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-495464cea2ff924e">Sentry 为什么专门处理 Agent 运行中的卡住、重复与格式错误？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asentry">Sentry: Learning to Recover from LLM Agent Failures at Test Time</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Stanford University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>长程 Agent 不一定因缺知识失败，也可能陷入循环、重复无效动作或发出不合法调用。Sentry 研究在运行时识别这些故障并给恢复支持，使已有经验服务当前阻塞。恢复只是局部继续行动，不能直接等同于最终答对；真实本地对照还出现了负结果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：Agent 连续重复同一无效搜索，检测后可尝试相关恢复建议；即使之后开始读新页面，也仍要检查最终答案。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.02994">原论文</a> · <a href="../../../../agent-research/2610.02994-sentry/">实现解读</a> · <a href="#qa-495464cea2ff924e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sentry" data-paper-title="Sentry: Learning to Recover from LLM Agent Failures at Test Time" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sentry: Learning to Recover from LLM Agent Failures at Test Time Agent Stanford University 2026-10-02 Sentry 不把所有失败经验长期塞进 Agent 上下文，而是先识别当前行为失败，再按类别和标签检索相关恢复建议。外部验证器只看后续可观察进展、不看任务奖励，确认恢复后才把经验写入 playbook；动作格式错误走单独的硬修复路径。 未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。独立控制器与真实 checkpoint 的小预算工具任务验证；未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。数据使用 HotpotQA 官方 Hugging Face 镜像的 validation parquet。脚本校验固定 SHA-256，并按题目 ID 哈希排序；前 4 题建立记忆，之后 16 题保留给接口开发，再后 8 题作隔离对照。它们均来自官方 dev，不是官方 test。  失败恢复 条件记忆 测试时学习 Agent 运行流程与自进化：改的是哪一层 恢复建议为什么只有经后续可观察进展验证后才写入 playbook？ 失败后提出建议只是猜测，若直接永久保存，错误补救会成为新污染。外部验证器看后续行为是否真正恢复，不读取任务奖励来给行动者答案，再按失败类别检索适用经验；格式错误另走硬修复路径，避免把机械纠错与语义恢复混成一类能力。 例如建议“刷新登录”后若仍循环报错就不应入库；只有观察到继续完成后续步骤，才形成可供相似失败复用的证据。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-2ae4b0a62a5f04d6">恢复建议为什么只有经后续可观察进展验证后才写入 playbook？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asentry">Sentry: Learning to Recover from LLM Agent Failures at Test Time</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Stanford University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>失败后提出建议只是猜测，若直接永久保存，错误补救会成为新污染。外部验证器看后续行为是否真正恢复，不读取任务奖励来给行动者答案，再按失败类别检索适用经验；格式错误另走硬修复路径，避免把机械纠错与语义恢复混成一类能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如建议“刷新登录”后若仍循环报错就不应入库；只有观察到继续完成后续步骤，才形成可供相似失败复用的证据。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.02994">原论文</a> · <a href="../../../../agent-research/2610.02994-sentry/">实现解读</a> · <a href="#qa-2ae4b0a62a5f04d6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sentry" data-paper-title="Sentry: Learning to Recover from LLM Agent Failures at Test Time" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sentry: Learning to Recover from LLM Agent Failures at Test Time Agent Stanford University 2026-10-02 Sentry 不把所有失败经验长期塞进 Agent 上下文，而是先识别当前行为失败，再按类别和标签检索相关恢复建议。外部验证器只看后续可观察进展、不看任务奖励，确认恢复后才把经验写入 playbook；动作格式错误走单独的硬修复路径。 未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。独立控制器与真实 checkpoint 的小预算工具任务验证；未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。数据使用 HotpotQA 官方 Hugging Face 镜像的 validation parquet。脚本校验固定 SHA-256，并按题目 ID 哈希排序；前 4 题建立记忆，之后 16 题保留给接口开发，再后 8 题作隔离对照。它们均来自官方 dev，不是官方 test。  失败恢复 条件记忆 测试时学习 Agent 运行流程与自进化：改的是哪一层 按失败类别检索恢复建议，与把全部经验常驻上下文，有何信息取舍？ 条件检索只在检测到相应失败时提供相关类别和标签的经验，减少正常执行时的额外输入；常驻全部经验无需等待触发，却更容易加入无关建议。条件方式依赖检测和匹配是否可靠，漏检会错过帮助，误检也可能打断正常策略，不能由上下文减少直接推出成功提升。 教学例：网络超时后检索连接恢复经验，比每一步都携带所有格式与循环修复指南更聚焦；若把正常等待误判超时，干预仍会有害。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-f2eab53b675d142d">按失败类别检索恢复建议，与把全部经验常驻上下文，有何信息取舍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asentry">Sentry: Learning to Recover from LLM Agent Failures at Test Time</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Stanford University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>条件检索只在检测到相应失败时提供相关类别和标签的经验，减少正常执行时的额外输入；常驻全部经验无需等待触发，却更容易加入无关建议。条件方式依赖检测和匹配是否可靠，漏检会错过帮助，误检也可能打断正常策略，不能由上下文减少直接推出成功提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：网络超时后检索连接恢复经验，比每一步都携带所有格式与循环修复指南更聚焦；若把正常等待误判超时，干预仍会有害。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.02994">原论文</a> · <a href="../../../../agent-research/2610.02994-sentry/">实现解读</a> · <a href="#qa-f2eab53b675d142d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sentry" data-paper-title="Sentry: Learning to Recover from LLM Agent Failures at Test Time" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Sentry: Learning to Recover from LLM Agent Failures at Test Time Agent Stanford University 2026-10-02 Sentry 不把所有失败经验长期塞进 Agent 上下文，而是先识别当前行为失败，再按类别和标签检索相关恢复建议。外部验证器只看后续可观察进展、不看任务奖励，确认恢复后才把经验写入 playbook；动作格式错误走单独的硬修复路径。 未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。独立控制器与真实 checkpoint 的小预算工具任务验证；未复现原文四套环境，不宣称 WebShop、AppWorld、SWE-bench 或 Mind2Web 成绩。数据使用 HotpotQA 官方 Hugging Face 镜像的 validation parquet。脚本校验固定 SHA-256，并按题目 ID 哈希排序；前 4 题建立记忆，之后 16 题保留给接口开发，再后 8 题作隔离对照。它们均来自官方 dev，不是官方 test。  失败恢复 条件记忆 测试时学习 Agent 运行流程与自进化：改的是哪一层 本地三 seed HotpotQA 结果为什么不能改成提升或二十四个独立任务？ 三个生成 seed 重复同八题，均值低于基线，额外管理器和验证调用还增加成本；这是负结果。记忆建立后冻结，隔离题不用于重调 detector，官方 validation 派生留出也非官方 test，不能以挑一个 seed 的正差覆盖整体下降。 例如 seed43 多答对一题，但其他两个更差，报告全部配对结果才能看到不稳定，不能只宣传最好一次。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-fc327101cfc3f1ce">本地三 seed HotpotQA 结果为什么不能改成提升或二十四个独立任务？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asentry">Sentry: Learning to Recover from LLM Agent Failures at Test Time</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Stanford University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>三个生成 seed 重复同八题，均值低于基线，额外管理器和验证调用还增加成本；这是负结果。记忆建立后冻结，隔离题不用于重调 detector，官方 validation 派生留出也非官方 test，不能以挑一个 seed 的正差覆盖整体下降。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 seed43 多答对一题，但其他两个更差，报告全部配对结果才能看到不稳定，不能只宣传最好一次。</p>
<p class="ar-learning-sources">依据：核心规则与原文结果、本地复现、复现边界与失败记录；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.02994">原论文</a> · <a href="../../../../agent-research/2610.02994-sentry/">实现解读</a> · <a href="#qa-fc327101cfc3f1ce">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:active-saddler" data-paper-title="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization Agent POSTECH 2026-10-01 把反复出现的失败模式动态实例化为非平稳 bandit arm；课程控制器在发现新场景和重访已知弱点之间选择，并随 harness 修复结果更新优先级。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  Harness 优化 主动课程 RSI Agent 运行流程与自进化：改的是哪一层 有限修复预算下，ActiveSaddler 为什么需要选择下一批该暴露哪类失败？ harness 不可能对所有场景同时做同等深入修复，反复只测熟悉问题又会漏掉新弱点。ActiveSaddler 把训练课程当作动态决策，利用已有失败和修复反馈安排后续任务。选中困难场景只提供学习机会，不表示修复已实现，也不能把调度计数当成真实能力增长。 教学例：文件编辑故障已多次修好，浏览恢复问题刚出现；课程需要决定继续验证旧问题还是拿预算探索这个新故障。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-active-saddler-9c3dd285" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-eb7aff962dad76a3">有限修复预算下，ActiveSaddler 为什么需要选择下一批该暴露哪类失败？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aactive-saddler">ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · POSTECH</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>harness 不可能对所有场景同时做同等深入修复，反复只测熟悉问题又会漏掉新弱点。ActiveSaddler 把训练课程当作动态决策，利用已有失败和修复反馈安排后续任务。选中困难场景只提供学习机会，不表示修复已实现，也不能把调度计数当成真实能力增长。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：文件编辑故障已多次修好，浏览恢复问题刚出现；课程需要决定继续验证旧问题还是拿预算探索这个新故障。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00906">原论文</a> · <a href="../../../../agent-research/2610.00906-active-saddler/">实现解读</a> · <a href="#qa-eb7aff962dad76a3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:active-saddler" data-paper-title="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization Agent POSTECH 2026-10-01 把反复出现的失败模式动态实例化为非平稳 bandit arm；课程控制器在发现新场景和重访已知弱点之间选择，并随 harness 修复结果更新优先级。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  Harness 优化 主动课程 RSI Agent 运行流程与自进化：改的是哪一层 失败模式作为非平稳 bandit arm，为什么必须允许发现新场景并重访旧弱点？ harness 修复后旧失败的收益会变化，固定课程可能不断测试已经解决的问题，又漏掉新暴露的缺陷。控制器用价值与探索项安排预算，周期性引入未见场景，保持发现和验证两种需求；次数或优先级只是课程信号，不能当模型能力指标。 例如超时问题已修好后应降低重复练习，但仍偶尔复测防回退，同时探索此前没有覆盖的权限错误场景。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-bd6e14f5e934fc23">失败模式作为非平稳 bandit arm，为什么必须允许发现新场景并重访旧弱点？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aactive-saddler">ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · POSTECH</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>harness 修复后旧失败的收益会变化，固定课程可能不断测试已经解决的问题，又漏掉新暴露的缺陷。控制器用价值与探索项安排预算，周期性引入未见场景，保持发现和验证两种需求；次数或优先级只是课程信号，不能当模型能力指标。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如超时问题已修好后应降低重复练习，但仍偶尔复测防回退，同时探索此前没有覆盖的权限错误场景。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00906">原论文</a> · <a href="../../../../agent-research/2610.00906-active-saddler/">实现解读</a> · <a href="#qa-bd6e14f5e934fc23">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:active-saddler" data-paper-title="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization Agent POSTECH 2026-10-01 把反复出现的失败模式动态实例化为非平稳 bandit arm；课程控制器在发现新场景和重访已知弱点之间选择，并随 harness 修复结果更新优先级。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  Harness 优化 主动课程 RSI Agent 运行流程与自进化：改的是哪一层 固定难题采样与修复后动态调整失败优先级，面对的回报是否平稳？ 固定采样通常沿用预先设定的难度或频率，而修复会改变旧失败模式的价值：曾经常错的场景可能不再值得反复投入，新缺陷又可能出现。动态调度要跟随这种非平稳反馈更新，不能把历史失败率永久当作当前收益，也不保证每次再访都有新信息。 教学例：解析器问题修好后，原难例已连续通过，继续占满课程会浪费预算；新发现的认证问题可能更值得安排。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-a4c5ad7e44c1c3e3">固定难题采样与修复后动态调整失败优先级，面对的回报是否平稳？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aactive-saddler">ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · POSTECH</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>固定采样通常沿用预先设定的难度或频率，而修复会改变旧失败模式的价值：曾经常错的场景可能不再值得反复投入，新缺陷又可能出现。动态调度要跟随这种非平稳反馈更新，不能把历史失败率永久当作当前收益，也不保证每次再访都有新信息。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：解析器问题修好后，原难例已连续通过，继续占满课程会浪费预算；新发现的认证问题可能更值得安排。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00906">原论文</a> · <a href="../../../../agent-research/2610.00906-active-saddler/">实现解读</a> · <a href="#qa-a4c5ad7e44c1c3e3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:active-saddler" data-paper-title="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization Agent POSTECH 2026-10-01 把反复出现的失败模式动态实例化为非平稳 bandit arm；课程控制器在发现新场景和重访已知弱点之间选择，并随 harness 修复结果更新优先级。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。执行动态 failure arm 与探索/利用调度；不调用 AutoSaddler 或真实 GAIA2/Terminal-Bench 环境。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  Harness 优化 主动课程 RSI Agent 运行流程与自进化：改的是哪一层 本地动态 arm 调度是否包括 AutoSaddler 的真实修复链？ 不包括。本地只执行失败 arm 创建、探索利用和优先级更新，没有调用 AutoSaddler 或真实 GAIA2、Terminal-Bench。观察次数和选择权重验证调度规则，不能用合成反馈声称 harness 已被修好，真实 rollout 成本也仍须另计。 例如人为降低某 arm 收益后选择次数减少，说明控制器响应变化；它没有证明任何实际工具失败被解决。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-49be3a394da7a5ca">本地动态 arm 调度是否包括 AutoSaddler 的真实修复链？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aactive-saddler">ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · POSTECH</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不包括。本地只执行失败 arm 创建、探索利用和优先级更新，没有调用 AutoSaddler 或真实 GAIA2、Terminal-Bench。观察次数和选择权重验证调度规则，不能用合成反馈声称 harness 已被修好，真实 rollout 成本也仍须另计。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如人为降低某 arm 收益后选择次数减少，说明控制器响应变化；它没有证明任何实际工具失败被解决。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00906">原论文</a> · <a href="../../../../agent-research/2610.00906-active-saddler/">实现解读</a> · <a href="#qa-49be3a394da7a5ca">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:flowright" data-paper-title="It Takes Workflows to Evolve Better Workflows" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="It Takes Workflows to Evolve Better Workflows Agent William &amp; Mary 2026-10-01 利用 workflow 拓扑把稀疏结果拆为层级、结构感知的 role credit，使单角色自进化、上下游协同或多 Agent co-evolution 可共用一个 harness。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  工作流进化 多 Agent 层级奖励 Agent 运行流程与自进化：改的是哪一层 多 Agent 工作流只在末尾得到结果时，为什么很难知道该改进哪个角色？ 终局成败由多个角色及其依赖共同形成，把同一奖励发给所有人会掩盖谁真正推动或阻碍了流程。FlowRight 研究利用工作流结构组织角色信用，支持不同范围的协同改进。结构权重是一种归因规则，不是每个角色真实因果贡献的直接测量。 教学例：检索者找到证据，写作者却误读结论；若只给所有角色同一失败分数，后续更新可能连有效检索习惯也一起改坏。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-flowright-b0c3085e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-769d988dd4262bbd">多 Agent 工作流只在末尾得到结果时，为什么很难知道该改进哪个角色？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aflowright">It Takes Workflows to Evolve Better Workflows</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · William &amp; Mary</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>终局成败由多个角色及其依赖共同形成，把同一奖励发给所有人会掩盖谁真正推动或阻碍了流程。FlowRight 研究利用工作流结构组织角色信用，支持不同范围的协同改进。结构权重是一种归因规则，不是每个角色真实因果贡献的直接测量。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：检索者找到证据，写作者却误读结论；若只给所有角色同一失败分数，后续更新可能连有效检索习惯也一起改坏。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.01026">原论文</a> · <a href="../../../../agent-research/2610.01026-flowright/">实现解读</a> · <a href="#qa-769d988dd4262bbd">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:flowright" data-paper-title="It Takes Workflows to Evolve Better Workflows" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="It Takes Workflows to Evolve Better Workflows Agent William &amp; Mary 2026-10-01 利用 workflow 拓扑把稀疏结果拆为层级、结构感知的 role credit，使单角色自进化、上下游协同或多 Agent co-evolution 可共用一个 harness。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  工作流进化 多 Agent 层级奖励 Agent 运行流程与自进化：改的是哪一层 为什么结构感知 role credit 要看 workflow 拓扑，而不是把终局回报平均给所有角色？ 不同角色的位置与下游影响不同，平均分配掩盖了某个无效节点或关键上游。拓扑权重把有效性和后继关系纳入分配，使单角色改进与上下游协同共享控制框架；这种分摊仍是信用规则，不等于已识别各角色的真实因果贡献，须用执行对照检验。 例如检索者的错误传给三个下游，修复它可能比润色末段更重要；拓扑能提示这种传播范围，而非按人数平分奖励。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-bff8ef395659ef30">为什么结构感知 role credit 要看 workflow 拓扑，而不是把终局回报平均给所有角色？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aflowright">It Takes Workflows to Evolve Better Workflows</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · William &amp; Mary</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不同角色的位置与下游影响不同，平均分配掩盖了某个无效节点或关键上游。拓扑权重把有效性和后继关系纳入分配，使单角色改进与上下游协同共享控制框架；这种分摊仍是信用规则，不等于已识别各角色的真实因果贡献，须用执行对照检验。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如检索者的错误传给三个下游，修复它可能比润色末段更重要；拓扑能提示这种传播范围，而非按人数平分奖励。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.01026">原论文</a> · <a href="../../../../agent-research/2610.01026-flowright/">实现解读</a> · <a href="#qa-bff8ef395659ef30">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:flowright" data-paper-title="It Takes Workflows to Evolve Better Workflows" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="It Takes Workflows to Evolve Better Workflows Agent William &amp; Mary 2026-10-01 利用 workflow 拓扑把稀疏结果拆为层级、结构感知的 role credit，使单角色自进化、上下游协同或多 Agent co-evolution 可共用一个 harness。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  工作流进化 多 Agent 层级奖励 Agent 运行流程与自进化：改的是哪一层 单角色自进化、上下游协同与多角色共同进化，各改变哪些参与者？ 单角色更新把其他参与者固定，便于观察局部变化；上下游协同关注依赖接口，多个角色共同变化则可调整整体配合，但更难区分收益来源。FlowRight 用统一工作流和信用表达支持这些范围，不能把某一范围有效直接推为所有联合更新都有效。 教学例：只改写作者与同时改检索者和写作者，可能需要不同验证；后者也许适配了新证据格式，不能只归功于写作能力。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-1e685b943960b7cf">单角色自进化、上下游协同与多角色共同进化，各改变哪些参与者？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aflowright">It Takes Workflows to Evolve Better Workflows</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · William &amp; Mary</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>单角色更新把其他参与者固定，便于观察局部变化；上下游协同关注依赖接口，多个角色共同变化则可调整整体配合，但更难区分收益来源。FlowRight 用统一工作流和信用表达支持这些范围，不能把某一范围有效直接推为所有联合更新都有效。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：只改写作者与同时改检索者和写作者，可能需要不同验证；后者也许适配了新证据格式，不能只归功于写作能力。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.01026">原论文</a> · <a href="../../../../agent-research/2610.01026-flowright/">实现解读</a> · <a href="#qa-1e685b943960b7cf">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:flowright" data-paper-title="It Takes Workflows to Evolve Better Workflows" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="It Takes Workflows to Evolve Better Workflows Agent William &amp; Mary 2026-10-01 利用 workflow 拓扑把稀疏结果拆为层级、结构感知的 role credit，使单角色自进化、上下游协同或多 Agent co-evolution 可共用一个 harness。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。执行结构 credit 守恒分配；不生成 workflow、不训练 Qwen3.5，也不运行 DataWright。本地对照口径：基线为机制关闭或默认状态，实验组为开启对应核心算子；相对百分比不适用。本批指标只验证不变量、梯度或状态转换，不表示论文规模效果。  工作流进化 多 Agent 层级奖励 Agent 运行流程与自进化：改的是哪一层 valid_i(1+children_i) 的实现需要核对什么，本地没有完成什么？ 应让无效角色权重为零，并按全部有效权重归一化，检查信用守恒及无有效项边界。当前本地只执行这个分配算子，不生成 workflow、不训练 Qwen3.5 或运行 DataWright；结构统计通过不能当多 Agent 共同进化能力提升。 例如一个无效节点有十个孩子也不应因拓扑大获得信用；若所有节点无效，要显式处理而不是除以零。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-d5eae1a0fd5db0e8">valid_i(1+children_i) 的实现需要核对什么，本地没有完成什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aflowright">It Takes Workflows to Evolve Better Workflows</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · William &amp; Mary</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>应让无效角色权重为零，并按全部有效权重归一化，检查信用守恒及无有效项边界。当前本地只执行这个分配算子，不生成 workflow、不训练 Qwen3.5 或运行 DataWright；结构统计通过不能当多 Agent 共同进化能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一个无效节点有十个孩子也不应因拓扑大获得信用；若所有节点无效，要显式处理而不是除以零。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.01026">原论文</a> · <a href="../../../../agent-research/2610.01026-flowright/">实现解读</a> · <a href="#qa-d5eae1a0fd5db0e8">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rule-evolve" data-paper-title="Self-Evolving Coding Rules for AI Coding Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Evolving Coding Rules for AI Coding Agents Agent 原文首页未列第一作者机构 2026-09-30 维护 coding rule 候选池，由 mutator 生成变体，再只用隔离 validation evaluator 选择并回写更优规则。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行候选变异后的 validation 选择；不调用 LLM mutator。执行候选变异后的 validation 选择；不调用 LLM mutator。本地对照口径：基线为机制关闭或默认状态，实验组执行定义性算子；L1 不报告正式相对提升，百分比不适用。  RSI Coding Agent 规则进化 Agent 运行流程与自进化：改的是哪一层 RuleEvolve 为什么把 coding rule 当作可以检验和迭代的开发经验？ 编码 Agent 的工作规则会影响反复发生的定位、编辑和测试行为，手写一句建议未必适合当前任务分布。RuleEvolve 研究从规则变体中选择有实际证据的版本，使经验能持续修订。规则文字更详细不代表执行更好，选择还需隔离验证，不能依生成者自信直接回写。 教学例：新增“修改前先查调用点”的规则后，要看是否在相同开发任务上帮助修复，而不只评判这句话听起来是否合理。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-rule-evolve-f1ced1e2" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-846804b9a08fcd6a">RuleEvolve 为什么把 coding rule 当作可以检验和迭代的开发经验？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arule-evolve">Self-Evolving Coding Rules for AI Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列第一作者机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>编码 Agent 的工作规则会影响反复发生的定位、编辑和测试行为，手写一句建议未必适合当前任务分布。RuleEvolve 研究从规则变体中选择有实际证据的版本，使经验能持续修订。规则文字更详细不代表执行更好，选择还需隔离验证，不能依生成者自信直接回写。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：新增“修改前先查调用点”的规则后，要看是否在相同开发任务上帮助修复，而不只评判这句话听起来是否合理。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00650">原论文</a> · <a href="../../../../agent-research/2610.00650-rule-evolve/">实现解读</a> · <a href="#qa-846804b9a08fcd6a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rule-evolve" data-paper-title="Self-Evolving Coding Rules for AI Coding Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Evolving Coding Rules for AI Coding Agents Agent 原文首页未列第一作者机构 2026-09-30 维护 coding rule 候选池，由 mutator 生成变体，再只用隔离 validation evaluator 选择并回写更优规则。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行候选变异后的 validation 选择；不调用 LLM mutator。执行候选变异后的 validation 选择；不调用 LLM mutator。本地对照口径：基线为机制关闭或默认状态，实验组执行定义性算子；L1 不报告正式相对提升，百分比不适用。  RSI Coding Agent 规则进化 Agent 运行流程与自进化：改的是哪一层 为什么 mutator 生成的 coding rule 不能依据生成者自评直接回写？ 规则看似合理可能只适合少数样例，甚至损害旧行为。隔离 validation evaluator 对候选池和变体统一测量，再选择回写，把提议与接纳的依据分开；用于选择的数据也已属于开发反馈，最终测试不能继续交给 mutator 反复调整。 例如新规则要求所有函数都重试，文字上强调鲁棒性，却可能让非幂等调用重复执行；独立验证才能发现这种退化。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-e4060e8043015f09">为什么 mutator 生成的 coding rule 不能依据生成者自评直接回写？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arule-evolve">Self-Evolving Coding Rules for AI Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列第一作者机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>规则看似合理可能只适合少数样例，甚至损害旧行为。隔离 validation evaluator 对候选池和变体统一测量，再选择回写，把提议与接纳的依据分开；用于选择的数据也已属于开发反馈，最终测试不能继续交给 mutator 反复调整。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如新规则要求所有函数都重试，文字上强调鲁棒性，却可能让非幂等调用重复执行；独立验证才能发现这种退化。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00650">原论文</a> · <a href="../../../../agent-research/2610.00650-rule-evolve/">实现解读</a> · <a href="#qa-e4060e8043015f09">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rule-evolve" data-paper-title="Self-Evolving Coding Rules for AI Coding Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Evolving Coding Rules for AI Coding Agents Agent 原文首页未列第一作者机构 2026-09-30 维护 coding rule 候选池，由 mutator 生成变体，再只用隔离 validation evaluator 选择并回写更优规则。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行候选变异后的 validation 选择；不调用 LLM mutator。执行候选变异后的 validation 选择；不调用 LLM mutator。本地对照口径：基线为机制关闭或默认状态，实验组执行定义性算子；L1 不报告正式相对提升，百分比不适用。  RSI Coding Agent 规则进化 Agent 运行流程与自进化：改的是哪一层 维护规则候选池与每次立刻覆盖唯一规则，在搜索和回退上有何区别？ 候选池让多个版本在相同评价口径下竞争，旧规则可作为比较和保留对象；立即覆盖把提案直接变成运行状态，失败后可能丢掉可用基线。候选池并不自动提供正确裁判，仍需隔离 evaluator，且不能用候选数量替代真实工具任务效果。 教学例：一条新规则更重视搜索、另一条更重视测试，可先保留两者比较；若每次生成即覆盖，就难区分是哪次修改造成退化。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-5c0648898c9a12dc">维护规则候选池与每次立刻覆盖唯一规则，在搜索和回退上有何区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arule-evolve">Self-Evolving Coding Rules for AI Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列第一作者机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>候选池让多个版本在相同评价口径下竞争，旧规则可作为比较和保留对象；立即覆盖把提案直接变成运行状态，失败后可能丢掉可用基线。候选池并不自动提供正确裁判，仍需隔离 evaluator，且不能用候选数量替代真实工具任务效果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一条新规则更重视搜索、另一条更重视测试，可先保留两者比较；若每次生成即覆盖，就难区分是哪次修改造成退化。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00650">原论文</a> · <a href="../../../../agent-research/2610.00650-rule-evolve/">实现解读</a> · <a href="#qa-5c0648898c9a12dc">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:rule-evolve" data-paper-title="Self-Evolving Coding Rules for AI Coding Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Evolving Coding Rules for AI Coding Agents Agent 原文首页未列第一作者机构 2026-09-30 维护 coding rule 候选池，由 mutator 生成变体，再只用隔离 validation evaluator 选择并回写更优规则。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行候选变异后的 validation 选择；不调用 LLM mutator。执行候选变异后的 validation 选择；不调用 LLM mutator。本地对照口径：基线为机制关闭或默认状态，实验组执行定义性算子；L1 不报告正式相对提升，百分比不适用。  RSI Coding Agent 规则进化 Agent 运行流程与自进化：改的是哪一层 本地 mutation 后选择能否称为 LLM 规则进化已运行？ 不能。本地仅验证候选变异后的 validation 选择，不调用 LLM mutator 或完整 Coding Agent。argmax 在给定真实分数上正确是控制流证据，若分数来自 fixture 就不能解释为代码质量；旧规则和失败候选也应保留审计。 例如三个预设候选分数中选最大，只证明选择器；没有模型提出规则、实际修代码，就未验证整条自进化路径。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-0dd59670d06cd928">本地 mutation 后选择能否称为 LLM 规则进化已运行？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Arule-evolve">Self-Evolving Coding Rules for AI Coding Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列第一作者机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。本地仅验证候选变异后的 validation 选择，不调用 LLM mutator 或完整 Coding Agent。argmax 在给定真实分数上正确是控制流证据，若分数来自 fixture 就不能解释为代码质量；旧规则和失败候选也应保留审计。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如三个预设候选分数中选最大，只证明选择器；没有模型提出规则、实际修代码，就未验证整条自进化路径。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2610.00650">原论文</a> · <a href="../../../../agent-research/2610.00650-rule-evolve/">实现解读</a> · <a href="#qa-0dd59670d06cd928">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:branch-mixture" data-paper-title="Mixture of Self-Improving Branches for Agent Harness Optimization" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mixture of Self-Improving Branches for Agent Harness Optimization Agent 原文首页未列机构 2026-09-29 将 harness 搜索拆成多条分支，每条分支维护不同的开发子集和 proposal policy；全分支都解决的样本被移除，具有分支区分度的样本被保留，部署时由只看输入特征的 router 选择开发集冠军。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 优化 分支搜索 RSI Agent 运行流程与自进化：改的是哪一层 为什么多分支要维护不同开发子集和 proposal policy？ 如果所有分支看同样样本并采用相同提案，很容易收敛成重复 harness；差异化子集与策略保留专长，后续由输入路由选择。分支数增加也消耗开发成本，不能把多次搜索的总预算隐去再与单分支比较。 例如一支专攻工具格式，另一支专攻长程验证，输入路由才有不同能力可选，而不是多个同名副本。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-branch-mixture-203f2124" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-d71231e390a01996">为什么多分支要维护不同开发子集和 proposal policy？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abranch-mixture">Mixture of Self-Improving Branches for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>如果所有分支看同样样本并采用相同提案，很容易收敛成重复 harness；差异化子集与策略保留专长，后续由输入路由选择。分支数增加也消耗开发成本，不能把多次搜索的总预算隐去再与单分支比较。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一支专攻工具格式，另一支专攻长程验证，输入路由才有不同能力可选，而不是多个同名副本。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37834">原论文</a> · <a href="../../../../agent-research/2609.37834-branch-mixture/">实现解读</a> · <a href="#qa-d71231e390a01996">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:branch-mixture" data-paper-title="Mixture of Self-Improving Branches for Agent Harness Optimization" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mixture of Self-Improving Branches for Agent Harness Optimization Agent 原文首页未列机构 2026-09-29 将 harness 搜索拆成多条分支，每条分支维护不同的开发子集和 proposal policy；全分支都解决的样本被移除，具有分支区分度的样本被保留，部署时由只看输入特征的 router 选择开发集冠军。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 优化 分支搜索 RSI Agent 运行流程与自进化：改的是哪一层 为什么全分支都解决的开发样本可移除，仍要保留有分支区分度的样本？ 共同已会样本对判断分支差异的信息量较小，持续占预算会稀释真正弱点。各分支保留有辨别力的子集与提议策略，部署 router 再按输入选择开发冠军；这种适应性开发集不能被当独立最终测试，路由也不能读取测试标签来挑赢家。 例如所有分支都能做简单排序，只有图搜索任务能区分两套策略，课程可把更多预算留给后者而不重复刷共同强项。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-aabf9fb0b40ae634">为什么全分支都解决的开发样本可移除，仍要保留有分支区分度的样本？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abranch-mixture">Mixture of Self-Improving Branches for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>共同已会样本对判断分支差异的信息量较小，持续占预算会稀释真正弱点。各分支保留有辨别力的子集与提议策略，部署 router 再按输入选择开发冠军；这种适应性开发集不能被当独立最终测试，路由也不能读取测试标签来挑赢家。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如所有分支都能做简单排序，只有图搜索任务能区分两套策略，课程可把更多预算留给后者而不重复刷共同强项。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37834">原论文</a> · <a href="../../../../agent-research/2609.37834-branch-mixture/">实现解读</a> · <a href="#qa-aabf9fb0b40ae634">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:branch-mixture" data-paper-title="Mixture of Self-Improving Branches for Agent Harness Optimization" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mixture of Self-Improving Branches for Agent Harness Optimization Agent 原文首页未列机构 2026-09-29 将 harness 搜索拆成多条分支，每条分支维护不同的开发子集和 proposal policy；全分支都解决的样本被移除，具有分支区分度的样本被保留，部署时由只看输入特征的 router 选择开发集冠军。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 优化 分支搜索 RSI Agent 运行流程与自进化：改的是哪一层 输入路由多个专门分支，与始终运行一个全局冠军，有何假设差异？ 全局冠军假设同一 harness 能覆盖各类输入，分支混合则允许不同流程各擅长一部分任务，再由公开输入特征选择。专门化可能改善匹配，也引入路由错误与维护成本；路由只能用部署时可见信息，不能读当前测试真实分数再挑赢家。 教学例：代码题和浏览题分别有开发集冠军，router 可据任务特征选择；若先看两者在本题的金标得分才选择，就不是可部署路由。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-9a69ceef4c84d93f">输入路由多个专门分支，与始终运行一个全局冠军，有何假设差异？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abranch-mixture">Mixture of Self-Improving Branches for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>全局冠军假设同一 harness 能覆盖各类输入，分支混合则允许不同流程各擅长一部分任务，再由公开输入特征选择。专门化可能改善匹配，也引入路由错误与维护成本；路由只能用部署时可见信息，不能读当前测试真实分数再挑赢家。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：代码题和浏览题分别有开发集冠军，router 可据任务特征选择；若先看两者在本题的金标得分才选择，就不是可部署路由。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37834">原论文</a> · <a href="../../../../agent-research/2609.37834-branch-mixture/">实现解读</a> · <a href="#qa-9a69ceef4c84d93f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:branch-mixture" data-paper-title="Mixture of Self-Improving Branches for Agent Harness Optimization" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Mixture of Self-Improving Branches for Agent Harness Optimization Agent 原文首页未列机构 2026-09-29 将 harness 搜索拆成多条分支，每条分支维护不同的开发子集和 proposal policy；全分支都解决的样本被移除，具有分支区分度的样本被保留，部署时由只看输入特征的 router 选择开发集冠军。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。执行分支子集分化和输入路由；没有 LLM 生成 harness，也不运行 SWE-bench。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 优化 分支搜索 RSI Agent 运行流程与自进化：改的是哪一层 部署 router 可以读取各分支在当前 test 的真实得分来挑冠军吗？ 不能。router 只看输入特征并选择开发期冠军，test 标签和未来执行分数不得进入。当前本地仅实现子集分化与线性输入路由，没有 LLM 生成 harness 或 SWE-bench，分支选择正确的 fixture 不代表真实混合模型收益。 例如先跑所有分支再看隐藏 judge 选最好，是 oracle ensemble，不是只依据请求输入的部署路由。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-6112ff8a7f4f4deb">部署 router 可以读取各分支在当前 test 的真实得分来挑冠军吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Abranch-mixture">Mixture of Self-Improving Branches for Agent Harness Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · 原文首页未列机构</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。router 只看输入特征并选择开发期冠军，test 标签和未来执行分数不得进入。当前本地仅实现子集分化与线性输入路由，没有 LLM 生成 harness 或 SWE-bench，分支选择正确的 fixture 不代表真实混合模型收益。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如先跑所有分支再看隐藏 judge 选最好，是 oracle ensemble，不是只依据请求输入的部署路由。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37834">原论文</a> · <a href="../../../../agent-research/2609.37834-branch-mixture/">实现解读</a> · <a href="#qa-6112ff8a7f4f4deb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-skills" data-paper-title="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI Agent Apodex / University of Illinois Urbana-Champaign 2026-09-29 从开发任务的 harness 执行反馈中提炼包含 when、provide、use 的 meta-skill，再冻结技能库；测试任务只检索相关 meta-skill 来构建新 harness，不用测试结果反向修改技能库。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 设计 Meta-skill RSI Agent 运行流程与自进化：改的是哪一层 Meta-Skills 为什么关注“怎样配置 Agent 工作方式”的可迁移经验？ 相似任务可能共享规划、取证或验证习惯，若每次只保留具体答案，下一任务仍需重新设计流程。Meta-Skills 把这种如何工作的经验作为可复用对象，让检索结果指导 harness 使用。经验必须有适用条件，不能将某题有效的提示无条件施加到所有任务。 教学例：处理多源数字比较时先建证据表是流程经验；具体表中的数字只属于原任务，不应一起作为新任务答案复用。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-meta-skills-2db3e168" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-e92a721ec01e3781">Meta-Skills 为什么关注“怎样配置 Agent 工作方式”的可迁移经验？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-skills">Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Apodex / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>相似任务可能共享规划、取证或验证习惯，若每次只保留具体答案，下一任务仍需重新设计流程。Meta-Skills 把这种如何工作的经验作为可复用对象，让检索结果指导 harness 使用。经验必须有适用条件，不能将某题有效的提示无条件施加到所有任务。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：处理多源数字比较时先建证据表是流程经验；具体表中的数字只属于原任务，不应一起作为新任务答案复用。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.38143">原论文</a> · <a href="../../../../agent-research/2609.38143-meta-skills/">实现解读</a> · <a href="#qa-e92a721ec01e3781">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-skills" data-paper-title="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI Agent Apodex / University of Illinois Urbana-Champaign 2026-09-29 从开发任务的 harness 执行反馈中提炼包含 when、provide、use 的 meta-skill，再冻结技能库；测试任务只检索相关 meta-skill 来构建新 harness，不用测试结果反向修改技能库。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 设计 Meta-skill RSI Agent 运行流程与自进化：改的是哪一层 为什么 meta-skill 要显式写 when、provide、use，而不只留一句“以后多验证”？ when 指出触发条件，provide 说明该补什么资源，use 规定如何把它接进流程，三者把宽泛建议转成可检索的设计知识。技能库在开发后冻结，测试只检索构建 harness；若再用测试成败改库，就不再是对未见任务的固定技能迁移。 例如“当工具输出不完整时，提供原始日志入口，并先核对再重试”比一句“更谨慎”更容易形成具体运行组件。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-6a366ef3d536dcd6">为什么 meta-skill 要显式写 when、provide、use，而不只留一句“以后多验证”？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-skills">Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Apodex / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>when 指出触发条件，provide 说明该补什么资源，use 规定如何把它接进流程，三者把宽泛建议转成可检索的设计知识。技能库在开发后冻结，测试只检索构建 harness；若再用测试成败改库，就不再是对未见任务的固定技能迁移。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如“当工具输出不完整时，提供原始日志入口，并先核对再重试”比一句“更谨慎”更容易形成具体运行组件。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.38143">原论文</a> · <a href="../../../../agent-research/2609.38143-meta-skills/">实现解读</a> · <a href="#qa-6a366ef3d536dcd6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-skills" data-paper-title="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI Agent Apodex / University of Illinois Urbana-Champaign 2026-09-29 从开发任务的 harness 执行反馈中提炼包含 when、provide、use 的 meta-skill，再冻结技能库；测试任务只检索相关 meta-skill 来构建新 harness，不用测试结果反向修改技能库。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 设计 Meta-skill RSI Agent 运行流程与自进化：改的是哪一层 冻结开发技能库后测试只检索，与测试边做边写回有什么区别？ 冻结用于检查开发经验能否迁移，测试反馈写回会让后续任务利用评测结果，改变测试时信息合同。可以在当前任务利用允许的执行观察构建 harness，但不能把私有 test 得分用于长期修订或重选已报告结果。 例如 test1 错了后新增精确对应规则再跑 test1，就不再是固定库泛化，应另列为新的学习协议。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-07f0a4ee787f4c47">冻结开发技能库后测试只检索，与测试边做边写回有什么区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-skills">Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Apodex / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>冻结用于检查开发经验能否迁移，测试反馈写回会让后续任务利用评测结果，改变测试时信息合同。可以在当前任务利用允许的执行观察构建 harness，但不能把私有 test 得分用于长期修订或重选已报告结果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 test1 错了后新增精确对应规则再跑 test1，就不再是固定库泛化，应另列为新的学习协议。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.38143">原论文</a> · <a href="../../../../agent-research/2609.38143-meta-skills/">实现解读</a> · <a href="#qa-07f0a4ee787f4c47">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:meta-skills" data-paper-title="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI Agent Apodex / University of Illinois Urbana-Champaign 2026-09-29 从开发任务的 harness 执行反馈中提炼包含 when、provide、use 的 meta-skill，再冻结技能库；测试任务只检索相关 meta-skill 来构建新 harness，不用测试结果反向修改技能库。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。执行开发反馈 refine 与冻结后检索；fixture reward 不是 AI4AI benchmark。本地对照口径：基线为论文机制关闭或默认状态，实验组为开启对应核心算子；本批只验证不变量和状态转换，跨模型相对变化不适用。  Harness 设计 Meta-skill RSI Agent 运行流程与自进化：改的是哪一层 本地开发 refine 与冻结检索如何限定证据结论？ 本地仅验证技能库接受开发反馈、冻结后检索不写回及相关状态不变量，fixture reward 不是 AI4AI benchmark。没有真实 harness proposer 和任务模型时，when 字段匹配成功不能算已学会可泛化设计策略，更不能复制原文提升数值。 例如检索器找到带“长文本”标签的 meta-skill，可检查路由，但未验证它在真实长上下文任务里改善结果。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-e690a5adb56993a1">本地开发 refine 与冻结检索如何限定证据结论？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ameta-skills">Learning Meta-Skills for Agent Harness Design in Test-Time AI4AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Apodex / University of Illinois Urbana-Champaign</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>本地仅验证技能库接受开发反馈、冻结后检索不写回及相关状态不变量，fixture reward 不是 AI4AI benchmark。没有真实 harness proposer 和任务模型时，when 字段匹配成功不能算已学会可泛化设计策略，更不能复制原文提升数值。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如检索器找到带“长文本”标签的 meta-skill，可检查路由，但未验证它在真实长上下文任务里改善结果。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.38143">原论文</a> · <a href="../../../../agent-research/2609.38143-meta-skills/">实现解读</a> · <a href="#qa-e690a5adb56993a1">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:video-rsi" data-paper-title="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution Agent Tsinghua University 2026-09-29 视频 Agent 的执行 trace 只包含当前 harness 选择观察的证据，因此失败解释可能无法区分。Video-RSI 让模型回访原训练视频、主动收集额外观察，形成可检验诊断并改写 harness；候选只有在准确率提高且成本不恶化，或成本下降且准确率不恶化时才保留。 复现级别：L1 接纳规则。复现级别：L1 接纳规则。实现准确率—视觉成本双目标的 Pareto 接纳；未在视频 benchmark 上自动改写并执行完整 harness。未把训练视频私有答案或 example-level score 暴露给候选 harness；当前不含真实视频解码、代码改写 sandbox 和跨代停止条件，因而暂不登记为 Evolve 可执行 operator。  RSI Harness 演化 视频理解 Agent Agent 运行流程与自进化：改的是哪一层 视频 Agent 为什么可能需要改取证流程，而不只是换一个更强回答提示？ 长视频包含大量时刻和细节，错误可能发生在选帧、定位、读取或证据组织，而非最后一句回答。Video RSI 研究依据执行过程改进视频任务的 harness，让有限成本用在真正需要的证据上。观察到流程变化不等于理解能力已提高，需要同时检查准确性和真实成本。 教学例：问题问某人离开前做了什么，Agent 若只取开头和结尾，改写最终提示也看不到中间关键动作，需要先改取证。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-video-rsi-6a868dfd" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-852af1294a326d1e">视频 Agent 为什么可能需要改取证流程，而不只是换一个更强回答提示？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Avideo-rsi">Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>长视频包含大量时刻和细节，错误可能发生在选帧、定位、读取或证据组织，而非最后一句回答。Video RSI 研究依据执行过程改进视频任务的 harness，让有限成本用在真正需要的证据上。观察到流程变化不等于理解能力已提高，需要同时检查准确性和真实成本。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：问题问某人离开前做了什么，Agent 若只取开头和结尾，改写最终提示也看不到中间关键动作，需要先改取证。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37950">原论文</a> · <a href="../../../../agent-research/2609.37950-video-rsi/">实现解读</a> · <a href="#qa-852af1294a326d1e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:video-rsi" data-paper-title="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution Agent Tsinghua University 2026-09-29 视频 Agent 的执行 trace 只包含当前 harness 选择观察的证据，因此失败解释可能无法区分。Video-RSI 让模型回访原训练视频、主动收集额外观察，形成可检验诊断并改写 harness；候选只有在准确率提高且成本不恶化，或成本下降且准确率不恶化时才保留。 复现级别：L1 接纳规则。复现级别：L1 接纳规则。实现准确率—视觉成本双目标的 Pareto 接纳；未在视频 benchmark 上自动改写并执行完整 harness。未把训练视频私有答案或 example-level score 暴露给候选 harness；当前不含真实视频解码、代码改写 sandbox 和跨代停止条件，因而暂不登记为 Evolve 可执行 operator。  RSI Harness 演化 视频理解 Agent Agent 运行流程与自进化：改的是哪一层 为什么只读失败 trace 可能不足以确定视频 Agent 的取证问题？ trace 只记录旧 harness 选择看到的部分，没看到的关键帧无法从日志中重新推断。回访训练视频补观察，可检验是漏证据还是推理错，再改接口；接纳保持准确率与成本双门槛，不能用加权总分掩盖明显质量或费用退化。 例如旧策略只取视频开头，关键动作在末尾，失败日志没有该动作；回看原训练视频才能验证应修改采样而非答案措辞。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-8a4bdd987fbb14e7">为什么只读失败 trace 可能不足以确定视频 Agent 的取证问题？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Avideo-rsi">Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>trace 只记录旧 harness 选择看到的部分，没看到的关键帧无法从日志中重新推断。回访训练视频补观察，可检验是漏证据还是推理错，再改接口；接纳保持准确率与成本双门槛，不能用加权总分掩盖明显质量或费用退化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如旧策略只取视频开头，关键动作在末尾，失败日志没有该动作；回看原训练视频才能验证应修改采样而非答案措辞。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37950">原论文</a> · <a href="../../../../agent-research/2609.37950-video-rsi/">实现解读</a> · <a href="#qa-8a4bdd987fbb14e7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:video-rsi" data-paper-title="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution Agent Tsinghua University 2026-09-29 视频 Agent 的执行 trace 只包含当前 harness 选择观察的证据，因此失败解释可能无法区分。Video-RSI 让模型回访原训练视频、主动收集额外观察，形成可检验诊断并改写 harness；候选只有在准确率提高且成本不恶化，或成本下降且准确率不恶化时才保留。 复现级别：L1 接纳规则。复现级别：L1 接纳规则。实现准确率—视觉成本双目标的 Pareto 接纳；未在视频 benchmark 上自动改写并执行完整 harness。未把训练视频私有答案或 example-level score 暴露给候选 harness；当前不含真实视频解码、代码改写 sandbox 和跨代停止条件，因而暂不登记为 Evolve 可执行 operator。  RSI Harness 演化 视频理解 Agent Agent 运行流程与自进化：改的是哪一层 accuracy/cost 双门槛与单一加权分数相比保护了什么？ 候选须准确率不降且成本不升，并至少一项严格改善，防止一个目标的大幅好转掩盖另一个明显退化。允许误差阈值要预先声明，不能事后为接纳调松；双门槛也依赖同协议测量，不自动保证泛化。 例如准确率下降十点但帧数减半，可能在加权和中胜出，却不符合此处不恶化要求，应拒绝。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-b4df352f6dc0c05f">accuracy/cost 双门槛与单一加权分数相比保护了什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Avideo-rsi">Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>候选须准确率不降且成本不升，并至少一项严格改善，防止一个目标的大幅好转掩盖另一个明显退化。允许误差阈值要预先声明，不能事后为接纳调松；双门槛也依赖同协议测量，不自动保证泛化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如准确率下降十点但帧数减半，可能在加权和中胜出，却不符合此处不恶化要求，应拒绝。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37950">原论文</a> · <a href="../../../../agent-research/2609.37950-video-rsi/">实现解读</a> · <a href="#qa-b4df352f6dc0c05f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:video-rsi" data-paper-title="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution Agent Tsinghua University 2026-09-29 视频 Agent 的执行 trace 只包含当前 harness 选择观察的证据，因此失败解释可能无法区分。Video-RSI 让模型回访原训练视频、主动收集额外观察，形成可检验诊断并改写 harness；候选只有在准确率提高且成本不恶化，或成本下降且准确率不恶化时才保留。 复现级别：L1 接纳规则。复现级别：L1 接纳规则。实现准确率—视觉成本双目标的 Pareto 接纳；未在视频 benchmark 上自动改写并执行完整 harness。未把训练视频私有答案或 example-level score 暴露给候选 harness；当前不含真实视频解码、代码改写 sandbox 和跨代停止条件，因而暂不登记为 Evolve 可执行 operator。  RSI Harness 演化 视频理解 Agent Agent 运行流程与自进化：改的是哪一层 本地 Pareto gate 已通过，为什么仍不登记可执行 Evolve operator？ 当前缺真实视频解码、代码改写沙箱与跨代停止条件，控制器不能完整执行和评估候选。gate 仅检查给定指标的接纳关系，不能用 fixture 分数证明视频 Agent 提升，也不能把注册名或三 seed 规则检查称为端到端进化。 例如输入两组数字可以算支配关系，但没有从候选 harness 真跑视频获得数字，就没有可晋级能力证据。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-4c1480a393a3ca8e">本地 Pareto gate 已通过，为什么仍不登记可执行 Evolve operator？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Avideo-rsi">Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>当前缺真实视频解码、代码改写沙箱与跨代停止条件，控制器不能完整执行和评估候选。gate 仅检查给定指标的接纳关系，不能用 fixture 分数证明视频 Agent 提升，也不能把注册名或三 seed 规则检查称为端到端进化。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如输入两组数字可以算支配关系，但没有从候选 harness 真跑视频获得数字，就没有可晋级能力证据。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.37950">原论文</a> · <a href="../../../../agent-research/2609.37950-video-rsi/">实现解读</a> · <a href="#qa-4c1480a393a3ca8e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness-learning" data-paper-title="Harness Learning Enables Generalizable Test-Time Adaptation" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness Learning Enables Generalizable Test-Time Adaptation Agent Johns Hopkins University 2026-09-28 论文把测试时适配的对象从模型参数转为可执行 harness：proposer 根据真实执行反馈修改验证、解释器、检索或重试组件；底层任务模型保持冻结，多轮执行后保留更有效的脚手架。 复现级别：L1 无 gold 机制诊断。复现级别：L1 无 gold 机制诊断。实现由执行反馈驱动的 harness revision policy 与多轮适配；冻结任务策略，不读取答案或计划。当前没有接入通用 Agent runner 或 Evolve，因为二者尚不能安全执行任意 harness 并完成隔离验证；本页不把规则化 mini-suite 的成功率宣称为 Agent 能力提升。HarnessProposer 与 adapt_harness 可接入外部真实执行 callback；汇总诊断见 ../../experiments/sep30-p0-p1-mechanisms-seeds42-44.json。  Harness 学习 测试时适配 元学习 Agent 运行流程与自进化：改的是哪一层 Harness Learning 为什么把工具协议、记忆和规划流程也视为可学习对象？ 模型权重相同，外部工作流程仍会影响它能看到什么、何时调用工具和怎样恢复错误。Harness Learning 研究根据任务反馈修订这些可执行组织方式，减少把所有缺陷都归因于底座。流程适配有独立作用域，不能将它描述成模型参数已学到新能力。 教学例：底座不变，只加入每次提交前的测试流程，也可能改变结果；这种变化来自执行组织，不能当成模型权重训练收益。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-harness-learning-a67122de" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-ad3546d8176fcc6f">Harness Learning 为什么把工具协议、记忆和规划流程也视为可学习对象？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness-learning">Harness Learning Enables Generalizable Test-Time Adaptation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Johns Hopkins University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>模型权重相同，外部工作流程仍会影响它能看到什么、何时调用工具和怎样恢复错误。Harness Learning 研究根据任务反馈修订这些可执行组织方式，减少把所有缺陷都归因于底座。流程适配有独立作用域，不能将它描述成模型参数已学到新能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：底座不变，只加入每次提交前的测试流程，也可能改变结果；这种变化来自执行组织，不能当成模型权重训练收益。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.35738">原论文</a> · <a href="../../../../agent-research/2609.35738-harness-learning/">实现解读</a> · <a href="#qa-ad3546d8176fcc6f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness-learning" data-paper-title="Harness Learning Enables Generalizable Test-Time Adaptation" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness Learning Enables Generalizable Test-Time Adaptation Agent Johns Hopkins University 2026-09-28 论文把测试时适配的对象从模型参数转为可执行 harness：proposer 根据真实执行反馈修改验证、解释器、检索或重试组件；底层任务模型保持冻结，多轮执行后保留更有效的脚手架。 复现级别：L1 无 gold 机制诊断。复现级别：L1 无 gold 机制诊断。实现由执行反馈驱动的 harness revision policy 与多轮适配；冻结任务策略，不读取答案或计划。当前没有接入通用 Agent runner 或 Evolve，因为二者尚不能安全执行任意 harness 并完成隔离验证；本页不把规则化 mini-suite 的成功率宣称为 Agent 能力提升。HarnessProposer 与 adapt_harness 可接入外部真实执行 callback；汇总诊断见 ../../experiments/sep30-p0-p1-mechanisms-seeds42-44.json。  Harness 学习 测试时适配 元学习 Agent 运行流程与自进化：改的是哪一层 冻结任务模型权重，为什么仍然可以发生测试时适配？ 可适配对象是模型外可执行组件，如验证、解释器、检索或重试协议；执行反馈改变这些脚手架，进而影响同一模型之后的行为。它不同于微调，也不允许借接口把隐藏答案送给 proposer；本地分类策略更新更不能冒充整篇真实 LLM 适配链。 例如模型不变，但失败后为 shell 输出加入截断与错误定位器，下一次更易处理；改的是交互运行方式而非神经权重。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-a6385fbc64265b44">冻结任务模型权重，为什么仍然可以发生测试时适配？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness-learning">Harness Learning Enables Generalizable Test-Time Adaptation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Johns Hopkins University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>可适配对象是模型外可执行组件，如验证、解释器、检索或重试协议；执行反馈改变这些脚手架，进而影响同一模型之后的行为。它不同于微调，也不允许借接口把隐藏答案送给 proposer；本地分类策略更新更不能冒充整篇真实 LLM 适配链。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如模型不变，但失败后为 shell 输出加入截断与错误定位器，下一次更易处理；改的是交互运行方式而非神经权重。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.35738">原论文</a> · <a href="../../../../agent-research/2609.35738-harness-learning/">实现解读</a> · <a href="#qa-a6385fbc64265b44">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness-learning" data-paper-title="Harness Learning Enables Generalizable Test-Time Adaptation" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness Learning Enables Generalizable Test-Time Adaptation Agent Johns Hopkins University 2026-09-28 论文把测试时适配的对象从模型参数转为可执行 harness：proposer 根据真实执行反馈修改验证、解释器、检索或重试组件；底层任务模型保持冻结，多轮执行后保留更有效的脚手架。 复现级别：L1 无 gold 机制诊断。复现级别：L1 无 gold 机制诊断。实现由执行反馈驱动的 harness revision policy 与多轮适配；冻结任务策略，不读取答案或计划。当前没有接入通用 Agent runner 或 Evolve，因为二者尚不能安全执行任意 harness 并完成隔离验证；本页不把规则化 mini-suite 的成功率宣称为 Agent 能力提升。HarnessProposer 与 adapt_harness 可接入外部真实执行 callback；汇总诊断见 ../../experiments/sep30-p0-p1-mechanisms-seeds42-44.json。  Harness 学习 测试时适配 元学习 Agent 运行流程与自进化：改的是哪一层 组内相对奖励更新 revision policy 与手写固定修订规则有何不同？ 本地按候选执行分减组均值形成优势，对 revision logit 做 REINFORCE，允许反馈影响提案偏好；固定规则没有这种参数学习。该小型分类 proposer 仍不是论文完整通用 harness 学习，不能从一个公式推断所有组件都能安全自由修改。 例如同组某修订实际更有效，它得到正优势增加选择倾向；不是因为规则作者预先指定它永远最好。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-fdbd2dc11b469064">组内相对奖励更新 revision policy 与手写固定修订规则有何不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness-learning">Harness Learning Enables Generalizable Test-Time Adaptation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Johns Hopkins University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>本地按候选执行分减组均值形成优势，对 revision logit 做 REINFORCE，允许反馈影响提案偏好；固定规则没有这种参数学习。该小型分类 proposer 仍不是论文完整通用 harness 学习，不能从一个公式推断所有组件都能安全自由修改。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如同组某修订实际更有效，它得到正优势增加选择倾向；不是因为规则作者预先指定它永远最好。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.35738">原论文</a> · <a href="../../../../agent-research/2609.35738-harness-learning/">实现解读</a> · <a href="#qa-fdbd2dc11b469064">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harness-learning" data-paper-title="Harness Learning Enables Generalizable Test-Time Adaptation" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Harness Learning Enables Generalizable Test-Time Adaptation Agent Johns Hopkins University 2026-09-28 论文把测试时适配的对象从模型参数转为可执行 harness：proposer 根据真实执行反馈修改验证、解释器、检索或重试组件；底层任务模型保持冻结，多轮执行后保留更有效的脚手架。 复现级别：L1 无 gold 机制诊断。复现级别：L1 无 gold 机制诊断。实现由执行反馈驱动的 harness revision policy 与多轮适配；冻结任务策略，不读取答案或计划。当前没有接入通用 Agent runner 或 Evolve，因为二者尚不能安全执行任意 harness 并完成隔离验证；本页不把规则化 mini-suite 的成功率宣称为 Agent 能力提升。HarnessProposer 与 adapt_harness 可接入外部真实执行 callback；汇总诊断见 ../../experiments/sep30-p0-p1-mechanisms-seeds42-44.json。  Harness 学习 测试时适配 元学习 Agent 运行流程与自进化：改的是哪一层 为何支持外部 callback 仍不能称已接入通用 Agent runner 或 Evolve？ 可信 callback 只是执行接口，通用系统还要安全运行任意 harness 并隔离验证。当前缺这条完整链，适配输入也只允许 score 与 failure 类型，不含 gold 或隐藏 verifier 字段；mini-suite 成功率不能当开放 Agent 能力。 例如 callback 直接返回预设高分能测闭环控制，但没有实际候选执行，就不能用该回调作为晋级证据。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-6af322ce5a688d5e">为何支持外部 callback 仍不能称已接入通用 Agent runner 或 Evolve？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharness-learning">Harness Learning Enables Generalizable Test-Time Adaptation</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Johns Hopkins University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>可信 callback 只是执行接口，通用系统还要安全运行任意 harness 并隔离验证。当前缺这条完整链，适配输入也只允许 score 与 failure 类型，不含 gold 或隐藏 verifier 字段；mini-suite 成功率不能当开放 Agent 能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 callback 直接返回预设高分能测闭环控制，但没有实际候选执行，就不能用该回调作为晋级证据。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.35738">原论文</a> · <a href="../../../../agent-research/2609.35738-harness-learning/">实现解读</a> · <a href="#qa-6af322ce5a688d5e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx-model-replay" data-paper-title="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems Agent Kuaishou 2026-09-24 早期 AgentX 关注从研究构想到实现、评估的单次闭环；AgentX-Model 追问一次实验之后如何决定下一次做什么。Research Agent 负责跨论文和实验路径提出、独立审查研究问题；Model Agent 接收获批提案，在固定业务输入与预测任务下多轮改代码、训练、测量，并返回中间最佳实现、负结果和未解问题。两者通过提案而非共享完整工作日志衔接。 本地保真度：公开数据机制验证（concept demo）。本地保真度：公开数据机制验证（concept demo）。执行了双角色提案/审查/调查接口、四类动作和带依赖的结果盲回放；角色由确定性规则驱动，实验图由 MovieLens-1M 上实际训练的六个轻量模型节点组成。它不是论文的私有 473 节点历史图、LLM Agent 系统或线上 A/B 复现。本地两个“Agent”是有隔离接口的确定性执行角色，而非论文使用的 Pi/Claude Code/GLM、独立 LLM 审查或自动编程；模型变种也是预设可执行候选，非系统自主发明。六节点依赖图来自本仓库真实公开数据实验，不是作者 473 节点生产日志；  研究自动化 依赖约束历史回放 Agent 运行流程与自进化：改的是哪一层 AgentX-Model 为什么需要把一次研究选择与后续真实实验串起来？ 自动研究要决定下一步试什么，再由实现和评测获得新证据，不能只持续生成方案文本。该工作通过研究与模型执行角色衔接提案，使搜索历史反映实际试过的候选。历史 replay 只能重放已有结果的揭示与选择，不能证明这些训练实验在本地重新发生。 教学例：研究者提出换损失函数，执行者训练后才返回结果；重放旧日志时也应等选中该候选后揭示分数，不能提前偷看未来。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-agentx-model-replay-82b929d4" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-026d2b5abf0f0211">AgentX-Model 为什么需要把一次研究选择与后续真实实验串起来？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx-model-replay">Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>自动研究要决定下一步试什么，再由实现和评测获得新证据，不能只持续生成方案文本。该工作通过研究与模型执行角色衔接提案，使搜索历史反映实际试过的候选。历史 replay 只能重放已有结果的揭示与选择，不能证明这些训练实验在本地重新发生。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：研究者提出换损失函数，执行者训练后才返回结果；重放旧日志时也应等选中该候选后揭示分数，不能提前偷看未来。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.30001">原论文</a> · <a href="../../../../agent-research/2609.30001-agentx-model/">实现解读</a> · <a href="#qa-026d2b5abf0f0211">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx-model-replay" data-paper-title="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems Agent Kuaishou 2026-09-24 早期 AgentX 关注从研究构想到实现、评估的单次闭环；AgentX-Model 追问一次实验之后如何决定下一次做什么。Research Agent 负责跨论文和实验路径提出、独立审查研究问题；Model Agent 接收获批提案，在固定业务输入与预测任务下多轮改代码、训练、测量，并返回中间最佳实现、负结果和未解问题。两者通过提案而非共享完整工作日志衔接。 本地保真度：公开数据机制验证（concept demo）。本地保真度：公开数据机制验证（concept demo）。执行了双角色提案/审查/调查接口、四类动作和带依赖的结果盲回放；角色由确定性规则驱动，实验图由 MovieLens-1M 上实际训练的六个轻量模型节点组成。它不是论文的私有 473 节点历史图、LLM Agent 系统或线上 A/B 复现。本地两个“Agent”是有隔离接口的确定性执行角色，而非论文使用的 Pi/Claude Code/GLM、独立 LLM 审查或自动编程；模型变种也是预设可执行候选，非系统自主发明。六节点依赖图来自本仓库真实公开数据实验，不是作者 473 节点生产日志；  研究自动化 依赖约束历史回放 Agent 运行流程与自进化：改的是哪一层 Research Agent 与 Model Agent 为什么通过提案衔接，而不是共享完整实验日志？ 提案明确研究问题、约束和获批方向，模型实现侧再在固定业务输入与预测任务下多轮试验，减少两侧上下文相互淹没。返回中间最佳、负结果与未解问题支持下一研究决策；衔接的是证据化研究接口，不是只报最后一个漂亮分数。 例如研究侧提出检验长历史压缩假设，模型侧反馈最佳版本及失效条件，研究者据此决定下一假设，无需读每次编译输出。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-900b22adccd50c90">Research Agent 与 Model Agent 为什么通过提案衔接，而不是共享完整实验日志？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx-model-replay">Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>提案明确研究问题、约束和获批方向，模型实现侧再在固定业务输入与预测任务下多轮试验，减少两侧上下文相互淹没。返回中间最佳、负结果与未解问题支持下一研究决策；衔接的是证据化研究接口，不是只报最后一个漂亮分数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如研究侧提出检验长历史压缩假设，模型侧反馈最佳版本及失效条件，研究者据此决定下一假设，无需读每次编译输出。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.30001">原论文</a> · <a href="../../../../agent-research/2609.30001-agentx-model/">实现解读</a> · <a href="#qa-900b22adccd50c90">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx-model-replay" data-paper-title="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems Agent Kuaishou 2026-09-24 早期 AgentX 关注从研究构想到实现、评估的单次闭环；AgentX-Model 追问一次实验之后如何决定下一次做什么。Research Agent 负责跨论文和实验路径提出、独立审查研究问题；Model Agent 接收获批提案，在固定业务输入与预测任务下多轮改代码、训练、测量，并返回中间最佳实现、负结果和未解问题。两者通过提案而非共享完整工作日志衔接。 本地保真度：公开数据机制验证（concept demo）。本地保真度：公开数据机制验证（concept demo）。执行了双角色提案/审查/调查接口、四类动作和带依赖的结果盲回放；角色由确定性规则驱动，实验图由 MovieLens-1M 上实际训练的六个轻量模型节点组成。它不是论文的私有 473 节点历史图、LLM Agent 系统或线上 A/B 复现。本地两个“Agent”是有隔离接口的确定性执行角色，而非论文使用的 Pi/Claude Code/GLM、独立 LLM 审查或自动编程；模型变种也是预设可执行候选，非系统自主发明。六节点依赖图来自本仓库真实公开数据实验，不是作者 473 节点生产日志；  研究自动化 依赖约束历史回放 Agent 运行流程与自进化：改的是哪一层 相对父节点提升与刷新整条祖先路径最佳为什么不同？ 若父节点曾退化，子实验恢复一部分即可得到正增量，却未超过更早冠军。同时计算父差与可比祖先差避免把恢复宣传为新突破；Diagnose 主要降低不确定性，也不应与涨 AUC 的行动按同一即时目标排序。 例如祖先 AUC .80、父本 .75、子本 .78，子比父涨 .03，但仍比路径最佳低 .02，两个事实应同时保留。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-24e0589e2f1f44db">相对父节点提升与刷新整条祖先路径最佳为什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx-model-replay">Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>若父节点曾退化，子实验恢复一部分即可得到正增量，却未超过更早冠军。同时计算父差与可比祖先差避免把恢复宣传为新突破；Diagnose 主要降低不确定性，也不应与涨 AUC 的行动按同一即时目标排序。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如祖先 AUC .80、父本 .75、子本 .78，子比父涨 .03，但仍比路径最佳低 .02，两个事实应同时保留。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.30001">原论文</a> · <a href="../../../../agent-research/2609.30001-agentx-model/">实现解读</a> · <a href="#qa-24e0589e2f1f44db">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx-model-replay" data-paper-title="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems Agent Kuaishou 2026-09-24 早期 AgentX 关注从研究构想到实现、评估的单次闭环；AgentX-Model 追问一次实验之后如何决定下一次做什么。Research Agent 负责跨论文和实验路径提出、独立审查研究问题；Model Agent 接收获批提案，在固定业务输入与预测任务下多轮改代码、训练、测量，并返回中间最佳实现、负结果和未解问题。两者通过提案而非共享完整工作日志衔接。 本地保真度：公开数据机制验证（concept demo）。本地保真度：公开数据机制验证（concept demo）。执行了双角色提案/审查/调查接口、四类动作和带依赖的结果盲回放；角色由确定性规则驱动，实验图由 MovieLens-1M 上实际训练的六个轻量模型节点组成。它不是论文的私有 473 节点历史图、LLM Agent 系统或线上 A/B 复现。本地两个“Agent”是有隔离接口的确定性执行角色，而非论文使用的 Pi/Claude Code/GLM、独立 LLM 审查或自动编程；模型变种也是预设可执行候选，非系统自主发明。六节点依赖图来自本仓库真实公开数据实验，不是作者 473 节点生产日志；  研究自动化 依赖约束历史回放 Agent 运行流程与自进化：改的是哪一层 历史 replay 的候选结果何时揭示，本地数据如何避免未来泄露？ 只有父实验已选才能选子节点，候选结果选中后才揭示；MovieLens 按时间留后两交互验证测试，训练统计不读未来，champion 只看 validation。规则选择器与逻辑回归 replay 不冒充论文 LLM 研究 Agent，更不复刻线上 A/B。 例如未选择的另一个分支即使记录里成绩很高，也不能让 selector 提前读取来决定下一步，否则变成未来指标 oracle。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-9e537d66be10432b">历史 replay 的候选结果何时揭示，本地数据如何避免未来泄露？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx-model-replay">Advancing Model Research in AgentX: Long-Horizon Autonomy for Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>只有父实验已选才能选子节点，候选结果选中后才揭示；MovieLens 按时间留后两交互验证测试，训练统计不读未来，champion 只看 validation。规则选择器与逻辑回归 replay 不冒充论文 LLM 研究 Agent，更不复刻线上 A/B。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如未选择的另一个分支即使记录里成绩很高，也不能让 selector 提前读取来决定下一步，否则变成未来指标 oracle。</p>
<p class="ar-learning-sources">依据：本地复现、可执行路径与防泄漏边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.30001">原论文</a> · <a href="../../../../agent-research/2609.30001-agentx-model/">实现解读</a> · <a href="#qa-9e537d66be10432b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-two" data-paper-title="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI Agent Google Cloud AI Research 2026-09-17 ScientistTwo 面向给定科学问题的持续研究：先提炼已有方法局限，再生成并筛选新颖想法；在复现的子集基线上做工程迭代，只有被判为 Good 的想法才升到全量 benchmark。新一轮想法同时利用成功与失败日志，并加入尚未尝试的高新颖度种子，避免只围绕早期赢家局部搜索。通过全量验证后，系统还执行消融、严格结果比较、论文写作、补充实验式 rebuttal 和 meta-review。结构变简单或审稿意见被回应，并不自动证明方法更好； 固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。诊断用明示的固定回调真值表，seed 只扰动种子输入顺序。L1 CPU 控制合同，不是完整自主科学家。本地不运行 LLM、编写或执行科研代码、判断新颖性、评价方法有效性或生成论文；所有这些行为都是外部接口。固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。这是 CPU 控制语义，不是可执行的科研 Agent、语义 critic、novelty checker 或实验平台。未实现自动文献检索、代码修复、结果多指标比较、消融设计、LLM 写作、真实 rebuttal 实验或完整 meta-review；  科学研究 Agent 有界评审与证据驱动研究控制 Agent 运行流程与自进化：改的是哪一层 ScientistTwo的想法在子集上被判为Good，为什么还不能算一次成功科研产物？ 子集用于低成本筛选，相对复现的子集基线判断是否值得升阶。全量benchmark有独立实验与critic，仍可失败或需要工程修改；本地升阶门保留这些判定，不把subset Good自动复制成full Good。 教学例：一个方法在短序列子集更快，但全量长序列显存溢出；它可以获准全量验证，却不能凭子集结果被写成全benchmark成功。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-scientist-two-021c7e34" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-14562af5fd2ad2cf">ScientistTwo的想法在子集上被判为Good，为什么还不能算一次成功科研产物？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-two">ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>子集用于低成本筛选，相对复现的子集基线判断是否值得升阶。全量benchmark有独立实验与critic，仍可失败或需要工程修改；本地升阶门保留这些判定，不把subset Good自动复制成full Good。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个方法在短序列子集更快，但全量长序列显存溢出；它可以获准全量验证，却不能凭子集结果被写成全benchmark成功。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.19644">原论文</a> · <a href="../../../../agent-research/2609.19644-scientist-two/">实现解读</a> · <a href="#qa-14562af5fd2ad2cf">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-two" data-paper-title="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI Agent Google Cloud AI Research 2026-09-17 ScientistTwo 面向给定科学问题的持续研究：先提炼已有方法局限，再生成并筛选新颖想法；在复现的子集基线上做工程迭代，只有被判为 Good 的想法才升到全量 benchmark。新一轮想法同时利用成功与失败日志，并加入尚未尝试的高新颖度种子，避免只围绕早期赢家局部搜索。通过全量验证后，系统还执行消融、严格结果比较、论文写作、补充实验式 rebuttal 和 meta-review。结构变简单或审稿意见被回应，并不自动证明方法更好； 固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。诊断用明示的固定回调真值表，seed 只扰动种子输入顺序。L1 CPU 控制合同，不是完整自主科学家。本地不运行 LLM、编写或执行科研代码、判断新颖性、评价方法有效性或生成论文；所有这些行为都是外部接口。固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。这是 CPU 控制语义，不是可执行的科研 Agent、语义 critic、novelty checker 或实验平台。未实现自动文献检索、代码修复、结果多指标比较、消融设计、LLM 写作、真实 rebuttal 实验或完整 meta-review；  科学研究 Agent 有界评审与证据驱动研究控制 Agent 运行流程与自进化：改的是哪一层 ScientistTwo为什么给Idea Evolver传入失败历史，又加入没有试过的种子？ 失败日志能定位无效假设和工程边界，删掉它们会使进化反复犯同类错误。只围绕成功种子又容易局部最优，所以每轮把历史驱动提案和按外部novelty排序的未试seed合并；本地不替代语义novelty判断。 教学例：早期想法都依赖慢检索，失败日志说明瓶颈在I/O；新提案可以针对缓存，同时仍测试一个完全不同的无检索种子，而不是只改变旧方案参数。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-e658d51865a6c4c4">ScientistTwo为什么给Idea Evolver传入失败历史，又加入没有试过的种子？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-two">ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>失败日志能定位无效假设和工程边界，删掉它们会使进化反复犯同类错误。只围绕成功种子又容易局部最优，所以每轮把历史驱动提案和按外部novelty排序的未试seed合并；本地不替代语义novelty判断。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：早期想法都依赖慢检索，失败日志说明瓶颈在I/O；新提案可以针对缓存，同时仍测试一个完全不同的无检索种子，而不是只改变旧方案参数。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.19644">原论文</a> · <a href="../../../../agent-research/2609.19644-scientist-two/">实现解读</a> · <a href="#qa-e658d51865a6c4c4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-two" data-paper-title="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI Agent Google Cloud AI Research 2026-09-17 ScientistTwo 面向给定科学问题的持续研究：先提炼已有方法局限，再生成并筛选新颖想法；在复现的子集基线上做工程迭代，只有被判为 Good 的想法才升到全量 benchmark。新一轮想法同时利用成功与失败日志，并加入尚未尝试的高新颖度种子，避免只围绕早期赢家局部搜索。通过全量验证后，系统还执行消融、严格结果比较、论文写作、补充实验式 rebuttal 和 meta-review。结构变简单或审稿意见被回应，并不自动证明方法更好； 固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。诊断用明示的固定回调真值表，seed 只扰动种子输入顺序。L1 CPU 控制合同，不是完整自主科学家。本地不运行 LLM、编写或执行科研代码、判断新颖性、评价方法有效性或生成论文；所有这些行为都是外部接口。固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。这是 CPU 控制语义，不是可执行的科研 Agent、语义 critic、novelty checker 或实验平台。未实现自动文献检索、代码修复、结果多指标比较、消融设计、LLM 写作、真实 rebuttal 实验或完整 meta-review；  科学研究 Agent 有界评审与证据驱动研究控制 Agent 运行流程与自进化：改的是哪一层 ScientistTwo的消融和review循环能否替代ScientistOne的证据完整性审计？ 不能。前者安排怎样补实验、改方法和写论文；后者核对分数复算、规则、引文与方法代码一致性。一个外部review给高分或strict comparator返回true，仍可能建立在不真实的日志或错误语义上；控制通过不是证据正确。 教学例：rebuttal把抄来的分数写进更漂亮的表格并获高评审分，仍未通过独立执行和来源核验；多一次写作循环不会使该分数真实。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-e7bfa4bb4017a5b0">ScientistTwo的消融和review循环能否替代ScientistOne的证据完整性审计？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-two">ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。前者安排怎样补实验、改方法和写论文；后者核对分数复算、规则、引文与方法代码一致性。一个外部review给高分或strict comparator返回true，仍可能建立在不真实的日志或错误语义上；控制通过不是证据正确。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：rebuttal把抄来的分数写进更漂亮的表格并获高评审分，仍未通过独立执行和来源核验；多一次写作循环不会使该分数真实。</p>
<p class="ar-learning-sources">依据：背景与主要改动、数据协议与代码映射、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.19644">原论文</a> · <a href="../../../../agent-research/2609.19644-scientist-two/">实现解读</a> · <a href="#qa-e7bfa4bb4017a5b0">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-two" data-paper-title="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI Agent Google Cloud AI Research 2026-09-17 ScientistTwo 面向给定科学问题的持续研究：先提炼已有方法局限，再生成并筛选新颖想法；在复现的子集基线上做工程迭代，只有被判为 Good 的想法才升到全量 benchmark。新一轮想法同时利用成功与失败日志，并加入尚未尝试的高新颖度种子，避免只围绕早期赢家局部搜索。通过全量验证后，系统还执行消融、严格结果比较、论文写作、补充实验式 rebuttal 和 meta-review。结构变简单或审稿意见被回应，并不自动证明方法更好； 固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。诊断用明示的固定回调真值表，seed 只扰动种子输入顺序。L1 CPU 控制合同，不是完整自主科学家。本地不运行 LLM、编写或执行科研代码、判断新颖性、评价方法有效性或生成论文；所有这些行为都是外部接口。固定回调只验证状态与预算，完整研究实验成本过高，不复现（审查 DONE）。这是 CPU 控制语义，不是可执行的科研 Agent、语义 critic、novelty checker 或实验平台。未实现自动文献检索、代码修复、结果多指标比较、消融设计、LLM 写作、真实 rebuttal 实验或完整 meta-review；  科学研究 Agent 有界评审与证据驱动研究控制 Agent 运行流程与自进化：改的是哪一层 Fig.4最后一轮critic要求refine，为什么本地仍返回exhausted而不是返回修改后的candidate？ 原文伪代码只有accept分支能返回成功；最后refine虽被调用，但没有剩余critic槽确认其有效。返回修改产物为成功会绕过判据。review_rebuttal还明确在无复审槽时不再生成未复审稿，两个函数的计费单位及约定都写清楚。 教学例：只允许一次critic，旧代码被要求修复后得到新代码；新代码还没被评价，不能因refine函数返回了对象就假定bug修好。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-18fba17b4de22180">Fig.4最后一轮critic要求refine，为什么本地仍返回exhausted而不是返回修改后的candidate？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-two">ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>原文伪代码只有accept分支能返回成功；最后refine虽被调用，但没有剩余critic槽确认其有效。返回修改产物为成功会绕过判据。review_rebuttal还明确在无复审槽时不再生成未复审稿，两个函数的计费单位及约定都写清楚。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：只允许一次critic，旧代码被要求修复后得到新代码；新代码还没被评价，不能因refine函数返回了对象就假定bug修好。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射、结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.19644">原论文</a> · <a href="../../../../agent-research/2609.19644-scientist-two/">实现解读</a> · <a href="#qa-18fba17b4de22180">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciencebuddy" data-paper-title="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents Agent Gen-Verse research collaboration 2026-09-15 内层递归演化交互 harness，外层用成功轨迹更新科学 Agent 策略。本地 reference kernel 保留决定性门控、权重或状态转换，并输出可审计中间量，以便与相邻方法在统一预算下比较。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行双层状态更新；没有连接真实实验室环境。本地执行双层状态更新；没有连接真实实验室环境。三种子结果见 metrics/mechanism-seeds42-44.json。统一 receipt 标记 diagnostic_only=true，不会被公开看板当成完整能力提升。  科学 Agent 递归自进化 Agent 运行流程与自进化：改的是哪一层 ScienceBuddy 为什么把科学任务中的工具交互和策略学习放在同一持续过程里？ 科学任务常需要提出动作、使用工具、解释观察并调整后续方案，固定一次提示难以覆盖不断出现的反馈。ScienceBuddy 研究工作流程与策略如何在这种交互中共同改进。两个层面的变化要分别追踪，模拟状态更新不能替代真实科学环境或模型训练证据。 教学例：检索发现原假设缺少证据后，流程可改为先核查来源；策略是否真正学会这种判断，还需要后续实际任务验证。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-sciencebuddy-cd9b47fe" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-c3463aea1843b4ca">ScienceBuddy 为什么把科学任务中的工具交互和策略学习放在同一持续过程里？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciencebuddy">ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Gen-Verse research collaboration</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>科学任务常需要提出动作、使用工具、解释观察并调整后续方案，固定一次提示难以覆盖不断出现的反馈。ScienceBuddy 研究工作流程与策略如何在这种交互中共同改进。两个层面的变化要分别追踪，模拟状态更新不能替代真实科学环境或模型训练证据。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：检索发现原假设缺少证据后，流程可改为先核查来源；策略是否真正学会这种判断，还需要后续实际任务验证。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.17523">原论文</a> · <a href="../../../../agent-research/2609.17523-sciencebuddy/">实现解读</a> · <a href="#qa-c3463aea1843b4ca">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciencebuddy" data-paper-title="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents Agent Gen-Verse research collaboration 2026-09-15 内层递归演化交互 harness，外层用成功轨迹更新科学 Agent 策略。本地 reference kernel 保留决定性门控、权重或状态转换，并输出可审计中间量，以便与相邻方法在统一预算下比较。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行双层状态更新；没有连接真实实验室环境。本地执行双层状态更新；没有连接真实实验室环境。三种子结果见 metrics/mechanism-seeds42-44.json。统一 receipt 标记 diagnostic_only=true，不会被公开看板当成完整能力提升。  科学 Agent 递归自进化 Agent 运行流程与自进化：改的是哪一层 内层演化 harness、外层更新策略，为什么不能简化成同一轮反复改 prompt？ 两层修改对象不同：内层优化交互方式，外层利用成功执行轨迹改变科学 Agent 的参数策略，后者又影响下一轮内层搜索。只有真实执行、筛选和训练组成闭环，才体现递归中的递归；参考门控函数或合成统计不能替代这些模型与环境过程。 例如先找到更好的实验检查流程，再用其成功轨迹训练 Agent，使之后更会使用该流程；仅把提示重写三遍没有第二层更新。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-83f78a9174f9ee29">内层演化 harness、外层更新策略，为什么不能简化成同一轮反复改 prompt？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciencebuddy">ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Gen-Verse research collaboration</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>两层修改对象不同：内层优化交互方式，外层利用成功执行轨迹改变科学 Agent 的参数策略，后者又影响下一轮内层搜索。只有真实执行、筛选和训练组成闭环，才体现递归中的递归；参考门控函数或合成统计不能替代这些模型与环境过程。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如先找到更好的实验检查流程，再用其成功轨迹训练 Agent，使之后更会使用该流程；仅把提示重写三遍没有第二层更新。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.17523">原论文</a> · <a href="../../../../agent-research/2609.17523-sciencebuddy/">实现解读</a> · <a href="#qa-83f78a9174f9ee29">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciencebuddy" data-paper-title="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents Agent Gen-Verse research collaboration 2026-09-15 内层递归演化交互 harness，外层用成功轨迹更新科学 Agent 策略。本地 reference kernel 保留决定性门控、权重或状态转换，并输出可审计中间量，以便与相邻方法在统一预算下比较。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行双层状态更新；没有连接真实实验室环境。本地执行双层状态更新；没有连接真实实验室环境。三种子结果见 metrics/mechanism-seeds42-44.json。统一 receipt 标记 diagnostic_only=true，不会被公开看板当成完整能力提升。  科学 Agent 递归自进化 Agent 运行流程与自进化：改的是哪一层 双层反馈相比固定 harness 的单层训练可能带来什么取舍？ 双层可同时改善数据产生方式与策略，但两侧都变会增加归因与非平稳性，需分别记录版本、轨迹来源和更新。固定 harness 较易控制却可能限制探索；机制比较不能代替科学任务能力与真实实验结果。 例如外层成绩上升可能来自更强工具反馈，也可能来自新参数，若版本不记录，就难判断哪一层贡献。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-ec29bbe804bbe212">双层反馈相比固定 harness 的单层训练可能带来什么取舍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciencebuddy">ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Gen-Verse research collaboration</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>双层可同时改善数据产生方式与策略，但两侧都变会增加归因与非平稳性，需分别记录版本、轨迹来源和更新。固定 harness 较易控制却可能限制探索；机制比较不能代替科学任务能力与真实实验结果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如外层成绩上升可能来自更强工具反馈，也可能来自新参数，若版本不记录，就难判断哪一层贡献。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.17523">原论文</a> · <a href="../../../../agent-research/2609.17523-sciencebuddy/">实现解读</a> · <a href="#qa-ec29bbe804bbe212">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:sciencebuddy" data-paper-title="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents Agent Gen-Verse research collaboration 2026-09-15 内层递归演化交互 harness，外层用成功轨迹更新科学 Agent 策略。本地 reference kernel 保留决定性门控、权重或状态转换，并输出可审计中间量，以便与相邻方法在统一预算下比较。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行双层状态更新；没有连接真实实验室环境。本地执行双层状态更新；没有连接真实实验室环境。三种子结果见 metrics/mechanism-seeds42-44.json。统一 receipt 标记 diagnostic_only=true，不会被公开看板当成完整能力提升。  科学 Agent 递归自进化 Agent 运行流程与自进化：改的是哪一层 本地 double-state reference 是否包含实验室和真实科学策略学习？ 不包含。本地只执行双层状态更新与门控 reference，没有真实实验室环境、完整科学任务或论文规模训练。三 seed 中间量能验证分支和信息流，不是可复制的科学发现成功率，也不能按状态更新次数声称递归学习已完整验证。 例如计数显示内层改两次、外层更新一次，只说明控制状态发生变化，没有真实轨迹和梯度就不足以证明策略学会任务。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-04bf786ad243175c">本地 double-state reference 是否包含实验室和真实科学策略学习？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Asciencebuddy">ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Gen-Verse research collaboration</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不包含。本地只执行双层状态更新与门控 reference，没有真实实验室环境、完整科学任务或论文规模训练。三 seed 中间量能验证分支和信息流，不是可复制的科学发现成功率，也不能按状态更新次数声称递归学习已完整验证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如计数显示内层改两次、外层更新一次，只说明控制状态发生变化，没有真实轨迹和梯度就不足以证明策略学会任务。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.17523">原论文</a> · <a href="../../../../agent-research/2609.17523-sciencebuddy/">实现解读</a> · <a href="#qa-04bf786ad243175c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stellar-colosseum" data-paper-title="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science Agent Google Research 2026-09-14 长证明失败不仅是单步推理不够好，还可能路线不成熟、子问题假设不匹配、跨节依赖循环，或把已被攻击的结论传下去。Colosseum先探索策略，经readiness gate确定路线能否支持稳定的证明结构，再分解为依赖DAG；独立节并行求解，局部失败重试，完整文档再全局核查，必要时重新探索。每阶段也不是单模型一次生成：候选和针对它的falsification记录成对进入树综合。每个综合节点独立随机抽取若干不同输入，组间可重叠而非分区；综合保留冲突和反驳，不按票数把异议平均掉。 完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。review_only：历史Google高优先补漏，仅资料收录。完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。仅固定v1资料、成本、原图和双语学习内容，没有语义策略器、readiness gate模型、证明grader、Long Proof运行时、Codeforces执行器或TCS-Bench接入。无runtime、能力metrics或GPU收据。  Harness 与自我改进 多Agent长程科学研究 Agent 运行流程与自进化：改的是哪一层 readiness gate通过是否表示证明已经正确？ 不是。它只表示路线足够稳定，未解决命题能明确分给证明小节。局部结果和拼接全文还要分别复核，严重策略缺陷应回到探索而不是强行续写。 教学例：知道需要证明哪条lemma不等于已证明它，更不等于它的前提可被下游直接引用。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-stellar-colosseum-8449360f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-02048153a50d509e">readiness gate通过是否表示证明已经正确？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astellar-colosseum">Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。它只表示路线足够稳定，未解决命题能明确分给证明小节。局部结果和拼接全文还要分别复核，严重策略缺陷应回到探索而不是强行续写。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：知道需要证明哪条lemma不等于已证明它，更不等于它的前提可被下游直接引用。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.15983v1">原论文</a> · <a href="../../../../agent-research/2609.15983-stellar-colosseum/">实现解读</a> · <a href="#qa-02048153a50d509e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stellar-colosseum" data-paper-title="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science Agent Google Research 2026-09-14 长证明失败不仅是单步推理不够好，还可能路线不成熟、子问题假设不匹配、跨节依赖循环，或把已被攻击的结论传下去。Colosseum先探索策略，经readiness gate确定路线能否支持稳定的证明结构，再分解为依赖DAG；独立节并行求解，局部失败重试，完整文档再全局核查，必要时重新探索。每阶段也不是单模型一次生成：候选和针对它的falsification记录成对进入树综合。每个综合节点独立随机抽取若干不同输入，组间可重叠而非分区；综合保留冲突和反驳，不按票数把异议平均掉。 完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。review_only：历史Google高优先补漏，仅资料收录。完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。仅固定v1资料、成本、原图和双语学习内容，没有语义策略器、readiness gate模型、证明grader、Long Proof运行时、Codeforces执行器或TCS-Bench接入。无runtime、能力metrics或GPU收据。  Harness 与自我改进 多Agent长程科学研究 Agent 运行流程与自进化：改的是哪一层 候选树综合是把样本分组后多数投票吗？ 不是。每节点组内无放回，组间独立可重叠；输入保留候选及其反驳。语义综合可修补或保留冲突，明确致命缺陷不能被多数模糊认可压掉。 教学例：一个反例足以推翻定理，即使另外五个模型说看起来没问题。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-d663e8f2a687793c">候选树综合是把样本分组后多数投票吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astellar-colosseum">Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。每节点组内无放回，组间独立可重叠；输入保留候选及其反驳。语义综合可修补或保留冲突，明确致命缺陷不能被多数模糊认可压掉。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个反例足以推翻定理，即使另外五个模型说看起来没问题。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.15983v1">原论文</a> · <a href="../../../../agent-research/2609.15983-stellar-colosseum/">实现解读</a> · <a href="#qa-d663e8f2a687793c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stellar-colosseum" data-paper-title="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science Agent Google Research 2026-09-14 长证明失败不仅是单步推理不够好，还可能路线不成熟、子问题假设不匹配、跨节依赖循环，或把已被攻击的结论传下去。Colosseum先探索策略，经readiness gate确定路线能否支持稳定的证明结构，再分解为依赖DAG；独立节并行求解，局部失败重试，完整文档再全局核查，必要时重新探索。每阶段也不是单模型一次生成：候选和针对它的falsification记录成对进入树综合。每个综合节点独立随机抽取若干不同输入，组间可重叠而非分区；综合保留冲突和反驳，不按票数把异议平均掉。 完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。review_only：历史Google高优先补漏，仅资料收录。完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。仅固定v1资料、成本、原图和双语学习内容，没有语义策略器、readiness gate模型、证明grader、Long Proof运行时、Codeforces执行器或TCS-Bench接入。无runtime、能力metrics或GPU收据。  Harness 与自我改进 多Agent长程科学研究 Agent 运行流程与自进化：改的是哪一层 Stellar Colosseum和ScientistTwo的全局核查可以统一成success字段吗？ 不应。前者核对证明假设、跨节依赖和目标结论，后者组织子集／全量实验、消融和评审。两者都需外部语义判断，但判断对象与充分证据不同。 教学例：benchmark均分提高不能证明数学引理，证明无矛盾也不能替代真实实验对照。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-c2c32ed8b03c31e4">Stellar Colosseum和ScientistTwo的全局核查可以统一成success字段吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astellar-colosseum">Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不应。前者核对证明假设、跨节依赖和目标结论，后者组织子集／全量实验、消融和评审。两者都需外部语义判断，但判断对象与充分证据不同。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：benchmark均分提高不能证明数学引理，证明无矛盾也不能替代真实实验对照。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.15983v1">原论文</a> · <a href="../../../../agent-research/2609.15983-stellar-colosseum/">实现解读</a> · <a href="#qa-c2c32ed8b03c31e4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:stellar-colosseum" data-paper-title="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science Agent Google Research 2026-09-14 长证明失败不仅是单步推理不够好，还可能路线不成熟、子问题假设不匹配、跨节依赖循环，或把已被攻击的结论传下去。Colosseum先探索策略，经readiness gate确定路线能否支持稳定的证明结构，再分解为依赖DAG；独立节并行求解，局部失败重试，完整文档再全局核查，必要时重新探索。每阶段也不是单模型一次生成：候选和针对它的falsification记录成对进入树综合。每个综合节点独立随机抽取若干不同输入，组间可重叠而非分区；综合保留冲突和反驳，不按票数把异议平均掉。 完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。review_only：历史Google高优先补漏，仅资料收录。完整语义研究实验成本过高，不复现（审查 DONE），不以通用tree／DAG组件冒充证明能力。仅固定v1资料、成本、原图和双语学习内容，没有语义策略器、readiness gate模型、证明grader、Long Proof运行时、Codeforces执行器或TCS-Bench接入。无runtime、能力metrics或GPU收据。  Harness 与自我改进 多Agent长程科学研究 Agent 运行流程与自进化：改的是哪一层 71.0%与oracle77.3%为什么必须分开，参考proof能给选择器吗？ 71.0%来自8次critique的可执行选路；77.3%只是假设知道两套候选谁正确的上界。参考proof仅供最终grader，若给actor或选择器就把oracle上界伪装成真实能力。 教学例：不知道答案时选候选，与事后看gold挑正确那条，是不同评测协议。 2026-11-15">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-92f626d83f8f2223">71.0%与oracle77.3%为什么必须分开，参考proof能给选择器吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Astellar-colosseum">Stellar Colosseum: A Many-Agent Harness for Long-Horizon Research in Mathematics and Theoretical Computer Science</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-15 · Google Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>71.0%来自8次critique的可执行选路；77.3%只是假设知道两套候选谁正确的上界。参考proof仅供最终grader，若给actor或选择器就把oracle上界伪装成真实能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：不知道答案时选候选，与事后看gold挑正确那条，是不同评测协议。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.15983v1">原论文</a> · <a href="../../../../agent-research/2609.15983-stellar-colosseum/">实现解读</a> · <a href="#qa-92f626d83f8f2223">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:cobra-skills" data-paper-title="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization Agent The Chinese University of Hong Kong, Shenzhen 2026-09-10 把技能优化视为动态候选空间中的预算化 contextual bandit，优先评估高收益或高信息量技能，再依据执行反馈演化。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  技能进化 Contextual bandit Agent 运行流程与自进化：改的是哪一层 技能候选持续增长时，COBRA-Skills 为什么不能给每个候选同样多的试验机会？ 评估技能会消耗任务执行预算，候选数量与质量又会随演化变化，平均分配可能浪费在明显无用或重复的条目上。COBRA-Skills 研究结合当前上下文和已见反馈安排试验，使有限预算更有针对性。选择器只能利用已获得证据，不能把未执行候选的效果当成已知。 教学例：十份相似技能已有多次失败记录，新生成的一份可能仍值得少量探索；预算不够时，全部各跑百次并不可行。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-cobra-skills-f91c343f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-1c56fd2f44841929">技能候选持续增长时，COBRA-Skills 为什么不能给每个候选同样多的试验机会？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acobra-skills">COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · The Chinese University of Hong Kong, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>评估技能会消耗任务执行预算，候选数量与质量又会随演化变化，平均分配可能浪费在明显无用或重复的条目上。COBRA-Skills 研究结合当前上下文和已见反馈安排试验，使有限预算更有针对性。选择器只能利用已获得证据，不能把未执行候选的效果当成已知。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：十份相似技能已有多次失败记录，新生成的一份可能仍值得少量探索；预算不够时，全部各跑百次并不可行。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式或操作；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11682">原论文</a> · <a href="../../../../agent-research/2609.11682-cobra-skills/">实现解读</a> · <a href="#qa-1c56fd2f44841929">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:cobra-skills" data-paper-title="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization Agent The Chinese University of Hong Kong, Shenzhen 2026-09-10 把技能优化视为动态候选空间中的预算化 contextual bandit，优先评估高收益或高信息量技能，再依据执行反馈演化。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  技能进化 Contextual bandit Agent 运行流程与自进化：改的是哪一层 动态技能候选为什么适合预算化 contextual bandit，而不是只按历史最高分排序？ 技能收益依赖当前任务，新增或修订候选又缺乏历史数据。上下文 bandit 在利用已知高收益与探索高信息量候选之间分配评测预算，再用真实反馈演化；仅看历史最高值会偏向早期幸运技能，忽略新任务条件和未评候选的不确定性。 例如旧技能擅长文件操作，新任务转向网页，多给新候选少量试验可能比持续验证旧冠军更有信息价值。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-0f97cc70d3ab4160">动态技能候选为什么适合预算化 contextual bandit，而不是只按历史最高分排序？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acobra-skills">COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · The Chinese University of Hong Kong, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>技能收益依赖当前任务，新增或修订候选又缺乏历史数据。上下文 bandit 在利用已知高收益与探索高信息量候选之间分配评测预算，再用真实反馈演化；仅看历史最高值会偏向早期幸运技能，忽略新任务条件和未评候选的不确定性。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如旧技能擅长文件操作，新任务转向网页，多给新候选少量试验可能比持续验证旧冠军更有信息价值。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式或操作；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11682">原论文</a> · <a href="../../../../agent-research/2609.11682-cobra-skills/">实现解读</a> · <a href="#qa-0f97cc70d3ab4160">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:cobra-skills" data-paper-title="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization Agent The Chinese University of Hong Kong, Shenzhen 2026-09-10 把技能优化视为动态候选空间中的预算化 contextual bandit，优先评估高收益或高信息量技能，再依据执行反馈演化。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  技能进化 Contextual bandit Agent 运行流程与自进化：改的是哪一层 提出一个技能变体与获得它的执行收益，为什么应分成两个证据阶段？ 提案根据已有经验生成可能更好的行为描述，尚未说明它在当前任务有效；执行评估才产生可用于预算分配和后续演化的反馈。候选空间可动态扩展，但加入集合不等于获得正奖励。COBRA-Skills 的 bandit 选择需要区分已测收益和未测不确定性，不能用提案自评补齐结果。 教学例：新技能写得更详细，可先安排试验；只有任务真实执行后才知道它是否帮助，而不能直接把“预计改进”当作成功样本。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-dd3c458ed7ccbf9b">提出一个技能变体与获得它的执行收益，为什么应分成两个证据阶段？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acobra-skills">COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · The Chinese University of Hong Kong, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>提案根据已有经验生成可能更好的行为描述，尚未说明它在当前任务有效；执行评估才产生可用于预算分配和后续演化的反馈。候选空间可动态扩展，但加入集合不等于获得正奖励。COBRA-Skills 的 bandit 选择需要区分已测收益和未测不确定性，不能用提案自评补齐结果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：新技能写得更详细，可先安排试验；只有任务真实执行后才知道它是否帮助，而不能直接把“预计改进”当作成功样本。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式或操作；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11682">原论文</a> · <a href="../../../../agent-research/2609.11682-cobra-skills/">实现解读</a> · <a href="#qa-dd3c458ed7ccbf9b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:cobra-skills" data-paper-title="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization Agent The Chinese University of Hong Kong, Shenzhen 2026-09-10 把技能优化视为动态候选空间中的预算化 contextual bandit，优先评估高收益或高信息量技能，再依据执行反馈演化。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。本地执行 contextual-UCB 分配和反馈接纳；没有调用外部 LLM 或六套真实环境。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  技能进化 Contextual bandit Agent 运行流程与自进化：改的是哪一层 本地 contextual-UCB 分配是否覆盖真实 LLM 技能演化？ 不覆盖。本地执行分配和反馈准入 reference，没有外部 LLM 或六套环境。候选 index、置信项和预算可独立检查，实际技能文本生成与任务执行尚未发生；不能把 fixture 反馈写成真实成本降低或 Agent 能力提升。 例如一个数值 arm 的 UCB 变大而被选中，仅验证 bandit 公式，没有证明对应自然语言技能在网页任务可执行。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-e657576f6a249149">本地 contextual-UCB 分配是否覆盖真实 LLM 技能演化？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acobra-skills">COBRA-Skills: Contextual Bandit-Guided Evolution for Agent Skill Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · The Chinese University of Hong Kong, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不覆盖。本地执行分配和反馈准入 reference，没有外部 LLM 或六套环境。候选 index、置信项和预算可独立检查，实际技能文本生成与任务执行尚未发生；不能把 fixture 反馈写成真实成本降低或 Agent 能力提升。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一个数值 arm 的 UCB 变大而被选中，仅验证 bandit 公式，没有证明对应自然语言技能在网页任务可执行。</p>
<p class="ar-learning-sources">依据：核心公式或操作、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11682">原论文</a> · <a href="../../../../agent-research/2609.11682-cobra-skills/">实现解读</a> · <a href="#qa-e657576f6a249149">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ecdysis" data-paper-title="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents Agent Chengdu Institute of Computer Applications, Chinese Academy of Sciences 2026-09-10 聚合跨任务重复失败以区分模型偶发错误和 harness 系统缺陷，再由 FDCR 多角色诊断形成修复规格。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  Harness 自进化 失败诊断 Agent 运行流程与自进化：改的是哪一层 Ecdysis 为什么先问失败来自模型偶发行为，还是来自运行流程的共同缺陷？ 相同 Agent 在不同任务出错，既可能是具体理解错误，也可能是工具包装、上下文或恢复流程反复制造问题。Ecdysis 研究从多次执行中找到可系统修复的 harness 缺陷，使改进针对共享原因。重复现象只是诊断线索，不能未经修复执行和验证就宣称问题已解决。 教学例：多题都因工具结果被截断而漏证据，可能是共享接口问题；只有一道题误读内容，则不应马上改所有任务的流程。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-ecdysis-3d533dc6" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-a195b04da4575d0d">Ecdysis 为什么先问失败来自模型偶发行为，还是来自运行流程的共同缺陷？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aecdysis">Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Chengdu Institute of Computer Applications, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>相同 Agent 在不同任务出错，既可能是具体理解错误，也可能是工具包装、上下文或恢复流程反复制造问题。Ecdysis 研究从多次执行中找到可系统修复的 harness 缺陷，使改进针对共享原因。重复现象只是诊断线索，不能未经修复执行和验证就宣称问题已解决。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：多题都因工具结果被截断而漏证据，可能是共享接口问题；只有一道题误读内容，则不应马上改所有任务的流程。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式或操作；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11677">原论文</a> · <a href="../../../../agent-research/2609.11677-ecdysis/">实现解读</a> · <a href="#qa-a195b04da4575d0d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ecdysis" data-paper-title="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents Agent Chengdu Institute of Computer Applications, Chinese Academy of Sciences 2026-09-10 聚合跨任务重复失败以区分模型偶发错误和 harness 系统缺陷，再由 FDCR 多角色诊断形成修复规格。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  Harness 自进化 失败诊断 Agent 运行流程与自进化：改的是哪一层 为什么同一种失败要跨任务聚合，才能判断是 harness 系统缺陷？ 单次出错可能来自模型随机性或特殊题意，重复出现的模式才更提示共同运行接口存在问题。多角色诊断把这些证据转成可验证修复规格，避免每遇一次失败就改全局框架；聚合相关性仍不是充分因果证明，修复后必须做受影响行为对照。 例如许多任务都因日志被截断而漏掉错误码，比单题猜错更支持检查输出接口；应针对截断机制修复而非泛泛换模型。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-bdf6583baffee7b9">为什么同一种失败要跨任务聚合，才能判断是 harness 系统缺陷？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aecdysis">Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Chengdu Institute of Computer Applications, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>单次出错可能来自模型随机性或特殊题意，重复出现的模式才更提示共同运行接口存在问题。多角色诊断把这些证据转成可验证修复规格，避免每遇一次失败就改全局框架；聚合相关性仍不是充分因果证明，修复后必须做受影响行为对照。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如许多任务都因日志被截断而漏掉错误码，比单题猜错更支持检查输出接口；应针对截断机制修复而非泛泛换模型。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式或操作；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11677">原论文</a> · <a href="../../../../agent-research/2609.11677-ecdysis/">实现解读</a> · <a href="#qa-bdf6583baffee7b9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ecdysis" data-paper-title="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents Agent Chengdu Institute of Computer Applications, Chinese Academy of Sciences 2026-09-10 聚合跨任务重复失败以区分模型偶发错误和 harness 系统缺陷，再由 FDCR 多角色诊断形成修复规格。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  Harness 自进化 失败诊断 Agent 运行流程与自进化：改的是哪一层 形成修复规格与直接执行 harness 补丁，分别处在改进链的哪一步？ FDCR 的多角色诊断把失败证据组织成可讨论的修复规格，说明应该改哪里和为何改；真正执行还需生成具体补丁、接入运行并验证后果。诊断输出不能冒充已修改系统，触发门或修复建议数量也不说明任务成功提升，本地 reference 尤其要保持这个证据边界。 教学例：规格指出“保留工具返回的错误字段”，代码是否真的修改并在后续任务生效，需要另行检查补丁和运行记录。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-cd6fec7b3d5c110c">形成修复规格与直接执行 harness 补丁，分别处在改进链的哪一步？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aecdysis">Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Chengdu Institute of Computer Applications, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>FDCR 的多角色诊断把失败证据组织成可讨论的修复规格，说明应该改哪里和为何改；真正执行还需生成具体补丁、接入运行并验证后果。诊断输出不能冒充已修改系统，触发门或修复建议数量也不说明任务成功提升，本地 reference 尤其要保持这个证据边界。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：规格指出“保留工具返回的错误字段”，代码是否真的修改并在后续任务生效，需要另行检查补丁和运行记录。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式或操作；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11677">原论文</a> · <a href="../../../../agent-research/2609.11677-ecdysis/">实现解读</a> · <a href="#qa-cd6fec7b3d5c110c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:ecdysis" data-paper-title="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents Agent Chengdu Institute of Computer Applications, Chinese Academy of Sciences 2026-09-10 聚合跨任务重复失败以区分模型偶发错误和 harness 系统缺陷，再由 FDCR 多角色诊断形成修复规格。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。本地只在公开 observation 上聚合失败签名和触发修复门；不生成或执行 harness 代码。三种子指标见 metrics/mechanism-seeds42-44.json。所有候选使用相同公开 fixture、预算和 seed；本页结果只证明核心状态转换实际执行。  Harness 自进化 失败诊断 Agent 运行流程与自进化：改的是哪一层 本地触发 FDCR 修复门是否已生成或执行 harness 补丁？ 没有。本地只聚合公开 observation 的失败签名并触发受限修复门，不生成或执行代码，也没有论文规模训练。门触发说明统计满足条件，不证明诊断正确或真实缺陷已修，三 seed 计数不能换算原文速度和准确率。 例如三次同类失败后状态变为“待修复”，只是调度信号；没有实际补丁和重跑就不能标为已解决。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-fb9a1324918e6565">本地触发 FDCR 修复门是否已生成或执行 harness 补丁？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aecdysis">Ecdysis: Efficient and Effective Training of Runtime Harnesses for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Chengdu Institute of Computer Applications, Chinese Academy of Sciences</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>没有。本地只聚合公开 observation 的失败签名并触发受限修复门，不生成或执行代码，也没有论文规模训练。门触发说明统计满足条件，不证明诊断正确或真实缺陷已修，三 seed 计数不能换算原文速度和准确率。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如三次同类失败后状态变为“待修复”，只是调度信号；没有实际补丁和重跑就不能标为已解决。</p>
<p class="ar-learning-sources">依据：核心公式或操作、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11677">原论文</a> · <a href="../../../../agent-research/2609.11677-ecdysis/">实现解读</a> · <a href="#qa-fb9a1324918e6565">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:maple" data-paper-title="MAPLE: Memory-Augmented Planning with Language and Evolution" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MAPLE: Memory-Augmented Planning with Language and Evolution Agent Harbin Institute of Technology, Shenzhen 2026-09-10 MAPLE 把自然语言优化知识变成可持续修改的程序状态：生成候选、检查可执行性、接纳更好的方案，并把已接受程序带到后续问题中继续进化，而不是每次从零提示。 复现级别：持久状态机制诊断。复现级别：持久状态机制诊断。实现候选方案接纳、跨任务复用和版本化状态，不执行论文的数学优化器或 LLM 代码生成。三种子结果见 metrics/mini-suite-seeds42-44.json。本地只接纳由非空命名操作构成的公开计划并验证后续复用；没有运行作者求解器、训练模型或外部工具，因此不把 mini-suite 成功率作为论文能力复现。  持久化优化规划 Agent 运行流程与自进化：改的是哪一层 MAPLE 为什么希望优化知识能随着连续求解保留下来？ 连续问题常有共享结构，若每题从零提案，已验证的程序改进很难积累。MAPLE 把可执行解法作为持续研究状态，让下一问题从已接受程序继续探索。继承也可能带来旧假设偏差，必须重新验证新问题条件，不能把可执行或历史成功当成当前最优证明。 教学例：上一次排程程序已处理资源冲突，新问题可从该程序起步；但新增加的时间窗口约束仍需实现与测试。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-maple-2e42a8d7" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-bf5ce6d0765f08ca">MAPLE 为什么希望优化知识能随着连续求解保留下来？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amaple">MAPLE: Memory-Augmented Planning with Language and Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Harbin Institute of Technology, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>连续问题常有共享结构，若每题从零提案，已验证的程序改进很难积累。MAPLE 把可执行解法作为持续研究状态，让下一问题从已接受程序继续探索。继承也可能带来旧假设偏差，必须重新验证新问题条件，不能把可执行或历史成功当成当前最优证明。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：上一次排程程序已处理资源冲突，新问题可从该程序起步；但新增加的时间窗口约束仍需实现与测试。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11636">原论文</a> · <a href="../../../../agent-research/2609.11636-maple/">实现解读</a> · <a href="#qa-bf5ce6d0765f08ca">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:maple" data-paper-title="MAPLE: Memory-Augmented Planning with Language and Evolution" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MAPLE: Memory-Augmented Planning with Language and Evolution Agent Harbin Institute of Technology, Shenzhen 2026-09-10 MAPLE 把自然语言优化知识变成可持续修改的程序状态：生成候选、检查可执行性、接纳更好的方案，并把已接受程序带到后续问题中继续进化，而不是每次从零提示。 复现级别：持久状态机制诊断。复现级别：持久状态机制诊断。实现候选方案接纳、跨任务复用和版本化状态，不执行论文的数学优化器或 LLM 代码生成。三种子结果见 metrics/mini-suite-seeds42-44.json。本地只接纳由非空命名操作构成的公开计划并验证后续复用；没有运行作者求解器、训练模型或外部工具，因此不把 mini-suite 成功率作为论文能力复现。  持久化优化规划 Agent 运行流程与自进化：改的是哪一层 被接受程序作为后续问题的起点，为什么比每次重新提示更能积累优化知识？ 程序状态保留已经验证可执行的结构和取舍，下一题在其上修改，而不是靠自然语言重新回忆所有细节。接纳规则阻止未执行的想法直接覆盖可靠父本；跨问题继续进化也要检查任务差异，不能把某一实例的特化程序当成普适最佳。 例如上一题已实现可靠的数据解析，下一题可以在此基础改目标函数，而不每次从空脚本重新生成并重犯格式错误。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-fedfb0ce31b03cfb">被接受程序作为后续问题的起点，为什么比每次重新提示更能积累优化知识？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amaple">MAPLE: Memory-Augmented Planning with Language and Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Harbin Institute of Technology, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>程序状态保留已经验证可执行的结构和取舍，下一题在其上修改，而不是靠自然语言重新回忆所有细节。接纳规则阻止未执行的想法直接覆盖可靠父本；跨问题继续进化也要检查任务差异，不能把某一实例的特化程序当成普适最佳。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如上一题已实现可靠的数据解析，下一题可以在此基础改目标函数，而不每次从空脚本重新生成并重犯格式错误。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11636">原论文</a> · <a href="../../../../agent-research/2609.11636-maple/">实现解读</a> · <a href="#qa-fedfb0ce31b03cfb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:maple" data-paper-title="MAPLE: Memory-Augmented Planning with Language and Evolution" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MAPLE: Memory-Augmented Planning with Language and Evolution Agent Harbin Institute of Technology, Shenzhen 2026-09-10 MAPLE 把自然语言优化知识变成可持续修改的程序状态：生成候选、检查可执行性、接纳更好的方案，并把已接受程序带到后续问题中继续进化，而不是每次从零提示。 复现级别：持久状态机制诊断。复现级别：持久状态机制诊断。实现候选方案接纳、跨任务复用和版本化状态，不执行论文的数学优化器或 LLM 代码生成。三种子结果见 metrics/mini-suite-seeds42-44.json。本地只接纳由非空命名操作构成的公开计划并验证后续复用；没有运行作者求解器、训练模型或外部工具，因此不把 mini-suite 成功率作为论文能力复现。  持久化优化规划 Agent 运行流程与自进化：改的是哪一层 接受可执行程序与接受“看起来更好的”优化描述有什么不同？ 描述只表达意图，程序必须能运行并通过相应比较，才形成可继续演化的状态。可执行仍不代表更有效，合法性和收益是不同门槛；一次改进也不能证明对所有后续问题泛化，不应无条件继承失败提案。 例如“减少重复搜索”是建议，真正候选需要改变调用逻辑并验证没有漏掉必需证据，才能称接纳了优化。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8144cd5a6a2e654d">接受可执行程序与接受“看起来更好的”优化描述有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amaple">MAPLE: Memory-Augmented Planning with Language and Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Harbin Institute of Technology, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>描述只表达意图，程序必须能运行并通过相应比较，才形成可继续演化的状态。可执行仍不代表更有效，合法性和收益是不同门槛；一次改进也不能证明对所有后续问题泛化，不应无条件继承失败提案。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如“减少重复搜索”是建议，真正候选需要改变调用逻辑并验证没有漏掉必需证据，才能称接纳了优化。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11636">原论文</a> · <a href="../../../../agent-research/2609.11636-maple/">实现解读</a> · <a href="#qa-8144cd5a6a2e654d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:maple" data-paper-title="MAPLE: Memory-Augmented Planning with Language and Evolution" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MAPLE: Memory-Augmented Planning with Language and Evolution Agent Harbin Institute of Technology, Shenzhen 2026-09-10 MAPLE 把自然语言优化知识变成可持续修改的程序状态：生成候选、检查可执行性、接纳更好的方案，并把已接受程序带到后续问题中继续进化，而不是每次从零提示。 复现级别：持久状态机制诊断。复现级别：持久状态机制诊断。实现候选方案接纳、跨任务复用和版本化状态，不执行论文的数学优化器或 LLM 代码生成。三种子结果见 metrics/mini-suite-seeds42-44.json。本地只接纳由非空命名操作构成的公开计划并验证后续复用；没有运行作者求解器、训练模型或外部工具，因此不把 mini-suite 成功率作为论文能力复现。  持久化优化规划 Agent 运行流程与自进化：改的是哪一层 本地非空命名操作计划验证与作者求解器之间有什么差别？ 本地只接纳由非空命名操作组成的公开计划，并检查后续复用，没有作者求解器、训练模型或外部工具。计划表示的执行合同可验，但 mini-suite 满分不能作为原文优化能力或通用程序进化；不得把未实现的 solver 用名称注册补齐。 例如“搜索、验证”两个节点不是空字符串，可通过结构检查，却尚未证明真实搜索算法性能比上一版更好。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-97e540f60a62b382">本地非空命名操作计划验证与作者求解器之间有什么差别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amaple">MAPLE: Memory-Augmented Planning with Language and Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Harbin Institute of Technology, Shenzhen</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>本地只接纳由非空命名操作组成的公开计划，并检查后续复用，没有作者求解器、训练模型或外部工具。计划表示的执行合同可验，但 mini-suite 满分不能作为原文优化能力或通用程序进化；不得把未实现的 solver 用名称注册补齐。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如“搜索、验证”两个节点不是空字符串，可通过结构检查，却尚未证明真实搜索算法性能比上一版更好。</p>
<p class="ar-learning-sources">依据：本地复现与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.11636">原论文</a> · <a href="../../../../agent-research/2609.11636-maple/">实现解读</a> · <a href="#qa-97e540f60a62b382">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:procedural-graphs" data-paper-title="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents Agent Google 2026-09-08 方法把成功经验从自然语言片段提升为 procedure–relation–procedure 图。新经验先局部化为候选图编辑，再经过 held-out 验证门才写入长期结构，减少错误经验污染。 复现级别：公开观察解析诊断。复现级别：公开观察解析诊断。实现 procedure–relation–procedure 图和保守编辑门，不包含 LLM 生成或真实环境执行。三种子 evomem-mini 结果见 metrics/mini-suite-seeds42-44.json。本地编辑门以“已建立路线必须保留首尾节点”为确定性代理；策略看不到隐藏答案/计划，也未调用真实工具，因此仅验证图更新与拒绝路径。  自进化程序图 Agent 运行流程与自进化：改的是哪一层 procedure—relation—procedure 图比单纯保存技能片段多了什么？ 图显式表达程序之间的依赖或组合关系，让新经验可以修改局部执行结构，而不只是增加一段相似文字。关系正确性会影响后续路径，因此新编辑要经过独立 held-out 验证，不能因为来自一次成功轨迹就直接永久写入。 例如“认证后查询”表达先后约束，“查询后若失败刷新凭据”表达恢复关系，单独两个文本片段未必包含这些连接。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-procedural-graphs-6aeeaceb" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-0813fc391c0f0f1c">procedure—relation—procedure 图比单纯保存技能片段多了什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprocedural-graphs">Procedural Graphs: Self-Evolving Execution Structures for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>图显式表达程序之间的依赖或组合关系，让新经验可以修改局部执行结构，而不只是增加一段相似文字。关系正确性会影响后续路径，因此新编辑要经过独立 held-out 验证，不能因为来自一次成功轨迹就直接永久写入。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如“认证后查询”表达先后约束，“查询后若失败刷新凭据”表达恢复关系，单独两个文本片段未必包含这些连接。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.09153">原论文</a> · <a href="../../../../agent-research/2609.09153-procedural-graphs/">实现解读</a> · <a href="#qa-0813fc391c0f0f1c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:procedural-graphs" data-paper-title="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents Agent Google 2026-09-08 方法把成功经验从自然语言片段提升为 procedure–relation–procedure 图。新经验先局部化为候选图编辑，再经过 held-out 验证门才写入长期结构，减少错误经验污染。 复现级别：公开观察解析诊断。复现级别：公开观察解析诊断。实现 procedure–relation–procedure 图和保守编辑门，不包含 LLM 生成或真实环境执行。三种子 evomem-mini 结果见 metrics/mini-suite-seeds42-44.json。本地编辑门以“已建立路线必须保留首尾节点”为确定性代理；策略看不到隐藏答案/计划，也未调用真实工具，因此仅验证图更新与拒绝路径。  自进化程序图 Agent 运行流程与自进化：改的是哪一层 为什么经验写入要先局部化为图编辑，再经过 held-out 门？ 图中的过程关系会影响多条执行路径，整段新经验直接覆盖可能污染无关技能。局部编辑明确改哪条节点或关系，held-out 再检验是否超越原轨迹的偶然成功；验证通过只支持该评测范围，不能把训练轨迹上的自洽当作全局结构已可靠。 例如只新增“认证失败后刷新令牌”的恢复边，不重写整个上传图，再用未参与提议的任务检查是否引入重复认证。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-495c2876d5383645">为什么经验写入要先局部化为图编辑，再经过 held-out 门？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprocedural-graphs">Procedural Graphs: Self-Evolving Execution Structures for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>图中的过程关系会影响多条执行路径，整段新经验直接覆盖可能污染无关技能。局部编辑明确改哪条节点或关系，held-out 再检验是否超越原轨迹的偶然成功；验证通过只支持该评测范围，不能把训练轨迹上的自洽当作全局结构已可靠。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如只新增“认证失败后刷新令牌”的恢复边，不重写整个上传图，再用未参与提议的任务检查是否引入重复认证。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.09153">原论文</a> · <a href="../../../../agent-research/2609.09153-procedural-graphs/">实现解读</a> · <a href="#qa-495c2876d5383645">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:procedural-graphs" data-paper-title="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents Agent Google 2026-09-08 方法把成功经验从自然语言片段提升为 procedure–relation–procedure 图。新经验先局部化为候选图编辑，再经过 held-out 验证门才写入长期结构，减少错误经验污染。 复现级别：公开观察解析诊断。复现级别：公开观察解析诊断。实现 procedure–relation–procedure 图和保守编辑门，不包含 LLM 生成或真实环境执行。三种子 evomem-mini 结果见 metrics/mini-suite-seeds42-44.json。本地编辑门以“已建立路线必须保留首尾节点”为确定性代理；策略看不到隐藏答案/计划，也未调用真实工具，因此仅验证图更新与拒绝路径。  自进化程序图 Agent 运行流程与自进化：改的是哪一层 局部候选图编辑与重写整张程序图有什么取舍？ 局部编辑减少对已有路线的无关影响，便于归因与回退；整图重写更自由但容易破坏旧接口和有效路径。局部也不保证安全，修改一个关键节点可影响许多后续过程，仍需独立验证而非只查图格式。 例如替换查询节点可能改变所有下游输入，虽然只动一个节点，也应验证依赖它的路线是否保持可用。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-36893bcf703a5f2a">局部候选图编辑与重写整张程序图有什么取舍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprocedural-graphs">Procedural Graphs: Self-Evolving Execution Structures for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>局部编辑减少对已有路线的无关影响，便于归因与回退；整图重写更自由但容易破坏旧接口和有效路径。局部也不保证安全，修改一个关键节点可影响许多后续过程，仍需独立验证而非只查图格式。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如替换查询节点可能改变所有下游输入，虽然只动一个节点，也应验证依赖它的路线是否保持可用。</p>
<p class="ar-learning-sources">依据：背景与主要改动；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.09153">原论文</a> · <a href="../../../../agent-research/2609.09153-procedural-graphs/">实现解读</a> · <a href="#qa-36893bcf703a5f2a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:procedural-graphs" data-paper-title="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Procedural Graphs: Self-Evolving Execution Structures for LLM Agents Agent Google 2026-09-08 方法把成功经验从自然语言片段提升为 procedure–relation–procedure 图。新经验先局部化为候选图编辑，再经过 held-out 验证门才写入长期结构，减少错误经验污染。 复现级别：公开观察解析诊断。复现级别：公开观察解析诊断。实现 procedure–relation–procedure 图和保守编辑门，不包含 LLM 生成或真实环境执行。三种子 evomem-mini 结果见 metrics/mini-suite-seeds42-44.json。本地编辑门以“已建立路线必须保留首尾节点”为确定性代理；策略看不到隐藏答案/计划，也未调用真实工具，因此仅验证图更新与拒绝路径。  自进化程序图 Agent 运行流程与自进化：改的是哪一层 本地首尾节点保护能否当作完整 held-out 能力验证？ 不能。本地以既有路线首尾必须保留作为确定性编辑门，验证图更新与拒绝路径，不调用真实工具。该代理只保留结构条件，无法证明中间步骤语义正确或新图泛化，策略仍不得看到隐藏计划和答案。 例如保住起点终点却删除必需认证步骤仍可能结构过门，说明该合同不能替代实际任务成功判定。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-f6396bb67c386274">本地首尾节点保护能否当作完整 held-out 能力验证？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aprocedural-graphs">Procedural Graphs: Self-Evolving Execution Structures for LLM Agents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。本地以既有路线首尾必须保留作为确定性编辑门，验证图更新与拒绝路径，不调用真实工具。该代理只保留结构条件，无法证明中间步骤语义正确或新图泛化，策略仍不得看到隐藏计划和答案。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如保住起点终点却删除必需认证步骤仍可能结构过门，说明该合同不能替代实际任务成功判定。</p>
<p class="ar-learning-sources">依据：本地复现与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2609.09153">原论文</a> · <a href="../../../../agent-research/2609.09153-procedural-graphs/">实现解读</a> · <a href="#qa-f6396bb67c386274">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnesslens" data-paper-title="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification Agent Fudan University 2026-08-27 固定验证集浪费 rollout 且会用平均分掩盖局部回退。HarnessLens 从执行轨迹提出修改，只在受影响行为对应的任务上成对验证，并要求证据能归因到候选修改。 复现级别：核心机制 + L2.1 无 oracle 评测。复现级别：核心机制 + L2.1 无 oracle 评测。实现行为任务选择、配对验证与可归因证据门。未运行论文四个完整 benchmark；本地执行冻结测试集和无 answer/guide 接口的真实工具反馈协议。ToolRoute-L2.1 三 seed：joint success 0.8194，plan F1 0.8372，平均成本 5.0419。  行为相关 Harness 验证 Agent 运行流程与自进化：改的是哪一层 HarnessLens 为什么把验证成本本身当作 harness 搜索的瓶颈？ 每个候选都完整运行固定验证集会消耗大量 rollout，而整体平均值又可能掩盖少数受影响行为的退化。HarnessLens 研究让验证关注修改实际触及的行为，以有限预算获得更有针对性的证据。局部检查需说明覆盖边界，不能因节省评测就跳过归因或扩大质量结论。 教学例：只改浏览恢复逻辑，却把全部无关计算题重跑一遍可能浪费；应找到对应行为任务，但仍需承认其他行为未被新证据覆盖。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-harnesslens-7d46fb0d" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-1bd6146aa60c6f88">HarnessLens 为什么把验证成本本身当作 harness 搜索的瓶颈？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnesslens">Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>每个候选都完整运行固定验证集会消耗大量 rollout，而整体平均值又可能掩盖少数受影响行为的退化。HarnessLens 研究让验证关注修改实际触及的行为，以有限预算获得更有针对性的证据。局部检查需说明覆盖边界，不能因节省评测就跳过归因或扩大质量结论。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：只改浏览恢复逻辑，却把全部无关计算题重跑一遍可能浪费；应找到对应行为任务，但仍需承认其他行为未被新证据覆盖。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.27311">原论文</a> · <a href="../../../../agent-research/2608.27311-harnesslens/">实现解读</a> · <a href="#qa-1bd6146aa60c6f88">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnesslens" data-paper-title="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification Agent Fudan University 2026-08-27 固定验证集浪费 rollout 且会用平均分掩盖局部回退。HarnessLens 从执行轨迹提出修改，只在受影响行为对应的任务上成对验证，并要求证据能归因到候选修改。 复现级别：核心机制 + L2.1 无 oracle 评测。复现级别：核心机制 + L2.1 无 oracle 评测。实现行为任务选择、配对验证与可归因证据门。未运行论文四个完整 benchmark；本地执行冻结测试集和无 answer/guide 接口的真实工具反馈协议。ToolRoute-L2.1 三 seed：joint success 0.8194，plan F1 0.8372，平均成本 5.0419。  行为相关 Harness 验证 Agent 运行流程与自进化：改的是哪一层 行为感知的成对验证为什么比固定验证集平均分更能发现局部回退？ 修改只影响部分行为，混入大量无关题会稀释差异并浪费 rollout。针对受影响任务比较父子框架，要求变化可归因于该修改，才能辨别真正修复与偶然波动；局部通过仍需明确适用范围，不能从一个行为提升推导全部任务均变好。 例如只改重试组件，应配对检查超时和恢复任务；大量简单成功题可能把某个重试死循环的退化淹没在平均分里。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-5970447fb917ddcb">行为感知的成对验证为什么比固定验证集平均分更能发现局部回退？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnesslens">Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>修改只影响部分行为，混入大量无关题会稀释差异并浪费 rollout。针对受影响任务比较父子框架，要求变化可归因于该修改，才能辨别真正修复与偶然波动；局部通过仍需明确适用范围，不能从一个行为提升推导全部任务均变好。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如只改重试组件，应配对检查超时和恢复任务；大量简单成功题可能把某个重试死循环的退化淹没在平均分里。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.27311">原论文</a> · <a href="../../../../agent-research/2608.27311-harnesslens/">实现解读</a> · <a href="#qa-5970447fb917ddcb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnesslens" data-paper-title="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification Agent Fudan University 2026-08-27 固定验证集浪费 rollout 且会用平均分掩盖局部回退。HarnessLens 从执行轨迹提出修改，只在受影响行为对应的任务上成对验证，并要求证据能归因到候选修改。 复现级别：核心机制 + L2.1 无 oracle 评测。复现级别：核心机制 + L2.1 无 oracle 评测。实现行为任务选择、配对验证与可归因证据门。未运行论文四个完整 benchmark；本地执行冻结测试集和无 answer/guide 接口的真实工具反馈协议。ToolRoute-L2.1 三 seed：joint success 0.8194，plan F1 0.8372，平均成本 5.0419。  行为相关 Harness 验证 Agent 运行流程与自进化：改的是哪一层 通过局部行为接纳门，与证明整个 Agent 能力提升，证据范围有何差别？ 局部门要求目标行为的配对增益为正且可归因，回答这次改动在所选行为上是否值得接纳；整体能力还涉及未覆盖任务、其他行为及资源影响。Δ_b 与 A_b 不能自动外推到所有任务。应同时保留验证集合和修改作用域，而非把局部通过改名为全面能力验证。 教学例：恢复任务五个样例改善，能支持这类改动的有限接纳；不能直接声称代码生成、数学和所有浏览任务都变好了。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-1fec5db47abd72cf">通过局部行为接纳门，与证明整个 Agent 能力提升，证据范围有何差别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnesslens">Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>局部门要求目标行为的配对增益为正且可归因，回答这次改动在所选行为上是否值得接纳；整体能力还涉及未覆盖任务、其他行为及资源影响。Δ_b 与 A_b 不能自动外推到所有任务。应同时保留验证集合和修改作用域，而非把局部通过改名为全面能力验证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：恢复任务五个样例改善，能支持这类改动的有限接纳；不能直接声称代码生成、数学和所有浏览任务都变好了。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.27311">原论文</a> · <a href="../../../../agent-research/2608.27311-harnesslens/">实现解读</a> · <a href="#qa-1fec5db47abd72cf">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:harnesslens" data-paper-title="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification Agent Fudan University 2026-08-27 固定验证集浪费 rollout 且会用平均分掩盖局部回退。HarnessLens 从执行轨迹提出修改，只在受影响行为对应的任务上成对验证，并要求证据能归因到候选修改。 复现级别：核心机制 + L2.1 无 oracle 评测。复现级别：核心机制 + L2.1 无 oracle 评测。实现行为任务选择、配对验证与可归因证据门。未运行论文四个完整 benchmark；本地执行冻结测试集和无 answer/guide 接口的真实工具反馈协议。ToolRoute-L2.1 三 seed：joint success 0.8194，plan F1 0.8372，平均成本 5.0419。  行为相关 Harness 验证 Agent 运行流程与自进化：改的是哪一层 Δ_b&gt;0 之外的 A_b 条件为什么不能省略？ 正差可能来自随机重试或环境变化，A_b 要求改善证据可归因到候选。当前本地有无 answer/guide 的真实工具反馈协议，但未运行论文四个完整 benchmark；本地成功率不能替代原文 held-out 提升，结构标签也不自动证明因果。 例如两次运行随机结果不同，若未检查候选行为是否实际触发，就不能把这次正差全归给补丁。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-aad409452ebef205">Δ_b&gt;0 之外的 A_b 条件为什么不能省略？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aharnesslens">Verify Smarter, Evolve Further: Efficient Harness Evolution through Behavior-Aware Verification</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Fudan University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>正差可能来自随机重试或环境变化，A_b 要求改善证据可归因到候选。当前本地有无 answer/guide 的真实工具反馈协议，但未运行论文四个完整 benchmark；本地成功率不能替代原文 held-out 提升，结构标签也不自动证明因果。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如两次运行随机结果不同，若未检查候选行为是否实际触发，就不能把这次正差全归给补丁。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.27311">原论文</a> · <a href="../../../../agent-research/2608.27311-harnesslens/">实现解读</a> · <a href="#qa-aad409452ebef205">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:jit-agent" data-paper-title="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution Agent LV-NUS Lab 2026-08-26 把 harness 形式化为 memory、planning、action protocol、tools/skills 四个可生成模块；模型按任务生成、失败后修复，并从历史配置 archive 蒸馏可迁移模式。 复现级别：核心机制 mini-suite。复现级别：核心机制 mini-suite。真实执行论文特有的控制流/目标；未把确定性任务成功率当作论文 benchmark 复现。本地 mini-suite 用公开、确定性的候选/计划任务隔离机制差异；论文 checkpoint、私有训练数据、外部服务和完整 benchmark 均未声称已复刻。JIT harness 在训练任务上即时写入/修复可复用路由，在 validation/test 冻结后仅通过公开 observation、工具元数据和真实调用反馈执行；不存在 answer、guide 或 reference-plan 接口。  Harness 即时生成与进化 Agent 运行流程与自进化：改的是哪一层 Jit-Agent 为什么希望根据当前任务生成工作流程，而不只选择固定提示？ 任务对记忆、规划、动作协议和工具的需求不同，一套通用 harness 可能过重或缺少关键支持。Jit-Agent 研究在任务到来时组合相应工作方式，让外部组织更贴近需求。即时生成仍需要质量约束和冻结评测，不能因为模块齐全就认为所得 Agent 一定胜过固定流程。 教学例：单步计算不一定需要长期记忆，而多页资料整理可能需要取证与进度管理；任务特征应影响使用哪些模块。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-jit-agent-92c11b63" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-22c8f75c233ddfc6">Jit-Agent 为什么希望根据当前任务生成工作流程，而不只选择固定提示？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ajit-agent">JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · LV-NUS Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>任务对记忆、规划、动作协议和工具的需求不同，一套通用 harness 可能过重或缺少关键支持。Jit-Agent 研究在任务到来时组合相应工作方式，让外部组织更贴近需求。即时生成仍需要质量约束和冻结评测，不能因为模块齐全就认为所得 Agent 一定胜过固定流程。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：单步计算不一定需要长期记忆，而多页资料整理可能需要取证与进度管理；任务特征应影响使用哪些模块。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.25593">原论文</a> · <a href="../../../../agent-research/2608.25593-jit-agent/">实现解读</a> · <a href="#qa-22c8f75c233ddfc6">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:jit-agent" data-paper-title="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution Agent LV-NUS Lab 2026-08-26 把 harness 形式化为 memory、planning、action protocol、tools/skills 四个可生成模块；模型按任务生成、失败后修复，并从历史配置 archive 蒸馏可迁移模式。 复现级别：核心机制 mini-suite。复现级别：核心机制 mini-suite。真实执行论文特有的控制流/目标；未把确定性任务成功率当作论文 benchmark 复现。本地 mini-suite 用公开、确定性的候选/计划任务隔离机制差异；论文 checkpoint、私有训练数据、外部服务和完整 benchmark 均未声称已复刻。JIT harness 在训练任务上即时写入/修复可复用路由，在 validation/test 冻结后仅通过公开 observation、工具元数据和真实调用反馈执行；不存在 answer、guide 或 reference-plan 接口。  Harness 即时生成与进化 Agent 运行流程与自进化：改的是哪一层 为什么按任务生成 harness 时，要把 memory、planning、action protocol、tools 分成模块？ 不同任务瓶颈可能位于不同层，模块化让生成与失败修复定位具体对象，也便于从配置档案提炼可迁移模式。即用即生成不等于无需验证，每个模块仍要满足运行合同；仅改提示内容却未生成相应工具或状态接口，不能算四模块都已实现。 例如长任务需要换记忆策略、短计算题只需配置计算工具，不必每次重建全部组件，也不能让两者混用不兼容协议。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-6f7f1b4cdc3ad572">为什么按任务生成 harness 时，要把 memory、planning、action protocol、tools 分成模块？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ajit-agent">JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · LV-NUS Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不同任务瓶颈可能位于不同层，模块化让生成与失败修复定位具体对象，也便于从配置档案提炼可迁移模式。即用即生成不等于无需验证，每个模块仍要满足运行合同；仅改提示内容却未生成相应工具或状态接口，不能算四模块都已实现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如长任务需要换记忆策略、短计算题只需配置计算工具，不必每次重建全部组件，也不能让两者混用不兼容协议。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.25593">原论文</a> · <a href="../../../../agent-research/2608.25593-jit-agent/">实现解读</a> · <a href="#qa-6f7f1b4cdc3ad572">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:jit-agent" data-paper-title="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution Agent LV-NUS Lab 2026-08-26 把 harness 形式化为 memory、planning、action protocol、tools/skills 四个可生成模块；模型按任务生成、失败后修复，并从历史配置 archive 蒸馏可迁移模式。 复现级别：核心机制 mini-suite。复现级别：核心机制 mini-suite。真实执行论文特有的控制流/目标；未把确定性任务成功率当作论文 benchmark 复现。本地 mini-suite 用公开、确定性的候选/计划任务隔离机制差异；论文 checkpoint、私有训练数据、外部服务和完整 benchmark 均未声称已复刻。JIT harness 在训练任务上即时写入/修复可复用路由，在 validation/test 冻结后仅通过公开 observation、工具元数据和真实调用反馈执行；不存在 answer、guide 或 reference-plan 接口。  Harness 即时生成与进化 Agent 运行流程与自进化：改的是哪一层 按任务即时生成与复用固定单一 harness 有何取舍？ 即时配置可适应不同任务需求，archive 还能帮助迁移，但生成与修复增加开发成本并可能引入不稳定。固定框架更容易维护却可能过于通用；比较需计入候选生成和实际失败，不能只挑最终成功配置忽略探索费用。 例如长检索任务需要引用核查，简单计算未必需要，按任务生成可区分；但无用核查器也可能拖慢简单任务。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-e2cd81f241f4787f">按任务即时生成与复用固定单一 harness 有何取舍？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ajit-agent">JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · LV-NUS Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>即时配置可适应不同任务需求，archive 还能帮助迁移，但生成与修复增加开发成本并可能引入不稳定。固定框架更容易维护却可能过于通用；比较需计入候选生成和实际失败，不能只挑最终成功配置忽略探索费用。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如长检索任务需要引用核查，简单计算未必需要，按任务生成可区分；但无用核查器也可能拖慢简单任务。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.25593">原论文</a> · <a href="../../../../agent-research/2608.25593-jit-agent/">实现解读</a> · <a href="#qa-e2cd81f241f4787f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:jit-agent" data-paper-title="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution Agent LV-NUS Lab 2026-08-26 把 harness 形式化为 memory、planning、action protocol、tools/skills 四个可生成模块；模型按任务生成、失败后修复，并从历史配置 archive 蒸馏可迁移模式。 复现级别：核心机制 mini-suite。复现级别：核心机制 mini-suite。真实执行论文特有的控制流/目标；未把确定性任务成功率当作论文 benchmark 复现。本地 mini-suite 用公开、确定性的候选/计划任务隔离机制差异；论文 checkpoint、私有训练数据、外部服务和完整 benchmark 均未声称已复刻。JIT harness 在训练任务上即时写入/修复可复用路由，在 validation/test 冻结后仅通过公开 observation、工具元数据和真实调用反馈执行；不存在 answer、guide 或 reference-plan 接口。  Harness 即时生成与进化 Agent 运行流程与自进化：改的是哪一层 本地训练期修路由与 test 冻结执行为什么要分开？ 训练任务可写入修复经验，validation/test 冻结后只凭公开观察、工具元数据和真实反馈行动，不能读取答案或 reference-plan。受控低成功率及真实 ToolRoute 结果应各按协议报告，没有原模型与完整 DeepSearchQA 就不能移用作者分数。 例如 test 看到报错可按已冻结规则恢复，但不能把隐藏正确路线写入 archive 后再说即时适配成功。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-7b9656fc577d1bd9">本地训练期修路由与 test 冻结执行为什么要分开？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ajit-agent">JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · LV-NUS Lab</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>训练任务可写入修复经验，validation/test 冻结后只凭公开观察、工具元数据和真实反馈行动，不能读取答案或 reference-plan。受控低成功率及真实 ToolRoute 结果应各按协议报告，没有原模型与完整 DeepSearchQA 就不能移用作者分数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如 test 看到报错可按已冻结规则恢复，但不能把隐藏正确路线写入 archive 后再说即时适配成功。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.25593">原论文</a> · <a href="../../../../agent-research/2608.25593-jit-agent/">实现解读</a> · <a href="#qa-7b9656fc577d1bd9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:proofevolve" data-paper-title="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving Agent University of Virginia / Meta AI 2026-08-26 单个完整证明的成功/失败无法给未闭合证明提供细粒度反馈。ProofEvolve 以 Lean kernel 接纳的 proof constructor 和子义务形成 AND-OR DAG。LLM 提议分解、修复和 schema 重组，archive 以结构描述符保存不同策略；已经闭合的子图可以抽象为跨题可复用 schema。 成本过高，不复现（审查 DONE）。CPU L1：外部已核 AND-OR DAG 的闭合度和反事实前沿增益。成本过高，不复现（审查 DONE）。verified_closure 接收已经过外部核验的有限声明图，空子集边表示闭合证明，完全没有边表示开放叶。拒绝未声明子状态、重复合取子项及循环；用 Fraction 精确均值，避免浮点数把很接近 1 的未闭合状态四舍五入成 1。frontier_gains 重算可达开放叶的反事实根增益。本地不生成 Lean 证明，也不访问作者的已证目标答案。  RSI 形式化数学 Agent Agent 运行流程与自进化：改的是哪一层 为什么要同时表达 AND 边与 OR 选择？ 一次证明分解的全部子义务需要成立，同一目标可以有几种不同分解。AND 取合取子图，OR 保留替代路径。 证明 A 且 B 的一条边要两个都关上；另有直接 Lean tactic 的有效边时可走替代路径。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-proofevolve-7c70211e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2a469022df66db7d">为什么要同时表达 AND 边与 OR 选择？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aproofevolve">ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · University of Virginia / Meta AI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>一次证明分解的全部子义务需要成立，同一目标可以有几种不同分解。AND 取合取子图，OR 保留替代路径。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>证明 A 且 B 的一条边要两个都关上；另有直接 Lean tactic 的有效边时可走替代路径。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.26334v1">原论文</a> · <a href="../../../../agent-research/2608.26334-proofevolve/">实现解读</a> · <a href="#qa-2a469022df66db7d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:proofevolve" data-paper-title="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving Agent University of Virginia / Meta AI 2026-08-26 单个完整证明的成功/失败无法给未闭合证明提供细粒度反馈。ProofEvolve 以 Lean kernel 接纳的 proof constructor 和子义务形成 AND-OR DAG。LLM 提议分解、修复和 schema 重组，archive 以结构描述符保存不同策略；已经闭合的子图可以抽象为跨题可复用 schema。 成本过高，不复现（审查 DONE）。CPU L1：外部已核 AND-OR DAG 的闭合度和反事实前沿增益。成本过高，不复现（审查 DONE）。verified_closure 接收已经过外部核验的有限声明图，空子集边表示闭合证明，完全没有边表示开放叶。拒绝未声明子状态、重复合取子项及循环；用 Fraction 精确均值，避免浮点数把很接近 1 的未闭合状态四舍五入成 1。frontier_gains 重算可达开放叶的反事实根增益。本地不生成 Lean 证明，也不访问作者的已证目标答案。  RSI 形式化数学 Agent Agent 运行流程与自进化：改的是哪一层 为何调度时重算根闭合度而非只数未证叶？ 一个子目标可能只出现在弱替代边，也可能影响多个共享子图。反事实关闭后重算根值才反映结构增益。 根的一条边得 2/3，另一未证单叶当前得 0；后者闭合反而能立即使根得 1。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-66e6a5705aede84d">为何调度时重算根闭合度而非只数未证叶？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aproofevolve">ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · University of Virginia / Meta AI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>一个子目标可能只出现在弱替代边，也可能影响多个共享子图。反事实关闭后重算根值才反映结构增益。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>根的一条边得 2/3，另一未证单叶当前得 0；后者闭合反而能立即使根得 1。</p>
<p class="ar-learning-sources">依据：核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.26334v1">原论文</a> · <a href="../../../../agent-research/2608.26334-proofevolve/">实现解读</a> · <a href="#qa-66e6a5705aede84d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:proofevolve" data-paper-title="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving Agent University of Virginia / Meta AI 2026-08-26 单个完整证明的成功/失败无法给未闭合证明提供细粒度反馈。ProofEvolve 以 Lean kernel 接纳的 proof constructor 和子义务形成 AND-OR DAG。LLM 提议分解、修复和 schema 重组，archive 以结构描述符保存不同策略；已经闭合的子图可以抽象为跨题可复用 schema。 成本过高，不复现（审查 DONE）。CPU L1：外部已核 AND-OR DAG 的闭合度和反事实前沿增益。成本过高，不复现（审查 DONE）。verified_closure 接收已经过外部核验的有限声明图，空子集边表示闭合证明，完全没有边表示开放叶。拒绝未声明子状态、重复合取子项及循环；用 Fraction 精确均值，避免浮点数把很接近 1 的未闭合状态四舍五入成 1。frontier_gains 重算可达开放叶的反事实根增益。本地不生成 Lean 证明，也不访问作者的已证目标答案。  RSI 形式化数学 Agent Agent 运行流程与自进化：改的是哪一层 与 AlphaEvolve 的候选程序分数相比，闭合度为何适合部分证明？ 它依赖 kernel 已核边和子义务，不需要完整证明就能区分进度。AlphaEvolve 的程序评分来自任务执行评价。 两个未证定理都未得到最终 pass，若一个有两个已核三分子义务，它能取得更高闭合度。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-1f1d9d38b4729af0">与 AlphaEvolve 的候选程序分数相比，闭合度为何适合部分证明？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aproofevolve">ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · University of Virginia / Meta AI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它依赖 kernel 已核边和子义务，不需要完整证明就能区分进度。AlphaEvolve 的程序评分来自任务执行评价。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>两个未证定理都未得到最终 pass，若一个有两个已核三分子义务，它能取得更高闭合度。</p>
<p class="ar-learning-sources">依据：同主题比较与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.26334v1">原论文</a> · <a href="../../../../agent-research/2608.26334-proofevolve/">实现解读</a> · <a href="#qa-1f1d9d38b4729af0">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:proofevolve" data-paper-title="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving Agent University of Virginia / Meta AI 2026-08-26 单个完整证明的成功/失败无法给未闭合证明提供细粒度反馈。ProofEvolve 以 Lean kernel 接纳的 proof constructor 和子义务形成 AND-OR DAG。LLM 提议分解、修复和 schema 重组，archive 以结构描述符保存不同策略；已经闭合的子图可以抽象为跨题可复用 schema。 成本过高，不复现（审查 DONE）。CPU L1：外部已核 AND-OR DAG 的闭合度和反事实前沿增益。成本过高，不复现（审查 DONE）。verified_closure 接收已经过外部核验的有限声明图，空子集边表示闭合证明，完全没有边表示开放叶。拒绝未声明子状态、重复合取子项及循环；用 Fraction 精确均值，避免浮点数把很接近 1 的未闭合状态四舍五入成 1。frontier_gains 重算可达开放叶的反事实根增益。本地不生成 Lean 证明，也不访问作者的已证目标答案。  RSI 形式化数学 Agent Agent 运行流程与自进化：改的是哪一层 本地为什么使用有理数而且拒绝循环？ 均匀子权重可以精确表示为分数；DAG 有序递推避免循环依赖把未证明目标循环支持成分数。 三条等权义务完成两条，分数精确为 2/3；若 A 依赖 A，应报非法图。 2026-12-18">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-2a96da6b6b5eea45">本地为什么使用有理数而且拒绝循环？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aproofevolve">ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving</a></p>
<p class="ar-learning-card__meta">问答新增：2026-12-18 · University of Virginia / Meta AI</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>均匀子权重可以精确表示为分数；DAG 有序递推避免循环依赖把未证明目标循环支持成分数。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>三条等权义务完成两条，分数精确为 2/3；若 A 依赖 A，应报非法图。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.26334v1">原论文</a> · <a href="../../../../agent-research/2608.26334-proofevolve/">实现解读</a> · <a href="#qa-2a96da6b6b5eea45">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envharness" data-paper-title="EnvHarness: Awakening Static Worlds for Agent Learning" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvHarness: Awakening Static Worlds for Agent Learning Agent Washington University in St. Louis 2026-08-20 静态环境不能针对当前策略的弱点持续提供练习。EnvHarness 不从头生成世界或替换评分器，而是在固定环境的 reset/step/observe/evaluate 接口外加包装层：Stage 改初始可达状态；Contract 改允许动作、转换反馈和观察；Chain 延长任务。原成功判据仍由基础环境判断，串行链组合各自成功。EnvRigger 先观察策略轨迹，再 Diagnose、Write、Validate，针对失败提供脚手架，针对全成功任务增加难度。 完整商业模型、五 benchmark、环境设计、技能评测及 RL 矩阵成本过高，不复现（审查 DONE）。未实现 EnvRigger 的轨迹诊断／组件生成／fresh-rollout 验收、技能提取、策略、RL、桥接真实 Docker／浏览器／游戏环境、上游持久化与源码编译隔离。L1 CPU 环境控制组件，不是 EnvRigger 或 Agent 学习系统。本地只做 Stage／Contract／串行 Chain 的接口语义；外部环境与 verifier 必须真实且可信，toy transition 真值表不表示 Agent 成功率。  环境与Agent共同进化 可组合环境接口 Agent 运行流程与自进化：改的是哪一层 EnvHarness为什么修改环境交互，却要保留基础环境的verifier？ 目标是提供有针对性的练习，而不是让新生成的世界随意定义成功。Stage/Contract仍由基础环境判断任务是否完成；串行Chain合取两个原判据。保留接口委托不自动证明外部verifier可靠，仍需审计。 教学例：把杯子藏进抽屉增加寻找难度，不能把‘看到抽屉’改成‘成功放好杯子’的评分条件。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-envharness-276371bd" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-c4cf20a5f50b7edf">EnvHarness为什么修改环境交互，却要保留基础环境的verifier？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvharness">EnvHarness: Awakening Static Worlds for Agent Learning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Washington University in St. Louis</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>目标是提供有针对性的练习，而不是让新生成的世界随意定义成功。Stage/Contract仍由基础环境判断任务是否完成；串行Chain合取两个原判据。保留接口委托不自动证明外部verifier可靠，仍需审计。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把杯子藏进抽屉增加寻找难度，不能把‘看到抽屉’改成‘成功放好杯子’的评分条件。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.19880">原论文</a> · <a href="../../../../agent-research/2608.19880-envharness/">实现解读</a> · <a href="#qa-c4cf20a5f50b7edf">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envharness" data-paper-title="EnvHarness: Awakening Static Worlds for Agent Learning" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvHarness: Awakening Static Worlds for Agent Learning Agent Washington University in St. Louis 2026-08-20 静态环境不能针对当前策略的弱点持续提供练习。EnvHarness 不从头生成世界或替换评分器，而是在固定环境的 reset/step/observe/evaluate 接口外加包装层：Stage 改初始可达状态；Contract 改允许动作、转换反馈和观察；Chain 延长任务。原成功判据仍由基础环境判断，串行链组合各自成功。EnvRigger 先观察策略轨迹，再 Diagnose、Write、Validate，针对失败提供脚手架，针对全成功任务增加难度。 完整商业模型、五 benchmark、环境设计、技能评测及 RL 矩阵成本过高，不复现（审查 DONE）。未实现 EnvRigger 的轨迹诊断／组件生成／fresh-rollout 验收、技能提取、策略、RL、桥接真实 Docker／浏览器／游戏环境、上游持久化与源码编译隔离。L1 CPU 环境控制组件，不是 EnvRigger 或 Agent 学习系统。本地只做 Stage／Contract／串行 Chain 的接口语义；外部环境与 verifier 必须真实且可信，toy transition 真值表不表示 Agent 成功率。  环境与Agent共同进化 可组合环境接口 Agent 运行流程与自进化：改的是哪一层 Stage为什么重放普通动作，并调用notify_replay_complete？ 动作重放使初始状态来自环境可达路径而非私有字段注入；随后通知环境恢复episode计数，避免准备阶段占用策略预算。可复现仍依赖seeded reset与底层确定性；本地拒绝准备重放已经完成任务的情况。 教学例：先拿杯子放进抽屉再关门作为初态，但这些准备动作不应减少后续策略的可用步数。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-38f8c845ef16aba5">Stage为什么重放普通动作，并调用notify_replay_complete？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvharness">EnvHarness: Awakening Static Worlds for Agent Learning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Washington University in St. Louis</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>动作重放使初始状态来自环境可达路径而非私有字段注入；随后通知环境恢复episode计数，避免准备阶段占用策略预算。可复现仍依赖seeded reset与底层确定性；本地拒绝准备重放已经完成任务的情况。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：先拿杯子放进抽屉再关门作为初态，但这些准备动作不应减少后续策略的可用步数。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射、结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.19880">原论文</a> · <a href="../../../../agent-research/2608.19880-envharness/">实现解读</a> · <a href="#qa-38f8c845ef16aba5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envharness" data-paper-title="EnvHarness: Awakening Static Worlds for Agent Learning" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvHarness: Awakening Static Worlds for Agent Learning Agent Washington University in St. Louis 2026-08-20 静态环境不能针对当前策略的弱点持续提供练习。EnvHarness 不从头生成世界或替换评分器，而是在固定环境的 reset/step/observe/evaluate 接口外加包装层：Stage 改初始可达状态；Contract 改允许动作、转换反馈和观察；Chain 延长任务。原成功判据仍由基础环境判断，串行链组合各自成功。EnvRigger 先观察策略轨迹，再 Diagnose、Write、Validate，针对失败提供脚手架，针对全成功任务增加难度。 完整商业模型、五 benchmark、环境设计、技能评测及 RL 矩阵成本过高，不复现（审查 DONE）。未实现 EnvRigger 的轨迹诊断／组件生成／fresh-rollout 验收、技能提取、策略、RL、桥接真实 Docker／浏览器／游戏环境、上游持久化与源码编译隔离。L1 CPU 环境控制组件，不是 EnvRigger 或 Agent 学习系统。本地只做 Stage／Contract／串行 Chain 的接口语义；外部环境与 verifier 必须真实且可信，toy transition 真值表不表示 Agent 成功率。  环境与Agent共同进化 可组合环境接口 Agent 运行流程与自进化：改的是哪一层 EnvHarness与Harness²都叫harness，改变的是同一层吗？ 不是。Harness²修改固定模型外的工具、记忆、提示与脚本，并根据执行对照积累改进经验；EnvHarness包装固定环境的初态、动作/观察和任务长度。两者可以概念上互补，但本地并未集成二者，也不能把环境toy检查当成agent能力改进。 教学例：给agent加测试工具是agent harness；禁止环境中的直接提交捷径是environment harness，影响变量和归因不同。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-ec0de8774f4b1f0a">EnvHarness与Harness²都叫harness，改变的是同一层吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvharness">EnvHarness: Awakening Static Worlds for Agent Learning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Washington University in St. Louis</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不是。Harness²修改固定模型外的工具、记忆、提示与脚本，并根据执行对照积累改进经验；EnvHarness包装固定环境的初态、动作/观察和任务长度。两者可以概念上互补，但本地并未集成二者，也不能把环境toy检查当成agent能力改进。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：给agent加测试工具是agent harness；禁止环境中的直接提交捷径是environment harness，影响变量和归因不同。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.19880">原论文</a> · <a href="../../../../agent-research/2608.19880-envharness/">实现解读</a> · <a href="#qa-ec0de8774f4b1f0a">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:envharness" data-paper-title="EnvHarness: Awakening Static Worlds for Agent Learning" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="EnvHarness: Awakening Static Worlds for Agent Learning Agent Washington University in St. Louis 2026-08-20 静态环境不能针对当前策略的弱点持续提供练习。EnvHarness 不从头生成世界或替换评分器，而是在固定环境的 reset/step/observe/evaluate 接口外加包装层：Stage 改初始可达状态；Contract 改允许动作、转换反馈和观察；Chain 延长任务。原成功判据仍由基础环境判断，串行链组合各自成功。EnvRigger 先观察策略轨迹，再 Diagnose、Write、Validate，针对失败提供脚手架，针对全成功任务增加难度。 完整商业模型、五 benchmark、环境设计、技能评测及 RL 矩阵成本过高，不复现（审查 DONE）。未实现 EnvRigger 的轨迹诊断／组件生成／fresh-rollout 验收、技能提取、策略、RL、桥接真实 Docker／浏览器／游戏环境、上游持久化与源码编译隔离。L1 CPU 环境控制组件，不是 EnvRigger 或 Agent 学习系统。本地只做 Stage／Contract／串行 Chain 的接口语义；外部环境与 verifier 必须真实且可信，toy transition 真值表不表示 Agent 成功率。  环境与Agent共同进化 可组合环境接口 Agent 运行流程与自进化：改的是哪一层 串行Chain里A完成了，什么时候不能启动B，也不能返回成功？ A的原verifier失败或共享步预算已耗尽时，不启动B；B未执行或未成功，合取就不成立。B只在成功交接时lazy reset，每段原verifier在边界缓存，evaluate不反复运行昂贵scorer。 教学例：总预算两步，A正好两步成功，B还未开始；不能把A成功记成组合任务成功，也不能偷偷给B新预算。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-950a6e15f5a7a4bb">串行Chain里A完成了，什么时候不能启动B，也不能返回成功？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aenvharness">EnvHarness: Awakening Static Worlds for Agent Learning</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Washington University in St. Louis</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>A的原verifier失败或共享步预算已耗尽时，不启动B；B未执行或未成功，合取就不成立。B只在成功交接时lazy reset，每段原verifier在边界缓存，evaluate不反复运行昂贵scorer。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：总预算两步，A正好两步成功，B还未开始；不能把A成功记成组合任务成功，也不能偷偷给B新预算。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射、结果与负控；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.19880">原论文</a> · <a href="../../../../agent-research/2608.19880-envharness/">实现解读</a> · <a href="#qa-950a6e15f5a7a4bb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-gym" data-paper-title="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback Agent Google Cloud 2026-08-16 业务规则变化往往比 Agent 代码发布更快。Agent Gym 不重新训练或直接改写 acting agent，而在其 JSON 产物之后加独立纠错规则层：确定性条件检测、按作用域收集、按动作层级合并，再由领域专家审核新规则。规则和原 Agent 可以独立版本化、撤销与审计。 完整系统成本过高，不复现（审查 DONE）。三 seed 诊断使用相同明确构造的规则合同：四条匹配规则中，同 scope 的低优先规则被抑制；仅纯 CPU / L1：ALF 确定性规则、真实 JSON 状态变更、三层动作合并执行与显式人工准入。没有真实发票 Agent、LLM 规则发现或语义审查。完整系统成本过高，不复现（审查 DONE）。这是 Google 官网触发的八月论文补漏，不是 11 月 12 日新首发。Condition 实际支持八个原文描述的常用操作：equals、not_equals、contains、starts_with、greater_than、less_than、in_list、is_null；  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 Agent Gym为什么不把每条新业务例外都变成一次模型重训？ 它把原acting agent与下游ALF规则层分开。显式条件只在匹配的案例上修正JSON，专家可以审核、关闭和回滚规则；原Agent和模型权重不必为每条例外改变。自动把规则晋升回原Agent仍是未来工作。 教学例：紧急维修低于2000的授权例外可做窄条件纠错；这不等于模型已学会所有新采购规则，也不应放宽无关案例。 2026-11-12">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-agent-gym-41ee8f46" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-5527f5b42e559e98">Agent Gym为什么不把每条新业务例外都变成一次模型重训？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-gym">Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-12 · Google Cloud</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它把原acting agent与下游ALF规则层分开。显式条件只在匹配的案例上修正JSON，专家可以审核、关闭和回滚规则；原Agent和模型权重不必为每条例外改变。自动把规则晋升回原Agent仍是未来工作。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：紧急维修低于2000的授权例外可做窄条件纠错；这不等于模型已学会所有新采购规则，也不应放宽无关案例。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.15591">原论文</a> · <a href="../../../../agent-research/2608.15591-agent-gym/">实现解读</a> · <a href="#qa-5527f5b42e559e98">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-gym" data-paper-title="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback Agent Google Cloud 2026-08-16 业务规则变化往往比 Agent 代码发布更快。Agent Gym 不重新训练或直接改写 acting agent，而在其 JSON 产物之后加独立纠错规则层：确定性条件检测、按作用域收集、按动作层级合并，再由领域专家审核新规则。规则和原 Agent 可以独立版本化、撤销与审计。 完整系统成本过高，不复现（审查 DONE）。三 seed 诊断使用相同明确构造的规则合同：四条匹配规则中，同 scope 的低优先规则被抑制；仅纯 CPU / L1：ALF 确定性规则、真实 JSON 状态变更、三层动作合并执行与显式人工准入。没有真实发票 Agent、LLM 规则发现或语义审查。完整系统成本过高，不复现（审查 DONE）。这是 Google 官网触发的八月论文补漏，不是 11 月 12 日新首发。Condition 实际支持八个原文描述的常用操作：equals、not_equals、contains、starts_with、greater_than、less_than、in_list、is_null；  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 为什么ALF必须合并动作，并按Continuation→Patch→Edit执行？ 多条规则分别运行LLM容易互相覆盖。先合并续跑到最早阶段，再对目标字段并集做一次patch，最后保留常量编辑，既保留纠错优先关系又把两个LLM层限制为最多两次调用。同scope还只选首条优先匹配规则。 教学例：续跑把status改为continued，patch改为patched，最终常量规则改为approved；若先Edit后续跑，approved就会丢失。 2026-11-12">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-334aac28baa9e4e5">为什么ALF必须合并动作，并按Continuation→Patch→Edit执行？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-gym">Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-12 · Google Cloud</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>多条规则分别运行LLM容易互相覆盖。先合并续跑到最早阶段，再对目标字段并集做一次patch，最后保留常量编辑，既保留纠错优先关系又把两个LLM层限制为最多两次调用。同scope还只选首条优先匹配规则。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：续跑把status改为continued，patch改为patched，最终常量规则改为approved；若先Edit后续跑，approved就会丢失。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.15591">原论文</a> · <a href="../../../../agent-research/2608.15591-agent-gym/">实现解读</a> · <a href="#qa-334aac28baa9e4e5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-gym" data-paper-title="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback Agent Google Cloud 2026-08-16 业务规则变化往往比 Agent 代码发布更快。Agent Gym 不重新训练或直接改写 acting agent，而在其 JSON 产物之后加独立纠错规则层：确定性条件检测、按作用域收集、按动作层级合并，再由领域专家审核新规则。规则和原 Agent 可以独立版本化、撤销与审计。 完整系统成本过高，不复现（审查 DONE）。三 seed 诊断使用相同明确构造的规则合同：四条匹配规则中，同 scope 的低优先规则被抑制；仅纯 CPU / L1：ALF 确定性规则、真实 JSON 状态变更、三层动作合并执行与显式人工准入。没有真实发票 Agent、LLM 规则发现或语义审查。完整系统成本过高，不复现（审查 DONE）。这是 Google 官网触发的八月论文补漏，不是 11 月 12 日新首发。Condition 实际支持八个原文描述的常用操作：equals、not_equals、contains、starts_with、greater_than、less_than、in_list、is_null；  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 Agent Gym的规则批准与PASE的程序patch接受，有什么不同？ Agent Gym核对目标与collateral后由SME显式批准下游纠错规则，运行时不直接编辑原Agent。PASE维护skill/program配对，以held-out validation严格改善决定是否接受程序替换。人工规则治理和测得的任务效果准入不能互相充当证据。 教学例：一个采购例外经专家授权可以保留；一个电子表格程序即使语法正确，也须validation分数提高才被PASE接受，不能拿专家喜欢代替分数。 2026-11-12">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-7c780d5921f4153c">Agent Gym的规则批准与PASE的程序patch接受，有什么不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-gym">Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-12 · Google Cloud</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Agent Gym核对目标与collateral后由SME显式批准下游纠错规则，运行时不直接编辑原Agent。PASE维护skill/program配对，以held-out validation严格改善决定是否接受程序替换。人工规则治理和测得的任务效果准入不能互相充当证据。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个采购例外经专家授权可以保留；一个电子表格程序即使语法正确，也须validation分数提高才被PASE接受，不能拿专家喜欢代替分数。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.15591">原论文</a> · <a href="../../../../agent-research/2608.15591-agent-gym/">实现解读</a> · <a href="#qa-7c780d5921f4153c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agent-gym" data-paper-title="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback Agent Google Cloud 2026-08-16 业务规则变化往往比 Agent 代码发布更快。Agent Gym 不重新训练或直接改写 acting agent，而在其 JSON 产物之后加独立纠错规则层：确定性条件检测、按作用域收集、按动作层级合并，再由领域专家审核新规则。规则和原 Agent 可以独立版本化、撤销与审计。 完整系统成本过高，不复现（审查 DONE）。三 seed 诊断使用相同明确构造的规则合同：四条匹配规则中，同 scope 的低优先规则被抑制；仅纯 CPU / L1：ALF 确定性规则、真实 JSON 状态变更、三层动作合并执行与显式人工准入。没有真实发票 Agent、LLM 规则发现或语义审查。完整系统成本过高，不复现（审查 DONE）。这是 Google 官网触发的八月论文补漏，不是 11 月 12 日新首发。Condition 实际支持八个原文描述的常用操作：equals、not_equals、contains、starts_with、greater_than、less_than、in_list、is_null；  Harness与自进化 规则纠错与人工治理 Agent 运行流程与自进化：改的是哪一层 本地ALF的批准字段和callback通过，能证明是真人批准或语义正确吗？ 不能。组件要求精确规则摘要、目标匹配、外部具名批准及collateral警告确认，但不认证真人身份；callback必须返回真实修订JSON而不是success标签，仍不证明修正符合业务语义。八个条件操作也不是论文全部21个操作或完整Agent。 教学例：callback把合法字符串状态改成错误字符串仍可能过类型检查，所以返回semantic_correctness_verified=false；缺批准或改错字段类型则机械拒绝。 2026-11-12">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-e0516cad368c1716">本地ALF的批准字段和callback通过，能证明是真人批准或语义正确吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagent-gym">Agent Gym: A Framework for Continuous Evaluation and Evolution of LLM Agents Through Human-in-the-Loop Feedback</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-12 · Google Cloud</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。组件要求精确规则摘要、目标匹配、外部具名批准及collateral警告确认，但不认证真人身份；callback必须返回真实修订JSON而不是success标签，仍不证明修正符合业务语义。八个条件操作也不是论文全部21个操作或完整Agent。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：callback把合法字符串状态改成错误字符串仍可能过类型检查，所以返回semantic_correctness_verified=false；缺批准或改错字段类型则机械拒绝。</p>
<p class="ar-learning-sources">依据：数据协议与代码映射、结果、负控与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.15591">原论文</a> · <a href="../../../../agent-research/2608.15591-agent-gym/">实现解读</a> · <a href="#qa-e0516cad368c1716">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:openloopevolve" data-paper-title="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks Agent Tsinghua University 2026-08-10 把 observation/planning/memory/action/verification/recovery 等 Loop Policy 资产版本化，以 Champion–Challenger、发布监控和回滚治理进化。 复现级别：核心 Agent 机制 mini-suite。复现级别：核心 Agent 机制 mini-suite。本地实现独立规划、记忆、credit assignment 或拓扑路径，并在确定性任务上记录过程计数；不是原论文完整外部环境。确定性 mini-suite 不访问真实浏览器、AppWorld、SWE-bench 或外部工具服务；它验证机制分支、过程状态和报告契约可执行。完整环境结果需按原文资源另行复现。运行目录是 runs/agent-research/，仓库只保存指标。另见 ../../experiments/。  自进化 策略治理 Agent 运行流程与自进化：改的是哪一层 Loop Policy 为什么不仅是一段 system prompt？ 观察、规划、记忆、行动、验证与恢复等资产共同决定长程行为，版本化需覆盖这些组件及其组合。只改提示可能漏掉真正瓶颈，只有保存可执行版本、比较并监控，才可追踪进化；资产文件齐全也不等于其行为有效。 例如提示要求“失败后重试”，若工具恢复中间件仍不能辨认超时，实际循环未必具备有效恢复能力。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-openloopevolve-709aab65" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-4968c00f9e6ec87b">Loop Policy 为什么不仅是一段 system prompt？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aopenloopevolve">OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>观察、规划、记忆、行动、验证与恢复等资产共同决定长程行为，版本化需覆盖这些组件及其组合。只改提示可能漏掉真正瓶颈，只有保存可执行版本、比较并监控，才可追踪进化；资产文件齐全也不等于其行为有效。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如提示要求“失败后重试”，若工具恢复中间件仍不能辨认超时，实际循环未必具备有效恢复能力。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.09380">原论文</a> · <a href="../../../../agent-research/2608.09380-openloopevolve/">实现解读</a> · <a href="#qa-4968c00f9e6ec87b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:openloopevolve" data-paper-title="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks Agent Tsinghua University 2026-08-10 把 observation/planning/memory/action/verification/recovery 等 Loop Policy 资产版本化，以 Champion–Challenger、发布监控和回滚治理进化。 复现级别：核心 Agent 机制 mini-suite。复现级别：核心 Agent 机制 mini-suite。本地实现独立规划、记忆、credit assignment 或拓扑路径，并在确定性任务上记录过程计数；不是原论文完整外部环境。确定性 mini-suite 不访问真实浏览器、AppWorld、SWE-bench 或外部工具服务；它验证机制分支、过程状态和报告契约可执行。完整环境结果需按原文资源另行复现。运行目录是 runs/agent-research/，仓库只保存指标。另见 ../../experiments/。  自进化 策略治理 Agent 运行流程与自进化：改的是哪一层 Champion–Challenger 之外，为什么还需要发布监控与回滚？ 离线候选优于冠军不保证上线分布和长期交互同样稳定，监控发现新退化后需要可追溯地恢复旧版本。版本化涵盖观察、规划、记忆、验证和恢复等资产，避免只记录模型名；发布治理是进化闭环的一部分，不能以候选评测一次通过替代。 例如挑战者在开发任务更省调用，上线却在权限错误时循环，监控应定位版本并回滚到旧策略，而不是继续无界试错。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-0f68c8d27ea47fea">Champion–Challenger 之外，为什么还需要发布监控与回滚？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aopenloopevolve">OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>离线候选优于冠军不保证上线分布和长期交互同样稳定，监控发现新退化后需要可追溯地恢复旧版本。版本化涵盖观察、规划、记忆、验证和恢复等资产，避免只记录模型名；发布治理是进化闭环的一部分，不能以候选评测一次通过替代。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如挑战者在开发任务更省调用，上线却在权限错误时循环，监控应定位版本并回滚到旧策略，而不是继续无界试错。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.09380">原论文</a> · <a href="../../../../agent-research/2608.09380-openloopevolve/">实现解读</a> · <a href="#qa-0f68c8d27ea47fea">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:openloopevolve" data-paper-title="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks Agent Tsinghua University 2026-08-10 把 observation/planning/memory/action/verification/recovery 等 Loop Policy 资产版本化，以 Champion–Challenger、发布监控和回滚治理进化。 复现级别：核心 Agent 机制 mini-suite。复现级别：核心 Agent 机制 mini-suite。本地实现独立规划、记忆、credit assignment 或拓扑路径，并在确定性任务上记录过程计数；不是原论文完整外部环境。确定性 mini-suite 不访问真实浏览器、AppWorld、SWE-bench 或外部工具服务；它验证机制分支、过程状态和报告契约可执行。完整环境结果需按原文资源另行复现。运行目录是 runs/agent-research/，仓库只保存指标。另见 ../../experiments/。  自进化 策略治理 Agent 运行流程与自进化：改的是哪一层 Champion–Challenger 与每轮直接覆盖当前策略有什么区别？ 保留 champion 作为已验基线，challenger 经过比较再发布，并在运行监控中必要时回滚，减少未经验证改动长期污染。发布门需要实际评价与版本证据，不能把候选自评更好当接纳，线上监控也不等于自动允许任何外部部署。 例如新恢复策略在验证好但上线后出现新退化，应能恢复具体旧版本，而不是只剩一份被覆盖的配置。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-8f8d343b5c61d073">Champion–Challenger 与每轮直接覆盖当前策略有什么区别？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aopenloopevolve">OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>保留 champion 作为已验基线，challenger 经过比较再发布，并在运行监控中必要时回滚，减少未经验证改动长期污染。发布门需要实际评价与版本证据，不能把候选自评更好当接纳，线上监控也不等于自动允许任何外部部署。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如新恢复策略在验证好但上线后出现新退化，应能恢复具体旧版本，而不是只剩一份被覆盖的配置。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.09380">原论文</a> · <a href="../../../../agent-research/2608.09380-openloopevolve/">实现解读</a> · <a href="#qa-8f8d343b5c61d073">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:openloopevolve" data-paper-title="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks Agent Tsinghua University 2026-08-10 把 observation/planning/memory/action/verification/recovery 等 Loop Policy 资产版本化，以 Champion–Challenger、发布监控和回滚治理进化。 复现级别：核心 Agent 机制 mini-suite。复现级别：核心 Agent 机制 mini-suite。本地实现独立规划、记忆、credit assignment 或拓扑路径，并在确定性任务上记录过程计数；不是原论文完整外部环境。确定性 mini-suite 不访问真实浏览器、AppWorld、SWE-bench 或外部工具服务；它验证机制分支、过程状态和报告契约可执行。完整环境结果需按原文资源另行复现。运行目录是 runs/agent-research/，仓库只保存指标。另见 ../../experiments/。  自进化 策略治理 Agent 运行流程与自进化：改的是哪一层 本地版本和回滚状态是否已证明真实长期在线自演化？ 没有。本地确定性 PlanBench 只验证机制分支、版本状态与报告，没有真实浏览器、服务或 YC-Bench。代理成本、发布标志和回滚次数是控制证据，不是线上风险或成功率，原文 online/offline 结果不能直接搬成当前实测。 例如状态从 challenger 变 champion 可由规则触发，若未实际跑模型和工具，不能宣称已发布更强 Agent。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-a5becae453b70928">本地版本和回滚状态是否已证明真实长期在线自演化？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aopenloopevolve">OpenLoopEvolve: A Verifiable Self-Evolution Framework for Loop Policies in Long-Horizon Complex Tasks</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Tsinghua University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>没有。本地确定性 PlanBench 只验证机制分支、版本状态与报告，没有真实浏览器、服务或 YC-Bench。代理成本、发布标志和回滚次数是控制证据，不是线上风险或成功率，原文 online/offline 结果不能直接搬成当前实测。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如状态从 challenger 变 champion 可由规则触发，若未实际跑模型和工具，不能宣称已发布更强 Agent。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2608.09380">原论文</a> · <a href="../../../../agent-research/2608.09380-openloopevolve/">实现解读</a> · <a href="#qa-a5becae453b70928">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx" data-paper-title="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems Agent Kuaishou 2026-06-26 传统推荐迭代需要工程师串联假设、生产代码、上线 A/B 和归因，经验也难以跨实验积累。AgentX 将流程改造成四阶段闭环：Brainstorm Agent 从实验库、系统知识、数据分析和外部论文生成有证据的候选；Developing Agent 在仓库约束下实现并验证；Evaluation Agent 用护栏否决的线上 A/B 判断；最后以 SGPO 从成功与失败轨迹更新 Agent harness。 复现级别：核心闭环 mini-suite。复现级别：核心闭环 mini-suite。本地实现 Brainstorm、Developing、Evaluation 与 Harness Evolution 四阶段控制流，并验证实验知识复用带来的执行成本下降。本地没有 Kuaishou 内部仓库、流量平台、线上用户或 SGPO 大模型训练，因此不能复现论文的业务增益。mini-suite 验证的是四阶段闭环、正负结果资产化、验证门槛与跨 episode 复用；average proxy cost 仅是控制流成本，不冒充人效、收入或线上时长。  研究自动化 工业推荐 Agent Agent 运行流程与自进化：改的是哪一层 四阶段闭环为什么让失败轨迹也进入实验知识库？ 失败可说明实现限制、护栏风险和不成立假设，帮助后续提案避免重复；只收成功会产生幸存者偏差。Brainstorm、Developing、Evaluation 与 SGPO 分工串联证据、代码、线上验证及经验更新，仍需区分作者生产系统与本地控制流。 例如某特征离线涨分却线上伤害延迟，记录失败及条件可防下一轮再次提出同样高风险方案。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-agentx-26ba162a" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2476b944234ef8ff">四阶段闭环为什么让失败轨迹也进入实验知识库？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx">AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>失败可说明实现限制、护栏风险和不成立假设，帮助后续提案避免重复；只收成功会产生幸存者偏差。Brainstorm、Developing、Evaluation 与 SGPO 分工串联证据、代码、线上验证及经验更新，仍需区分作者生产系统与本地控制流。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如某特征离线涨分却线上伤害延迟，记录失败及条件可防下一轮再次提出同样高风险方案。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.26859">原论文</a> · <a href="../../../../agent-research/2606.26859-agentx/">实现解读</a> · <a href="#qa-2476b944234ef8ff">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx" data-paper-title="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems Agent Kuaishou 2026-06-26 传统推荐迭代需要工程师串联假设、生产代码、上线 A/B 和归因，经验也难以跨实验积累。AgentX 将流程改造成四阶段闭环：Brainstorm Agent 从实验库、系统知识、数据分析和外部论文生成有证据的候选；Developing Agent 在仓库约束下实现并验证；Evaluation Agent 用护栏否决的线上 A/B 判断；最后以 SGPO 从成功与失败轨迹更新 Agent harness。 复现级别：核心闭环 mini-suite。复现级别：核心闭环 mini-suite。本地实现 Brainstorm、Developing、Evaluation 与 Harness Evolution 四阶段控制流，并验证实验知识复用带来的执行成本下降。本地没有 Kuaishou 内部仓库、流量平台、线上用户或 SGPO 大模型训练，因此不能复现论文的业务增益。mini-suite 验证的是四阶段闭环、正负结果资产化、验证门槛与跨 episode 复用；average proxy cost 仅是控制流成本，不冒充人效、收入或线上时长。  研究自动化 工业推荐 Agent Agent 运行流程与自进化：改的是哪一层 主指标显著改善后，为什么护栏越界仍能否决候选发布？ 推荐系统需要在目标收益与关键约束之间满足共同条件，单指标上涨可能以稳定性或其他重要体验为代价。Evaluation Agent 用线上证据和护栏否决，成功失败都写回实验知识；harness 学习依据完整轨迹，而不是只筛赢家形成乐观偏差。 例如点击率提高却导致关键时延明显越界，不能只拿上涨指标宣称可上线；失败原因也应进入下一轮提案证据。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-5c6f98a0c4e7b3e7">主指标显著改善后，为什么护栏越界仍能否决候选发布？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx">AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>推荐系统需要在目标收益与关键约束之间满足共同条件，单指标上涨可能以稳定性或其他重要体验为代价。Evaluation Agent 用线上证据和护栏否决，成功失败都写回实验知识；harness 学习依据完整轨迹，而不是只筛赢家形成乐观偏差。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如点击率提高却导致关键时延明显越界，不能只拿上涨指标宣称可上线；失败原因也应进入下一轮提案证据。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.26859">原论文</a> · <a href="../../../../agent-research/2606.26859-agentx/">实现解读</a> · <a href="#qa-5c6f98a0c4e7b3e7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx" data-paper-title="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems Agent Kuaishou 2026-06-26 传统推荐迭代需要工程师串联假设、生产代码、上线 A/B 和归因，经验也难以跨实验积累。AgentX 将流程改造成四阶段闭环：Brainstorm Agent 从实验库、系统知识、数据分析和外部论文生成有证据的候选；Developing Agent 在仓库约束下实现并验证；Evaluation Agent 用护栏否决的线上 A/B 判断；最后以 SGPO 从成功与失败轨迹更新 Agent harness。 复现级别：核心闭环 mini-suite。复现级别：核心闭环 mini-suite。本地实现 Brainstorm、Developing、Evaluation 与 Harness Evolution 四阶段控制流，并验证实验知识复用带来的执行成本下降。本地没有 Kuaishou 内部仓库、流量平台、线上用户或 SGPO 大模型训练，因此不能复现论文的业务增益。mini-suite 验证的是四阶段闭环、正负结果资产化、验证门槛与跨 episode 复用；average proxy cost 仅是控制流成本，不冒充人效、收入或线上时长。  研究自动化 工业推荐 Agent Agent 运行流程与自进化：改的是哪一层 离线实现验证与生产线上 A/B，在 AgentX 中分别支持什么结论？ 离线检查能发现代码、数据和运行合同问题，为进入安全流量提供准备；线上 A/B 才观察业务环境中主指标及护栏的变化。二者任务和风险口径不同，离线通过不能替代线上发布判定。作者生产证据也不能由本地小型 episode 或更新计数冒充。 教学例：推荐代码通过单元测试，仅说明实现可进入后续实验；是否改善用户行为且不损害延迟，还需对应流量下的对照。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-594ae560d1f3665d">离线实现验证与生产线上 A/B，在 AgentX 中分别支持什么结论？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx">AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>离线检查能发现代码、数据和运行合同问题，为进入安全流量提供准备；线上 A/B 才观察业务环境中主指标及护栏的变化。二者任务和风险口径不同，离线通过不能替代线上发布判定。作者生产证据也不能由本地小型 episode 或更新计数冒充。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：推荐代码通过单元测试，仅说明实现可进入后续实验；是否改善用户行为且不损害延迟，还需对应流量下的对照。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.26859">原论文</a> · <a href="../../../../agent-research/2606.26859-agentx/">实现解读</a> · <a href="#qa-594ae560d1f3665d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:agentx" data-paper-title="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems Agent Kuaishou 2026-06-26 传统推荐迭代需要工程师串联假设、生产代码、上线 A/B 和归因，经验也难以跨实验积累。AgentX 将流程改造成四阶段闭环：Brainstorm Agent 从实验库、系统知识、数据分析和外部论文生成有证据的候选；Developing Agent 在仓库约束下实现并验证；Evaluation Agent 用护栏否决的线上 A/B 判断；最后以 SGPO 从成功与失败轨迹更新 Agent harness。 复现级别：核心闭环 mini-suite。复现级别：核心闭环 mini-suite。本地实现 Brainstorm、Developing、Evaluation 与 Harness Evolution 四阶段控制流，并验证实验知识复用带来的执行成本下降。本地没有 Kuaishou 内部仓库、流量平台、线上用户或 SGPO 大模型训练，因此不能复现论文的业务增益。mini-suite 验证的是四阶段闭环、正负结果资产化、验证门槛与跨 episode 复用；average proxy cost 仅是控制流成本，不冒充人效、收入或线上时长。  研究自动化 工业推荐 Agent Agent 运行流程与自进化：改的是哪一层 本地 120 个 episode 的 policy update 计数能说明 SGPO 大模型训练吗？ 不能。本地验证四阶段、资产化和复用状态，没有快手仓库、用户流量或 SGPO 训练。average proxy cost 不是人效、收入或用户时长；原文上线收益属作者证据，不能用确定性满分声称复刻工业推荐系统迭代。 例如实验知识复用一百零八次是本地流程计数，没有真实 A/B 就不能将它换算成年化收入或生产业务价值。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-296e78851537b605">本地 120 个 episode 的 policy update 计数能说明 SGPO 大模型训练吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aagentx">AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Kuaishou</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。本地验证四阶段、资产化和复用状态，没有快手仓库、用户流量或 SGPO 训练。average proxy cost 不是人效、收入或用户时长；原文上线收益属作者证据，不能用确定性满分声称复刻工业推荐系统迭代。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如实验知识复用一百零八次是本地流程计数，没有真实 A/B 就不能将它换算成年化收入或生产业务价值。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.26859">原论文</a> · <a href="../../../../agent-research/2606.26859-agentx/">实现解读</a> · <a href="#qa-296e78851537b605">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:apex-prompt" data-paper-title="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection Agent Google 2026-06-09 同一提示谱系的候选往往在许多样本上全对或全错，全部重测浪费预算；随提示改进，哪些错误可修、哪些样本可区分候选也会改变。APEX不更新模型权重，而是用稀疏历史成绩动态分层：Mixed-Fail优先用于外部LLM批评/变异，Mixed-unknown必须进入候选比较，再用正负配额检查修复与回退。Easy/Hard只是近期观测的一致性，不是永久难度或因果可修复性证明。 完整实验成本过高，不复现（审查 DONE），不自动重试。component_only、L1 CPU机制诊断；component_only、L1 CPU机制诊断；不生成提示、不执行LLM或judge，不是完整APEX或Evolve能力。完整实验成本过高，不复现（审查 DONE），不自动重试。SparseHistory保存唯一提示ID、有序谱系、开发样本ID与二元成绩/None，不包含query、参考答案、隐藏全成绩表或测试数据。部分分须由外部评测按论文“只有满分算1”先转换；本地拒绝0.5而不擅自解释。每个提示只有一行，增量评测填充父行并追加新候选行，避免重复计算同一缓存为多代历史。  自进化 自动提示优化 动态数据选择 评测预算与缓存 Agent 运行流程与自进化：改的是哪一层 APEX优化模型权重、提示，还是数据集本身？ 最终优化对象是提示，模型权重不变；独特之处是沿提示谱系动态选择开发数据，用Mixed-Fail指导变异、Mixed-unknown和正负配额指导比较。Easy/Hard/Mixed是近期二元观测分类，不是改写标签或保证某题可修。 教学例：某题在父辈提示上先对后错，应作为Mixed-Fail检查回退；三个最近提示都错的题是Hard，不代表给它更多调用就能补足模型知识。 2026-11-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-apex-prompt-51ada09c" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-ec164a306e7cdb78">APEX优化模型权重、提示，还是数据集本身？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aapex-prompt">APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-29 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>最终优化对象是提示，模型权重不变；独特之处是沿提示谱系动态选择开发数据，用Mixed-Fail指导变异、Mixed-unknown和正负配额指导比较。Easy/Hard/Mixed是近期二元观测分类，不是改写标签或保证某题可修。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：某题在父辈提示上先对后错，应作为Mixed-Fail检查回退；三个最近提示都错的题是Hard，不代表给它更多调用就能补足模型知识。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、结果、负控与未规定情形；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.11459v1">原论文</a> · <a href="../../../../agent-research/2606.11459-apex-prompt/">实现解读</a> · <a href="#qa-ec164a306e7cdb78">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:apex-prompt" data-paper-title="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection Agent Google 2026-06-09 同一提示谱系的候选往往在许多样本上全对或全错，全部重测浪费预算；随提示改进，哪些错误可修、哪些样本可区分候选也会改变。APEX不更新模型权重，而是用稀疏历史成绩动态分层：Mixed-Fail优先用于外部LLM批评/变异，Mixed-unknown必须进入候选比较，再用正负配额检查修复与回退。Easy/Hard只是近期观测的一致性，不是永久难度或因果可修复性证明。 完整实验成本过高，不复现（审查 DONE），不自动重试。component_only、L1 CPU机制诊断；component_only、L1 CPU机制诊断；不生成提示、不执行LLM或judge，不是完整APEX或Evolve能力。完整实验成本过高，不复现（审查 DONE），不自动重试。SparseHistory保存唯一提示ID、有序谱系、开发样本ID与二元成绩/None，不包含query、参考答案、隐藏全成绩表或测试数据。部分分须由外部评测按论文“只有满分算1”先转换；本地拒绝0.5而不擅自解释。每个提示只有一行，增量评测填充父行并追加新候选行，避免重复计算同一缓存为多代历史。  自进化 自动提示优化 动态数据选择 评测预算与缓存 Agent 运行流程与自进化：改的是哪一层 lookback为什么不是最后k行，Mixed又为什么可以是当前未评测？ Eq6先按样本删除None，再取最近k个有效结果；tier来自这段历史，当前缓存0/1/None则是独立维度。历史有0和1但当前缺失的题属于Mixed-unknown，Algorithm1必须先纳入评测，而不是把None当错。 教学例：一题五行成绩为0、1、None、None、1。k=3应取0、1、1而判Mixed；先裁最后三行再删空只剩1，会错误判Easy。 2026-11-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-edf485f06ae40a50">lookback为什么不是最后k行，Mixed又为什么可以是当前未评测？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aapex-prompt">APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-29 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Eq6先按样本删除None，再取最近k个有效结果；tier来自这段历史，当前缓存0/1/None则是独立维度。历史有0和1但当前缺失的题属于Mixed-unknown，Algorithm1必须先纳入评测，而不是把None当错。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一题五行成绩为0、1、None、None、1。k=3应取0、1、1而判Mixed；先裁最后三行再删空只剩1，会错误判Easy。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.11459v1">原论文</a> · <a href="../../../../agent-research/2606.11459-apex-prompt/">实现解读</a> · <a href="#qa-edf485f06ae40a50">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:apex-prompt" data-paper-title="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection Agent Google 2026-06-09 同一提示谱系的候选往往在许多样本上全对或全错，全部重测浪费预算；随提示改进，哪些错误可修、哪些样本可区分候选也会改变。APEX不更新模型权重，而是用稀疏历史成绩动态分层：Mixed-Fail优先用于外部LLM批评/变异，Mixed-unknown必须进入候选比较，再用正负配额检查修复与回退。Easy/Hard只是近期观测的一致性，不是永久难度或因果可修复性证明。 完整实验成本过高，不复现（审查 DONE），不自动重试。component_only、L1 CPU机制诊断；component_only、L1 CPU机制诊断；不生成提示、不执行LLM或judge，不是完整APEX或Evolve能力。完整实验成本过高，不复现（审查 DONE），不自动重试。SparseHistory保存唯一提示ID、有序谱系、开发样本ID与二元成绩/None，不包含query、参考答案、隐藏全成绩表或测试数据。部分分须由外部评测按论文“只有满分算1”先转换；本地拒绝0.5而不擅自解释。每个提示只有一行，增量评测填充父行并追加新候选行，避免重复计算同一缓存为多代历史。  自进化 自动提示优化 动态数据选择 评测预算与缓存 Agent 运行流程与自进化：改的是哪一层 APEX、CROP与EvalAlloc都节省调用，机制能互换吗？ 不能。APEX由近期谱系成绩挑选区分候选的数据；CROP为提示优化加入准确性和长度双反馈；EvalAlloc拟合固定item参照并校准稀疏评测。它们分别改变数据选择、目标反馈和fitness估计，不是相同的省钱公式，也不能由局部测试比较能力。 教学例：把一题从Hard移到Mixed会改变APEX采样优先级；压缩同一回答的token属于CROP反馈；预测未测item并以实测覆盖预测属于EvalAlloc。三者的数字不能直接混算为费用收益。 2026-11-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-d8881e9f3c1d6886">APEX、CROP与EvalAlloc都节省调用，机制能互换吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aapex-prompt">APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-29 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。APEX由近期谱系成绩挑选区分候选的数据；CROP为提示优化加入准确性和长度双反馈；EvalAlloc拟合固定item参照并校准稀疏评测。它们分别改变数据选择、目标反馈和fitness估计，不是相同的省钱公式，也不能由局部测试比较能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：把一题从Hard移到Mixed会改变APEX采样优先级；压缩同一回答的token属于CROP反馈；预测未测item并以实测覆盖预测属于EvalAlloc。三者的数字不能直接混算为费用收益。</p>
<p class="ar-learning-sources">依据：同主题比较与边界、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.11459v1">原论文</a> · <a href="../../../../agent-research/2606.11459-apex-prompt/">实现解读</a> · <a href="#qa-d8881e9f3c1d6886">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:apex-prompt" data-paper-title="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection Agent Google 2026-06-09 同一提示谱系的候选往往在许多样本上全对或全错，全部重测浪费预算；随提示改进，哪些错误可修、哪些样本可区分候选也会改变。APEX不更新模型权重，而是用稀疏历史成绩动态分层：Mixed-Fail优先用于外部LLM批评/变异，Mixed-unknown必须进入候选比较，再用正负配额检查修复与回退。Easy/Hard只是近期观测的一致性，不是永久难度或因果可修复性证明。 完整实验成本过高，不复现（审查 DONE），不自动重试。component_only、L1 CPU机制诊断；component_only、L1 CPU机制诊断；不生成提示、不执行LLM或judge，不是完整APEX或Evolve能力。完整实验成本过高，不复现（审查 DONE），不自动重试。SparseHistory保存唯一提示ID、有序谱系、开发样本ID与二元成绩/None，不包含query、参考答案、隐藏全成绩表或测试数据。部分分须由外部评测按论文“只有满分算1”先转换；本地拒绝0.5而不擅自解释。每个提示只有一行，增量评测填充父行并追加新候选行，避免重复计算同一缓存为多代历史。  自进化 自动提示优化 动态数据选择 评测预算与缓存 Agent 运行流程与自进化：改的是哪一层 N个评测样本就等于N次新调用吗，预算不足能随便缩减必选集合吗？ 不一定。新候选每个样本需一个cell，父提示已有缓存可复用、缺失则还需一个cell。Mixed-unknown是必选，若其超过N或池/全局调用不足，本地拒绝，不发明缩减或跨池启发式；稀疏pass rate定义不完整也必须显式提供，不能用隐藏全表补齐。 教学例：选7个样本，其中父提示3个未测，则计划需要7+3=10个新cell，不是7次；剩余9次应拒绝。三seed只是重排同一成绩表，不是证明APEX节约了实际LLM费用。 2026-11-29">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-496c3044c544a5d3">N个评测样本就等于N次新调用吗，预算不足能随便缩减必选集合吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aapex-prompt">APEX: Automated Prompt Engineering eXpert with Dynamic Data Selection</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-29 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不一定。新候选每个样本需一个cell，父提示已有缓存可复用、缺失则还需一个cell。Mixed-unknown是必选，若其超过N或池/全局调用不足，本地拒绝，不发明缩减或跨池启发式；稀疏pass rate定义不完整也必须显式提供，不能用隐藏全表补齐。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：选7个样本，其中父提示3个未测，则计划需要7+3=10个新cell，不是7次；剩余9次应拒绝。三seed只是重排同一成绩表，不是证明APEX节约了实际LLM费用。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与代码映射、结果、负控与未规定情形、完整实验与成本决定；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2606.11459v1">原论文</a> · <a href="../../../../agent-research/2606.11459-apex-prompt/">实现解读</a> · <a href="#qa-496c3044c544a5d3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-one" data-paper-title="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence Agent Google Cloud AI Research 2026-05-25 研究产物看起来完整，仍可能引用虚构、分数无法复算或方法描述与代码不同。CoE 将主张连到可核验来源；独立 I1–I4 检查分数、规则、引用和方法/代码一致性。来源存在不等于主张被支持。原文 §3 与 §5 完整实验成本过高，不复现（审查 DONE）。本地实现低成本 CoE 机械核验内核与语义审计接口，不是完整自主科学家。固定刺激为 L0；完整实验成本过高，不复现（审查 DONE）。canonical evaluator 的可信性、日志是否由实际实验产生、语义判断是否正确仍由上层证据保障；哈希只能证明“相同字节”，不能证明“字节描述了真实实验”。本地不将任意 Python callback 当安全沙箱。  科学研究 Agent 证据链与完整性审计 Agent 运行流程与自进化：改的是哪一层 Scientist-One 为什么要让研究主张能被独立追溯和重新核查？ 自动研究可生成许多代码、图表和结论，但报告中的数字可能缺少真实执行或与来源口径不一致。Scientist-One 研究把主张、证据与执行记录连接起来，使读者能检查结论从何而来。证据链存在只是审计入口，仍需核对内容、单位和实验阶段，不能用哈希代替真实性。 教学例：报告写准确率提升，应能追到对应数据划分与运行结果；找到一个有哈希的文件，并不能证明里面记录的是准确率。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-scientist-one-ba34af9f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-0de4476b19cd6939">Scientist-One 为什么要让研究主张能被独立追溯和重新核查？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-one">ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>自动研究可生成许多代码、图表和结论，但报告中的数字可能缺少真实执行或与来源口径不一致。Scientist-One 研究把主张、证据与执行记录连接起来，使读者能检查结论从何而来。证据链存在只是审计入口，仍需核对内容、单位和实验阶段，不能用哈希代替真实性。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：报告写准确率提升，应能追到对应数据划分与运行结果；找到一个有哈希的文件，并不能证明里面记录的是准确率。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2605.26340">原论文</a> · <a href="../../../../agent-research/2605.26340-scientist-one/">实现解读</a> · <a href="#qa-0de4476b19cd6939">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-one" data-paper-title="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence Agent Google Cloud AI Research 2026-05-25 研究产物看起来完整，仍可能引用虚构、分数无法复算或方法描述与代码不同。CoE 将主张连到可核验来源；独立 I1–I4 检查分数、规则、引用和方法/代码一致性。来源存在不等于主张被支持。原文 §3 与 §5 完整实验成本过高，不复现（审查 DONE）。本地实现低成本 CoE 机械核验内核与语义审计接口，不是完整自主科学家。固定刺激为 L0；完整实验成本过高，不复现（审查 DONE）。canonical evaluator 的可信性、日志是否由实际实验产生、语义判断是否正确仍由上层证据保障；哈希只能证明“相同字节”，不能证明“字节描述了真实实验”。本地不将任意 Python callback 当安全沙箱。  科学研究 Agent 证据链与完整性审计 Agent 运行流程与自进化：改的是哪一层 来源和日志都存在，为什么还要核对 metric、stage、unit 与 direction？ 同一日志可能同时含训练、消融和正式评测，多种数值不能互相替代。主张需连到身份和口径一致的证据，再检查可复算性与方法代码一致性；没有定量主张时溯源率应为空而非满分，来源存在本身也不证明它支持文本结论。 例如日志记录的是训练 loss 下降，报告却写测试准确率提高，即使数字可追溯也不算主张获得对应证据。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-0979e17fc2ce7849">来源和日志都存在，为什么还要核对 metric、stage、unit 与 direction？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-one">ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>同一日志可能同时含训练、消融和正式评测，多种数值不能互相替代。主张需连到身份和口径一致的证据，再检查可复算性与方法代码一致性；没有定量主张时溯源率应为空而非满分，来源存在本身也不证明它支持文本结论。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如日志记录的是训练 loss 下降，报告却写测试准确率提高，即使数字可追溯也不算主张获得对应证据。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2605.26340">原论文</a> · <a href="../../../../agent-research/2605.26340-scientist-one/">实现解读</a> · <a href="#qa-0979e17fc2ce7849">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-one" data-paper-title="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence Agent Google Cloud AI Research 2026-05-25 研究产物看起来完整，仍可能引用虚构、分数无法复算或方法描述与代码不同。CoE 将主张连到可核验来源；独立 I1–I4 检查分数、规则、引用和方法/代码一致性。来源存在不等于主张被支持。原文 §3 与 §5 完整实验成本过高，不复现（审查 DONE）。本地实现低成本 CoE 机械核验内核与语义审计接口，不是完整自主科学家。固定刺激为 L0；完整实验成本过高，不复现（审查 DONE）。canonical evaluator 的可信性、日志是否由实际实验产生、语义判断是否正确仍由上层证据保障；哈希只能证明“相同字节”，不能证明“字节描述了真实实验”。本地不将任意 Python callback 当安全沙箱。  科学研究 Agent 证据链与完整性审计 Agent 运行流程与自进化：改的是哪一层 数值 CPR 与学术引用真实性为什么是不同问题？ CPR 检查定量主张能否追溯到数值匹配的执行日志，还要求 metric、stage、unit 和方向一致；引用核验另需检索与语义消歧。数值对应可能正确但引用虚构，真实论文也可能不支持当前断言，两个检查不能互相代替。 例如日志中的训练 loss 不能拿来支持 test accuracy，即使数值恰好相同；存在一篇同名论文也不证明它说过该结果。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-4d5ea75c7583ba81">数值 CPR 与学术引用真实性为什么是不同问题？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-one">ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>CPR 检查定量主张能否追溯到数值匹配的执行日志，还要求 metric、stage、unit 和方向一致；引用核验另需检索与语义消歧。数值对应可能正确但引用虚构，真实论文也可能不支持当前断言，两个检查不能互相代替。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如日志中的训练 loss 不能拿来支持 test accuracy，即使数值恰好相同；存在一篇同名论文也不证明它说过该结果。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2605.26340">原论文</a> · <a href="../../../../agent-research/2605.26340-scientist-one/">实现解读</a> · <a href="#qa-4d5ea75c7583ba81">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:scientist-one" data-paper-title="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence Agent Google Cloud AI Research 2026-05-25 研究产物看起来完整，仍可能引用虚构、分数无法复算或方法描述与代码不同。CoE 将主张连到可核验来源；独立 I1–I4 检查分数、规则、引用和方法/代码一致性。来源存在不等于主张被支持。原文 §3 与 §5 完整实验成本过高，不复现（审查 DONE）。本地实现低成本 CoE 机械核验内核与语义审计接口，不是完整自主科学家。固定刺激为 L0；完整实验成本过高，不复现（审查 DONE）。canonical evaluator 的可信性、日志是否由实际实验产生、语义判断是否正确仍由上层证据保障；哈希只能证明“相同字节”，不能证明“字节描述了真实实验”。本地不将任意 Python callback 当安全沙箱。  科学研究 Agent 证据链与完整性审计 Agent 运行流程与自进化：改的是哪一层 五次复算零均值、无定量主张和投票平局该怎样处理？ 零均值且确定时要求报告精确零，不加宽松 ε；没有定量主张 CPR 为 null，不是满分；无多数或弃权保留 unverified。I1 用总体标准差容差，可信 evaluator 和日志来源仍由上层保障，本地 fixture 未验证整篇研究。 例如一篇没有任何数字的稿件不能因分母为零得到 CPR=1，两个审查者意见相反也不能默认多数通过。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-79ed0d4a52806e10">五次复算零均值、无定量主张和投票平局该怎样处理？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ascientist-one">ScientistOne: Towards Human-Level Autonomous Research via Chain-of-Evidence</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>零均值且确定时要求报告精确零，不加宽松 ε；没有定量主张 CPR 为 null，不是满分；无多数或弃权保留 unverified。I1 用总体标准差容差，可信 evaluator 和日志来源仍由上层保障，本地 fixture 未验证整篇研究。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一篇没有任何数字的稿件不能因分母为零得到 CPR=1，两个审查者意见相反也不能默认多数通过。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、结果与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2605.26340">原论文</a> · <a href="../../../../agent-research/2605.26340-scientist-one/">实现解读</a> · <a href="#qa-79ed0d4a52806e10">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:co-director" data-paper-title="Co-Director: Agentic Generative Video Storytelling" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Co-Director: Agentic Generative Video Storytelling Agent Google Inc. 2026-04-27 Co-Director 将生成式视频拆为全局创意方向与局部多模态修正。创意方向有策略 3 类、叙事 3 类、美学 4 类；一次完整视频产生三个战略效果分，各自更新所属轴，而最终视频用独立质量分选择。原文写 UCB1 和 LLM 初始化期望值；所链接官方实现的 warm start 具体是优先选择 LLM 推荐的未试 arm。源码没有为推荐凭空增加观察次数。本地按该可核实接口执行，不捏造数值先验、MLLM打分或视频。 完整实验成本过高，不复现（审查 DONE）；component_only／L1机制诊断，不是完整模型或Agent能力复现。component_only／L1机制诊断，不是完整模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；仅以下精确定义子组件可执行。没有orchestrator、LLM推荐器、storyline/keyframe self-refinement、Gemini/NanoBanana/Veo/TTS/Lyria接口、GenAd-Bench或视频judge。外部MLLM分数需独立验证，不用随机分替代真实视觉评价；本地未接Evolve。  生成式视频 Agent Agent 运行流程与自进化：改的是哪一层 Co-Director为什么是10个分轴参数而不是36个独立组合arm？ 创意策略3、叙事3、美学4分别维护统计，每次视频更新三个选中arm。联合组合虽有36种，但没有把一次视频虚增成36次评价。 教学例：一个视频提供策略分80、叙事分50、美学分70，分别写回3个维度。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-co-director-00a4e5db" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-bb169768cd05e9ad">Co-Director为什么是10个分轴参数而不是36个独立组合arm？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aco-director">Co-Director: Agentic Generative Video Storytelling</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Inc.</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>创意策略3、叙事3、美学4分别维护统计，每次视频更新三个选中arm。联合组合虽有36种，但没有把一次视频虚增成36次评价。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个视频提供策略分80、叙事分50、美学分70，分别写回3个维度。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.24842">原论文</a> · <a href="../../../../agent-research/2604.24842-co-director/">实现解读</a> · <a href="#qa-bb169768cd05e9ad">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:co-director" data-paper-title="Co-Director: Agentic Generative Video Storytelling" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Co-Director: Agentic Generative Video Storytelling Agent Google Inc. 2026-04-27 Co-Director 将生成式视频拆为全局创意方向与局部多模态修正。创意方向有策略 3 类、叙事 3 类、美学 4 类；一次完整视频产生三个战略效果分，各自更新所属轴，而最终视频用独立质量分选择。原文写 UCB1 和 LLM 初始化期望值；所链接官方实现的 warm start 具体是优先选择 LLM 推荐的未试 arm。源码没有为推荐凭空增加观察次数。本地按该可核实接口执行，不捏造数值先验、MLLM打分或视频。 完整实验成本过高，不复现（审查 DONE）；component_only／L1机制诊断，不是完整模型或Agent能力复现。component_only／L1机制诊断，不是完整模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；仅以下精确定义子组件可执行。没有orchestrator、LLM推荐器、storyline/keyframe self-refinement、Gemini/NanoBanana/Veo/TTS/Lyria接口、GenAd-Bench或视频judge。外部MLLM分数需独立验证，不用随机分替代真实视觉评价；本地未接Evolve。  生成式视频 Agent Agent 运行流程与自进化：改的是哪一层 为什么best_video不能直接选三轴战略分之和最高者？ 论文把战略有效性用于bandit更新，视频总体质量用于最终产物选择。高战略分仍可能有扩散伪影或时序问题，两个信号不能偷换。 教学例：视频A战略分低但清晰完整，B战略分高却人物漂移；已有质量judge可能选A。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-7714cf986d42e3b1">为什么best_video不能直接选三轴战略分之和最高者？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aco-director">Co-Director: Agentic Generative Video Storytelling</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Inc.</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>论文把战略有效性用于bandit更新，视频总体质量用于最终产物选择。高战略分仍可能有扩散伪影或时序问题，两个信号不能偷换。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：视频A战略分低但清晰完整，B战略分高却人物漂移；已有质量judge可能选A。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.24842">原论文</a> · <a href="../../../../agent-research/2604.24842-co-director/">实现解读</a> · <a href="#qa-7714cf986d42e3b1">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:co-director" data-paper-title="Co-Director: Agentic Generative Video Storytelling" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Co-Director: Agentic Generative Video Storytelling Agent Google Inc. 2026-04-27 Co-Director 将生成式视频拆为全局创意方向与局部多模态修正。创意方向有策略 3 类、叙事 3 类、美学 4 类；一次完整视频产生三个战略效果分，各自更新所属轴，而最终视频用独立质量分选择。原文写 UCB1 和 LLM 初始化期望值；所链接官方实现的 warm start 具体是优先选择 LLM 推荐的未试 arm。源码没有为推荐凭空增加观察次数。本地按该可核实接口执行，不捏造数值先验、MLLM打分或视频。 完整实验成本过高，不复现（审查 DONE）；component_only／L1机制诊断，不是完整模型或Agent能力复现。component_only／L1机制诊断，不是完整模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；仅以下精确定义子组件可执行。没有orchestrator、LLM推荐器、storyline/keyframe self-refinement、Gemini/NanoBanana/Veo/TTS/Lyria接口、GenAd-Bench或视频judge。外部MLLM分数需独立验证，不用随机分替代真实视觉评价；本地未接Evolve。  生成式视频 Agent Agent 运行流程与自进化：改的是哪一层 分轴reward更新是否证明找到了每个创意因素的因果贡献？ 不证明。MLLM给的是相关观察性评分，维度也可能交互。UCB组织探索利用，不是随机化因果实验或creditassignment识别。 教学例：换灯光同时改变角色表现，judge美学分变化不能独立归因灯光。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-708b8d2bec9834c1">分轴reward更新是否证明找到了每个创意因素的因果贡献？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aco-director">Co-Director: Agentic Generative Video Storytelling</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Inc.</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不证明。MLLM给的是相关观察性评分，维度也可能交互。UCB组织探索利用，不是随机化因果实验或creditassignment识别。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：换灯光同时改变角色表现，judge美学分变化不能独立归因灯光。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.24842">原论文</a> · <a href="../../../../agent-research/2604.24842-co-director/">实现解读</a> · <a href="#qa-708b8d2bec9834c1">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:co-director" data-paper-title="Co-Director: Agentic Generative Video Storytelling" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Co-Director: Agentic Generative Video Storytelling Agent Google Inc. 2026-04-27 Co-Director 将生成式视频拆为全局创意方向与局部多模态修正。创意方向有策略 3 类、叙事 3 类、美学 4 类；一次完整视频产生三个战略效果分，各自更新所属轴，而最终视频用独立质量分选择。原文写 UCB1 和 LLM 初始化期望值；所链接官方实现的 warm start 具体是优先选择 LLM 推荐的未试 arm。源码没有为推荐凭空增加观察次数。本地按该可核实接口执行，不捏造数值先验、MLLM打分或视频。 完整实验成本过高，不复现（审查 DONE）；component_only／L1机制诊断，不是完整模型或Agent能力复现。component_only／L1机制诊断，不是完整模型或Agent能力复现。完整实验成本过高，不复现（审查 DONE）；仅以下精确定义子组件可执行。没有orchestrator、LLM推荐器、storyline/keyframe self-refinement、Gemini/NanoBanana/Veo/TTS/Lyria接口、GenAd-Bench或视频judge。外部MLLM分数需独立验证，不用随机分替代真实视觉评价；本地未接Evolve。  生成式视频 Agent Agent 运行流程与自进化：改的是哪一层 官方warmstart推荐arm，能否直接给它添十次虚构高分？ 不能。所核源码优先选择推荐的未试arm，没有为推荐伪造观察次数。本地依同接口，真实reward回来才更新count；并列规则是局部约定。 教学例：推荐电影感美学只决定先试它，不能写入十次90分评价。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-681c184699efc24c">官方warmstart推荐arm，能否直接给它添十次虚构高分？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aco-director">Co-Director: Agentic Generative Video Storytelling</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Inc.</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。所核源码优先选择推荐的未试arm，没有为推荐伪造观察次数。本地依同接口，真实reward回来才更新count；并列规则是局部约定。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：推荐电影感美学只决定先试它，不能写入十次90分评价。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式、数据协议与代码映射、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.24842">原论文</a> · <a href="../../../../agent-research/2604.24842-co-director/">实现解读</a> · <a href="#qa-681c184699efc24c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:crop" data-paper-title="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization Agent Google 2026-04-08 自动提示优化通常根据答错原因不断添加指令，可能使推理越来越长。CROP固定目标模型的权重，在离线优化阶段加入第二条文本反馈：任务评估器指出准确性问题；长度评估器在输出token数超过阈值时，建议逐步删掉叙述性冗余、保留必要计算。元优化器接收两条反馈，更新系统提示，最终推理仍只需要目标模型的一次前向生成。它既不是把答案硬截断，也不是向GRPO loss直接加长度reward，更不是对提示文本求数值梯度。“文本梯度”是外部评估模型生成的自然语言批评； 完整实验：成本过高，不复现（审查 DONE），不自动重试。诊断用确定性回调替身，不是LLM能力：检查12-token回复触发长度批评、4-token回复在阈值4时不触发；本地状态：L1 外部回调控制组件，diagnostic only，不是已验证的 LLM 提示优化能力或权重后训练。完整实验：成本过高，不复现（审查 DONE），不自动重试。optimize_prompt接受有限的外部预分批训练样本及五类回调：generate、task_evaluator、brevity_evaluator、optimizer、validate。它实际执行阈值分流、文本拼接、循环更新和最佳提示选择，不实现或默认调用任何LLM/API。  Agent自我进化 提示优化与推理成本 Agent 运行流程与自进化：改的是哪一层 CROP优化的是模型参数、单次答案，还是系统提示？ 它固定目标模型权重，离线迭代系统提示。目标模型先生成，任务批评器和长度批评器分别指出准确性与冗余问题，元优化器据此重写提示；部署时使用选好的提示进行一次生成。它不是对答案硬截断，也不是RL权重后训练。 教学示意：把“逐项解释每一步”逐轮改成“保留合并算式，删掉重复叙述”，属于提示优化；把回复超过50tokens直接截掉，不是CROP。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-crop-02b87dce" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-1abbf5985f2cce1c">CROP优化的是模型参数、单次答案，还是系统提示？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acrop">CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它固定目标模型权重，离线迭代系统提示。目标模型先生成，任务批评器和长度批评器分别指出准确性与冗余问题，元优化器据此重写提示；部署时使用选好的提示进行一次生成。它不是对答案硬截断，也不是RL权重后训练。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>把“逐项解释每一步”逐轮改成“保留合并算式，删掉重复叙述”，属于提示优化；把回复超过50tokens直接截掉，不是CROP。</p>
<p class="ar-learning-sources">依据：背景与主要改动、原论文关键图；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.14214v1">原论文</a> · <a href="../../../../agent-research/2604.14214-crop/">实现解读</a> · <a href="#qa-1abbf5985f2cce1c">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:crop" data-paper-title="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization Agent Google 2026-04-08 自动提示优化通常根据答错原因不断添加指令，可能使推理越来越长。CROP固定目标模型的权重，在离线优化阶段加入第二条文本反馈：任务评估器指出准确性问题；长度评估器在输出token数超过阈值时，建议逐步删掉叙述性冗余、保留必要计算。元优化器接收两条反馈，更新系统提示，最终推理仍只需要目标模型的一次前向生成。它既不是把答案硬截断，也不是向GRPO loss直接加长度reward，更不是对提示文本求数值梯度。“文本梯度”是外部评估模型生成的自然语言批评； 完整实验：成本过高，不复现（审查 DONE），不自动重试。诊断用确定性回调替身，不是LLM能力：检查12-token回复触发长度批评、4-token回复在阈值4时不触发；本地状态：L1 外部回调控制组件，diagnostic only，不是已验证的 LLM 提示优化能力或权重后训练。完整实验：成本过高，不复现（审查 DONE），不自动重试。optimize_prompt接受有限的外部预分批训练样本及五类回调：generate、task_evaluator、brevity_evaluator、optimizer、validate。它实际执行阈值分流、文本拼接、循环更新和最佳提示选择，不实现或默认调用任何LLM/API。  Agent自我进化 提示优化与推理成本 Agent 运行流程与自进化：改的是哪一层 为什么长度批评有阈值，两个“文本梯度”又该怎样合并？ Sec.3.3只在生成token数严格超过阈值时调用长度批评，避免已简短的推理持续被压缩。Eq.3将任务批评、换行、长度批评逐样本拼接，再交给元优化器；这不是把两个数值loss求均值。长度批评应渐进删掉叙述性冗余，保留必要计算。 教学示意：阈值为40时，40-token回复不触发，41-token回复才触发；“检查单位换算”与“删除重复开场白”是两条文本反馈，不能用一个标量0.7代替。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-f7cafa9a397e5728">为什么长度批评有阈值，两个“文本梯度”又该怎样合并？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acrop">CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Sec.3.3只在生成token数严格超过阈值时调用长度批评，避免已简短的推理持续被压缩。Eq.3将任务批评、换行、长度批评逐样本拼接，再交给元优化器；这不是把两个数值loss求均值。长度批评应渐进删掉叙述性冗余，保留必要计算。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>阈值为40时，40-token回复不触发，41-token回复才触发；“检查单位换算”与“删除重复开场白”是两条文本反馈，不能用一个标量0.7代替。</p>
<p class="ar-learning-sources">依据：核心公式、数据协议与实现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.14214v1">原论文</a> · <a href="../../../../agent-research/2604.14214-crop/">实现解读</a> · <a href="#qa-f7cafa9a397e5728">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:crop" data-paper-title="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization Agent Google 2026-04-08 自动提示优化通常根据答错原因不断添加指令，可能使推理越来越长。CROP固定目标模型的权重，在离线优化阶段加入第二条文本反馈：任务评估器指出准确性问题；长度评估器在输出token数超过阈值时，建议逐步删掉叙述性冗余、保留必要计算。元优化器接收两条反馈，更新系统提示，最终推理仍只需要目标模型的一次前向生成。它既不是把答案硬截断，也不是向GRPO loss直接加长度reward，更不是对提示文本求数值梯度。“文本梯度”是外部评估模型生成的自然语言批评； 完整实验：成本过高，不复现（审查 DONE），不自动重试。诊断用确定性回调替身，不是LLM能力：检查12-token回复触发长度批评、4-token回复在阈值4时不触发；本地状态：L1 外部回调控制组件，diagnostic only，不是已验证的 LLM 提示优化能力或权重后训练。完整实验：成本过高，不复现（审查 DONE），不自动重试。optimize_prompt接受有限的外部预分批训练样本及五类回调：generate、task_evaluator、brevity_evaluator、optimizer、validate。它实际执行阈值分流、文本拼接、循环更新和最佳提示选择，不实现或默认调用任何LLM/API。  Agent自我进化 提示优化与推理成本 Agent 运行流程与自进化：改的是哪一层 CROP比单纯准确率提示优化多了什么，是否能说token节省完全无损？ 它在提示优化中同时引入长度文本反馈与输出token成本选优，而不是只追准确率。但论文Table3存在准确率下降：例如Gemini2Flash在ObjectCounting从96.0%降到94.8%，平均tokens从101.2降到19.6。应呈现成本—准确率权衡，不能把摘要的概括写成每个任务都无损。 教学示意：两个提示准确率都0.9，分别花100与50tokens，CROP分数可偏向后者；若短提示准确率明显更差，不能只展示长度下降。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-45e2a0411f0723d5">CROP比单纯准确率提示优化多了什么，是否能说token节省完全无损？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acrop">CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它在提示优化中同时引入长度文本反馈与输出token成本选优，而不是只追准确率。但论文Table3存在准确率下降：例如Gemini2Flash在ObjectCounting从96.0%降到94.8%，平均tokens从101.2降到19.6。应呈现成本—准确率权衡，不能把摘要的概括写成每个任务都无损。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>两个提示准确率都0.9，分别花100与50tokens，CROP分数可偏向后者；若短提示准确率明显更差，不能只展示长度下降。</p>
<p class="ar-learning-sources">依据：背景与主要改动、论文离线与线上效果、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.14214v1">原论文</a> · <a href="../../../../agent-research/2604.14214-crop/">实现解读</a> · <a href="#qa-45e2a0411f0723d5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:crop" data-paper-title="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization Agent Google 2026-04-08 自动提示优化通常根据答错原因不断添加指令，可能使推理越来越长。CROP固定目标模型的权重，在离线优化阶段加入第二条文本反馈：任务评估器指出准确性问题；长度评估器在输出token数超过阈值时，建议逐步删掉叙述性冗余、保留必要计算。元优化器接收两条反馈，更新系统提示，最终推理仍只需要目标模型的一次前向生成。它既不是把答案硬截断，也不是向GRPO loss直接加长度reward，更不是对提示文本求数值梯度。“文本梯度”是外部评估模型生成的自然语言批评； 完整实验：成本过高，不复现（审查 DONE），不自动重试。诊断用确定性回调替身，不是LLM能力：检查12-token回复触发长度批评、4-token回复在阈值4时不触发；本地状态：L1 外部回调控制组件，diagnostic only，不是已验证的 LLM 提示优化能力或权重后训练。完整实验：成本过高，不复现（审查 DONE），不自动重试。optimize_prompt接受有限的外部预分批训练样本及五类回调：generate、task_evaluator、brevity_evaluator、optimizer、validate。它实际执行阈值分流、文本拼接、循环更新和最佳提示选择，不实现或默认调用任何LLM/API。  Agent自我进化 提示优化与推理成本 Agent 运行流程与自进化：改的是哪一层 本地如何避免用测试集或最后一个未测提示选优，为什么回调诊断不代表真实收益？ 本地要求固定validation revision和样本ID，与冻结CoT均长基准一致；train/test不能作为选优测量，训练ID不得重叠。每轮先验证当前提示，再请求下一提示，因此最后未测提案不会被选中。诊断中的模型与批评器是确定性测试替身，只证明门控、拼接和选择合同，不证明真实LLM会学到更好提示。 教学示意：已测提示A分数0.8、B分数0.9，优化器最后又提出C；C没有validation记录时只能返回B，不能因为C更新得最晚就返回C。 2026-10-30">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-029893dfd176215d">本地如何避免用测试集或最后一个未测提示选优，为什么回调诊断不代表真实收益？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Acrop">CROP: Token-Efficient Reasoning in Large Language Models via Regularized Prompt Optimization</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-30 · Google</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>本地要求固定validation revision和样本ID，与冻结CoT均长基准一致；train/test不能作为选优测量，训练ID不得重叠。每轮先验证当前提示，再请求下一提示，因此最后未测提案不会被选中。诊断中的模型与批评器是确定性测试替身，只证明门控、拼接和选择合同，不证明真实LLM会学到更好提示。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>已测提示A分数0.8、B分数0.9，优化器最后又提出C；C没有validation记录时只能返回B，不能因为C更新得最晚就返回C。</p>
<p class="ar-learning-sources">依据：数据协议与实现边界、本地结果与负控、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2604.14214v1">原论文</a> · <a href="../../../../agent-research/2604.14214-crop/">实现解读</a> · <a href="#qa-029893dfd176215d">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:hyperagents" data-paper-title="HyperAgents" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HyperAgents Agent University of British Columbia 2026-03-19 把任务 Agent 与修改它的 meta Agent 放入同一可编辑程序，并在开放档案中积累变体；父代概率同时奖励当前性能与较少后代的探索价值，使改进机制本身也可继续被改进。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。三种子诊断：metrics/mechanism-seeds42-44.json  RSI 开放式进化 元认知自修改 Agent 运行流程与自进化：改的是哪一层 HyperAgents 为什么不仅改任务解法，还允许改“生成下一版解法”的程序？ 固定改进器会持续沿同一套提案和反思方式搜索，它自身的限制可能阻碍后续进步。HyperAgents 把任务程序与 meta 程序一起纳入可编辑对象，研究改进方法能否随经验演化。自改代码增加了验证难度，档案里出现新版本不等于真实性能或长期进步已得到证明。 教学例：某版本总提出相似改动，可以尝试修改提案器本身；之后仍要验证新提案器是否真的带来更有效候选。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-hyperagents-ae71283f" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-42342c52c5c76f30">HyperAgents 为什么不仅改任务解法，还允许改“生成下一版解法”的程序？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahyperagents">HyperAgents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of British Columbia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>固定改进器会持续沿同一套提案和反思方式搜索，它自身的限制可能阻碍后续进步。HyperAgents 把任务程序与 meta 程序一起纳入可编辑对象，研究改进方法能否随经验演化。自改代码增加了验证难度，档案里出现新版本不等于真实性能或长期进步已得到证明。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：某版本总提出相似改动，可以尝试修改提案器本身；之后仍要验证新提案器是否真的带来更有效候选。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.19461">原论文</a> · <a href="../../../../agent-research/2603.19461-hyperagents/">实现解读</a> · <a href="#qa-42342c52c5c76f30">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:hyperagents" data-paper-title="HyperAgents" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HyperAgents Agent University of British Columbia 2026-03-19 把任务 Agent 与修改它的 meta Agent 放入同一可编辑程序，并在开放档案中积累变体；父代概率同时奖励当前性能与较少后代的探索价值，使改进机制本身也可继续被改进。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。三种子诊断：metrics/mechanism-seeds42-44.json  RSI 开放式进化 元认知自修改 Agent 运行流程与自进化：改的是哪一层 父代抽样为什么同时考虑性能和已有后代数？ 只追最高分容易反复扩展同一分支，降低探索多样性；后代数惩罚给较少探索的可行父本机会。任务 Agent 与修改机制都在可编辑程序里，让改进方式本身也能演化；抽样概率只是预算分配，不代表每个后代被接受或性能必然递增。 例如冠军已有二十个子版本，稍弱但只试过一次的父本可获得更多机会，可能发现不同的改进路径而非一直局部打磨。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-1955136546ec1e42">父代抽样为什么同时考虑性能和已有后代数？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahyperagents">HyperAgents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of British Columbia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>只追最高分容易反复扩展同一分支，降低探索多样性；后代数惩罚给较少探索的可行父本机会。任务 Agent 与修改机制都在可编辑程序里，让改进方式本身也能演化；抽样概率只是预算分配，不代表每个后代被接受或性能必然递增。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如冠军已有二十个子版本，稍弱但只试过一次的父本可获得更多机会，可能发现不同的改进路径而非一直局部打磨。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.19461">原论文</a> · <a href="../../../../agent-research/2603.19461-hyperagents/">实现解读</a> · <a href="#qa-1955136546ec1e42">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:hyperagents" data-paper-title="HyperAgents" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HyperAgents Agent University of British Columbia 2026-03-19 把任务 Agent 与修改它的 meta Agent 放入同一可编辑程序，并在开放档案中积累变体；父代概率同时奖励当前性能与较少后代的探索价值，使改进机制本身也可继续被改进。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。三种子诊断：metrics/mechanism-seeds42-44.json  RSI 开放式进化 元认知自修改 Agent 运行流程与自进化：改的是哪一层 固定 meta Agent 的程序搜索，与允许 meta Agent 一起被编辑，有何搜索范围差异？ 固定改进器只在任务解法空间内生成变体，允许编辑 meta Agent 则还可改变候选生成和改进流程，扩大搜索对象。更大空间也带来失效与归因困难，需要分别执行和评价新程序。当前本地 archive 操作不生成或运行任意源码，不能用档案谱系冒充完整程序自修改。 教学例：只改排序函数属于任务层；把“如何选择待试函数”的策略也改写，才涉及 meta 层，但新增自由度未必自动有效。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-a6ebd187b8938135">固定 meta Agent 的程序搜索，与允许 meta Agent 一起被编辑，有何搜索范围差异？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahyperagents">HyperAgents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of British Columbia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>固定改进器只在任务解法空间内生成变体，允许编辑 meta Agent 则还可改变候选生成和改进流程，扩大搜索对象。更大空间也带来失效与归因困难，需要分别执行和评价新程序。当前本地 archive 操作不生成或运行任意源码，不能用档案谱系冒充完整程序自修改。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：只改排序函数属于任务层；把“如何选择待试函数”的策略也改写，才涉及 meta 层，但新增自由度未必自动有效。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.19461">原论文</a> · <a href="../../../../agent-research/2603.19461-hyperagents/">实现解读</a> · <a href="#qa-a6ebd187b8938135">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:hyperagents" data-paper-title="HyperAgents" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="HyperAgents Agent University of British Columbia 2026-03-19 把任务 Agent 与修改它的 meta Agent 放入同一可编辑程序，并在开放档案中积累变体；父代概率同时奖励当前性能与较少后代的探索价值，使改进机制本身也可继续被改进。 复现级别：L1 核心机制诊断。复现级别：L1 核心机制诊断。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。本地执行论文父代分布和有界结构化 archive step；禁止执行生成代码或 shell，因此只验证搜索控制机制，不声称复现自指代码修改能力。三种子诊断：metrics/mechanism-seeds42-44.json  RSI 开放式进化 元认知自修改 Agent 运行流程与自进化：改的是哪一层 本地 archive step 是否执行模型生成源码或 shell？ 没有。本地只计算父代分布和有界结构化档案，禁止执行生成代码或 shell，因此不能宣称验证自指程序修改能力。概率和为一、谱系更新正常是搜索控制证据，不能替代真实任务 Agent 与 meta Agent 的行为评测。 例如修改记录中的一个字段可测 archive，但若未运行修改后的程序，就不知道它会不会破坏任务执行或改进策略。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-ccc25faa1e3c6fce">本地 archive step 是否执行模型生成源码或 shell？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Ahyperagents">HyperAgents</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of British Columbia</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>没有。本地只计算父代分布和有界结构化档案，禁止执行生成代码或 shell，因此不能宣称验证自指程序修改能力。概率和为一、谱系更新正常是搜索控制证据，不能替代真实任务 Agent 与 meta Agent 的行为评测。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如修改记录中的一个字段可测 archive，但若未运行修改后的程序，就不知道它会不会破坏任务执行或改进策略。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.19461">原论文</a> · <a href="../../../../agent-research/2603.19461-hyperagents/">实现解读</a> · <a href="#qa-ccc25faa1e3c6fce">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:polca" data-paper-title="POLCA: Stochastic Generative Optimization with LLM" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="POLCA: Stochastic Generative Optimization with LLM Agent University of Wisconsin-Madison 2026-03-16 随机 minibatch、程序与评估器都会产生噪声。POLCA 不仅保留一次最高分，而是持续更新候选评价历史；Summarizer 形成全局经验，Proposer 利用当前反馈提出参数，语义 epsilon-net 限制冗余候选。原文 §3 完整实验：成本过高，不复现（审查 DONE）。诊断记录 component_only / L0；优先队列和真实回调接口已实现，没有声称已运行 LLM 优化器或 benchmark 能力。完整实验：成本过高，不复现（审查 DONE）。6 项测试通过，覆盖严格 epsilon 边界、新候选互相过滤、同一有放回 minibatch、跨轮噪声均值/方差、完整输入/输出历史送入 Summarizer/Proposer、预算耗尽及拒绝 test split。诊断记录  Agent 自进化 随机优化 程序搜索 Agent 运行流程与自进化：改的是哪一层 带噪声的优化任务为什么容易把一次偶然高分误当成好方案？ 随机批次、程序执行和评价器都会让同一候选的分数波动，只记最高观察会偏向运气好的候选。POLCA 研究让搜索利用评价历史和全局经验，并限制提案冗余。历史更多并不消除偏差，仍需相同评测条件与预算控制，不能用未测提案的预期替代真实观察。 教学例：配置甲偶然遇到容易批次得高分，配置乙在多批次较稳定；只看各自最高值可能选错，保留完整历史才能检查。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-polca-3e1ab10b" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-0893e96060cf1920">带噪声的优化任务为什么容易把一次偶然高分误当成好方案？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apolca">POLCA: Stochastic Generative Optimization with LLM</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Wisconsin-Madison</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>随机批次、程序执行和评价器都会让同一候选的分数波动，只记最高观察会偏向运气好的候选。POLCA 研究让搜索利用评价历史和全局经验，并限制提案冗余。历史更多并不消除偏差，仍需相同评测条件与预算控制，不能用未测提案的预期替代真实观察。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：配置甲偶然遇到容易批次得高分，配置乙在多批次较稳定；只看各自最高值可能选错，保留完整历史才能检查。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.14769">原论文</a> · <a href="../../../../agent-research/2603.14769-polca/">实现解读</a> · <a href="#qa-0893e96060cf1920">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:polca" data-paper-title="POLCA: Stochastic Generative Optimization with LLM" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="POLCA: Stochastic Generative Optimization with LLM Agent University of Wisconsin-Madison 2026-03-16 随机 minibatch、程序与评估器都会产生噪声。POLCA 不仅保留一次最高分，而是持续更新候选评价历史；Summarizer 形成全局经验，Proposer 利用当前反馈提出参数，语义 epsilon-net 限制冗余候选。原文 §3 完整实验：成本过高，不复现（审查 DONE）。诊断记录 component_only / L0；优先队列和真实回调接口已实现，没有声称已运行 LLM 优化器或 benchmark 能力。完整实验：成本过高，不复现（审查 DONE）。6 项测试通过，覆盖严格 epsilon 边界、新候选互相过滤、同一有放回 minibatch、跨轮噪声均值/方差、完整输入/输出历史送入 Summarizer/Proposer、预算耗尽及拒绝 test split。诊断记录  Agent 自进化 随机优化 程序搜索 Agent 运行流程与自进化：改的是哪一层 为什么候选评价要维护历史均值，并用语义 epsilon-net 限制冗余？ 随机数据和评估器会带来噪声，一次高分可能是偶然，持续记录提供更稳的候选比较。语义距离约束减少把预算浪费在近似重复提案上，加入新候选后还要重算距离；经验均值规则与理论 UCB 不能混作同一实现，也不能把均值排名当显著性结论。 例如十个候选只是同一提示换标点，语义过滤可少测这些重复项；某方案首轮幸运高分，也应结合后续评价而非永久封王。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-d412acefc26869b2">为什么候选评价要维护历史均值，并用语义 epsilon-net 限制冗余？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apolca">POLCA: Stochastic Generative Optimization with LLM</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Wisconsin-Madison</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>随机数据和评估器会带来噪声，一次高分可能是偶然，持续记录提供更稳的候选比较。语义距离约束减少把预算浪费在近似重复提案上，加入新候选后还要重算距离；经验均值规则与理论 UCB 不能混作同一实现，也不能把均值排名当显著性结论。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如十个候选只是同一提示换标点，语义过滤可少测这些重复项；某方案首轮幸运高分，也应结合后续评价而非永久封王。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.14769">原论文</a> · <a href="../../../../agent-research/2603.14769-polca/">实现解读</a> · <a href="#qa-d412acefc26869b2">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:polca" data-paper-title="POLCA: Stochastic Generative Optimization with LLM" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="POLCA: Stochastic Generative Optimization with LLM Agent University of Wisconsin-Madison 2026-03-16 随机 minibatch、程序与评估器都会产生噪声。POLCA 不仅保留一次最高分，而是持续更新候选评价历史；Summarizer 形成全局经验，Proposer 利用当前反馈提出参数，语义 epsilon-net 限制冗余候选。原文 §3 完整实验：成本过高，不复现（审查 DONE）。诊断记录 component_only / L0；优先队列和真实回调接口已实现，没有声称已运行 LLM 优化器或 benchmark 能力。完整实验：成本过高，不复现（审查 DONE）。6 项测试通过，覆盖严格 epsilon 边界、新候选互相过滤、同一有放回 minibatch、跨轮噪声均值/方差、完整输入/输出历史送入 Summarizer/Proposer、预算耗尽及拒绝 test split。诊断记录  Agent 自进化 随机优化 程序搜索 Agent 运行流程与自进化：改的是哪一层 POLCA 正文的经验均值优先级与理论 UCB 版本，为什么不应混成同一更新规则？ 经验均值使用候选实际已有的平均回报排序，UCB 还会显式加入对不确定性的探索奖励。两者会给少评候选不同优先级，预算与选择轨迹也可能随之改变。正文实现和理论分析的规则需要分别说明，本地不能未经实现就把某一种规则的性质归给另一种。 教学例：新候选只评过一次，均值排序未必选它；UCB 可能因不确定度较大再给机会，这会形成不同的下一轮。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-72aa3981c593eb47">POLCA 正文的经验均值优先级与理论 UCB 版本，为什么不应混成同一更新规则？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apolca">POLCA: Stochastic Generative Optimization with LLM</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Wisconsin-Madison</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>经验均值使用候选实际已有的平均回报排序，UCB 还会显式加入对不确定性的探索奖励。两者会给少评候选不同优先级，预算与选择轨迹也可能随之改变。正文实现和理论分析的规则需要分别说明，本地不能未经实现就把某一种规则的性质归给另一种。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：新候选只评过一次，均值排序未必选它；UCB 可能因不确定度较大再给机会，这会形成不同的下一轮。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.14769">原论文</a> · <a href="../../../../agent-research/2603.14769-polca/">实现解读</a> · <a href="#qa-72aa3981c593eb47">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:polca" data-paper-title="POLCA: Stochastic Generative Optimization with LLM" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="POLCA: Stochastic Generative Optimization with LLM Agent University of Wisconsin-Madison 2026-03-16 随机 minibatch、程序与评估器都会产生噪声。POLCA 不仅保留一次最高分，而是持续更新候选评价历史；Summarizer 形成全局经验，Proposer 利用当前反馈提出参数，语义 epsilon-net 限制冗余候选。原文 §3 完整实验：成本过高，不复现（审查 DONE）。诊断记录 component_only / L0；优先队列和真实回调接口已实现，没有声称已运行 LLM 优化器或 benchmark 能力。完整实验：成本过高，不复现（审查 DONE）。6 项测试通过，覆盖严格 epsilon 边界、新候选互相过滤、同一有放回 minibatch、跨轮噪声均值/方差、完整输入/输出历史送入 Summarizer/Proposer、预算耗尽及拒绝 test split。诊断记录  Agent 自进化 随机优化 程序搜索 Agent 运行流程与自进化：改的是哪一层 metric 预算耗尽后未测提案和失败前观察如何保存？ 实际调用前计数，失败前已完成的观察保留；未评价提案标 deferred_budget，不加入有回报统计，旧新候选用同一有放回 batch。callback 无默认伪 LLM 兜底，输入输出深拷贝保护历史；本地测试不证明真实生成优化能力。 例如最后预算只够评一个新提案，另三个不能记成零分或默认成功，它们没有观测，应与已测候选区分。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-b232414eebadc9b4">metric 预算耗尽后未测提案和失败前观察如何保存？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Apolca">POLCA: Stochastic Generative Optimization with LLM</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · University of Wisconsin-Madison</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>实际调用前计数，失败前已完成的观察保留；未评价提案标 deferred_budget，不加入有回报统计，旧新候选用同一有放回 batch。callback 无默认伪 LLM 兜底，输入输出深拷贝保护历史；本地测试不证明真实生成优化能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如最后预算只够评一个新提案，另三个不能记成零分或默认成功，它们没有观测，应与已测候选区分。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、代码映射与边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2603.14769">原论文</a> · <a href="../../../../agent-research/2603.14769-polca/">实现解读</a> · <a href="#qa-b232414eebadc9b4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mars-research" data-paper-title="MARS: Modular Agent with Reflective Search for Automated AI Research" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MARS: Modular Agent with Reflective Search for Automated AI Research Agent Google Cloud AI Research 2026-02-02 自动研究不仅要生成正确代码，还需在有限训练时间内分辨改动价值。MARS 使用“设计—拆分—实现”生成模块化仓库，以预算感知 MCTS 选择新方案、改进或调试；比较新旧执行结果和代码差异，提炼解决方案经验与调试经验，供其他搜索分支复用。图按原文 Figure 2 重绘。原文流程图。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。MLE-Bench 包含 75 个竞赛，每竞赛预算 24 小时单张 A100-40GB，另有大内存、存储和闭源 LLM 调用；完整多方法三次评测显然超出短时单卡预算（§5.1）。成本过高，不复现（审查 DONE），不启动下载与竞赛训练来验证成本。  自进化与经验复用 预算感知自动研究 Agent 运行流程与自进化：改的是哪一层 Design—Split—Implement 为什么要先生成模块化仓库？ 研究改动涉及多个组件，先明确设计与模块边界再实现，可让搜索分支局部改进并复用调试经验，而不每次重写整体代码。模块化也可能界面不完整，真正效果仍来自训练执行，不能把仓库结构漂亮或代码差异小当算法已正确实现。 例如数据加载、模型与评测分开后，可只替换模型分支并保持同一评测入口，便于比较而不混入数据改动。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-mars-research-5e806f85" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-dc84c4925aa29228">Design—Split—Implement 为什么要先生成模块化仓库？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amars-research">MARS: Modular Agent with Reflective Search for Automated AI Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>研究改动涉及多个组件，先明确设计与模块边界再实现，可让搜索分支局部改进并复用调试经验，而不每次重写整体代码。模块化也可能界面不完整，真正效果仍来自训练执行，不能把仓库结构漂亮或代码差异小当算法已正确实现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如数据加载、模型与评测分开后，可只替换模型分支并保持同一评测入口，便于比较而不混入数据改动。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2602.02660v1">原论文</a> · <a href="../../../../agent-research/2602.02660-mars-research/">实现解读</a> · <a href="#qa-dc84c4925aa29228">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mars-research" data-paper-title="MARS: Modular Agent with Reflective Search for Automated AI Research" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MARS: Modular Agent with Reflective Search for Automated AI Research Agent Google Cloud AI Research 2026-02-02 自动研究不仅要生成正确代码，还需在有限训练时间内分辨改动价值。MARS 使用“设计—拆分—实现”生成模块化仓库，以预算感知 MCTS 选择新方案、改进或调试；比较新旧执行结果和代码差异，提炼解决方案经验与调试经验，供其他搜索分支复用。图按原文 Figure 2 重绘。原文流程图。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。MLE-Bench 包含 75 个竞赛，每竞赛预算 24 小时单张 A100-40GB，另有大内存、存储和闭源 LLM 调用；完整多方法三次评测显然超出短时单卡预算（§5.1）。成本过高，不复现（审查 DONE），不启动下载与竞赛训练来验证成本。  自进化与经验复用 预算感知自动研究 Agent 运行流程与自进化：改的是哪一层 为什么研究搜索的节点价值要同时考虑指标和运行时间？ 有限训练预算下，同等质量但更慢的方案会挤占后续探索，单看分数可能选中不划算的路线。MARS 归一化执行指标并加入时间惩罚，再有界地安排改进或调试；反思经验来自代码差与真实结果，不能用模型预期性能替代节点测量。 例如两种方案都到相近验证分数，一种耗时十倍，预算感知搜索可优先较快者，留下资源检验更多结构假设。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-c36b6b4056dd27e5">为什么研究搜索的节点价值要同时考虑指标和运行时间？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amars-research">MARS: Modular Agent with Reflective Search for Automated AI Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>有限训练预算下，同等质量但更慢的方案会挤占后续探索，单看分数可能选中不划算的路线。MARS 归一化执行指标并加入时间惩罚，再有界地安排改进或调试；反思经验来自代码差与真实结果，不能用模型预期性能替代节点测量。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如两种方案都到相近验证分数，一种耗时十倍，预算感知搜索可优先较快者，留下资源检验更多结构假设。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2602.02660v1">原论文</a> · <a href="../../../../agent-research/2602.02660-mars-research/">实现解读</a> · <a href="#qa-c36b6b4056dd27e5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mars-research" data-paper-title="MARS: Modular Agent with Reflective Search for Automated AI Research" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MARS: Modular Agent with Reflective Search for Automated AI Research Agent Google Cloud AI Research 2026-02-02 自动研究不仅要生成正确代码，还需在有限训练时间内分辨改动价值。MARS 使用“设计—拆分—实现”生成模块化仓库，以预算感知 MCTS 选择新方案、改进或调试；比较新旧执行结果和代码差异，提炼解决方案经验与调试经验，供其他搜索分支复用。图按原文 Figure 2 重绘。原文流程图。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。MLE-Bench 包含 75 个竞赛，每竞赛预算 24 小时单张 A100-40GB，另有大内存、存储和闭源 LLM 调用；完整多方法三次评测显然超出短时单卡预算（§5.1）。成本过高，不复现（审查 DONE），不启动下载与竞赛训练来验证成本。  自进化与经验复用 预算感知自动研究 Agent 运行流程与自进化：改的是哪一层 新建、改进与调试三类搜索动作，各试图改变什么？ 新建探索不同研究方案，改进沿已有效节点提高性能，调试则修复尚不能有效执行的候选。三者产出的证据不同：报错减少不等于指标更好，已运行也不等于值得继续搜索。MARS 按执行状态和预算选择分支，并限制调试及子代数量，不能把失败候选的估计指标当实测。 教学例：导入错误先走调试，修好后才能测指标；指标有效但还有空间可做改进，完全换路线才属于新建。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-239f41d9330029f8">新建、改进与调试三类搜索动作，各试图改变什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amars-research">MARS: Modular Agent with Reflective Search for Automated AI Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>新建探索不同研究方案，改进沿已有效节点提高性能，调试则修复尚不能有效执行的候选。三者产出的证据不同：报错减少不等于指标更好，已运行也不等于值得继续搜索。MARS 按执行状态和预算选择分支，并限制调试及子代数量，不能把失败候选的估计指标当实测。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：导入错误先走调试，修好后才能测指标；指标有效但还有空间可做改进，完全换路线才属于新建。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2602.02660v1">原论文</a> · <a href="../../../../agent-research/2602.02660-mars-research/">实现解读</a> · <a href="#qa-239f41d9330029f8">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mars-research" data-paper-title="MARS: Modular Agent with Reflective Search for Automated AI Research" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MARS: Modular Agent with Reflective Search for Automated AI Research Agent Google Cloud AI Research 2026-02-02 自动研究不仅要生成正确代码，还需在有限训练时间内分辨改动价值。MARS 使用“设计—拆分—实现”生成模块化仓库，以预算感知 MCTS 选择新方案、改进或调试；比较新旧执行结果和代码差异，提炼解决方案经验与调试经验，供其他搜索分支复用。图按原文 Figure 2 重绘。原文流程图。 成本过高，不复现（审查 DONE）。历史高优先补漏资料；成本过高，不复现（审查 DONE）。没有本地能力结果或可执行 Evolve 算子。MLE-Bench 包含 75 个竞赛，每竞赛预算 24 小时单张 A100-40GB，另有大内存、存储和闭源 LLM 调用；完整多方法三次评测显然超出短时单卡预算（§5.1）。成本过高，不复现（审查 DONE），不启动下载与竞赛训练来验证成本。  自进化与经验复用 预算感知自动研究 Agent 运行流程与自进化：改的是哪一层 全节点指标相同、失败调试与经验容量有哪些明确边界？ 指标范围为零时归一化取 0.5，避免除零；论文至多十次调试、两个改进子代、三十条近期经验，限制搜索扩张。当前本地无实现或训练，作者代码与轨迹发布也不等于完整控制器可复现，不能仅抄奖励公式宣称研究能力。 例如所有候选 AUC 都相同，不应产生 NaN 或任选一个极高分；统一中值只让时间等其他条件继续起作用。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-6074a7a5727628e7">全节点指标相同、失败调试与经验容量有哪些明确边界？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amars-research">MARS: Modular Agent with Reflective Search for Automated AI Research</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Google Cloud AI Research</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>指标范围为零时归一化取 0.5，避免除零；论文至多十次调试、两个改进子代、三十条近期经验，限制搜索扩张。当前本地无实现或训练，作者代码与轨迹发布也不等于完整控制器可复现，不能仅抄奖励公式宣称研究能力。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如所有候选 AUC 都相同，不应产生 NaN 或任选一个极高分；统一中值只让时间等其他条件继续起作用。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现与成本判断；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2602.02660v1">原论文</a> · <a href="../../../../agent-research/2602.02660-mars-research/">实现解读</a> · <a href="#qa-6074a7a5727628e7">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:alphaevolve" data-paper-title="AlphaEvolve: A coding agent for scientific and algorithmic discovery" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AlphaEvolve: A coding agent for scientific and algorithmic discovery Agent Google DeepMind 2025-06-16 AlphaEvolve 把有自动评价器的算法改进问题写成程序进化：人类给出任务、初始程序和评价函数，提示采样器提供待改程序、已有高分构造及反馈；Gemini 2.0 Flash/Pro 混合提出代码修改，再由评估节点实际执行。带多维分数的程序进入进化数据库，为下一轮保留高质量和多样化材料。整个控制器、提案节点与评估池异步运行，以整体吞吐而非单次响应速度为目标。§2.1–2.6 成本过高，不复现（审查 DONE）。经典算法发现 / RSI 相关研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。仅资料与成本审查，没有本地 AlphaEvolve 控制器、数学发现结果或 Evolve 集成。已阅读固定 v1 的任务、提案、评价、进化与分布式流程，核对原图和官方结果仓库。上游 notebook 是结果及验证材料，不是控制器源码；OpenEvolve 等独立实现也不等于 Google 原版。没有下载模型、克隆大仓库、运行 notebook 或调用付费 LLM。  科学研究 Agent 程序进化与算法发现 Agent 运行流程与自进化：改的是哪一层 AlphaEvolve里人类定义“什么”、系统探索“如何做”，具体固定了什么？ 人类提供任务、初始程序和自动评价函数；模型与进化流程提出程序修改，并据执行反馈寻找更好的候选。系统并未因此获得自行定义所有科学目标或证明评价器充分性的能力，评价合同的缺漏仍可使高分偏离真实需求。 教学例：评价器只测排序速度而不检查结果是否排序，错误输出也可能很快。AlphaEvolve式搜索不能替人补上从未写进评价器的正确性要求。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-alphaevolve-e126e3f8" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-426ca8fb709f456b">AlphaEvolve里人类定义“什么”、系统探索“如何做”，具体固定了什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aalphaevolve">AlphaEvolve: A coding agent for scientific and algorithmic discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>人类提供任务、初始程序和自动评价函数；模型与进化流程提出程序修改，并据执行反馈寻找更好的候选。系统并未因此获得自行定义所有科学目标或证明评价器充分性的能力，评价合同的缺漏仍可使高分偏离真实需求。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：评价器只测排序速度而不检查结果是否排序，错误输出也可能很快。AlphaEvolve式搜索不能替人补上从未写进评价器的正确性要求。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.13131v1">原论文</a> · <a href="../../../../agent-research/2506.13131-alphaevolve/">实现解读</a> · <a href="#qa-426ca8fb709f456b">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:alphaevolve" data-paper-title="AlphaEvolve: A coding agent for scientific and algorithmic discovery" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AlphaEvolve: A coding agent for scientific and algorithmic discovery Agent Google DeepMind 2025-06-16 AlphaEvolve 把有自动评价器的算法改进问题写成程序进化：人类给出任务、初始程序和评价函数，提示采样器提供待改程序、已有高分构造及反馈；Gemini 2.0 Flash/Pro 混合提出代码修改，再由评估节点实际执行。带多维分数的程序进入进化数据库，为下一轮保留高质量和多样化材料。整个控制器、提案节点与评估池异步运行，以整体吞吐而非单次响应速度为目标。§2.1–2.6 成本过高，不复现（审查 DONE）。经典算法发现 / RSI 相关研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。仅资料与成本审查，没有本地 AlphaEvolve 控制器、数学发现结果或 Evolve 集成。已阅读固定 v1 的任务、提案、评价、进化与分布式流程，核对原图和官方结果仓库。上游 notebook 是结果及验证材料，不是控制器源码；OpenEvolve 等独立实现也不等于 Google 原版。没有下载模型、克隆大仓库、运行 notebook 或调用付费 LLM。  科学研究 Agent 程序进化与算法发现 Agent 运行流程与自进化：改的是哪一层 评价级联和进化档案为什么是两件事，不能都简化成保留最高分？ 级联决定一个候选是否值得继续付出更贵的测试成本；进化数据库决定哪些已测程序/反馈成为后续提案材料，并兼顾多维质量与多样性。只留单一最高分会丢失可用于重组的不同结构，论文也没有公开唯一的完整档案与迁移实现供直接照搬。 教学例：候选A小测试已经算错，可提前停止；候选B正确但不是当前最快，仍可能因不同结构成为后续提示素材。前者是评价准入，后者是材料保留。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-ac7e3798ac5eaf49">评价级联和进化档案为什么是两件事，不能都简化成保留最高分？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aalphaevolve">AlphaEvolve: A coding agent for scientific and algorithmic discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>级联决定一个候选是否值得继续付出更贵的测试成本；进化数据库决定哪些已测程序/反馈成为后续提案材料，并兼顾多维质量与多样性。只留单一最高分会丢失可用于重组的不同结构，论文也没有公开唯一的完整档案与迁移实现供直接照搬。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：候选A小测试已经算错，可提前停止；候选B正确但不是当前最快，仍可能因不同结构成为后续提示素材。前者是评价准入，后者是材料保留。</p>
<p class="ar-learning-sources">依据：核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.13131v1">原论文</a> · <a href="../../../../agent-research/2506.13131-alphaevolve/">实现解读</a> · <a href="#qa-ac7e3798ac5eaf49">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:alphaevolve" data-paper-title="AlphaEvolve: A coding agent for scientific and algorithmic discovery" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AlphaEvolve: A coding agent for scientific and algorithmic discovery Agent Google DeepMind 2025-06-16 AlphaEvolve 把有自动评价器的算法改进问题写成程序进化：人类给出任务、初始程序和评价函数，提示采样器提供待改程序、已有高分构造及反馈；Gemini 2.0 Flash/Pro 混合提出代码修改，再由评估节点实际执行。带多维分数的程序进入进化数据库，为下一轮保留高质量和多样化材料。整个控制器、提案节点与评估池异步运行，以整体吞吐而非单次响应速度为目标。§2.1–2.6 成本过高，不复现（审查 DONE）。经典算法发现 / RSI 相关研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。仅资料与成本审查，没有本地 AlphaEvolve 控制器、数学发现结果或 Evolve 集成。已阅读固定 v1 的任务、提案、评价、进化与分布式流程，核对原图和官方结果仓库。上游 notebook 是结果及验证材料，不是控制器源码；OpenEvolve 等独立实现也不等于 Google 原版。没有下载模型、克隆大仓库、运行 notebook 或调用付费 LLM。  科学研究 Agent 程序进化与算法发现 Agent 运行流程与自进化：改的是哪一层 AlphaEvolve的自动评价与ScientistOne的Chain-of-Evidence审计能互相替代吗？ 不能。AlphaEvolve的任务评价给程序质量和搜索方向；ScientistOne还追踪论文claim到代码、评价器、引文与方法实现的一致性。高任务分数不证明论文引用真实或描述忠实，证据链完整也不意味着发现了最优算法。 教学例：一个矩阵乘法构造通过数值/精确验证，不自动证明围绕它写的所有创新声称和引文；反过来，有可追踪来源的文章也可能只复现已有构造。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-353dfd68233b59db">AlphaEvolve的自动评价与ScientistOne的Chain-of-Evidence审计能互相替代吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aalphaevolve">AlphaEvolve: A coding agent for scientific and algorithmic discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。AlphaEvolve的任务评价给程序质量和搜索方向；ScientistOne还追踪论文claim到代码、评价器、引文与方法实现的一致性。高任务分数不证明论文引用真实或描述忠实，证据链完整也不意味着发现了最优算法。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：一个矩阵乘法构造通过数值/精确验证，不自动证明围绕它写的所有创新声称和引文；反过来，有可追踪来源的文章也可能只复现已有构造。</p>
<p class="ar-learning-sources">依据：核心公式、论文离线与线上效果；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.13131v1">原论文</a> · <a href="../../../../agent-research/2506.13131-alphaevolve/">实现解读</a> · <a href="#qa-353dfd68233b59db">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:alphaevolve" data-paper-title="AlphaEvolve: A coding agent for scientific and algorithmic discovery" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="AlphaEvolve: A coding agent for scientific and algorithmic discovery Agent Google DeepMind 2025-06-16 AlphaEvolve 把有自动评价器的算法改进问题写成程序进化：人类给出任务、初始程序和评价函数，提示采样器提供待改程序、已有高分构造及反馈；Gemini 2.0 Flash/Pro 混合提出代码修改，再由评估节点实际执行。带多维分数的程序进入进化数据库，为下一轮保留高质量和多样化材料。整个控制器、提案节点与评估池异步运行，以整体吞吐而非单次响应速度为目标。§2.1–2.6 成本过高，不复现（审查 DONE）。经典算法发现 / RSI 相关研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。仅资料与成本审查，没有本地 AlphaEvolve 控制器、数学发现结果或 Evolve 集成。已阅读固定 v1 的任务、提案、评价、进化与分布式流程，核对原图和官方结果仓库。上游 notebook 是结果及验证材料，不是控制器源码；OpenEvolve 等独立实现也不等于 Google 原版。没有下载模型、克隆大仓库、运行 notebook 或调用付费 LLM。  科学研究 Agent 程序进化与算法发现 Agent 运行流程与自进化：改的是哪一层 运行alphaevolve_results里的数学验证notebook，为什么不能算运行了AlphaEvolve？ 它检查已经公布的构造，未执行产生构造的提示采样、Flash/Pro提案、分布式评价和进化数据库。官方README明确不含AlphaEvolve运行代码；本库也没有这些模块，不用社区控制器或玩具档案冒充原系统，完整高成本实验不复现。 教学例：验证现成4×4复数rank-48张量分解，说明那个对象满足检查；不说明系统重新发现了它，更不能把结论改成任意域rank-48。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-49c20bb4ec771751">运行alphaevolve_results里的数学验证notebook，为什么不能算运行了AlphaEvolve？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aalphaevolve">AlphaEvolve: A coding agent for scientific and algorithmic discovery</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google DeepMind</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>它检查已经公布的构造，未执行产生构造的提示采样、Flash/Pro提案、分布式评价和进化数据库。官方README明确不含AlphaEvolve运行代码；本库也没有这些模块，不用社区控制器或玩具档案冒充原系统，完整高成本实验不复现。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：验证现成4×4复数rank-48张量分解，说明那个对象满足检查；不说明系统重新发现了它，更不能把结论改成任意域rank-48。</p>
<p class="ar-learning-sources">依据：论文离线与线上效果、来源核验、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.13131v1">原论文</a> · <a href="../../../../agent-research/2506.13131-alphaevolve/">实现解读</a> · <a href="#qa-49c20bb4ec771751">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mle-star" data-paper-title="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement Agent Google Cloud / KAIST 2025-05-27 直接让 LLM 重写整份训练脚本，容易一直使用熟悉的旧模型，又在数据处理、模型选择和调参之间反复跳转。MLE-STAR 先从网络检索任务相关模型与示例代码，实际训练候选并按 validation 指标排序，再逐个尝试合并，只有改进才保留。随后执行消融，找出影响最大且尚未重点细化的代码块；对这个块做多轮计划、改写和训练评估，再把最佳替换写回完整方案。外层循环重新定位下一块，另有独立的集成策略搜索与数据泄漏/数据使用检查。§3.1–3.4 成本过高，不复现（审查 DONE）。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。经典自主机器学习研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。本页没有本地 Agent、训练结果、可执行算子或 Evolve 接入。本轮阅读 v1 的方法、算法和资源配置，核对 PDF 首页机构与提交历史，并保留原图。作者仓库的 example_final_solutions、example_intermediate_outputs 是生成产物；目录存在不证明发布了完整编排、搜索或审计控制器。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。  科学研究 Agent 自动机器学习与定向代码细化 Agent 运行流程与自进化：改的是哪一层 MLE-STAR检索到新模型以后，为什么不能直接拿它替换当前方案？ 网络检索只提供模型描述和示例，不提供当前任务上的可靠收益。原文先生成可执行候选、用训练/验证划分实际评估并排序，再逐个合并；合并不改进就丢弃，不能凭搜索排名或论文SOTA标签选模型。 教学例：检索模型A在别的数据上领先，但当前validation为0.88，已有方案为0.91。它不因发布时间更新就自动取代已有模型；test分数不参与这个选择。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-mle-star-1d1044e5" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-a95ed40a35c9a9f5">MLE-STAR检索到新模型以后，为什么不能直接拿它替换当前方案？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amle-star">MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud / KAIST</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>网络检索只提供模型描述和示例，不提供当前任务上的可靠收益。原文先生成可执行候选、用训练/验证划分实际评估并排序，再逐个合并；合并不改进就丢弃，不能凭搜索排名或论文SOTA标签选模型。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：检索模型A在别的数据上领先，但当前validation为0.88，已有方案为0.91。它不因发布时间更新就自动取代已有模型；test分数不参与这个选择。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.15692v1">原论文</a> · <a href="../../../../agent-research/2506.15692-mle-star/">实现解读</a> · <a href="#qa-a95ed40a35c9a9f5">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mle-star" data-paper-title="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement Agent Google Cloud / KAIST 2025-05-27 直接让 LLM 重写整份训练脚本，容易一直使用熟悉的旧模型，又在数据处理、模型选择和调参之间反复跳转。MLE-STAR 先从网络检索任务相关模型与示例代码，实际训练候选并按 validation 指标排序，再逐个尝试合并，只有改进才保留。随后执行消融，找出影响最大且尚未重点细化的代码块；对这个块做多轮计划、改写和训练评估，再把最佳替换写回完整方案。外层循环重新定位下一块，另有独立的集成策略搜索与数据泄漏/数据使用检查。§3.1–3.4 成本过高，不复现（审查 DONE）。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。经典自主机器学习研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。本页没有本地 Agent、训练结果、可执行算子或 Evolve 接入。本轮阅读 v1 的方法、算法和资源配置，核对 PDF 首页机构与提交历史，并保留原图。作者仓库的 example_final_solutions、example_intermediate_outputs 是生成产物；目录存在不证明发布了完整编排、搜索或审计控制器。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。  科学研究 Agent 自动机器学习与定向代码细化 Agent 运行流程与自进化：改的是哪一层 MLE-STAR的内层和外层循环分别改变什么，为什么要保留消融反馈？ 外层执行消融定位影响较大、尚未重点细化的代码块；内层针对该块提出多个计划，替换后执行完整验证并保留最好方案。此前消融和已改块记录用于避免一直只改同一部分；不等于每轮任意重写整个训练流水线。 教学例：消融提示缺失值处理最敏感，内层比较均值、分组中位数等可执行改法；结束后外层再判断是否该细化特征编码。示例分支不是本地实验。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-9573e7c1a6a5f5d3">MLE-STAR的内层和外层循环分别改变什么，为什么要保留消融反馈？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amle-star">MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud / KAIST</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>外层执行消融定位影响较大、尚未重点细化的代码块；内层针对该块提出多个计划，替换后执行完整验证并保留最好方案。此前消融和已改块记录用于避免一直只改同一部分；不等于每轮任意重写整个训练流水线。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：消融提示缺失值处理最敏感，内层比较均值、分组中位数等可执行改法；结束后外层再判断是否该细化特征编码。示例分支不是本地实验。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.15692v1">原论文</a> · <a href="../../../../agent-research/2506.15692-mle-star/">实现解读</a> · <a href="#qa-9573e7c1a6a5f5d3">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mle-star" data-paper-title="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement Agent Google Cloud / KAIST 2025-05-27 直接让 LLM 重写整份训练脚本，容易一直使用熟悉的旧模型，又在数据处理、模型选择和调参之间反复跳转。MLE-STAR 先从网络检索任务相关模型与示例代码，实际训练候选并按 validation 指标排序，再逐个尝试合并，只有改进才保留。随后执行消融，找出影响最大且尚未重点细化的代码块；对这个块做多轮计划、改写和训练评估，再把最佳替换写回完整方案。外层循环重新定位下一块，另有独立的集成策略搜索与数据泄漏/数据使用检查。§3.1–3.4 成本过高，不复现（审查 DONE）。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。经典自主机器学习研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。本页没有本地 Agent、训练结果、可执行算子或 Evolve 接入。本轮阅读 v1 的方法、算法和资源配置，核对 PDF 首页机构与提交历史，并保留原图。作者仓库的 example_final_solutions、example_intermediate_outputs 是生成产物；目录存在不证明发布了完整编排、搜索或审计控制器。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。  科学研究 Agent 自动机器学习与定向代码细化 Agent 运行流程与自进化：改的是哪一层 同属自动研究，MLE-STAR与MARS的搜索单位和成本处理有何不同？ MLE-STAR重点用真实消融选择代码块，再在该块上做嵌套细化和集成；MARS重点用预算感知MCTS调度模块化仓库候选，并比较代码/结果差异来复用经验。前者的高影响块不等于后者的成本惩罚奖励，不能据不同竞赛配置直接排名。 教学例：两个改法都提高0.01，但训练分别1分钟和1小时；MARS的成本项可以改变节点排序，MLE-STAR所描述的块内验证改进条件本身没有同一个预算奖励公式。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-184f24759f796d81">同属自动研究，MLE-STAR与MARS的搜索单位和成本处理有何不同？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amle-star">MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud / KAIST</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>MLE-STAR重点用真实消融选择代码块，再在该块上做嵌套细化和集成；MARS重点用预算感知MCTS调度模块化仓库候选，并比较代码/结果差异来复用经验。前者的高影响块不等于后者的成本惩罚奖励，不能据不同竞赛配置直接排名。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：两个改法都提高0.01，但训练分别1分钟和1小时；MARS的成本项可以改变节点排序，MLE-STAR所描述的块内验证改进条件本身没有同一个预算奖励公式。</p>
<p class="ar-learning-sources">依据：核心公式、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.15692v1">原论文</a> · <a href="../../../../agent-research/2506.15692-mle-star/">实现解读</a> · <a href="#qa-184f24759f796d81">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:mle-star" data-paper-title="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement Agent Google Cloud / KAIST 2025-05-27 直接让 LLM 重写整份训练脚本，容易一直使用熟悉的旧模型，又在数据处理、模型选择和调参之间反复跳转。MLE-STAR 先从网络检索任务相关模型与示例代码，实际训练候选并按 validation 指标排序，再逐个尝试合并，只有改进才保留。随后执行消融，找出影响最大且尚未重点细化的代码块；对这个块做多轮计划、改写和训练评估，再把最佳替换写回完整方案。外层循环重新定位下一块，另有独立的集成策略搜索与数据泄漏/数据使用检查。§3.1–3.4 成本过高，不复现（审查 DONE）。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。经典自主机器学习研究补漏；deferred_high_cost。成本过高，不复现（审查 DONE）。本页没有本地 Agent、训练结果、可执行算子或 Evolve 接入。本轮阅读 v1 的方法、算法和资源配置，核对 PDF 首页机构与提交历史，并保留原图。作者仓库的 example_final_solutions、example_intermediate_outputs 是生成产物；目录存在不证明发布了完整编排、搜索或审计控制器。未下载 Kaggle 数据、未调用外部 LLM、未执行这些脚本。  科学研究 Agent 自动机器学习与定向代码细化 Agent 运行流程与自进化：改的是哪一层 作者公开了final solution，为什么本库仍不把它标成已实现的MLE-STAR Agent？ 最终脚本只保存一次研究的产物，不包含检索、消融定位、内外层决策、失败恢复和集成搜索的完整生成过程。运行脚本也不能恢复这些能力。原文完整矩阵需八V100及多小时，因此本次只做资料/成本审查，没有本地模块、能力指标或Evolve算子。 教学例：仓库有一个训练XGBoost的最终脚本，可以审查它做了什么；不能由此声称本地系统会自行搜索、消融并选择这个脚本。 2026-11-13">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-82ef0316f381bc46">作者公开了final solution，为什么本库仍不把它标成已实现的MLE-STAR Agent？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Amle-star">MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement</a></p>
<p class="ar-learning-card__meta">问答新增：2026-11-13 · Google Cloud / KAIST</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>最终脚本只保存一次研究的产物，不包含检索、消融定位、内外层决策、失败恢复和集成搜索的完整生成过程。运行脚本也不能恢复这些能力。原文完整矩阵需八V100及多小时，因此本次只做资料/成本审查，没有本地模块、能力指标或Evolve算子。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：仓库有一个训练XGBoost的最终脚本，可以审查它做了什么；不能由此声称本地系统会自行搜索、消融并选择这个脚本。</p>
<p class="ar-learning-sources">依据：来源核验、高成本完整实验；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2506.15692v1">原论文</a> · <a href="../../../../agent-research/2506.15692-mle-star/">实现解读</a> · <a href="#qa-82ef0316f381bc46">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-refine" data-paper-title="Self-Refine" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Refine Agent Carnegie Mellon University 2023-03-30 一次生成很难同时满足所有约束。Self-Refine 让同一个 LLM 先生成初稿，再针对任务维度给出可执行反馈，最后据此改写；若反馈判断已满足要求则停止，不需要额外训练数据、人工反馈或外部 reward model。 Self-Refine 在不更新参数的情况下循环执行“生成—自反馈—改写”，把推理时计算用于发现并修正当前答案的问题。实现显式初稿、约束反馈、修订和停止链路；mini-suite 用确定性 critic 验证状态迁移，没有调用论文中的通用 LLM，也不能用 1.0 成功率替代七项原始 benchmark 结果。PlanBench mini 固定 120 episodes：joint success 1.0000、平均成本 2.0000，执行 120 次反馈和 120 次 refinement，共记录 240 个 reasoning steps。  自我迭代 Agent 运行流程与自进化：改的是哪一层 Self-Refine 为什么把一次输出看成还能按具体要求改进的草稿？ 开放生成常同时要求正确、完整、清晰或符合风格，一次回答可能只满足其中部分。Self-Refine 让模型先生成，再明确检查不足并修订，不依赖额外参数训练。循环需要有可执行反馈，模型也可能误判或越改越差，因此改了多轮不等于质量已经提高。 教学例：初稿解释正确却缺少例子，反馈指出这一缺口后再补写；若反馈只有“再好一点”，下一轮未必知道该改哪里。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-self-refine-16be87c4" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-f58bee1c1db1b73e">Self-Refine 为什么把一次输出看成还能按具体要求改进的草稿？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-refine">Self-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>开放生成常同时要求正确、完整、清晰或符合风格，一次回答可能只满足其中部分。Self-Refine 让模型先生成，再明确检查不足并修订，不依赖额外参数训练。循环需要有可执行反馈，模型也可能误判或越改越差，因此改了多轮不等于质量已经提高。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：初稿解释正确却缺少例子，反馈指出这一缺口后再补写；若反馈只有“再好一点”，下一轮未必知道该改哪里。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.17651">原论文</a> · <a href="../../../../agent-research/2303.17651-self-refine/">实现解读</a> · <a href="#qa-f58bee1c1db1b73e">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-refine" data-paper-title="Self-Refine" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Refine Agent Carnegie Mellon University 2023-03-30 一次生成很难同时满足所有约束。Self-Refine 让同一个 LLM 先生成初稿，再针对任务维度给出可执行反馈，最后据此改写；若反馈判断已满足要求则停止，不需要额外训练数据、人工反馈或外部 reward model。 Self-Refine 在不更新参数的情况下循环执行“生成—自反馈—改写”，把推理时计算用于发现并修正当前答案的问题。实现显式初稿、约束反馈、修订和停止链路；mini-suite 用确定性 critic 验证状态迁移，没有调用论文中的通用 LLM，也不能用 1.0 成功率替代七项原始 benchmark 结果。PlanBench mini 固定 120 episodes：joint success 1.0000、平均成本 2.0000，执行 120 次反馈和 120 次 refinement，共记录 240 个 reasoning steps。  自我迭代 Agent 运行流程与自进化：改的是哪一层 同一模型同时写初稿和反馈，为什么还要把反馈作为单独步骤显式生成？ 显式反馈把不满足的约束转成可执行修改方向，使改写不只是随机再采样一遍答案。生成、反馈和精炼承担不同角色，停止仍依赖模型自身判断；无需外部训练并不意味着反馈一定正确，也不能把反复润色当作已经有独立事实验证。 例如初稿遗漏单位，反馈明确指出需补每个数值单位，改写才有具体目标；仅说“再写好一点”很难定位同一缺陷。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-439d518e3a48ecee">同一模型同时写初稿和反馈，为什么还要把反馈作为单独步骤显式生成？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-refine">Self-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>显式反馈把不满足的约束转成可执行修改方向，使改写不只是随机再采样一遍答案。生成、反馈和精炼承担不同角色，停止仍依赖模型自身判断；无需外部训练并不意味着反馈一定正确，也不能把反复润色当作已经有独立事实验证。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如初稿遗漏单位，反馈明确指出需补每个数值单位，改写才有具体目标；仅说“再写好一点”很难定位同一缺陷。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.17651">原论文</a> · <a href="../../../../agent-research/2303.17651-self-refine/">实现解读</a> · <a href="#qa-439d518e3a48ecee">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-refine" data-paper-title="Self-Refine" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Refine Agent Carnegie Mellon University 2023-03-30 一次生成很难同时满足所有约束。Self-Refine 让同一个 LLM 先生成初稿，再针对任务维度给出可执行反馈，最后据此改写；若反馈判断已满足要求则停止，不需要额外训练数据、人工反馈或外部 reward model。 Self-Refine 在不更新参数的情况下循环执行“生成—自反馈—改写”，把推理时计算用于发现并修正当前答案的问题。实现显式初稿、约束反馈、修订和停止链路；mini-suite 用确定性 critic 验证状态迁移，没有调用论文中的通用 LLM，也不能用 1.0 成功率替代七项原始 benchmark 结果。PlanBench mini 固定 120 episodes：joint success 1.0000、平均成本 2.0000，执行 120 次反馈和 120 次 refinement，共记录 240 个 reasoning steps。  自我迭代 Agent 运行流程与自进化：改的是哪一层 与 Reflexion 的跨 trial episodic memory 相比，Self-Refine 更关注哪种循环？ Self-Refine 围绕当前初稿做反馈和修订，Reflexion 将失败经验写入有界记忆供下一 trial 使用。两者可组合却不是同一状态机制，前者不自动形成长期经验库，也不能因为多次改写就称参数 RL。 例如一封邮件在当前轮改三次是 Self-Refine；把“先核对收件人”经验用于明天的新邮件则涉及跨 trial 记忆。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-aafa2deef3b0dbdb">与 Reflexion 的跨 trial episodic memory 相比，Self-Refine 更关注哪种循环？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-refine">Self-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>Self-Refine 围绕当前初稿做反馈和修订，Reflexion 将失败经验写入有界记忆供下一 trial 使用。两者可组合却不是同一状态机制，前者不自动形成长期经验库，也不能因为多次改写就称参数 RL。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如一封邮件在当前轮改三次是 Self-Refine；把“先核对收件人”经验用于明天的新邮件则涉及跨 trial 记忆。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.17651">原论文</a> · <a href="../../../../agent-research/2303.17651-self-refine/">实现解读</a> · <a href="#qa-aafa2deef3b0dbdb">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:self-refine" data-paper-title="Self-Refine" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Self-Refine Agent Carnegie Mellon University 2023-03-30 一次生成很难同时满足所有约束。Self-Refine 让同一个 LLM 先生成初稿，再针对任务维度给出可执行反馈，最后据此改写；若反馈判断已满足要求则停止，不需要额外训练数据、人工反馈或外部 reward model。 Self-Refine 在不更新参数的情况下循环执行“生成—自反馈—改写”，把推理时计算用于发现并修正当前答案的问题。实现显式初稿、约束反馈、修订和停止链路；mini-suite 用确定性 critic 验证状态迁移，没有调用论文中的通用 LLM，也不能用 1.0 成功率替代七项原始 benchmark 结果。PlanBench mini 固定 120 episodes：joint success 1.0000、平均成本 2.0000，执行 120 次反馈和 120 次 refinement，共记录 240 个 reasoning steps。  自我迭代 Agent 运行流程与自进化：改的是哪一层 本地确定性 critic 的停止能代表真实 LLM 自评可靠性吗？ 不能。本地显式生成、反馈、修订和停止的状态链由受控 critic 验证，没有通用 LLM 或七项原 benchmark。停止只证明该判定合同，不能推断模型在开放事实题也能识别自己已正确，更不能用本地满分替代人类偏好。 例如规则检查文本长度合格就停止，无法证明其中事实无误；真实自评可能过早满意，需独立证据评估。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-d41641b7b845502f">本地确定性 critic 的停止能代表真实 LLM 自评可靠性吗？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Aself-refine">Self-Refine</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Carnegie Mellon University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>不能。本地显式生成、反馈、修订和停止的状态链由受控 critic 验证，没有通用 LLM 或七项原 benchmark。停止只证明该判定合同，不能推断模型在开放事实题也能识别自己已正确，更不能用本地满分替代人类偏好。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如规则检查文本长度合格就停止，无法证明其中事实无误；真实自评可能过早满意，需独立证据评估。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.17651">原论文</a> · <a href="../../../../agent-research/2303.17651-self-refine/">实现解读</a> · <a href="#qa-d41641b7b845502f">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:reflexion" data-paper-title="Reflexion" data-learning-pending="false" data-level="basics" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Reflexion Agent Northeastern University 2023-03-20 传统 RL 要大量采样与参数更新。Reflexion 把稀疏标量/二值反馈“放大”为可执行的自然语言经验，写入长期 episodic memory；Actor 在下一 trial 读取反思，Evaluator 继续判定成功与否。 本页实现失败反馈 → 语言反思 → 有界 episodic memory → 下一 trial 改进，全程不更新模型权重。实现跨 trial 的失败、语言经验与复用闭环，但反思模板和 evaluator 是确定性的；没有调用 GPT-4、ALFWorld、HotpotQA 或代码执行器。0.9 来自“每个新族首次失败”的可审计协议，不等同 HumanEval pass@1。PlanBench mini 有 12 个重复任务族。每族首次暴露计划错误，Evaluator 失败后生成一条可复用反思；后续 episode 读取当前上下文并执行完整计划。  自我反思 Agent 运行流程与自进化：改的是哪一层 Reflexion 为什么在多次尝试之间保存失败教训，而不只重新随机作答？ 同一任务反复尝试时，单纯重采样容易重复原来的错误。Reflexion 将执行评价转成可读经验，供后续尝试调整行为，使反馈跨 trial 保留。记下教训不等于它正确或可迁移，外部奖励与文字反思的作用应分开，模型参数也不会因此自动完成 RL 更新。 教学例：第一次搜索停在无效页面，反思可提醒下一次检查来源和扩大查询；只重新开始而不保留教训，可能再次走同一路。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<span id="paper-agent-research-reflexion-b837a66e" class="ar-learning-paper-anchor"></span>
<p class="ar-learning-level">基础理解</p>
<h2 id="qa-2a78cc6a61444ea4">Reflexion 为什么在多次尝试之间保存失败教训，而不只重新随机作答？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Areflexion">Reflexion</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northeastern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>同一任务反复尝试时，单纯重采样容易重复原来的错误。Reflexion 将执行评价转成可读经验，供后续尝试调整行为，使反馈跨 trial 保留。记下教训不等于它正确或可迁移，外部奖励与文字反思的作用应分开，模型参数也不会因此自动完成 RL 更新。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>教学例：第一次搜索停在无效页面，反思可提醒下一次检查来源和扩大查询；只重新开始而不保留教训，可能再次走同一路。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.11366">原论文</a> · <a href="../../../../agent-research/2303.11366-reflexion/">实现解读</a> · <a href="#qa-2a78cc6a61444ea4">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:reflexion" data-paper-title="Reflexion" data-learning-pending="false" data-level="mechanism" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Reflexion Agent Northeastern University 2023-03-20 传统 RL 要大量采样与参数更新。Reflexion 把稀疏标量/二值反馈“放大”为可执行的自然语言经验，写入长期 episodic memory；Actor 在下一 trial 读取反思，Evaluator 继续判定成功与否。 本页实现失败反馈 → 语言反思 → 有界 episodic memory → 下一 trial 改进，全程不更新模型权重。实现跨 trial 的失败、语言经验与复用闭环，但反思模板和 evaluator 是确定性的；没有调用 GPT-4、ALFWorld、HotpotQA 或代码执行器。0.9 来自“每个新族首次失败”的可审计协议，不等同 HumanEval pass@1。PlanBench mini 有 12 个重复任务族。每族首次暴露计划错误，Evaluator 失败后生成一条可复用反思；后续 episode 读取当前上下文并执行完整计划。  自我反思 Agent 运行流程与自进化：改的是哪一层 verbal reinforcement 为什么不等于对模型参数做强化学习更新？ 反馈被转换成自然语言经验写入有界 episodic memory，下一次尝试改变的是模型所见上下文，而非通过梯度修改权重。反思能传递比二元成败更具体的经验，但记忆内容仍可能错误，Evaluator 必须继续判定实际执行，不能由反思自称学会。 例如失败后记下“先确认文件路径再编辑”，下一轮读取这句话会改变行为；即使权重完全相同也可表现不同。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">核心机制</p>
<h2 id="qa-bb3bffbeb91462b9">verbal reinforcement 为什么不等于对模型参数做强化学习更新？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Areflexion">Reflexion</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northeastern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>反馈被转换成自然语言经验写入有界 episodic memory，下一次尝试改变的是模型所见上下文，而非通过梯度修改权重。反思能传递比二元成败更具体的经验，但记忆内容仍可能错误，Evaluator 必须继续判定实际执行，不能由反思自称学会。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如失败后记下“先确认文件路径再编辑”，下一轮读取这句话会改变行为；即使权重完全相同也可表现不同。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.11366">原论文</a> · <a href="../../../../agent-research/2303.11366-reflexion/">实现解读</a> · <a href="#qa-bb3bffbeb91462b9">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:reflexion" data-paper-title="Reflexion" data-learning-pending="false" data-level="comparison" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Reflexion Agent Northeastern University 2023-03-20 传统 RL 要大量采样与参数更新。Reflexion 把稀疏标量/二值反馈“放大”为可执行的自然语言经验，写入长期 episodic memory；Actor 在下一 trial 读取反思，Evaluator 继续判定成功与否。 本页实现失败反馈 → 语言反思 → 有界 episodic memory → 下一 trial 改进，全程不更新模型权重。实现跨 trial 的失败、语言经验与复用闭环，但反思模板和 evaluator 是确定性的；没有调用 GPT-4、ALFWorld、HotpotQA 或代码执行器。0.9 来自“每个新族首次失败”的可审计协议，不等同 HumanEval pass@1。PlanBench mini 有 12 个重复任务族。每族首次暴露计划错误，Evaluator 失败后生成一条可复用反思；后续 episode 读取当前上下文并执行完整计划。  自我反思 Agent 运行流程与自进化：改的是哪一层 二值失败到可执行反思相比直接保存奖励多了什么？ 二值奖励只说未成功，反思尝试提炼原因和下一次应避免或尝试的行为，提供可操作上下文。推断仍可能错误，需要真实下一 trial 反馈检验；不能把隐藏标准计划直接写成反思，再把成功归因自主学习。 例如“失败”不足以说明要改哪里，“日期参数需 ISO 格式”更可执行，但必须来自可见报错而不是 gold route。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">方法对比</p>
<h2 id="qa-e6913428acdd0141">二值失败到可执行反思相比直接保存奖励多了什么？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Areflexion">Reflexion</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northeastern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>二值奖励只说未成功，反思尝试提炼原因和下一次应避免或尝试的行为，提供可操作上下文。推断仍可能错误，需要真实下一 trial 反馈检验；不能把隐藏标准计划直接写成反思，再把成功归因自主学习。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如“失败”不足以说明要改哪里，“日期参数需 ISO 格式”更可执行，但必须来自可见报错而不是 gold route。</p>
<p class="ar-learning-sources">依据：背景与主要改动、核心公式；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.11366">原论文</a> · <a href="../../../../agent-research/2303.11366-reflexion/">实现解读</a> · <a href="#qa-e6913428acdd0141">问题链接</a></p>
</details>
</article>
<article class="ar-learning-card ar-learning-qa" data-learning-card data-identity="agent-research:reflexion" data-paper-title="Reflexion" data-learning-pending="false" data-level="implementation" data-domain="agent-research" data-theme="agent-research" data-topic="agent-research/harness-and-self-improvement" data-search="Reflexion Agent Northeastern University 2023-03-20 传统 RL 要大量采样与参数更新。Reflexion 把稀疏标量/二值反馈“放大”为可执行的自然语言经验，写入长期 episodic memory；Actor 在下一 trial 读取反思，Evaluator 继续判定成功与否。 本页实现失败反馈 → 语言反思 → 有界 episodic memory → 下一 trial 改进，全程不更新模型权重。实现跨 trial 的失败、语言经验与复用闭环，但反思模板和 evaluator 是确定性的；没有调用 GPT-4、ALFWorld、HotpotQA 或代码执行器。0.9 来自“每个新族首次失败”的可审计协议，不等同 HumanEval pass@1。PlanBench mini 有 12 个重复任务族。每族首次暴露计划错误，Evaluator 失败后生成一条可复用反思；后续 episode 读取当前上下文并执行完整计划。  自我反思 Agent 运行流程与自进化：改的是哪一层 mini-suite 0.9 与 ToolRoute 的隔离结果为什么要分别解读？ 前者按每个新族首次失败、后续复用的确定性协议构造，反思模板与 evaluator 也固定；后者是另一个无 reference policy 接口的工具环境。两者都非 HumanEval pass@1，记忆有界追加和失败保留可验证，数值不能跨协议排名或替代原论文。 例如十二个任务族各故意失败一次会决定总体比例，这与模型在一百二十个独立编程题上的自然错误分布不同。 2026-10-27">
<p class="ar-learning-card__domain"><a href="./">Agent / 运行流程与自进化：改的是哪一层</a></p>
<p class="ar-learning-level">实现细节</p>
<h2 id="qa-cba650900339d0a3">mini-suite 0.9 与 ToolRoute 的隔离结果为什么要分别解读？</h2>
<p class="ar-learning-paper"><a href="../../../all/?paper=agent-research%3Areflexion">Reflexion</a></p>
<p class="ar-learning-card__meta">问答新增：2026-10-27 · Northeastern University</p>
<details class="ar-learning-answer"><summary>展开答案与例子</summary>
<p><strong>答案：</strong>前者按每个新族首次失败、后续复用的确定性协议构造，反思模板与 evaluator 也固定；后者是另一个无 reference policy 接口的工具环境。两者都非 HumanEval pass@1，记忆有界追加和失败保留可验证，数值不能跨协议排名或替代原论文。</p>
<p class="ar-learning-example"><strong>教学例子：</strong>例如十二个任务族各故意失败一次会决定总体比例，这与模型在一百二十个独立编程题上的自然错误分布不同。</p>
<p class="ar-learning-sources">依据：核心公式、本地复现、复现边界；例子用于解释机制。</p>
<p class="ar-learning-card__links"><a href="https://arxiv.org/abs/2303.11366">原论文</a> · <a href="../../../../agent-research/2303.11366-reflexion/">实现解读</a> · <a href="#qa-cba650900339d0a3">问题链接</a></p>
</details>
</article>
</div>
<button type="button" class="ar-learning-more" data-learning-more hidden>显示更多</button>
</div>


<details class="ar-learning-guide" markdown="1"><summary>主题导读与阅读路线</summary>

## 先想一个问题

失败之后，是改一次提示、积累经验，还是改变整个任务执行流程？

## 记住这一点

先区分三种变化：当前回合重新作答、跨回合保存语言经验，以及修改工具组织、工作流或运行框架。Reflexion 把失败反馈转为下一次尝试可读的经验，不更新模型权重；更完整的研究系统还会提出候选、实现、评估并保留谱系。每一层变化都要有独立验收：流程被改写不等于任务能力已经提升。 CROP把系统提示作为离线可变对象，EvalAlloc则改变候选获得多少评测与如何估计fitness；前者的token目标与后者的cell预算不能混写成同一种自进化收益。

## 一个例子

假设一次研究任务忘记核对数据版本。可先把失误写入下次计划；进一步可把“校验版本与样本切分”加入工作流入口。评估时用未参与修改的任务，记录成功率和总调用成本，再与旧流程比较。只在刚失败的同一个例子上重跑成功，说明修复了这个例子，尚未证明流程能泛化。

## 什么时候要小心

用来提出修改的开发反馈和最终留出评测必须分开，不能让被评估系统读取隐藏答案或评分计划。AgentX 等论文涉及真实研究或工业闭环，本地 mini-suite、固定回调或资料收录不能冒充这些完整能力。完整实验因成本终止的条目仍为未复现，不应因归入“自进化”而重新排入训练队列。

## 先读这几篇

先读 Reflexion，看语言经验如何跨尝试保存；再读 Self-Refine，对比单次反馈修订；最后读 AgentX，理解候选开发、评估与运行流程更新的完整边界，并对照本地仅实现的部分。

1. [Reflexion](../../../agent-research/2303.11366-reflexion/README.md) · [原论文](https://arxiv.org/abs/2303.11366)
2. [Self-Refine](../../../agent-research/2303.17651-self-refine/README.md) · [原论文](https://arxiv.org/abs/2303.17651)
3. [AgentX: Towards Agent-Driven Self-Iteration of Industrial Recommender Systems](../../../agent-research/2606.26859-agentx/README.md) · [原论文](https://arxiv.org/abs/2606.26859)

## 自测一下

把一次失败后的提醒写进提示模板，模型权重没有变化，可以称为模型通过 RL 学会了吗？

??? note "展开参考答案"

    不可以。发生的是提示、记忆或运行流程的更新。它可能改善后续行为，但需要按对应层级报告，并用留出任务验证。只有真正收集训练信号并更新策略参数，才能进一步讨论训练算法与模型学习。

</details>

[跨主题搜索全部问答](../../all.md) · [最近新增](../../recent.md)
