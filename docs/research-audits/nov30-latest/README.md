# 11月30日：9个低成本组件与Google/Meta历史补录

[English](../../en/research-audits/nov30-latest/README.md)

本轮交付15项：**9个CPU L1机制组件、6项仅研究资料**。10项是11月26日首发的延迟捕获，另5项是旧稿修订或正式身份补录；不是15篇今天新发，也不是完整模型/Agent能力复现。

## 实际交付

| 项目 | 原始arXiv日期 | 本轮范围 |
| --- | --- | --- |
| [DuoFormer](../../recommendation-components/2611.35395-duoformer/README.md) | 2026-11-26 | 角色掩码、低秩增量与CDGR；原文生产A/B已核 |
| [REM](../../recommendation-components/2611.35508-rem/README.md) | 2026-11-26 | AVF/IPF与外部等级的词典序排序；不虚构原文未指定的量化阈值；生产A/B已核 |
| [Universal Scaling](../../foundation-models/2611.35517-universal-scaling/README.md) | 2026-11-26 | 训练轨迹拟合、预算预测与validation选型；跨尺度关系不是凸性自动保证 |
| [Memryoshka](../../foundation-models/2611.35456-memryoshka/README.md) | 2026-11-26 | 渐进位码、条件均值解码与不可复活的预算截断 |
| [Fisher Allocation](../../foundation-models/2611.35589-fisher-allocation/README.md) | 2026-11-26 | 样本级Fisher、两种预算口径与前缀堆分配；不冒称不等成本全局整数最优 |
| [SEARS](../../multimodal-models/2611.36074-sears/README.md) | 2026-11-26 | 外部特征原型、有效LoRA尺度与ARS合成；非完整持续VLM训练 |
| [Abstention OPSD](../../post-training/2611.36016-abstention-opsd/README.md) | 2026-11-26 | 全词表反向KL、completion等权归一化与固定初始rollout选择 |
| [SERF](../../foundation-models/2611.36026-serf/README.md) | 2026-11-26 | 图像Flow奖励后训练的时间采样、独立重噪与端点梯度；不是LLM算法 |
| [Memory Descendant](../../agent-research/2611.35443-memory-descendant/README.md) | 2026-11-26 | 显式Boolean DAG证书与派生状态修复；非LLM因果归因能力 |
| [Four-token Waldo](../../foundation-models/2611.35551-four-token-waldo/README.md) | 2026-11-26 | Google合作论文；8 A100、FSDP、多模型视觉搜索，仅资料 |
| [Conformal Unlearning](../../foundation-models/2602.03787-conformal-unlearning/README.md) | 2026-02-03 | Google旧稿11月26日v2修订；新界与遗留阈值公式不一致，双语披露，不造验证器 |
| [SWE-sweep](../../agent-research/2611.35250-swe-sweep/README.md) | 2026-11-25 | Meta正式身份补录；旧账已有10月报告线索，arXiv日期不等于最早全球公开日期 |
| [SCALE4D](../../foundation-models/2611.35119-scale4d/README.md) | 2026-11-25 | 既有Meta高成本报告的正式arXiv身份补录，不重开训练 |
| [Weakness-targeted RWR](../../multimodal-models/2601.04339-weakness-targeted-rwr/README.md) | 2026-01-07 | Meta图文联合生成旧稿v4；修订日与PDF署日均不替代首发 |
| [TESR](../../recommendation-components/2511.21095-tesr/README.md) | 2025-11-26 | Meta生产短视频召回v3；核对真实A/B及组合上线混杂，私有资产缺失不复现 |

14项完整实验明确**成本过高，不复现（审查 DONE）**。TESR没有公开训练资产或算力/时长，单列为**私有资产缺失，不复现（审查 DONE，成本未知）**，不伪造高成本估算。全部不自动重试、不排入完整训练队列。

## 本地结果及边界

9个组件均以42/43/44三种子真实执行，整批CPU实测0.187439334秒；没有CUDA宣传路径、GPU运行或新GPU回执。没有下载模型/训练数据，没有模型或API调用。冻结执行源为`3f4482ef714cfd713362e4269367603c731c70b3`，13个执行源文件有便携Git证明。正式指标从同一份原始结果派生，不把三seed数学机制诊断升级成能力比较或Evolve集成。

15篇中英文页与原图、60道逐题校对的四级双语问答及15项同主题深读同步。源论文的结果与本地诊断分别呈现；缺失教师、VLM、策略或真实环境时，不以fixture替代后声称复现成功。

## 来源覆盖与限制

官方API本轮捕获1619个身份，相对11月29日923个增加696：313个原始首发在11月26日，383个更早首发/修订/延迟到达；另有17个共有身份的原始事实字段变化。**696不是今天新论文数，也不是待实现积压。** 最新首发/更新为11月26日；本轮没有观察到请求窗口11月29–30日首发，不声称全网没有。

公告仍是11月26日1157个身份，与上轮逐条内容一致。API可以先于公告出现，不能因公告未变化便跳过API。15项均未核实进入本份公告，不编造公告日。

Google/Meta的6个公开仓库查询及Google单体提交、6个官方页共13次直接传输成功；实际正文是否可读另标。窄查询观察到0个新建、7个推送、0个Google单体提交；Meta另一次较宽32条观察/8份README核对不与窄查询数量混用。框架维护、旧模型仓库更新与Coming Soon项目不是新论文；缺正文或正式身份的来源观察保留例外，不伪称全文DONE。

元数据索引SHA绑定11月27日2091身份基线：只保留当前重叠范围的938条四字段记录，加681个新到基线身份；相对11月29日的696个新增中有15个早已在旧基线。1153个旧基线身份未在当前较窄窗口捕获，**不是论文撤回或删除**。摘要/作者等七字段比较另绑私有原始池，不复制全部旧池。

**审查水位仍为11月15日。** 本轮只完成这15项有限选题，不宣称全部696个捕获、313个11月26日首发或所有来源的方法审查闭环。

[固定交付范围](task-scope.json) · [来源覆盖](source-coverage.json) · [来源选择与限制](priority-primary-selection.json) · [CPU原始结果](raw-cpu.json) · [冻结源码](frozen-sources.json) · [验证](verification.json) · [清理记录](cleanup.json)
