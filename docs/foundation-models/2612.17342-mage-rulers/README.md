# MAGE 用偶遇的尺子估计真实尺度

> 本地 CPU L1 计算给定尺寸证据的对数似然与固定网格尺度。完整深度数据生产、训练和评测成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [固定 v1](https://arxiv.org/abs/2612.17342v1) · [正文](https://arxiv.org/html/2612.17342v1) |
| 公司 / 作者机构 | 一作 Guangzhao He 署名 Google DeepMind 与 Cornell University |
| 首次公开日期 | **2026-12-10 18:59:54 UTC**，arXiv v1，cs.CV 于 12 月 11 日公告 |
| 原作者源码 | 截至 2026-12-14 未找到公开实现。[作者项目页](https://guangzhaohe.com/mage/) 的 Code 按钮仍是占位链接 |
| 本地 adapter / key | `adapter: null`，`mage-rulers`，CPU L1 |
| 本地复现代码目录 | `src/auto_research/foundation_models/mage_rulers.py` · `tests/test_dec14_mage_rulers.py` |

## 原始论文总结

### 背景与主要改动

相对三维重建能恢复几何关系，却无法单凭投影判断一个场景的绝对尺寸。论文寻找画面中具有已知尺寸、已知尺寸分布或可采样尺寸的物体，测出其相对长度，再把彼此兼容的物理尺寸作为尺度证据。第一条流水线从图像或视频得到尺度标签，第二条用这些标签训练单目估计器。

~~~mermaid
flowchart LR
    A[检测可以量尺寸的物体] --> B[测出相对长度并检索物理尺寸]
    B --> C[筛去不一致的观测]
    C --> D[累加保留维度的对数似然]
    D --> E[估计共享尺度]
    E --> F[生成深度标签供尺度分支训练]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![固定 v1 Figure 2，物理尺寸先验与统一尺度](assets/paper-figure-01.png)](https://arxiv.org/html/2612.17342v1#S2.F2)

图片来自[原论文](https://arxiv.org/html/2612.17342v1#S2.F2) Figure 2，版权归原作者所有。原图说明见论文。[固定 HTML 和原 PNG 指纹](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

一个保留维度的相对长度是 $y_i$，物理尺寸在对数空间的密度是 $q_i$。设 $\theta=\log s$。固定 v1 式（1）–（5）与附录 A.1.4 给出均匀对数先验下的对数似然

$$
\ell(\theta)=\sum_i \log \widetilde q_i(\theta+\log y_i).
$$

已知尺寸使用自由度 4 的 Student t，多个候选尺寸使用等权混合。已知统计分布使用对数空间的高斯。若只有 $M$ 个同类尺寸样本，则用样本对数均值和自由度 $M-1$，内在尺度平方是样本方差乘以 $1+1/M$。附录按平方和开根号将每个分布的内在尺度与 0.08 测量噪声、像素段端点项 $\sqrt{2}/l_i$ 合并。不同物体的保留维度在给定尺度后按条件独立处理。

### 论文离线与线上效果

固定 v1 Table 2 单独报告 4,108 张评测图像中模型接受的 291 张（7.1%）。在同一子集，论文方法 AbsRel 为 6.60%，MoGe-2 为 11.13%；全量含回退为 13.93% 对 14.36%。附录 B.5 还展示所有尺子共同偏小的失败样例，说明一致性可与系统误差共存。正文与应用附录给出离线和定性证据，未报告生产 A/B。

## 本地复现

### 数据协议与代码映射

`Ruler` 表示经过筛选、同一物体重复测量已合并的尺寸。输入相对长度、像素跨度和尺寸先验。`scale_log_likelihood` 计算逐项加宽的对数密度，再以对数空间的等权混合与加法组合。`grid_scale` 在原文从 $10^{-3}$ 到 $10^3$ 的 6,001 点对数网格上取最大值。上游的检测、先验检索、RANSAC 和下游连续优化均在此接口之外。

~~~bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.mage_rulers import diagnostic; print(diagnostic(42, device="cpu"))'
~~~

### 结果、负控与成本

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)用合成观测核对共同峰值、短像素段更平的似然和样本先验自由度。全模型使用约 230 万短片构建 10 万帧标签，附录 A.3 报告 8 张 B40 和 1,700 个优化步；A.4 的单目评估平均每图调用 Gemini 74 次。按单张 A100/A30 或 Mac 预算，完整数据生成、训练和多基准评测成本过高，不复现（审查 DONE）。

### 同主题比较与边界

[SCALE4D](../2611.35119-scale4d/README.md)在共享多视角特征里编码已标定相机的平移尺度，并自训练无相机学生。MAGE 在已经得到相对三维结果之后，才用物体尺寸先验估计一个全局比例。前者的物理尺度证据来自相机与训练目标，后者的局部数值核来自保留尺子的米制尺寸分布。
