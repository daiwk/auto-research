# Accurate Scientific Dataset Curation with Gemini：来源可追溯不等于提取已经正确

[English](README-en.md)

> 仅论文与成本审查，`deferred_high_cost`。成本过高，不复现（审查 DONE）；没有本地提取Agent、评分器或可执行算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [官方技术报告](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf)；[官方发布](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) |
| 公司/作者机构 | 一作Lindsay Willmore，Google DeepMind；合作Google、Sabaragamuwa University of Sri Lanka、University of Nottingham，按固定PDF首页署名 |
| 首次公开日期与原文署日 | 报告署日与本轮可核官方发布均为2026-12-01（日精度）；精确首次公开UTC未核，无arXiv标识，不捏造ID或时刻 |
| 原作者开源代码 | [Science skills通用仓库](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce)可读，最新所见commit为Nov10；固定commit下本轮检查的`skills/dataset-curator/SKILL.md`返回404，未核到本报告专属实现，不能把通用仓库当已核完整释码 |
| 本地 Adapter / 稳定键 | 无Adapter、无算子；文献key `scientific-dataset-curation` |
| 本地复现代码目录 | 未创建；本目录仅保存研究资料、原图及成本结案 |

## 原始论文总结

### 背景与主要改动

科学数据分散于正文、跨页表格与补充工作簿。dataset-curator先与研究者确认范围和JSON schema，再检索全文/补充材料，分波并行提取，并把规范值与原文、页码或表格单元坐标配对。它依赖真实LLM读取与判断，不是一个确定性CSV解析器。

~~~mermaid
flowchart LR
 Q[研究范围与人工确认schema] --> R[全文和补充材料检索]
 R --> A[真实LLM分波提取]
 A --> D[规范值与逐字段原文]
 D --> P[确定性来源定位]
 P --> V[交互核验与导出]
~~~

### 核心机制与评分边界

原文§2.1把规范值、verbatim quote与页/行/bounding-box关联；小型交互任务（不超过10文档且不超过100页）默认完整定位，较大批次默认轻量页级provenance，完整验证需显式启用。定位成功证明文字出现过，不证明它对应所需实验条件或生物学含义。

§2.2与Appendix A/Table3规定12种schema及被评分字段，通常采用记录间1-to-1匹配的F1；Plant NLR等另有normalized set F1，DeNovo false/0行排除。通用数值容差、归一化与匹配细则没有在本轮读到的报告中完全展开，因此不自创fuzzy匹配器冒充作者评分器。

### 论文离线与线上效果

12个人工整理benchmark共1,036篇开放论文、56,714条GT记录。批量模式Carbon与Fable最高均值F1约0.65–0.68，Neon约0.61–0.63；这些是作者模型/平台结果，没有生产随机流量A/B。无skill的Neon及Astra各因一次安全拒绝只在11个benchmark上平均，而带skill及其他条形采用12个，不能把不同分母差值直接当纯skill因果收益。

<!-- paper-figure:start -->
### 原论文关键图

[![Dataset Curator原文Figure 1](assets/paper-figure-01.png)](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=2)

图片来自[原论文](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=2)，版权归原作者所有。原图与完整图注已目视核对，非重绘；[来源、裁切与SHA](assets/provenance.json)。不是本地提取系统。
<!-- paper-figure:end -->

## 本地复现

### 审查边界

仅核报告首页、§2–3、Appendix A及B的协议和成本。没有运行Antigravity、调用付费API、下载benchmark/模型、执行科学提取或写本地评分指标。schema校验、quote出现检查或示例表forward-fill不能代替主链LLM与原评分标准；本次不创建便宜替身算子。

### 同主题比较与边界

实读同属evaluation-and-reliability的[MultiVerse](../2611.37957-multiverse-scoring/README.md)：其success是所有适用verifier完整通过的请求级合取；本报告是领域字段/记录匹配F1。两者都需保留缺失与评分分母，但完整case成功率不能换成记录F1，跳过拒绝的11项均值也不等于12项全集表现。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。§3.2报告API成本约Neon每篇USD 0.22–0.38、Carbon USD 1.05–1.19。仅用带skill批量口径的USD 0.38/1.05乘1,036篇，单arm约USD 393.68/1,087.80，是配置推算而非本地测量；尚未计其他模型、单篇/批量、skill对照、harness、容器、评分与人工核验。费用不因有一张A100/A30或Mac而消失。不重试完整campaign，不接Evolve。
