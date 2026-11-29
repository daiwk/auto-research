# Verified Quantum Wiki：先独立验证，再积累可复用成果

[English](README-en.md)

> **component_only / L1 机制诊断**：本地只执行收到可信外部验证结果后的 wiki 合并规则，不运行 Lean、量子程序或 LLM。2026-11-29 已核实作者公开量子 Lean 库、题目规范和解的源码；**源码可读不等于本地验证完成**。完整实验仍为**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Discovering formally verified quantum programs with AI](https://arxiv.org/abs/2611.09822v1)；[固定 v1 正文](https://arxiv.org/html/2611.09822v1) |
| 公司 / 机构 | **Google DeepMind、Google Quantum AI**；作者包含在 Google 执行本项目的研究顾问 |
| 首次公开日期 | 2026-11-06 18:08:06 UTC（arXiv v1；北京时间 11 月 7 日 02:08:06）；11 月 9 日增量发现 |
| 原作者代码 | **已公开，2026-11-29 只读复核**：[官方 Apache-2.0 仓库](https://github.com/google-deepmind/formal-quantum-computation)。库与题目规范固定 main commit `489edc7039aa4cdded53724b39ea90e33d2c88b4`；解固定 discoveries commit `a88de8ff65d78af564b2373088ca369dc95f6547`。arXiv v1 当时的 Code availability 仍写稍后开源，保留为历史状态而非当前结论；未执行编译/Comparator |
| 本地 adapter / key | `verified-quantum-wiki`；`adapter: null`，不进入 Evolve 晋级 |
| 本地复现代码 | `src/auto_research/agent_research/verified_quantum_wiki.py` |

## 原始论文总结

### 背景与主要改动

量子程序的复杂度可能远超经典模拟能力，靠若干数值样例无法证明一般正确性。研究者先在量子 Hoare 逻辑（QHL）库中冻结正确性与资源规范，异构 LLM 团队搜索程序和 Lean 证明。论文不固定团队内部模型、框架或分工；共享的是规范、外部验证与协作协议（§1.1–1.2、附录 A–C）。

团队本地通过 Lean 不等于可接纳成果。附录 B 要求在干净沙箱中重放，使用 Lean Comparator 核对所有目标定理及其传递依赖定义，证明项只能依赖标准公理 `propext`、`Quot.sound`、`Classical.choice`，不能有 `sorry` 或自定义公理；资源定理还必须化简到申报成本。形式证明仍以规格为条件：若物理模型或计费规则有漏洞，应由研究者修正规范，不能将旧规格证明当作新问题的答案。

wiki 持有每题最佳验证解、可复用且能编译的 Lean 模块，以及经审阅的成功/待探索/死路笔记。每四小时的跨团队会议交换猜想与批评；会议估算和笔记不是已证明结果。附录 C 的更新门槛减少微小改进导致的频繁迁移，也允许为上下文与编译负担做代码简化。

<!-- paper-figure:start -->
### 原论文关键图

[![作者 Figure 1：冻结规范、独立验证与共享 wiki 的发现流程](assets/paper-figure-01.png)](https://arxiv.org/html/2611.09822v1#S0.F1)

图片来自[原论文](https://arxiv.org/pdf/2611.09822v1) 第 2 页 Figure 1，版权归原作者所有；仅裁出整幅图及完整图注，没有重绘、改变标签或数据。论文许可 CC BY 4.0，转换和视觉核对记录见 `assets/provenance.json`。图中的 Lean/kernel/agent 方框是**论文流程**，不是本地已实现组件。
<!-- paper-figure:end -->

### 核心公式

附录 C 的默认规则，设当前成本、代码大小为 $C_0,L_0$，候选为 $C_1,L_1$，外部重验证通过为 $V$：

$$
\mathrm{admit}=V\land\left[ C_1\le0.95C_0\ \lor\ (L_1\le0.80L_0\land C_1<C_0)\right].
$$

本地使用整数/有理数交叉乘法，避免 5% 和 20% 边界的浮点舍入。规则仅用于已有最佳解、$C_0>0$ 且同一规范和成本口径的比较；不定义首个解的初始化。论文没有指定代码大小按字节、行还是 token 测量，本地要求调用方对两项使用相同计量约定，不擅自宣称字节口径来自论文。

### 论文离线与线上效果

§2、图 2 的作者结果：并行 Grover 预期 oracle rounds 最多降低 1.41 倍；固定点 arcsin 的逻辑时空 $Q\mathcal T$ 成本降低超过 290 倍（原基线精度更低，此比值是下界）；聚变 stopping power、非 Born–Oppenheimer 动力学和 P450 分别降低 10.9、8.08、2.49 倍。这些是规范下的证明资源成本，不是实际量子硬件运行时间或本地 CPU 加速。

§2.6、图 5 的 61% 团队内 / 15% wiki / 24% 会议是三个科学应用共享阶段的对数成本下降的事后来源归因；论文承认混合贡献难拆分，不能当随机多 Agent 消融或因果增益。**线上 A/B 未报告**。附录 D 及讨论指出，科学应用仍超出早期容错量子硬件能力。

### 作者源码现状与本地边界（2026-11-29 复核）

本轮实际读取了固定版本的目录、源码及 challenge 配置，不只依据博客的开源表述：

| 作者材料 | 固定来源与只读核查范围 |
| --- | --- |
| 量子程序库 | [main 的 `QuantumComputation`](https://github.com/google-deepmind/formal-quantum-computation/tree/489edc7039aa4cdded53724b39ea90e33d2c88b4/QuantumComputation)：含 QHL、状态、程序语法和资源计数；抽读 `ResourceCounting/CostBounds.lean` 的成本界及组合规则 |
| 冻结题目 | [main 的 `QuantumComputationSpecs`](https://github.com/google-deepmind/formal-quantum-computation/tree/489edc7039aa4cdded53724b39ea90e33d2c88b4/QuantumComputationSpecs)：含 Grover、P450、Photochemistry、StoppingPower；抽读 Grover 规格的待填写定义与定理。规格中的 `sorry` 是挑战占位，不是已验证解 |
| 解与核验配置 | [discoveries 的 `QuantumComputationDiscoveries`](https://github.com/google-deepmind/formal-quantum-computation/tree/a88de8ff65d78af564b2373088ca369dc95f6547/QuantumComputationDiscoveries)：可读 Algorithms、Primitives 及资源表；抽读 Grover `BaselineRouter.lean` 与 FindAny challenge JSON，后者列明目标定理、可替换定义和三项允许公理 |

Git commit 的 committer 时间分别为 **2026-11-17 02:29:29 UTC**（main）和 **2026-11-23 16:18:49 UTC**（discoveries）。这是固定提交元数据，**不是精确的仓库首次公开时间**，也不是 11 月 29 日新论文。只读样本证实相关源码已发布，不证明全仓完整性、全部定理成立或论文多团队 harness 已完整公开；本轮没有安装 Lean、拉取依赖、运行 `lake` 或检查任一证明。本地组件与既有指标均未改动。

## 本地复现

### 数据协议与代码映射

`Solution` 显式携带冻结规范摘要、候选 artifact 摘要、成本口径、精确成本及代码大小。`ExternalComparatorResult` 是可信宿主提供的外部核验边界，记录干净重放、定理/传递定义一致、证明项检查、无 sorry、资源定理化简和所用公理。`admit` 验证凭据与候选绑定，再执行两个阈值分支，返回决定但不写 wiki。

摘要与凭据结构是本地防止错配的协议设计，**不是作者公布的 receipt 格式，也不是密码学验签**。调用方必须在信任边界外确认凭据来源；把 agent 自报的 `True` 填进对象不构成验证。真实仓库应用决定时还需对当前版本做原子比较并更新；当前版改变后要重新比较。本地不实现外部验证服务、签名、公理解析、成本证明、代码大小计算或并发 git 合并。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.verified_quantum_wiki import diagnostic; print(diagnostic(42, "cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_nov09_verified_quantum_wiki.py
```

### 结果、负控与边界

[三种子指标产物](metrics/component-cpu-seeds42-44.json)。

只使用明确标记为 synthetic 的凭据夹具，无数据下载、模型调用或金标准答案。种子 42–44 随机缩放成本和长度，逐种子检验相同九项 admission 契约：两个正边界及未达阈值、相同成本、缺失验证、定义变化、自定义公理、陈旧 artifact、成本未证明等负控。单元测试另覆盖每个外部检查失败、错误规范/计费口径、非精确或非法成本、代码大小和零基线。检查通过只表示本地合并规则正确，**实际 Lean 证明验证数为 0**，不是发现成功率、任务准确率或协作收益。

### 高成本完整实验

原实验包括多个独立团队、反复 LLM 提案/证明、共享库与五个量子问题，涉及成千上万逻辑量子比特及大规模证明。模型配置与总 token/API 成本未完整披露，不能据此给出可信总小时/美元估算。早期“作者库与规范尚未公开”的记录现已被上述固定源码纠正，不再作为当前缺失输入的结论。

[作者 discoveries 资源表](https://github.com/google-deepmind/formal-quantum-computation/blob/a88de8ff65d78af564b2373088ca369dc95f6547/QuantumComputationDiscoveries/README.md#statistics) 报告 P450、Photochemistry、StoppingPower 的 Comparator 峰值内存分别为 **230、233、232 GB，加 swap**；Grover FindAll 为每进程 28 GB、分片核验。对应科学问题的单次编译为 21 分钟至 2 小时 04 分钟，Comparator 为 35 分钟至 2 小时 27 分钟。它们是**作者报告的独立构建/核验成本，不是本机测量，也不是完整 Agent 搜索账单**；不能将编译与核验表相加冒充全流程成本。单个小型解的成本较低也不代表完整发现矩阵廉价。对本地 Mac 或单 A100/A30，开源没有移除多团队长搜索与大内存证明核验的成本门禁，完整实验仍为**成本过高，不复现（审查 DONE）**；不因代码发布自动重开，不下载权重、发起搜索或自动重试。只批准上述零模型调用 CPU 边界组件，`promotion_eligible=false`、`evolve_integrated=false`。
