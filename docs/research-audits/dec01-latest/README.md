# 12月1日：低成本机制、Google/Meta新稿与释码补录

[English](../../en/research-audits/dec01-latest/README.md)

本批收录17篇：11个CPU L1机制组件、6篇高成本仅资料。不是17篇今天首发：7篇11月30日、1篇11月29日、1篇11月28日、2篇11月27日、1篇11月26日，另5篇为旧稿修订或官方释码带出的历史补录。另纠正已有FUSE的作者开源链接，不新增一篇或重开完整实验。

## 交付列表

| 论文 | 本地范围 | 重要边界 |
| --- | --- | --- |
| [Pairwise e-process Ranking](../../foundation-models/2611.36603-pairwise-eprocess-ranking/README.md) | 主动proposal、序贯资本、双预算分配与缓存排序 | Google；无LLM预测器或真实排名campaign |
| [SeeSE3](../../foundation-models/2607.14228-seese3/README.md) | SE3 log、邻域、小型Siamese探针与伪逆 | Google7月论文11月30日释码；原论文与源码坐标冲突明确披露 |
| [MultiVerse](../../agent-research/2611.37957-multiverse-scoring/README.md) | 外部Boolean评分完整性及覆盖率 | Google；无Agent、judge或35服务模拟器 |
| [IDS](../../agent-research/2605.23109-ids/README.md) | 高成本资料 | Google合作；代码/证明共进化，不用字符串checker替代证明 |
| [TAP](../../post-training/2611.39004-tap/README.md) | tail-aware优势与实际合成bandit策略更新 | Meta合作；不是LLM安全能力评测 |
| [MobileLLM-R2](../../foundation-models/2611.39870-mobilellm-r2/README.md) | 高成本资料 | Meta；权重/推理代码公开范围与完整训练链分开 |
| [FADE](../../post-training/2607.01490-fade/README.md) | 高成本资料 | Meta7月旧稿11月27日v2；不猜全量版本差异 |
| [PhyGDPO](../../post-training/2512.24551-phygdpo/README.md) | 高成本资料 | Meta合作；2025原稿、11月29日v6，公开视频重实现不等于内部训练链 |
| [AMELI](../../multimodal-models/2305.14725-ameli/README.md) | 高成本资料 | Meta合作；2023原稿、11月29日v3，不造词法匹配替身 |
| [OmniPreRank](../../recommendation-components/2611.40289-omniprerank/README.md) | 完整状态续算、票据失效及整包回退 | Alibaba生产A/B；无EST/LCA训练或GPU服务测速 |
| [CC-RankMixer](../../recommendation-components/2611.40710-cc-rankmixer/README.md) | GELU view-center FFN、有限SGD与折叠 | Migu实际A/B采用p<.20业务阈值，未到p<.05 |
| [MT-STAR](../../recommendation-components/2611.36946-mt-star/README.md) | BGPO旧策略信用、clipped loss与地理项 | Meituan生产A/B；无0.5B训练、语义量化器或范围模型 |
| [Jev-GR](../../system-one/2611.41084-jev-gr/README.md) | catalog分叉loss与合法beam概率 | 高校决策模型应用，无生产A/B，不放宽工业门槛 |
| [TAME](../../agent-research/2611.40416-tame/README.md) | 平均/分类接纳门、锚点及统计界 | 不认证调用方的iid、保密性或真实安全 |
| [HybridCertified](../../post-training/2611.41071-hybrid-certified/README.md) | 精确McNemar、保终点停时、官方事实数组重放 | 固定观测统计复算，不产生新模型结果或独立seed |
| [ADD](../../post-training/2611.40583-add-opd/README.md) | top-K+tail区域质量与条件KL梯度核 | 无视觉教师、裁图、EMA或on-policy生成 |
| [StepJEPA](../../foundation-models/2611.40377-step-jepa/README.md) | 高成本资料 | 共享Transformer的完整latent训练，不用单一MSE充数 |

17项完整campaign均标注**成本过高，不复现（审查DONE）**，不自动排队或重试。CPU算子只保留论文明确命名的机制，不能据此宣称完整模型、Agent能力或Evolve已集成。正式执行源、计时和修复后的最终验证见下方原始回执；首次运行和交叉审发现也保留，不删除负控。

17篇双语文档与原图、68道逐题校对四级双语问答、18项同主题deep更新（含FUSE事实纠错）同步。原图裁切、来源与指纹在逐篇assets；ADD和SeeSE3的PDF读取/渲染限制分别披露，不用空白截图或第三方重绘替代。

## 来源覆盖不等于全部方法审完

请求窗口11月30日至12月1日，重叠更新边界11月26日。官方API捕获3541身份，相对上轮新增捕获2983：11月26/27/28/29/30日首发分别272/622/343/426/382，另938个更早原稿；45个共有身份原始事实变化。当前窗口观察382个11月30日首发、未观察12月1日首发，不宣称全网没有。**捕获数不是已审篇数或实现积压。**

公告1875身份，较前批新捕获1836；公告事件、原始发表、修订、源码新发布和捕获日分开。SeeSE3不在本次更新池，由官方仓库新发布单独核对原始日期，不伪造它属于3541池。

13次直接公共传输成功中12份内容可读，Meta目录返回不可用页。Google另10份重叠捕获不重复相加为新来源。原API遗漏1061个旧身份中1060在较窄更新floor外，`2611.35740`仍为live且在当前公告中，单列来源连续性例外，不称撤稿/删除或全文排除。来自11月27日完整索引基线的保留/变更/新增可精确重建本池，摘要/作者七字段比较另绑私有原始capture SHA。

**审查水位仍11月15日**。本轮闭合的是17篇有限选题和一项事实纠错，不冒称已逐篇核验2983个新增捕获或来源穷尽。

## 回执

[固定范围](task-scope.json) · [来源覆盖](source-coverage.json) · [公共捕获](priority-source-captures.json) · [历史释码身份](selected-source-identities.json) · [冻结源码](frozen-sources.json) · [CPU原始结果](raw-cpu.json) · [固定事实重放](hybrid-public-outcomes.json) · [验证](verification.json) · [清理](cleanup.json)
