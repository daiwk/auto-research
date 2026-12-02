# Checking Scientific Citations with Antigravity：可定位原文不等于语义已被支持

[English](README-en.md)

> 仅CPU L0 interface：已验证引用的全文筛选与1-based原文证据接口。不是引用真假判定、NLI、Agent能力或Evolve算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [官方技术报告](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)；[Dec1官方发布](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) |
| 公司/作者机构 | 一作Johannes Welbl，与Taylan Cemgil共同贡献；五位作者均为Google DeepMind，按固定PDF首页署名 |
| 首次公开日期与原文署日 | 报告署日2026-11-30；本轮可核官方发布为2026-12-01，均日精度。更早公开时间与精确UTC未核；无arXiv ID，不把报告署日说成已核首次在线时刻 |
| 原作者开源代码 | [Science skills通用仓库](https://github.com/google-deepmind/science-skills/tree/370f8f33e5bb27dffe8289ea9bdec436686613ce)可读，但本轮固定`skills/citation-checker/SKILL.md`为404；未核本报告专属可运行释码，不把平台上线等同完整源码发布 |
| 本地 Adapter / 稳定键 | 无完整Adapter；L0 key `citation-antigravity` |
| 本地复现代码目录 | [agent_research/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/agent_research)，模块`citation_antigravity.py` |

## 原始论文总结

### 背景与主要改动

书目信息存在、引用归因范围与被引原文蕴含是三件事。系统分解为引用/claim提取、CrossRef/OpenAlex及web匹配、全文获取、带句子坐标的NLI、确定性provenance校验与交互展示。文本匹配遇到良性书目变化还用LLM重审；本地没有用fuzzy或正则替代这些语义步骤。

~~~mermaid
flowchart LR
 E[引用与claim提取] --> M[真实检索与metadata核验]
 M --> G[已验证paper加可核claim gate]
 G --> R[全文与层级句索引]
 R --> N[真实NLI]
 N --> Q[坐标解析原文quote]
 Q --> V[校验与人工查看]
~~~

### 明确可分离的接口

原文pp5–6规定：只有`CORRECT`或`MINOR_INCONSISTENCY`的paper，且至少一条claim同时是unambiguously attributed与directly verifiable，才进入全文获取。零可核claim跳过检索/NLI；两条不同claim各满足一个flag不能合并为资格。本地`eligible_for_fulltext`仅消费外部已核status，不生成它。

全文按section→paragraph→sentence以1-based坐标索引，排除被引论文自己的bibliography。NLI返回三元句坐标或二元段坐标；原文quote由索引确定性解析，不接受模型自由编写的quote。本地`build_evidence_index/resolve/validate_quote`消费已经分段的源文本，保留段落原始空白并核sentence是按序verbatim span；不自称实现PDF分段或逻辑蕴含。

### 论文离线与线上效果

书目检查在17篇、969引用上运行5次，Argon报告precision90.2%±0.7%、recall70.1%±1.8%、F1 78.9%±1.0%。ACI另标200引用、402归因点（265无歧义/137有歧义）；ACV在200例上，Carbon precision95.1%、recall76.2%、F1 84.6%。不同任务/样本/指标不合并；没有生产A/B或本地语义准确率。

<!-- paper-figure:start -->
### 原论文关键图

[![Citation Checker原文Figure 2](assets/paper-figure-01.png)](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=5)

图片来自[原论文](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=5)，版权归原作者所有。完整原图和图注已目视核对；[裁切及SHA](assets/provenance.json)。本地只覆盖其中gate与原文解析接口。
<!-- paper-figure:end -->

## 本地复现

### 数据协议与代码映射

`ClaimFlags`拒绝隐式真值；`Paragraph/Section`保存显式来源；bibliography在编号前排除。引用核验、claim归因与支持性verdict都是外部输入，不提供假NLI或本地受测actor。source quote必须精确等于坐标所指的完整句/段，不能以包含关系或拼接近似通过。

### 结果与负控

47项联合组件单测覆盖gate、错误坐标、原始空白、伪quote与统计核。统一冻结commit `10f3c04cd829b4a66bb3ad41b814a99a21822757`后，42/43/44三个CPU接口检查均通过；B的seed不代表独立模型训练。详见[结构化L0指标](metrics/component-cpu-seeds42-44.json)。没有组件独立计时或能力提升结论，CUDA/MPS直接拒绝。

### 同主题比较与边界

实读[AlphaProof Code](../alphaproof-code/README.md)：其Lean内核、获批规格与传递依赖检查提供形式证明合同；这里的quote定位只保证给定坐标文字没有被改写，不证明claim由它推出。schema通过、文字存在与安全性质获证不能互换。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。完整链路含17篇×5次书目审计、969引用的级联检索与LLM复核，以及200例ACI/200例ACV人工标注和闭源Gemini模型。原文未披露完整美元或运行时，不补造。单A100/A30或Mac不提供这些模型、语义judge和harness；本轮不调API、不下载语料/模型、不自动重试，不进入Evolve。
