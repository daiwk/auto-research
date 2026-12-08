# ReActOPSD：用动作前的反思信号路由训练提示

[English](README-en.md)

> 本地复现为 CPU L1。执行互动后的教师提示路由，以及在给定对齐 token 分数上的置信门损失。完整模型训练成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [When Teachers Follow Student Errors: Restoring Action-Level Self-Distillation，固定 v1](https://arxiv.org/abs/2612.07712v1) · [全文](https://arxiv.org/html/2612.07712v1) |
| 公司 / 作者机构 | 第一作者 Lei Ye 署名北京邮电大学，与清华大学的 Hao Chen 共同一作。固定 v1 首页机构为北京邮电大学与清华大学。 |
| 原始首次公开日期 | **2026-12-04 15:57:00 UTC**，arXiv v1 提交记录。cs.AI 公告日期为 12 月 7 日，审查日期为 12 月 8 日。 |
| 原作者开源代码 | 截至 2026-12-08 未找到训练方法的作者公开源码。论文摘要指向[作者项目页](https://leiye302.github.io/ReActOPSD-Project-Page/)，页面 GitHub 按钮禁用且无源代码链接。 |
| 本地 Adapter / 方法键 | `adapter: null`，稳定方法键 `react-opsd`，域限定身份 `post-training:react-opsd`。 |
| 本地复现代码目录 | `src/auto_research/post_training/react_opsd.py` 与 `tests/test_react_opsd.py`。 |

## 原始论文总结

### 背景与主要改动

学生先生成一段推理，再执行动作。错误推理可能同时让学生和共享已生成前缀的教师偏向同一个错误动作。ReActOPSD 保留已经生成的推理，先用带标签的动作后缀训练模型选择何时生成 `<RETHINK>` 并学习后续动作。第二阶段由学生自主完成互动。事后，仅当该响应已生成反思标记且提示通过格式和命令合法性检查时，才把局部后见提示加入教师上下文。静态技能一直可供教师使用。学生采样与测试均从原互动上下文出发。

~~~mermaid
flowchart LR
  I[监督动作后缀与反思标记] --> P[学生独立完成互动]
  P --> H[仅教师接收静态技能及通过检查的触发提示]
  P --> S[学生按原前缀重打分同一响应]
  H --> T[更新前教师重打分同一响应]
  T --> D[对有效响应 token 计算置信门损失]
  S --> D
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 3：ReActOPSD 两阶段训练与提示路由](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.07712v1#page=4)

图片来自[原论文](https://arxiv.org/pdf/2612.07712v1#page=4)第 4 页 Figure 3，版权归原作者所有。保留完整原图和图注并目视核对。[来源和 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式与数据隔离

§4.1 的 Eq. (3)–(4) 对可靠推理保留采样动作，对不可靠推理在合法参考动作前加反思标记。动作后缀词元的平均负对数似然与全词表标记概率的 BCE 同时训练。§4.2 的 Eq. (5) 用已采样响应中的标记和提示有效性，决定是否给教师增加局部提示。Eq. (6) 用更新前教师的提示上下文和学生的原始上下文，对同一响应及生成前缀取分。

令 $t$ 和 $s$ 为对齐的教师、学生 token 对数概率，$m$ 为有效响应位置。§4.3 的 Eq. (7) 使用

$$
w_{ij}=\operatorname{sg}\!\left[\sigma\!\left(\beta(t_{ij}-\operatorname{sg}[s_{ij}])\right)\right],
\qquad
\mathcal L_{\mathrm{SD}}=\left\langle w_{ij}(t_{ij}-s_{ij})\right\rangle_m.
$$

教师分数和置信门均停止梯度。单个有效 token 对学生 log probability 的偏导为 $-w_{ij}/\sum m$。损失的数值可为负。局部提示门只控制教师上下文，置信门按 token 重加权，未触发标记的决策仍可用静态技能打分。训练目标还包含 GRPO、参考策略正则和熵项，见 Eq. (9) 与附录 B Table 5。

### 论文离线与线上效果

Table 1 对 Qwen2.5-1.5B 报告 ALFWorld 成功率 90.71%，相对 GRPO+OPSD 加 20.71 个百分点，WebShop 满奖励成功率 71.43%，Search-QA 七个数据集宏平均精确匹配 35.89%。图像生成实验沿用 GenEvolve 的原生 GRPO+SDL，只引入反思训练和教师提示，不能与这里的 Eq. (7) 直接等同。论文报告的是受控基准，未给出生产 A/B。

## 本地复现

### 数据协议与代码映射

`route_local_hints` 接收已采样的响应 token ID 与调用方完成合法性检查的提示，未生成或无效提示记为 `None`。输出仅表示是否给教师加入局部提示，原动作和学生上下文由调用方保留。`sampled_token_distillation` 接收同形状的教师分数、学生分数和布尔面罩，执行 Eq. (7)。返回有符号损失、置信门权重和对学生对数概率的显式梯度。调用方负责对齐 token、准备静态技能和上下文、校验提示、冻结更新前教师分数。模型、轨迹、提示生成器、环境、SFT、GRPO 和参数优化均不在本地组件中。

~~~bash
PYTHONPATH=src python -c 'from auto_research.post_training.react_opsd import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest -q tests/test_react_opsd.py
~~~

### 结果、负控与边界

20 项专项测试覆盖标记与合法提示同时存在的条件、负差值和零差值、不均匀有效位置、空面罩拒绝、padding 无效值不入平均、固定置信门的有限差分和极端有限 log probability。[CPU 三种子机制指标](metrics/component-cpu-seeds42-44.json)使用合成 token 和分数，未输入参考动作、真实轨迹或任务答案，不衡量 Agent 动作恢复或训练收益。

### 同主题比较与边界

同属 `teacher-and-context` 的 [CARE-OPD](../2611.34756-care-opd/README.md) 让教师后见判断哪些历史 turn 应回放，随后当前学生只从保留的原前缀生成一轮。ReActOPSD 先让学生完成轨迹，再用学生当时生成的标记给已采样决策增加教师提示，不改变本轮实际执行动作。两篇的选择对象分别是回放 turn 与教师评分上下文。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。§5.1 和附录 B Tables 4–5 的文本任务使用 Qwen2.5-1.5B/3B，按任务配置 6,400 至 16,000 条监督决策、900 至 4,000 步调度及 150 次在线更新，每次 128 或 1,024 条轨迹。附录 D 还使用视觉导航模型、图像生成器和外部提示/判分模型。完整矩阵超出单 A100/A30 或本地 Mac 预算。本轮无 checkpoint、任务数据下载、模型 API 或 GPU 执行，无 Evolve 晋级。
