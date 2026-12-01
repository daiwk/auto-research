# IDS：代码与证明共同演化，不以type-check替代完整证明

[English](README-en.md)

> Review-only，`deferred_high_cost`。**成本过高，不复现（审查 DONE）**；无本地Agent、证明器、假审计或实验指标。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Inductive Deductive Synthesis: Co-Evolving Code-and-Proof Generation](https://arxiv.org/abs/2605.23109v2)；[固定v2全文](https://arxiv.org/html/2605.23109v2) |
| 公司/作者机构 | 一作Shubham Agarwal：UC Berkeley；合作Google（Rui Meng、Tomas Pfister、Chun-Liang Li）与UC Santa Cruz，按固定v2署名核验 |
| 原始首次公开日期 | 2026-05-22 00:05:36 UTC，arXiv v1；本次审查v2更新2026-11-29 06:43:40 UTC，12月1日新捕获，不是新首发 |
| 原作者开源代码 | 原文链接 [skydiscover-ai/skydiscover](https://github.com/skydiscover-ai/skydiscover)；本库未克隆或执行其证明/分布式实验 |
| 本地 Adapter / 方法键 | 文献key `ids`；无Adapter、无local_operator、无Evolve集成 |
| 本地复现代码目录 | 无本地复现；仅本目录论文与成本审查，不把上游链接算成本地代码 |

## 原始论文总结

### 背景与主要改动

固定v2§3–4把实现与证明一起增量构造。Deductive Synthesis Agent在Rocq反馈下递归分解代码/证明；Inductive Synthesis Agent在局部卡住时提出helper lemma，在战略死路时重载新设计。已完成实现可提前benchmark，把性能反馈送回策略；最终还需确定性审计，拒绝空洞、弱规格、遗留假设。不是先生成整套程序再把证明当附属文档。

~~~mermaid
flowchart LR
 S[固定接口与性质规格] --> D[Deductive synthesis]
 D --> P[局部代码和证明]
 P --> R[Rocq检查partial state]
 R -->|继续| D
 R -->|停滞| I[Inductive proposer或reloader]
 I --> D
 P --> B[实现完成后性能benchmark]
 B --> I
 P --> A[闭合证明的非空洞审计]
 A --> O[预算内最佳已验证实现]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![IDS固定v2 Figure 1：inductive与deductive共同演化](assets/paper-figure-01.png)](https://arxiv.org/pdf/2605.23109v2#page=2)

> 固定v2第2页原Figure 1裁切；图中checker是实际形式工具，不是本库mock。[来源与SHA256](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2605.23109v2)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心机制与验收

partial state可包含Admitted，因此“Rocq接受当前文件”不等于原性质已经证明。最终验收须无未证洞、无新增非法假设、接口和规格保持、证明非空洞。v2报告去掉audit时21runs只有7个真实证明，9个遗留admit/axiom、5个空洞；有audit为20个真实闭合、1个未闭合。不能用字符串搜索admit或文件hash冒充上述形式语义审查。

战略重载与局部修复分工也重要：不停修补一个不可能证明的实现并不会因为调用次数增加而成为更好的搜索。性能benchmark测的是已抽取OCaml在固定分布式runtime下的吞吐，不是形式证明正确性的替代。

### 论文离线与线上效果

v2报告7个KV一致性规格完成7/7，平均每spec约6.9小时 / USD 106；跨benchmark结果依赖各自语言和工具链。分布式吞吐最高约3倍是与具体已验证系统的比较，不是通用代码Agent提升，更不是生产随机流量A/B。本轮没有独立重复这些结果。

## 本地审查与边界

### 来源与版本范围

实读固定v2署名、§3–5、Appendix F audit和成本。v1首发与v2修订日期从arXiv历史分开记录；本轮未对v1/v2全文作逐行diff，不宣称所有变化已穷尽。没有初始化LLM环境、Rocq/OCaml、Google Cloud cluster或昂贵试运行；无本地结果文件、无GPU回执、无可执行Evolve算子。

### 同主题比较与边界

[AlphaProof Code](../alphaproof-code/README.md)固定获批规格及其传递依赖，再检查机器码性质；IDS从接口规格共同合成实现与证明，允许中途有明确partial holes，最终需审计闭合与非空洞。两者都不能把“内核对某个弱命题说yes”当作用户真正要求已经满足。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。v2§5报告每spec平均6.9小时 / USD 106，七spec三runs据此约144.9小时 / USD 2,226（配置推算，非本地测量），另有5-VM Google Cloud分布式benchmark与多语言证明基准。单A100/A30或Mac不消除LLM API、工具链及集群开销。只保留论文知识，不下载大资源、不探跑、不自动重试；review DONE不等于实现或实验已完成。
