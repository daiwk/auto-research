# Memory Descendant：修错误状态，不必覆盖全部历史依赖

[English](README-en.md)

> `component_only` / L1 CPU可信输入下的Boolean DAG状态核；没有LLM归因、真实事实审计、语义检索或Agent能力复现。证书仅相对传入规则和值成立，不是真实世界事实证明。完整实验**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [When Does a Memory Descendant Need Repair? Structural Lineage vs. Stale State in Persistent Agent Memory](https://arxiv.org/abs/2611.35443v1)；[固定v1全文](https://arxiv.org/html/2611.35443v1) |
| 公司 / 作者机构 | 第一作者 Joongwon Chae，Tsinghua University；作者团队另含 Shanghai Innovation Institute、ByteDance Inc.、Chinese Medicine Guangdong Laboratory |
| 首次公开日期 | **2026-11-26 02:52:14 UTC**，arXiv v1；本轮审查2026-11-30 |
| 原作者开源代码 | 本轮arXiv摘要、正文及附录未找到作者独立源码仓库链接；未找到不等于确定未发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；key `memory-descendant`；`auto_research.agent_research.memory_descendant.diagnostic` |
| 本地复现代码目录 | `src/auto_research/agent_research/memory_descendant.py`；`tests/test_nov30_memory_descendant.py` |

## 原始论文总结

### 背景与主要改动

源事实修正后，历史上依赖它的结论可能无需改变；反过来，原先算错的stored value可能在真值不变时仍需修复。论文分开结构后代、当前修正敏感后代与真正过时的存储后代，研究在固定reachability修复算子下，究竟需要哪些provenance边。

关键不是随意删一半边：写入时记录的父值子集若足以**无论其余父值如何都强制当前输出**，它就包含证书。固定DAG/规则、局部正确写入、证书包含和每次读取全部结构父值重算这四项前提一起，才支撑跨顺序及同时修正的一致性。LLM material-support的经验结果与这个符号充分条件是两种证据。

```mermaid
flowchart LR
 R[可信根值与固定规则] --> W[局部正确写入]
 W --> C[保存充分证书边]
 A[外部根值修正] --> G[沿旧证书边求可达集]
 C --> G
 G --> T[拓扑顺序读全部结构父值重算]
 T --> N[刷新输出与证书边]
 N --> C
```

<!-- paper-figure:start -->
### 原论文关键图

[![Memory Descendant Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35443v1#page=3)

图片来自[原论文](https://arxiv.org/pdf/2611.35443v1#page=3)第3页Figure 1，版权归原作者所有。A/B/C面板及完整图注均保留并已目视核对；[来源指纹](assets/provenance.json)。模型结果不是本地结果。
<!-- paper-figure:end -->

### 核心公式

§3区分$A_{struct}=\{v:u\leadsto v\}$、$A_{sens}=\{v\in A_{struct}:F_v(X^- )\ne F_v(X^+)\}$与$A_{stale}=\{v\in A_{struct}:y_v^-\ne F_v(X^+)\}$。后两者未必互相包含。

父值$x$下的证书$S$满足：

$$
\forall z_{Pa(v)\setminus S},\quad f_v(x_S,z)=f_v(x).
$$

对unate Boolean规则，每个输入有固定正/负极性；保留符号化父值与当前输出相同的边形成value-agreement证书。命题2不要求全部结构边，但**重算仍要读取全部结构父值**，不能只在证书子图上重新算函数。OR在a=b=true时，单一父是充分证书，单变量but-for则一条边也不保留；后者会漏掉后续两次修正。

### 论文离线与线上效果

50个配对episode、深度1–5中，LLM图只覆盖约50–51%结构后代却覆盖95–100%过时状态；相同边预算/precision/recall的随机图只修约66–68%。Appendix H单episode的thinking attributor约14次调用、88k–89k输出token与315–321秒；不是本地耗时。公开非冗余lookup链上结构与过时覆盖趋同，不能保证所有数据都能省一半工作。未报告生产线上A/B。

## 本地复现与边界

### 数据协议与代码映射

`Rule`是固定Boolean真值表；`is_certificate`穷举遗漏父值，`minimal_certificate`在小域精确寻找充分子集；`value_agreement`先核每个输入单调极性，非unate显式拒绝。上限每规则10父是本地可负担域限制，不是论文通用复杂度结论。

`CertificateMemory`检查局部正确性及证书，沿旧证书边求修正可达集，按结构DAG拓扑读取全部父值重算并刷新边。`audit`返回新snapshot，不改调用方旧状态；未知根、非法值、cycle、missing parent、不充分边和初始局部错误均拒绝。可信root修正来自外部，模块不判断真实事实；符号规则不是替代LLM的能力实现。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.memory_descendant import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_nov30_memory_descendant.py -q
```

### 结果、负控与边界

穷举全部二输入Boolean函数与输入值，验证最小证书；unate门可成功，XOR/XNOR负控拒绝value-agreement。三根两层DAG全部初末组合都核顺序/同时修正与完整重建一致；OR过度决定负控说明but-for空边不充分，重算时被省略父仍可接替支持。还核负极性、常量规则、输入不变与无操作修正。

冻结源码 `3f4482ef714cfd713362e4269367603c731c70b3` 在seed42/43/44全部检查通过：[组件结果](metrics/component-cpu-seeds42-44.json)、[原始统一记录](../../research-audits/nov30-latest/raw-cpu.json)。同一教学DAG第一次修正只重算1节点，第二次同时修正重算2节点，与完整重建一致；不是模型归因分数。9个CPU组件各三seed的合计实测为0.18743933364748955秒，不是本篇耗时。该有限状态核seed不改变其确定性规则，三seed不是模型归因三次试验；无gold供actor读取，因为没有actor。无CUDA与Evolve晋级。

### 同主题比较与边界

已实读同属memory-and-skills的[MemGPT](../2310.08560-memgpt/README.md)。MemGPT决定信息放在何层、何时page-in/out；本篇决定可信源修正后哪些已写入结论必须重算。归档可取回不等于派生结论仍正确，证书充分也不证明模型会取回正确父值。既有确定性key的MemGPT诊断不是本篇LLM attribution基线。

### 完整实验与成本决定

§4、Appendix E/H：每reader有50episode×5depth=250个episode-depth，多个provenance条件、replay/closed-loop、两reader/两attributor以及public lookup验证。单episode attribution按论文配置约13.9–15.5调用；thinking输出约88k–89k tokens、315–321秒，另有repair调用与public子实验。这些是作者测量，条件可复用/缓存不能简单全部相乘冒称精确总账；完整多臂API campaign仍是小时级以上的成本风险。

单A100/A30或Mac有界预算仅承接符号证书核。完整实验**成本过高，不复现（审查 DONE）**：`not_reproduced_high_cost`、`full_experiment_review_done=true`；无模型/数据下载、无API、无探跑或自动重试。无需GPU receipt，因为没有CUDA宣传路径。

### 来源核对

固定v1 PDF SHA256：`e27ac415c2e77081e9d1d44c223ed4c9953f93aebf9636f46a7ce521b3972b83`。直接abs/HTML/PDF可读且首发与API一致；精读§3–4与Appendix H，结果陈述交叉核对摘要、引言和Figure 1。不是对313个新metadata的全文DONE宣告。
