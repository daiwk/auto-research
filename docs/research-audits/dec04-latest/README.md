# 2026-12-04：近期论文与官方释码收口

[English](../../en/research-audits/dec04-latest/README.md)

本批接收 **10 篇，7 个 CPU L1 机制组件、3 篇仅资料收录**。优先核对 Google/Meta 官方来源，机构归属依固定作者栏，不按交付分组推断。Meta 两个新仓库仍是未正式公开的 release candidate，仅作来源观察，不伪造论文。X-Harness 是 11 月历史论文的新释码，不是 12 月新首发。

## 交付范围

| 论文 | 本地交付 | 边界 |
| --- | --- | --- |
| [Unwrite](../../foundation-models/2612.04321-unwrite/README.md) | 同一外部递归 forward 的反事实状态追踪、低秩压缩和删除 | 小数组递归模型，不是 checkpoint 遗忘能力 |
| [RankCert](../../agent-research/2612.04061-rankcert/README.md) | 审计区间、floor/ceiling、部分序、固定下注与 e-BH | 不验证审计/污染/独立性假设，不重跑 Agent |
| [Trait-selection decomposition](../../post-training/2612.04323-trait-selection-decomposition/README.md) | 独立 readout 与真实 score-gradient 的单步 SGD 分解 | 不替代 AdamW/GRPO 或完整 RL 训练 |
| [CrossIRT](../../agent-research/2612.04148-crossirt/README.md) | 目标遮罩的 LOMO/LOFO、固定 ridge、作者评分面板重分析 | 固定 48×7 记录，重复种子不是独立 Agent 实验 |
| [REAL](../../recommendation-components/2612.03806-real-labeling/README.md) | 行业混淆格选择和已验证 patch 子集簿记 | 无 LLM/KB/规则生成；H→11H 扩量混杂保留 |
| [Moira](../../recommendation-components/2612.00834-moira/README.md) | 门控、逐 token 投影、前缀与采样、QPS 容量算术 | 无完整 PFFN/模型训练或分层服务 |
| [RADA](../../recommendation-components/2612.01571-rada/README.md) | 约束系数、影子分数、批后 dual/AMSGrad 与债务修正 | 外部预测流，不是生产策略或因果 OPE |
| [Gemini 4 Audio](../../multimodal-models/google-deepmind-20261202-gemini-4-audio/README.md) | 官方模型卡与两份评测报告审读 | 仅资料，无臆造通用 scorer/API 测试 |
| [X-Harness](../../agent-research/2611.34778-x-harness/README.md) | 固定论文与新官方代码事件核验 | 仅资料，无机器人/VLM 实验 |
| [51job 多任务招聘匹配](../../recommendation-components/2612.04106-job-person-multitask/README.md) | 多任务后训练与生产实验审读 | 仅资料；全局不显著与事后子集局限保留 |

全部原图均来自论文或固定作者来源，保留出处、完整图注与视觉核验；10 对中英正文、40 道逐题校对双语问答、10 组同主题双语深读已同步。**完整高成本实验均“成本过高，不复现（审查 DONE）”**，不进入自动重试/实现队列，无 Evolve 晋级。

## 执行证据

[冻结源码与便携 Git 证明](frozen-sources.json)绑定 13 个执行文件，提交 `0520159e2af04a547fd293ee403cb61e87bcb5a7`。[真实 CPU 原始结果](raw-cpu.json)为 7 组件×42/43/44，共 1.6022357079 秒；这是整批小算子诊断耗时，不是单方法/模型/线上延迟。每篇组件的 `metrics/component-cpu-seeds42-44.json` 保留原始每 seed 结果、源码和 raw 指纹。6 项为合成控制；CrossIRT 是作者固定评分产物重分析，不能混称合成 benchmark 或新 Agent 能力测量。

只下载约 22,943 字节的公开评分 CSV 与小型原文资料；无模型权重/训练数据下载、付费 API、新 CUDA 路径、GPU 实跑或 GPU 回执。未把纯 CPU 算术冒充 A100/A30 核验。一次误用符号 `HEAD` 的执行参数在运行前被拒，记录见 [attempts](execution-attempts.json)，未产生实验产物。

## 召回覆盖与未决范围

[元数据索引](metadata-index.json)、[公告来源状态](announcement-index.json)、[覆盖说明](source-coverage.json)区分来源传输和方法审查。官方 API 成功分页取得 3,839 个唯一身份，但返回 feed 标记提交窗口而非请求的更新窗口；**不据此声称旧稿修订覆盖完成**。九类 `/new` 抓取返回 HTTP 400，是来源不可用，不是成功的空论文池。保留先前成功库存和 12 月 2 日失败快照，不把旧身份解释为撤稿、拒绝或未交付积压。

3,839 是召回身份，不是新首发数、已审篇数或待实现数量；本批只闭环上述 10 项。最新实际观察首发/更新仍为 12 月 2 日；没有推断 12 月 3–4 日零新论文。**审查水位仍为 2026-11-15，下一轮保留 11 月 27 日重叠 floor**，没有宣称全来源穷尽。

正文线上证据与排除控制见 [industrial-primary-review.json](industrial-primary-review.json)；Google/Meta 官方来源和例外分别在 `google-primary-review.json`、`meta-primary-review.json`。不能仅凭摘要没有 A/B 或关键词命中判断；51job 的非显著全局实验也是生产证据，不应伪写正向收益。

## 本地复核

```bash
PYTHONPATH=src python scripts/curate_dec04_latest_evidence.py --check
PYTHONPATH=src python -m pytest tests/test_dec04_delivery.py
```

`integrate_dec04_learning.py` 是已执行的 append-once 整合器，不重复运行；冻结源码修改后不得沿用已有执行回执。最终 CI 状态以对应 PR 的实际检查为准，不把本地通过或提交时 pending 写成远端已通过。
