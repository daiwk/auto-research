# AMELI：先检索，再用属性证据区分相似商品

[English](README-en.md)

> `review_only`。这是 2023 年首发论文的当前 v3 审查，不是 2026 年 11 月新论文。完整实验成本过高，不复现（审查 DONE）；无本地 scorer、指标或 Evolve 算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [AMELI: Enhancing Multimodal Entity Linking with Fine-Grained Attributes](https://arxiv.org/abs/2305.14725v3)；[固定 v3 全文](https://arxiv.org/html/2305.14725v3) |
| 公司 / 作者机构 | 第一作者 Barry Menglong Yao：Virginia Tech；Yu Chen、Qifan Wang、Licheng Yu：Meta AI；首页符号逐人核对，不沿用 HTML 错位的邮箱映射 |
| 原始首次公开日期 | 2023-05-24 05:01:48 UTC；v3 更新 2026-11-29 10:11:59 UTC。正式会议为 EACL 2024；本轮不声称完成 v2→v3 全差分 |
| 原作者开源代码 | [作者代码](https://github.com/VT-NLP/Ameli)现重定向 [PLUM-Lab/Ameli](https://github.com/PLUM-Lab/Ameli)，包含 retrieval、attribute、disambiguation；README 声明代码 Apache-2.0、数据 CC-BY-4.0；未下载或运行 |
| 本地 Adapter / 稳定键 | `adapter: null`；`ameli`；无 operator |
| 本地复现代码目录 | 未建立；仅本目录文献审查 |

## 原始论文总结

### 背景与主要改动

同名商品可能仅颜色、显存或容量不同。本文以评论文本/图片指向实体，知识库实体同时有描述、图片和结构化属性。第一阶段用 SBERT/CLIP 检索；第二阶段把属性与评论配对送 DeBERTa NLI、再融合适配后的视觉分数和检索分数。属性抽取用 OCR、字符串匹配、ChatGPT 与 GPT-2，但这些工具不是 NLI/视觉核心的替代品。

```mermaid
flowchart LR
 R[评论文本与图片] --> C[SBERT和CLIP候选检索]
 K[商品知识库与属性] --> C
 C --> A[系统属性抽取与候选筛选]
 A --> N[DeBERTa属性NLI]
 A --> V[视觉表示残差适配]
 N --> F[验证集权重融合]
 V --> F
 C --> F
```

<!-- paper-figure:start -->
### 原论文关键图

[![AMELI Figure 3](assets/paper-figure-01.png)](https://arxiv.org/pdf/2305.14725v3#page=6)

固定 v3 第 6 页 Figure 3，原图及完整图注已目视核对；版权归作者，[指纹](assets/provenance.json)。图中 gold 指训练监督目标，不授权评测 actor 读取测试真值。
图片来自[原论文](https://arxiv.org/abs/2305.14725v3)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

§4 Eqs.4–5：多图视觉检索取所有评论/实体图片对的最大 cosine，再以开发集选择的 $\lambda$ 融合文本检索。§4.3 Eqs.6–10：对属性/描述与评论作 DeBERTa 配对编码，拼接后 MLP 得到文本消歧分数。Eq.15 最终 $s=\lambda_1s^t+\lambda_2s^v+(1-\lambda_1-\lambda_2)s^R$，融合权重只能在 Dev 选，不能在 Test 调。

System Attribute 是实际抽取结果；训练/开发的 Gold Attribute 用 gold entity 清理，测试 Gold Attribute 另由人工标注。后者用于 oracle 分析，不能混入可执行评测路径。

### 论文离线与线上效果

Table 3 多模态检索 Recall@10 为 85.84%，Recall@100 为 95.11%。Table 4 全流程 F1 为 51.51%，限定 gold 已在 top-10 的子集消歧 F1 为 60.22%；用 Gold Attribute 的 62.82%/73.57% 是 oracle，不是实际系统成绩。人类全流程 74.0% 来自小样本双人标注，不是整个测试集模型同预算对照。未报告生产线上 A/B，电商应用动机不等于部署实验。

## 本地复现

### 数据协议与代码映射

只读论文和作者 README；没有下载图片、运行 ChatGPT、训练 DeBERTa/CLIP 或加载作者 checkpoints。未用词项相似度/人工属性规则冒充多模态消歧。没有本地测量。

### 同主题比较与边界

已实读 [CLIP](../../reproductions/2103.00020-clip/README.md)。CLIP 学习可迁移图文表示；AMELI 在候选召回后增加属性证据与任务适配，不能期待全局相似度天然区分“16GB”和“32GB”。即使消歧器完美，也无法找回没进入候选集的实体。

### 完整实验与成本决定

Appendix J：一个检索训练为 1 A40×10 小时；一个消歧训练为 4 A40×7 小时，另有学习率 6 值×batch size 5 值搜索、属性抽取与多个基线。数据 16735 mentions/30472 评论图、34690 entities/177873 商品图/798216 属性。完整训练/选择 campaign 超出本轮单 A100/A30 或 Mac 有界预算，`not_reproduced_high_cost`，审查 DONE；这不是声称某个小推理子集必定无法运行，也不是本地时间测量。不自动重试。

### 来源核对

固定 v3 PDF SHA256：`b3e88862fce2d74d534182c3803e9311d1475c206258df2a4c700b9ea6dde145`。阅读 §3–5、Appendix J/K 和原始/修订 submission history；邮箱错位以 PDF 首页为准。
