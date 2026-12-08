# 函数坐标终点预测

> 本地 CPU L1 实现论文式（1）–（3）。给定此前训练运行的对齐 logits，用与当前模型相近的运行估计后续变化。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文 | [Predicting Final Model Behavior with Function Coordinates is Feasible，固定 v1](https://arxiv.org/abs/2612.07984v1) · [正文](https://arxiv.org/html/2612.07984v1) |
| 公司 / 机构 | 一作 George Stoica 署名 Georgia Institute of Technology 和 University of Washington。固定首页还列有 UC Irvine |
| 首次公开日期 | **2026-12-04 18:59:56 UTC**，arXiv v1。cs.LG 公告为 12 月 7 日 |
| 原作者代码 | [公开 MIT 源码](https://github.com/gstoica27/PredictingModelBehavior/tree/bcc98a490cdac1a74c5b03e11994745d3f06da9e)，包含探针代码、合成示例 notebook 和运行清单 |
| 本地 adapter / key | `adapter: null`，方法键 `function-coordinate-forecast` |
| 本地复现代码目录 | `src/auto_research/foundation_models/function_coordinate_forecast.py` · `tests/test_function_coordinate_forecast.py` |

## 原始论文总结

### 背景与主要改动

论文预测目标模型最终对每个固定样本的类别分布。每个 checkpoint 按相同样本和类别顺序产生坐标，历史池保存同训练比例和终点两份坐标。Delta estimator 依据整个矩阵的距离给每个历史运行一个权重，从当前目标坐标出发，加上历史剩余位移的加权组合。论文还做了因果 EMA，并只在已完成历史运行上选择平滑系数和权重困惑度。

```mermaid
flowchart LR
  P[历史同阶段 logits] --> C[按样本转到函数坐标]
  O[目标已观察 logits] --> C
  C --> W[全矩阵距离和困惑度约束]
  P --> D[历史剩余位移]
  E[历史终点 logits] --> D
  W --> F[加权位移加回目标坐标]
  D --> F
  F --> S[逐行 softmax 得到类别分布]
```

<!-- paper-figure:start -->
### 原论文关键图

[![Figure 2：同架构与数据条件下的终点分布预测](assets/paper-figure-01.png)](https://arxiv.org/pdf/2612.07984v1#page=6)

图片来自[原论文](https://arxiv.org/pdf/2612.07984v1#page=6)第 6 页，保留 Figure 2 和完整图注。版权归原作者所有，论文为 CC BY 4.0。[来源与指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

每行的中心化对数比为 $\operatorname{clr}(p)_c=\log p_c-\operatorname{mean}_k\log p_k$，等价于对 logits 做逐行中心化。令 $O_f$ 表示训练比例 $f$ 的坐标：

$$
d_j=\|O_f^{(h)}-O_f^{(j)}\|_2,\quad
w_j=\frac{\exp(-d_j/\tau)}{\sum_i\exp(-d_i/\tau)},\quad
\exp\bigl(-\sum_j w_j\log w_j\bigr)=P.
$$

$$
\widehat O_1^{(h)}=O_f^{(h)}+\sum_j w_j\bigl(O_1^{(j)}-O_f^{(j)}\bigr).
$$

距离按整个对齐矩阵计算，给定运行权重用于所有样本和类别。最后逐行做 softmax，把坐标还原为分布。

### 论文离线与线上效果

Figure 2 的同架构、同数据实验在已观察 20% 训练时报告约 0.5–0.7 nats 的终点至预测 KL，直接用已观察 checkpoint 为约 1.8–2.1 nats。Figure 3 的 DataComp 1B 小架构预测大架构条件约为 0.7–1.1 nats。论文未报告生产线上 A/B。作者仓库还纠正了 v1 的混淆矩阵描述，实际把整个矩阵归一至总和 1。原实验留出集合各类样本数量相同，因此这一写法与逐行 TV 的等权平均一致。

## 本地复现

### 数据协议与代码映射

`forecast_endpoint` 只收目标已观察 logits、历史已对齐的同阶段和终点 logits，以及外部冻结的困惑度。调用方须在整个历史池排除目标运行，数组本身无法核对运行身份。使用 CLR、欧氏距离、温度二分、加权位移和 softmax。最近有 $k$ 个并列时，最小困惑度为 $k$。最大困惑度为运行数，对应均匀权重。函数拒绝区间外的设置。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.function_coordinate_forecast import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

[三种子指标](metrics/component-cpu-seeds42-44.json)使用四条合成历史运行和五个样本，验证已知共同位移和权重困惑度。专项测试还覆盖不同位移、温度两端、并列、行偏移、饱和 logits 和三个类别同时达到 float64 上界的中心化。完整 EMA、检查点匹配、池内留一选参、真实 ImageNet 或混淆矩阵评估均未执行。目标终点不进入估计器。作者使用 1,061 次 CLIP 预训练运行、15,500 余 checkpoint、13 种 ViT 配置和三个训练语料，作者仓库称完整 logits 达数 TB。本轮单卡或 Mac 预算只覆盖 CPU 小数组诊断。未下载权重和训练数据，未调用模型 API，也未接入 Evolve。

### 同主题比较与边界

[Universal Scaling](../2611.35517-universal-scaling/README.md)在固定尺度族里拟合归一化轨迹、时间偏移和终点幂律。本文使用已完成运行的剩余位移估计每个样本的终点类别分布。前者可预测曲线上多个时间点，后者允许在终点分布上计算不同指标。两者均需隔离目标运行，预测单位和输入约束各不相同。
