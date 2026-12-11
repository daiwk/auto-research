# Cox-OPD 的轨迹生存权重

> 本地 CPU L1 计算固定 rollout 的生存权重和裁剪目标。完整训练和评测矩阵成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Match While Alive，固定 v2](https://arxiv.org/abs/2612.12553v2) · [正文](https://arxiv.org/html/2612.12553v2) |
| 公司 / 作者机构 | 一作 Xinyang Liu 署名 The University of Texas at Austin 和 Microsoft，合作者另署 Georgia Institute of Technology |
| 首次公开日期 | **2026-12-08 06:29:59 UTC**，arXiv v1。12 月 9 日公告，v2 于 12 月 9 日 19:15:14 UTC 提交并在 12 月 11 日公告 |
| 原作者代码 | [TrajMatchingAlive，固定仓库提交](https://github.com/xinyangATK/TrajMatchingAlive/tree/7a9bdf89aeb6a7b81918e4c96617a1082184dea4)，代码 MIT 许可 |
| 本地 adapter / key | `adapter: null`，方法键 `cox-opd`，CPU L1 |
| 本地复现代码目录 | `src/auto_research/post_training/cox_opd.py` · `tests/test_cox_opd.py` |

## 原始论文总结

### 背景与主要改动

标准 on-policy distillation 沿学生采样轨迹逐词元从教师取分。论文将教师匹配的有效期建模为潜在寿命，按每个词元之前累计的风险分配信用。学生生成整条轨迹之后才计算权重，实际长度决定基线风险。作者用另行采样的教师延续检验权重和可恢复性之间的关系，训练权重本身只使用缓存分数。

```mermaid
flowchart LR
  A[已生成的学生轨迹与缓存对数概率] --> B[单侧软拒绝分数]
  A --> C[实际长度决定深度基线]
  B --> D[比例风险]
  C --> D
  D --> E[仅累积当前词元之前的风险]
  E --> F[固定生存权重缩放优势]
  F --> G[裁剪的策略更新目标]
```

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v2 Figure 2 生存权重和教师可恢复性](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.12553v2#page=5)

图片来自[原论文](https://arxiv.org/pdf/2612.12553v2#page=5)第 5 页，裁切保留 Figure 2 和完整图注。版权归原作者所有，原论文采用 CC BY 4.0。[来源指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

令 $\ell_t$ 为快照学生与教师在已采样词元上的对数概率差，$L$ 为实际长度。式（8）、（10）、（11）和式（6）给出

$$
\delta_t=[1-e^{-\ell_t}]_+,
\qquad S_0(k)=1-(k/L)^p,
\qquad \lambda_0(k)=-\log S_0(k)+\log S_0(k-1),
$$

$$
w_t=\exp\left(-\sum_{k<t}\lambda_0(k)e^{\beta\delta_k}\right),
\qquad \widehat A_t=-w_t\ell_t.
$$

前缀求和排除当前位置，首词元权重为 1。末词元也不使用端点 $S_0(L)=0$。设 $\beta=0$ 只关闭内容偏差的增幅，仍保留深度基线。vanilla OPD 的单位权重要令风险为零。

### 论文离线与线上效果

固定 v2 Table 1 的 Qwen3-4B 学生从 30B-A3B 教师蒸馏时，六项离线基准平均为 59.08，vanilla OPD 为 57.26。§5.1 和附录 B 的数学评测使用 mean@32，代码使用每题四响应估计 pass@1。报告未给出生产 A/B。

## 本地复现

### 数据协议与代码映射

`survival_credit` 接收单条完成轨迹的有限对数概率差，向量不含提示或补齐。以对数空间合成风险，保留极小基线在放大前的数值。按附录 B.4，`clipped_rollout_loss` 用调用方提供的新旧策略比和上述固定优势，计算每条轨迹式（3）的负裁剪和。调用方可按自己的批协议对轨迹取平均。

```bash
PYTHONPATH=src python -c 'from auto_research.post_training.cox_opd import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

[三种子指标](metrics/component-cpu-seeds42-44.json)以短合成向量对照直接前缀求和及两支裁剪，检查首尾词元、尾部偏差与零敏感度。没有生成轨迹、教师续写、梯度更新、基准评测或 Evolve。作者 §5.1 使用 0.6B、1.7B、4B 学生与最多 30B-A3B 教师、57K 数学题及 25K 代码题，每更新 1,024 条响应，响应最多 16,384 token。上游 rollout 默认张量并行 4 卡。单 A100/A30 或 Mac 下完整多臂矩阵成本过高，不复现（审查 DONE）。

### 同主题比较与边界

[ReActOPSD](../2612.07712-react-opsd/README.md) 在通过校验的自生成标记处为教师附加局部提示，并按提示前后的分差决定贡献。Cox-OPD 对既有教师得分使用历史风险，影响同一 rollout 的后续位置。两者改动的分别是教师获取上下文的协议与已有分数的信用分配。
