# TAME：自我改进的平均增益与分类底线是两道门

[English](README-en.md)

> `component_only` / L1 CPU 接纳规则与统计边界核；没有LLM编辑、推理或能力评测。完整LLM实验**成本过高，不复现（审查 DONE）**。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [TAME: A Unified Acceptance Model for Self-Improvement Loops with Statistical Guarantees](https://arxiv.org/abs/2611.40416v1)；[固定v1全文](https://arxiv.org/html/2611.40416v1) |
| 公司 / 作者机构 | Jihun Hamm、Yunbei Zhang；Tulane University |
| 首次公开日期 | **2026-11-30 04:32:21 UTC**，arXiv v1；本轮2026-12-01新收录，不是当日首发 |
| 原作者开源代码 | 本轮原文、附录未找到作者代码仓库；不把未找到写成确定未发布 |
| 本地 Adapter / 稳定键 | `adapter: null`；`tame`；`auto_research.agent_research.tame.diagnostic` |
| 本地复现代码目录 | `src/auto_research/agent_research/tame.py`；`tests/test_dec01_tame.py` |

## 原始论文总结

### 背景与主要改动

平均分上升不能保证每类任务不退化；每步只和当前版本比较，也可能把许多小退化累积成大损失。TAME将接纳规则拆成容忍度、锚点、平均增益margin和评估数据四个选择。初始锚点不移动，record锚点只在接纳后取逐类历史最大值；incumbent锚点随当前状态下降，缺少相同的全程底线。

保证针对每一个部署状态，而非只看最后一轮。fresh certification必须在候选固定后抽样；复用认证集时，提案方只能看accept/reject bit，不能看题目、输出或分数。把这些条件删掉后，公式仍可计算，但不能继续宣称统计保证。

```mermaid
flowchart LR
 P[外部提案] --> E[同一认证题配对评分]
 E --> M[平均增益达到margin]
 E --> A[每类达到锚点减容忍度]
 M --> G[两门均通过才部署]
 A --> G
 G --> R[接纳后record逐类取最大]
```

<!-- paper-figure:start -->
### 原论文关键图

[![TAME原论文Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40416v1#page=2)

图片来自[原论文](https://arxiv.org/pdf/2611.40416v1#page=2)第2页Figure 1，版权归原作者所有。保留完整规则图和原图注并目视核对；[来源与裁切指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

等权类别下，接纳当且仅当：

$$
\frac1K\sum_c(\hat s_c(h')-\hat s_c(h_t))\ge\tau_t,
\qquad \hat s_c(h')\ge a_{c,t}-\eta\quad\forall c.
$$

$\tau=0$时要求严格正增益，平局拒绝。start为$\hat s_c(h_0)$；record按$b_{c,t+1}=\max(b_{c,t},\hat s_c(h'))$仅在接纳时更新。Lemma 1：$\epsilon=\sqrt{\log(2Km/\delta)/(2n)}$、$\nu=\sqrt{2\log(2/\delta)/(Kn)}$；后者还要求各类样本独立。$\tau>\nu$时每次接纳的真实平均增益至少$\tau-\nu$；start/record的类别损失界为$\eta+2\bar\epsilon$，不是无噪声零退化。

复用集的Proposition 2将$k_{max}\log(T+1)$加入union bound；需要最多$k_{max}$次接纳后刷新、最多$T$次决策，并且只向提案方释放决策bit。本地实现此数学界，但不能认证调用方确实保密或iid。

### 论文离线与线上效果

作者的Reasoning Gym锚点对照中，无固定锚点的30次独立run中，13次run曾在某个部署状态损失某类；start/record各自对应的30次run均未出现该事件。这里的30是run数，不是每个run的迭代数；它衡量运行中事件，不是最后状态准确率。附录实验还使用SE修正的实用锚点，不应直接等同正文高概率界。未报告生产线上A/B。

## 本地复现与边界

### 数据协议与代码映射

`step`只接外部类别分数，使用不可变`AnchorState`；拒绝不改record，接纳才更新record。`fresh_bounds`和`reuse_bounds`按原式计算误差界。没有模型、题目、gold、搜索或认证集访问；配对、iid、独立类别与bit隔离都是调用方责任。均值使用等权，不擅自新增加权目标；浮点比较不加未经论文授权的宽松epsilon。

```bash
PYTHONPATH=src python -c 'from auto_research.agent_research.tame import diagnostic; print(diagnostic(42, device="cpu"))'
python -m pytest tests/test_dec01_tame.py -q
```

### 结果、负控与边界

单测区分incumbent累积退化、start保护初始水平和record保护曾获增益，核对零margin平局、正margin等号、拒绝状态不变以及两类统计界。与本批另外两组件的57项针对性测试已通过；统一冻结源码运行与正式指标由批次runner生成。多seed仅改变机制输入，不构成独立LLM能力对照。不接Evolve、不接受CUDA。

### 同主题比较与边界

实读同卡的[Safety Must Survive Self-Improvement](../2610.01073-safe-self-improvement/README.md)。该方法对当前条件重新验证，并在无安全候选时回退founder；TAME限定平均与逐类的接纳条件，保护start/record数值底线。固定锚点不是执行当前安全验证，也不替代可执行fallback；两种控制可以组合，但不能互相冒名。

### 完整实验与成本决定

Appendix G.1：Qwen3-4B任务模型与编辑器使用两张RTX 6000 Ada；每次决策评分600–1200条回答，并对每个部署prompt做测试。作者报告anchor/margin每run **5–8小时**、evaluation每run **2–3小时**；每arm有15、10或20个run。单A100/A30或Mac预算明确不承接整个多臂campaign。完整实验**成本过高，不复现（审查 DONE）**；不下载模型/任务集、不付费调用、不GPU探跑、不自动重试。此终态不阻塞独立CPU数学核交付。

### 来源核对

精读固定v1 §§2–3、A.4、G.1，核查Figure 1；没有声称读完全部37页或扫完所有新元数据。原始UTC来自本批官方API与v1身份；原文指纹见本批`post-primary-review.json`。本轮不自动推进全域审查水位。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
