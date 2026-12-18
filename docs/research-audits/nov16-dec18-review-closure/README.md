# 2026-11-16—12-18 选题审查闭环

本轮将统一[审查水位](../../paper-discovery-watermark.json)由 **2026-11-15 推进至 2026-12-18**，按上海时区记录日期。下一次从 **12 月 17 日**重叠召回。

采用已授权的标题摘要选题筛查与受保护候选原文核对口径。每个登记身份有明确的本窗口处置。低成本接收范围已完成实际组件执行，完整方法和全来源穷尽仍有严格范围限制。

## 逐项对账

| 分区 | 数量 | 证据 |
| --- | ---: | --- |
| arXiv 原始去重召回并集 | 11,824 | 四轨两通道三次捕获及官方补发现 |
| 窗口外日期分流 | 2,714 | 首发、修订日期与官方事件分开 |
| 窗口内 arXiv 登记 | 9,110 | 精确身份与观测版本 |
| 独立官方原文 | 1 | Meta Universal Brain Model，固定作者 PDF，原始首发日未确认 |
| 本窗口全部登记 | **9,111** | 下列八类精确分区 |
| P2 选题级结案 | 7,820 | 标题摘要、版本和哈希 |
| 继承已有同版本终态 | 176 | 保留真实既有证据 |
| 受保护原文选题结案 | 891 | 已取得固定原文，按必要来源信号与范围筛查，未接收新方法 |
| 高成本完整实验仅审查 | 94 | 成本过高，不复现（审查 DONE） |
| 私有或原始资源不可得 | 37 | 完整实验不复现，审查 DONE |
| 生产门槛或研究范围不成立 | 58 | 原文证据与具体原因 |
| 低成本接收并实现 | **27** | CPU L1 三种子执行 |
| 固定原文实际不可用例外 | 8 | 真实固定版本 retrieval attempts |

受保护 arXiv 身份共 1,114，其中 1,106 取得并解析原文（含正文、表与署名位置的索引）。276 条有逐篇定向研究、生产、成本或范围说明，27 条有选定机制及执行证据，余项基于固定原文的署名、正文实验与部署/成本信号筛选。选题筛查保留未验证的算法、完整方法与能力边界；没有把弱召回信号移入未经许可的 P2。八个固定版本经过实际多路径抓取仍不可用，以新证据重开。

[完整登记](paper-register.json) · [输入元数据](input-index.json) · [窗口外日期索引](outside-window.json) · [P2 证据](p2-selection-screen.json) · [逐项原文决定](protected-primary-reviews.json) · [定向复核说明](manual-source-decisions.json) · [固定原文回执](protected-source-receipts.json) · [独立官方论文](official-primary-review.json)

## 召回和官方覆盖

