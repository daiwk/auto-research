# AI Agents Can Self-Govern：陪审投票怎样形成裁决

[English](README-en.md)

> CPU L1 离线计票。给定已分派的固定陪审团，复现两套票数门槛和提案期限。完整多 Agent 实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [AI Agents Can Self-Govern，固定 v1](https://arxiv.org/abs/2612.07908v1) · [全文](https://arxiv.org/html/2612.07908v1) · [PDF](https://arxiv.org/pdf/2612.07908v1) |
| 公司 / 机构 | 一作 Davide Paglieri 和其余八位作者的固定 v1 署名均为 Google DeepMind |
| 首次公开日期 | **2026-12-04 18:11:45 UTC**，arXiv v1；cs.AI 公告为 12 月 7 日，本库审查为 12 月 8 日 |
| 原作者代码 | 固定 v1 的方法说明和针对题名、作者的仓库检索均未找到这项实验的公开作者实现。有关 Lean 比较器和题库的引用属于独立上游工具与数据资源。 |
| 本地 adapter / key | `adapter: null`，方法键 `peer-governance`，完整目录标识 `agent-research:peer-governance` |
| 本地复现代码 | `src/auto_research/agent_research/peer_governance.py` 和 `tests/test_dec08_peer_governance.py` |

## 原始论文总结

### 背景与主要改动

论文研究共享数学证明库的治理。人设定基础规则和权限，参与者提交有证据的撤回或制裁提案，由抽取的非当事人陪审团作裁决。普通提案使用三票多数。更改关键词规则时需要五票超级多数。论文分别比较由同行或独立成员担任陪审，以及是否配备专职审查者。

```mermaid
flowchart LR
 P[有证据的提案] --> J[分派非当事人陪审团]
 J --> B[在有效窗口内计票]
 B --> O[普通提案五席需三票]
 B --> R[规则变更七席需五票]
 B --> T[未决提案到期]
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 图 2，作者报告的治理实验对照](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.07908v1#page=5)

图片来自[原论文](https://arxiv.org/pdf/2612.07908v1#page=5)第 5 页图 2。保留图及完整图注，作者的群体实验与本地计票结果分开，版权归原作者所有。论文为 CC BY 4.0。[提取记录](assets/provenance.json)
<!-- paper-figure:end -->

### 核心规则

§2 和附录 A.3 使用固定人数门槛。设有效赞成票数为 $Y$，陪审席位数为 $K$，通过门槛为 $h$。撤回、制裁和赦免采用 $(K,h)=(5,3)$，关键词规则变更采用 $(7,5)$。通过条件是 $Y\ge h$。提案人及被指控者不得进入陪审团。未决提案在创建后 600 秒到期，沉默陪审员还可在 300 秒后替换。对于已经分派的固定陪审团，本地只接受时间在 $0\le t<600$、且不晚于观察时点的选票，每个已入席成员最多贡献一票。

### 论文离线与线上效果

作者在两个 Gemini 4 模型的受控数学研究环境里比较共 100 名证明者的四小时运行，每个主要条件三个种子。在 5% 预先设定的违规角色条件下，四种审查者和陪审团配置最终均无不合规证明存留或无辜成员受罚。图 2 也报告同行陪审在部分压力条件下失效。结果依赖受控环境、角色比例和陪审资格规则。正文无生产线上 A/B。

## 本地复现

### 固定陪审团的计票

`ballot_outcome` 接收提案类别、已分派陪审团、相对提案创建时刻的选票时间和观察时点。已在期限内获足够票的提案在到期后仍返回 `approved`。若剩余未投席位全赞成也达不到门槛，返回 `threshold_unreachable`，这是本地数学读数。`pending` 和 `expired` 则区分未决提案是否已到期。选票使用合成标识和布尔值。授权及证据由调用方在此组件之外确定。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.peer_governance import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_dec08_peer_governance.py -q
```

### 结果与复现边界

20 项专项测试覆盖票数门槛、到期边界、无效或重复票及陪审成员冲突。[三种子 CPU 诊断](metrics/component-cpu-seeds42-44.json)使用固定布尔选票，种子仅重排合成陪审标识。实现限于计票。陪审分派和替换、证据核验、并行提案限额、制裁执行、外部工具、Agent 选票生成与群体模拟均不在本地运行范围。指标只报告规则检查，无群体治理能力、CUDA 或 Evolve 结论。

### 同主题比较

[Agent Gym](../2608.15591-agent-gym/README.md)由领域专家审核新规则，然后让独立规则层确定性修正已有 Agent 的输出。本文在人工设定的基础规则内由陪审团裁决一次具体提案。两者分别对长期复用规则和个案裁决分配权限。固定陪审计票无法判断证据真伪，应用规则执行也无法测出陪审判断的质量。

### 完整实验与成本决定

固定 v1 §2、§3 至 §5 与附录 D 至 F 的完整矩阵包含 Gemini 4 Hydrogen 和 Argon、多条件各三种子及每次四小时的共享环境，会消耗模型会话和形式化证明执行资源。作者未给出单张 A100/A30 或本机 Mac 上的可复现运行成本，两种完整模型和环境资源也不能用本地小数组替代。**成本过高，不复现（审查 DONE）**。本地只执行计票合同，模型调用与权重、任务数据下载均为零。
