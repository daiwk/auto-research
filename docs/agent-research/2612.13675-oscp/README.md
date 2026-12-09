# OSCP：让策略从成功轨迹学习有序状态变化

[English](README-en.md)

> **CPU L1 核心机制诊断。** 本地从已提取的变化生成有序训练标签，并执行候选组权重与目标 token 损失。完整训练和评测成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents，固定 v1](https://arxiv.org/abs/2612.13675v1) · [全文](https://arxiv.org/html/2612.13675v1) |
| 公司 / 作者机构 | 第一作者 Yaoyin Zhang 署名 StepFun 和复旦大学。固定 v1 署名还包括香港大学。 |
| 原始首次公开日期 | **2026-12-08 18:54:25 UTC**，arXiv v1 提交。cs.AI 公告日期为 12 月 9 日。 |
| 原作者开源代码 | [作者仓库](https://github.com/zyy182/OSCP/tree/41f29de0f003e095022b8517474f178acd2c5a65)，原作代码为 Apache-2.0，README 明确发布 Qwen2.5-7B 的 ALFWorld/WebShop 训练与评测代码。 |
| 本地 Adapter / 方法键 | `adapter: null`，稳定键 `oscp`，域限定身份 `agent-research:oscp`。 |
| 本地复现代码目录 | `src/auto_research/agent_research/oscp.py` 与 `tests/test_oscp.py`。 |

## 原始论文总结

### 背景与主要改动

轨迹奖励能评价整段执行结果，但很少说明任务怎样逐步完成。下一条原始观察又可能重复大量不相关文字。OSCP 复用当前策略已经采样的成功轨迹，用环境接口投影任务相关事实，再构造从各观察前缀直到成功终止的变化序列。策略用同一组参数学习动作和状态变化。辅助查询只含实际观察前缀与预测指令，环境结构化状态和未来转移只供训练标签生成。部署时仍用常规动作提示。

~~~mermaid
flowchart LR
  R[策略交互采样] --> G[所有轨迹进入策略优化]
  R --> S[成功轨迹构造训练标签]
  S --> Y[保留时间顺序的非空状态变化]
  S --> P[观察前缀与预测指令]
  P --> L[共享策略预测标签]
  Y --> L
  L --> J[目标词元损失与策略损失共同更新]
  G --> J
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 3：GRPO、PaW 与 OSCP 的训练流程](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.13675v1#page=5)

图片来自[原论文](https://arxiv.org/pdf/2612.13675v1#page=5)第 5 页 Figure 3，版权归原作者所有。原图和完整图注均已目视核对。[文件指纹与裁切](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式与信息隔离

令 $\delta_t$ 为步骤 $t$ 到下一步记录的任务相关变化，Eq. (7) 把剩余变化编码为 JSON 列表：

$$
Y_t^\tau=\operatorname{Serialize}\bigl(\operatorname{Events}(\delta_t,\dots,\delta_{T-1})\bigr).
$$

它跳过无变化步骤，保留不同步骤的先后关系，也保留随后被撤销的变化。同一步内的事实没有先后语义。附录 H 为 ALFWorld/WebShop 使用每步一组 `add` 和 `remove`，ScienceWorld 另包含公开、环境确认的事件类型。

令 $m_{k(i)}$ 为候选 $i$ 所属组贡献了合格前缀的**成功轨迹数**，$N$ 为合格前缀数。Eqs. (9)–(10) 的权重和单批损失为

$$
w_i=\frac{1/m_{k(i)}}{N^{-1}\sum_{j=1}^{N}1/m_{k(j)}},
\qquad
\ell_{\mathcal B}=-\frac{\sum_{i\in\mathcal B,\ell}w_i c_{i,\ell}\log p_{i,\ell}}
{\sum_{i\in\mathcal B,\ell}c_{i,\ell}}.
$$

附录 A 先在满足长度预算的候选池计算权重，再均匀无放回抽样至多 $M$ 条。$c$ 只选择变化标签和 EOS，分母为未加权的目标词元数。算法 1 的空辅助批损失为零。论文用批次期望作为辅助目标，再与基本策略损失共同更新。

### 论文离线与线上效果

§4 Table 1 的 Qwen2.5-7B-Instruct 对照报告 `GRPO + OSCP` 在 ALFWorld 达到 84.6% 成功率，对应 GRPO 75.1%、PaW 78.1%。WebShop 为 73.9%，对应 GRPO 68.1%、PaW 70.5%。ScienceWorld 达到训练成功率 40% 时，收集 rollout 数较 GRPO 少 40.6%。这些是作者在受控环境中的结果。未报告生产 A/B。[§4.2–4.4 与 Table 1](https://arxiv.org/html/2612.13675v1#S4)

## 本地复现

### 数据协议与代码映射

`serialize_ordered_target` 仅接收成功标志以及上游已经验证、提取的 ALFWorld/WebShop 形式变化，从指定非终止位置形成相同结构的 JSON 训练标签。`candidate_weights` 以候选的组别和父轨迹去重计算 Eq. (9)。`auxiliary_batch_loss` 使用从全池取出的权重与已对齐的标签词元 log probability 计算 Eq. (10) 的单批项。调用方提供合格池、抽到的批、目标和 EOS 面罩。本地没有环境投影器、ScienceWorld 事件接口、采样器、训练器、模型或策略入口。

~~~bash
PYTHONPATH=src python -c 'from auto_research.agent_research.oscp import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_oscp.py
~~~

### 结果、负控与边界

22 项专项测试覆盖同一步事实分组、逆转保留、空步骤略过、失败轨迹排除、重复前缀不会增加成功轨迹数、权重不会在抽样后重归一化、padding 排除和空批零损失。[CPU 42/43/44 结构化结果](metrics/component-cpu-seeds42-44.json)使用合成事件及分数，只有离线标签构造和算术检查。没有被测 Agent 读取标签，没有任务完成率或训练收益测量。

### 同主题比较与边界

同属 `agent-policy-learning` 的 [State2State](../2608.04934-state2state/README.md) 从环境探索派生起始和目标状态，用规则验证终态匹配，形成中训练任务。OSCP 复用在线策略的成功轨迹，把中间变化序列当作辅助训练目标。开门再关门可以匹配同一终态，但产生两个 OSCP 变化。终态验证和变化监督回答不同问题。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。§4.1 和附录 B 的 Qwen2.5-7B、Qwen3-8B 评测跨三个环境和多个训练臂。Table S1 的 7B 配置为 4–8 张 H100，每次更新采样 128 条轨迹，150–160 次更新。公开仓库的 WebShop 八卡路线还建议至少 768 GB 主机内存。完整路径所需资源超出单 A100/A30 或本地 Mac 的预算。本地只运行小数组和 JSON 诊断，无模型或任务数据下载、GPU、API 或 Evolve 晋级。