- [11 月 25 日](https://github.com/daiwk/auto-research/actions/runs/45589174432)、[12 月 5 日](https://github.com/daiwk/auto-research/actions/runs/47460583484)、[12 月 18 日](https://github.com/daiwk/auto-research/actions/runs/50200302487) 三次真实定时 Actions 捕获覆盖全部四条研究轨道、两种召回通道，共 24 份。全部原查询已取尽，零触顶、失败或缓存回退。合并窗口包括上一水位的 11 月 14 日重叠。召回去重 11,670 个 arXiv 身份，另由近期原始元数据、优先机构及官方仓库固定身份补录 154 个。实际最后日期按所取得的 12 月 18 日公告/元数据与官方来源观察范围；当日尚未发生的公告、新修订和 Atom 回显的旧文更新时间限制需继续按重叠策略处理。
- Google Research 官方实际 48 页，709 个不同论文详情 URL；相对 663 个旧链接有 62 个新观察链接、16 个未观察旧链接。最后三页的 34 个新增链接均取得详情；通过原文身份核对补入六个 arXiv 身份、重新保护两条原 P2。搜索相关的旧论文仍根据原始日期和目录终态区分。见 [Google 来源](google-source-review.json)。
- Google DeepMind 官方选编目录实际 10 页，271 个不同详情 URL，较旧 266 个有 7 个新观察链接、2 个未观察旧链接。通过 DeepMind 的作者仓库另确认 4RROW 当期固定身份。见 [DeepMind 来源](google-deepmind-source-review.json)。
- Meta 官方替代结果页实际扩展至 8 页，192 个不同链接，扩展后 48 个新增 URL 的详情均读取且原始日期在本窗口前；两个主要落地入口及年份过滤不能提供完整目录，未证明后续分页穷尽。Meta 作者仓库另确认 Grog3D 当期固定身份。三个官方 GitHub 组织的八份实际创建/push 分页覆盖 312 个不同仓库，119 份相关 README 已读取。仓库新建、更新、原著首发与公开代码状态分别记录。
- [22 项非阻塞来源例外](exception-archive.json)包含八条不可用固定 arXiv 版本及十四条官方文档、日期身份或分页问题。BioLLM、OmniStream、LiveAV-Bench、WOCR 等仍有来源限制，只在新证据出现时重开。目录中没有观察到旧 URL 的事实不推断撤稿。

## 低成本实现

27 个独立 CPU L1 机制全部纳入正式目录，包含七项历史上已接受而尚未实现、在本窗口再次观察到修订的项目。最早任务运算子、KV²、DRIC、Selective RL、Shibboleth 被动统计、Shared Memory 外部评分与 S1-SHAP 均已完成限定实现。

| 研究域 | 实现范围 |
| --- | --- |
| 推荐/广告（10） | ARI、BAD、RLEF、RoLGaL、GameHook、RecFormer、CURE、FiGen、GCR、DCDN |
| 后训练（4） | FLEx、First-Order In-Context Shapley、CFA、Selective RL Transfer |
| Agent（8） | StageGate-RSI、Tether、Bounded Judge CMLE、DRIC、Shibboleth、Shared Memory World、S1-SHAP、Frames |
| 基础模型（3） | Cap-and-Track、Task Operators、KV² |
| 多模态（2） | Fuxi、LoopMap |

[25 项固定实现范围](task-scope.json) · [实际原始结果](raw-cpu.json) · [Git 源冻结证明](frozen-sources.json)。[DCDN 与 Frames 补充范围](supplement/task-scope.json) · [实际原始结果](supplement/raw-cpu.json) · [Git 源冻结证明](supplement/frozen-sources.json)。

两批均执行种子 42、43、44，共 81 次机制诊断且所有控制项通过，实际运行累计约 0.245 秒（不含环境、检索及文档开销）。没有模型/训练数据下载、真实模型调用、付费 API 或 CUDA 路径。每项均有相邻已校对 CN/EN 说明、原论文图或结果表及出处、正式 CPU 指标、四级共 108 道双语问题和 27 条同主题深读更新。

27 项均有独立完整实验成本终态。单卡 A100/A30 或 Mac 无法负担的完整训练、闭源模型矩阵或私有生产实验不进入自动实现/重试队列。典型原文生产例包括 RecFormer 双阶段升级、RLEF 两轮真实广告实验、DCDN 真实线上两周排名对照；本地只核执行数学或状态机制。完整模型、线上业务收益、GPU 能力与 Evolve 晋级均没有由此获得验证。非优先且与四轨主题无关的经典 feature pipeline 调度、回溯 fraud 排名等依照原文适用范围结案，未将其冒充昂贵项目。

[当前实现对账](implementation-status.md)显示 27/27 接收候选已在目录，接受而未交付的本窗口组件为零。

## 历史与接续

[历史水位](../nov15-review-closure/closed-watermark-proposal.json)及原始实现资料保留，并通过哈希链接进[当前冻结状态](closed-watermark-proposal.json)。P2 选题级终态只用于本窗口，新的机构署名、真实生产证据、修订或用户优先级可重开。独立来源异常保持非阻塞，不把窗口日期分流当作全球论文方法拒绝。
