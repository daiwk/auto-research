# SOLAR-MA: Automated ReAct with Planning-Time Determinism and Bounded Repair

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.41797v1) · [PDF v1](https://arxiv.org/pdf/2612.41797v1) |
| 公司或作者机构 | Mo Zhang · The Hong Kong University of Science and Technology (Guangzhou), DCAI |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-25 05:45:21 UTC (arXiv v1) · — |
| 原作者代码 | [solar-ma-automated-react](https://github.com/fishysalt/solar-ma-automated-react) · [`71a6049f01e74eea56e026f9b388f7e6cf376cb5`](https://github.com/fishysalt/solar-ma-automated-react/commit/71a6049f01e74eea56e026f9b388f7e6cf376cb5) |
| 本地 adapter / key | `adapter: null` · `solar-ma` · CPU L1 |
| 本地复现代码 | `src/auto_research/agent_research/solar_ma.py` · `tests/test_dec29_solar.py` |

## 原始论文总结

### 背景与主要改动

智能体刚读完一份文件，若下一步只需提取字段和拼接文本，模型还要逐步决策吗？SOLAR-MA 在需要判断时一次生成一小段有依赖关系的操作，运行器执行完这段计划，再把观察交回模型。

~~~mermaid
flowchart LR
    A["生成局部计划"] --> B["校验依赖图"] --> C["执行并局部修复"] --> D["返回合并观察"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.41797v1#page=6)第 6 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

第 4.3 至 4.6 节把局部计划表示为带终点的有向无环图。工具节点按引用读取上游结果，合并节点等所有依赖进入终态。修复从故障节点沿单父子节点扩展，遇到汇合点、其他分支可达的节点或终点即停止。通过校验的补丁递增计划版本并保留无关结果。

### 论文离线与线上效果

表 2 的合成任务中，计划图通过 84/84，旧状态机通过 82/84。表 3、4 中，GAIA 共同完成的 43 题里，自动化 ReAct 通过 29 题，ReAct 通过 24 题。双侧 McNemar 检验 p=0.0625，平均 token 数分别为 24,621 和 682,053，基线有 9 次触及调用上限。论文没有线上 A/B 实验。

## 本地复现

本地按拓扑顺序串行执行字符串工具、规则和合并节点。合成故障检验了超时重试、固定边上的整批替换、越界拒绝和其他分支结果保留。补丁由测试提供，未运行模型规划、工程师生成、并行资源调度或 GAIA。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.solar_ma import diagnostic; print(diagnostic(42))'
```

| Metric | 42 | 43 | 44 |
| --- | ---: | ---: | ---: |
| `injected_timeouts` | 3 | 1 | 2 |
| `first_branch_attempts` | 4 | 2 | 3 |
| `failed_tool_attempts` | 2 | 2 | 2 |
| `accepted_repairs` | 1 | 1 | 1 |

[CPU · seeds 42/43/44](metrics/component-cpu-seeds42-44.json)

## 同主题比较与边界

ReAct 通常在工具返回后重新决策，适合每条观察都会改变意图的任务。SOLAR-MA 把依赖明确的步骤交给运行器，能保留已完成的兄弟分支。若拿到文件后才知道该提取哪个字段，应在读取后结束当前计划段。

## 高成本完整实验

第 5 节用 DeepSeek-chat 完成 336 条合成轨迹，还在 GAIA Level-1 上调用 deepseek-flash、多模态工具和外部搜索。基线的搜索配额在 53 题中的第 43 题后耗尽。完整评测需要外部服务与模型调用，超出 CPU 机制预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
