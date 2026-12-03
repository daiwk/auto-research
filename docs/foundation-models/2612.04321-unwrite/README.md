# Unwrite：把反事实差分随文本推进，再删除递归记忆

[English](README-en.md)

> CPU L1 数学机制：调用者提供的同一递归前向逐 token 推进两条轨迹，周期压缩真实差分。不是预训练语言模型、混合 attention 删除器或遗忘能力实验。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Unwrite: Deleting Records from Linear Attention Memory without Replay，固定 v1](https://arxiv.org/abs/2612.04321v1)；[PDF](https://arxiv.org/pdf/2612.04321v1) |
| 公司 / 作者机构 | Yihao Qiao：New York University；Sihao Hu：Georgia Institute of Technology，固定 v1 首页 byline |
| 原始首次公开日期 | **2026-12-02 18:47:33 UTC**，arXiv v1；PDF 封面 2026-12-3 是文档日期，不改写首发 |
| 原作者开源代码 | [yihao-qiao/Unwrite](https://github.com/yihao-qiao/Unwrite)，MIT；本轮仓库版本 `7690c408844eb132aae460dfd0c65280f2156b21`，模型与数据另有许可证，未下载 |
| 本地 Adapter / 方法键 | `adapter: null`；方法键 `unwrite`（域限定身份 `foundation-models:unwrite`）；不接 Evolve |
| 本地复现代码目录 | `src/auto_research/foundation_models/unwrite.py`；`tests/test_unwrite.py` |

## 原始论文总结

### 背景与主要改动

线性 attention 把历史写进固定矩阵，不能像 softmax KV 那样直接移除一段 token 的独立槽位。只保存纪录结束时的差分，再减去或沿事实路径的转移传播，会漏掉纪录对后续 token 的 key、value 和 gate 的影响。Unwrite 在纪录开始时复制状态，反事实行跳过该纪录，随后用**同一模型的完整前向**读取每个后缀 token，使它自己的隐状态决定后续写入。删除时读取的是一直推进的差分，不是一次冻结的线性传播。

```mermaid
flowchart LR
 A[纪录前状态] --> P[事实行读取纪录]
 A --> C[反事实行跳过纪录]
 P --> F[后缀每个token各自执行同一F]
 C --> F
 F --> R[纪录末及每k步压缩反事实减事实]
 R --> D[删除时加差分并恢复反事实卷积缓存]
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 2：时间轴、双路前向和低秩差分](assets/paper-figure-06.png)](https://arxiv.org/pdf/2612.04321v1#page=6)

固定 v1 第 6 页 Figure 2 及完整图注，直接渲染整页并目视核验，未改科学内容。[来源与 SHA256](assets/provenance.json)。版权归原作者；不是本地模型能力证据。
<!-- paper-figure:end -->

### 核心公式

以 $M^+$ 表示读过纪录的全模型状态，$\widehat M$ 表示纪录前状态启动、跳过纪录的行。每个后缀 token：

$$
M_t^+=F_{x_t}(M_{t-1}^+),\qquad
\widehat M_t=F_{x_t}(\widehat M_{t-1}),\qquad
D_t=\widehat M_t-M_t^+.
$$

在纪录结束和每 $k$ 个后缀 token 后，对每 head 的矩阵独立执行：

$$
\widehat M_t\leftarrow M_t^++P_r(\widehat M_t-M_t^+),\qquad
M_T^{\mathrm{delete}}=M_T^++P_r(\widehat M_T-M_T^+).
$$

$P_r$ 使用 oversampling=8、两次 power iteration 的 randomized range finder，再在子空间内精确截断；本地用等价小 SVD，而非作者的 Gram 特征分解。满秩直接保留原矩阵。短卷积缓存不截断。若删除不在压缩网格，先补一次压缩；删除本身不重新前向。

纯递归、单条首次删除、无截断时等于回放。混合 attention 的后缀 KV 仍可能受污染，本地**不实现**该路径。独立追踪多纪录时删除一个差分会加到每行，使其余差分不变；第 56 页证明明确指出，后续删除漏掉交互项，即使满秩也不保证等于联合回放。

### 论文离线与线上效果

作者在 GLA 340M、GDN 340M/1.3B 上报告接近 replay 的回答与较低 collateral damage；GDN 1.3B 删除约 1.4 ms、相对 checkpoint replay 最高 739 倍。它把工作前置到读取过程，并非总计算免费；Appendix F 在相同 chunk 下，一条纪录的读取约为普通读取的 1.5 倍（k=64）或 1.3 倍（k=256）。这些是作者测量，非本地 CPU 延迟。未报告生产线上 A/B。

## 本地复现

### 数据协议与代码映射

`RecurrentState` 保存各 head/layer 矩阵和未压缩缓存；`UnwriteTracker.begin_record/advance/end_record/delete` 实际执行跳过、双路逐 token 前向、纪录末/周期截断和全行 rebase；`randomized_truncation` 保留原文 range-finder 参数。CPU 为便于审查逐行调用同一个确定性 F，不声称作者批量 GPU 实现的吞吐。活跃行与工作区仍是 dense，不能仅凭因子存储声称总内存低秩。

被测 F 是两层真实非线性小递归更新，第二层的 gate/write 依赖各自状态；不读取 gold 答案或计划，不替代预训练模型。回放只用于隔离评估参照，绝不喂给被测前向。调用者必须把前向所需的全部纯递归状态放进对象；没有 tokenizer、checkpoint importer、学习型删改器或 hybrid cache。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.unwrite import diagnostic; print(diagnostic(42, device="cpu"))'
PYTHONPATH=src python -m pytest tests/test_unwrite.py -q
```

### 结果、负控与边界

21 项单测通过，检查满秩单删与独立回放一致、事实路径传播遗漏 forcing 的反例、冻结纪录末减法失败、纪录末/每 k 步/删除前压缩、缓存不截断、删除无前向、多纪录 rebase 但二次删除不等于联合回放，以及非法 rank、设备、状态形状和生命周期拒绝。[CPU seeds 42/43/44 结构化机制指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码 `0520159e2af04a547fd293ee403cb61e87bcb5a7` 与统一执行回执；只支持 L1 数值机制，不是模型遗忘、任务保留或 Agent 能力分数，不把整批七组件耗时当作本方法延迟。

### 同主题比较与边界

实读同属 `context-and-state` 的 [Integral DeltaNet 中英正文](../2611.32063-integral-deltanet/README.md)。Integral 保留 fast delta 并积分其历史，学习门决定读取两个时间尺度；Unwrite 不设计更强记忆模型，而在同一既定 F 旁边维持“从没读过纪录”的轨迹。历史积分不是反事实，第二份状态也不会自动具备删除语义；两篇 L1 不能比较语言能力。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**，终态 `not_reproduced_high_cost`。作者 matrix 涵盖 GLA/GDN 340M、GDN 1.3B、Qwen3.5 4B/9B、TOFU 与 KVEraser 上的多方法、rank/interval、1K–16K 后缀、保留/删除与成本扫描。Appendix F 还要求 warmup、同步计时及 5/20 次重复，GPU 全 float32、禁 TF32；本轮只有单 A100/A30 或 Mac，不下载模型/数据，不为估价探跑。没有本地完整耗时估算或 GPU 结果，保持不自动重试、不自动排队、不 Evolve 晋级。

### 原文审读与来源

实读固定 v1 首页、§3–4、Figure 2、Appendix F 第 53 页成本、末页单删与多删证明，以及作者 `truncate_rows/truncate_worlds/settle` 源码。论文 SHA256 `91fae500a4497a63d8d066b3c813c2d9902902de93f54fe0ea2d653bfcd467b7`；不是全模型实验逐项复验。
