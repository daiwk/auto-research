# SWE-sweep：不给issue线索的自主找错与多缺陷修复

[English](README-en.md)

> **仅论文/成本审查，未复现。** `deferred_high_cost`；成本过高，不复现（审查 DONE）。没有本地Agent、scorer、fixture、模型运行或能力指标；`local_operator: null`。本轮将既有来源例外关联到正式arXiv身份，不是11月30日新方法，也不重开旧成本终态。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [SWE-sweep: Can Agents Autonomously Find and Fix Bugs?](https://arxiv.org/abs/2611.35250v1)；[固定v1全文](https://arxiv.org/html/2611.35250v1) |
| 公司 / 作者机构 | 第一作者 Kilian Lieret，Meta FAIR；团队另含Meta TBD、Harvard University、University of Washington、Stanford University，按固定v1 byline |
| 首次公开日期 | **可核实的arXiv v1登记：2026-11-25 21:43:50 UTC**。既有[10月22日审查](../../research-audits/oct22-priority-backfill/README.md)已见官网旧报告署日2026-10-01，但当时精确首次公开UTC未核；不称11月25日是全网最早公开日。本轮PDF首屏署日Nov30、同v1 HTML署日Nov25，均不替代submission history，且不猜差异原因 |
| 原作者开源代码 | [公开作者仓库](https://github.com/facebookresearch/swe-sweep)有Harbor包装和任务评估材料；固定main `7310266380f6a109297c14ad0a33760e4a9dee59`的[LICENSE](https://github.com/facebookresearch/swe-sweep/blob/7310266380f6a109297c14ad0a33760e4a9dee59/LICENSE)仍只写供匿名投稿审查、公开发布再附许可，不能当作普通开源复用授权；第三方patch保留原仓库许可。本轮不复用代码 |
| 本地 Adapter / 稳定键 | `adapter: null`；key `swe-sweep`；`local_operator: null`，`local_command: null` |
| 本地复现代码目录 | 未创建（review-only）；只有本论文资料目录，没有可执行复现代码 |

## 原始论文总结

### 背景与主要改动

常见代码评测直接给issue；SWE-sweep只给仓库，要求Agent自己发现值得修的缺陷并修复多个共存bug。构建侧从真实issue–PR对提取修复及测试，用SZZ估计bug存续区间，再选择可同时复现最多bug的base commit。LM rebase、测试重现、单工作单元、仅凭仓库可发现性与相互兼容等过滤后，100仓库保留4068个bug，覆盖22语言。

“可发现”不等于给Agent泄露答案。默认actor看不到issue、gold fix、隐藏测试或定位线索；这些属于构建/独立评分侧。披露issue/文件/行号是**不同信息合同的消融**，不能冒充默认自主发现能力。基于历史修复只计已知bug，会漏记真正新发现，分数不代表仓库全部真实缺陷的召回率。

```mermaid
flowchart LR
 P[历史issue与PR仅构建侧] --> C[共同存续base commit与质量过滤]
 C --> A[Actor只见代码仓库]
 A --> F[自主发现与提交patch]
 F --> V[独立verifier恢复原测试]
 V --> H[逐bug隐藏测试加回归门槛]
 H --> M[全bug微平均]
```

<!-- paper-figure:start -->
### 原论文关键图

[![SWE-sweep Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35250v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.35250v1#page=2)第2页Figure 1，版权归原作者所有。完整原图与图注已目视核对；[来源指纹及裁切坐标](assets/provenance.json)。论文标CC-BY-4.0不等于作者代码仓库已有同等许可。
<!-- paper-figure:end -->

### 核心评估合同

令$B_r$为仓库$r$已知bug集合，$H_{rb}$表示bug全部隐藏测试通过，$P_r$表示原测试无新增失败：

$$
resolved(r,b)=\mathbf1[H_{rb}]\mathbf1[P_r],\qquad score=\frac{\sum_r\sum_{b\in B_r}resolved(r,b)}{\sum_r|B_r|}.
$$

这是按bug**微平均**，不是每仓库得分等权。一个引入原suite回归的patch会使该仓库任务分数归零。作者README说明先恢复可见测试、再逐个应用隐藏test patch，在单独verifier环境评分；修改测试文件不能代替修程序。隐藏测试覆盖有限，不是形式证明。

### 论文离线与线上效果

固定v1 Table 4最高Sol 5.6 xhigh解决4.7%已知bug，平均每仓库233turn、105k输出token、作者报告$72.30；全100仓库约$7k。7模型有10配置，不把配置数称模型数。§4.1在20仓库/684bug的issue信息消融中可达到75.3%，该分母和信息集都不同于全量默认4.7%，不能直接当同任务涨分。没有生产线上A/B。

## 审查与复现边界

### 同主题比较与边界

已实读同属evaluation-and-reliability的[GAIA](../2311.12983-gaia/README.md)。GAIA给明确问题并核最终短答案；SWE-sweep连“该修什么”也交给Actor，且用隐藏测试和原suite回归共同验收。答案精确匹配、通过若干测试和自主发现召回不是同一成功事件；既有gaia-mini不能当本篇能力基线。

### 完整实验与成本决定

§3每仓库Docker环境16vCPU/64GiB，每次上限1000step与12小时；这是上限，不是每次实耗。100仓库、4068bug、7模型10配置，另有信息消融/搜索扩展与大量构建和隐藏测试。Table 4约7千美元为作者当时测量，不是本轮调用或当前API报价；低价模型也不能消除完整环境/长轨迹/多配置开销。

单A100/A30或Mac的有界范围不承接完整API与容器campaign。**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`；没有下载模型/benchmark仓库、没有Docker任务、付费API、探跑或自动重试，不创建廉价fixture充当自主找错。无metrics文件、GPU receipt或Evolve晋级。

### 来源与日期核对

v1 PDF SHA256：`e47d11a8263eaf29d38168ffed35ba8926c31b002bcf2415b08082aca31a190b`；HTML SHA256：`365e8acd6cc32982737d12fc448e7b384317c8e3714e57cd59bc5c967458884b`。本轮读固定v1 §2–4.1、Table 4及作者README/许可，视检PDF首页byline/日期与Figure 1；不声称64页全文逐段审完。保留旧报告日期例外及原高成本结案，只新增身份关联与双语目录，不推进全库水位。
