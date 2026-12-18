# DCDN：同时学习乘积与比值交叉

[English](README-en.md)

> CPU L1，DCDN：同时学习乘积与比值交叉 的固定机制诊断。完整实验成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2611.27514v1) · [PDF v1](https://arxiv.org/pdf/2611.27514v1) |
| 公司或作者机构 | Mikhail Trapeznikov, AI VK / Lomonosov Moscow State University；相关机构：AI VK, Lomonosov Moscow State University |
| 原始发布日期 | **2026-11-20 12:06:35 UTC** (arXiv v1)，审查固定 v1 2026-11-20 12:06:35 UTC |
| 原作者代码 | [作者公开代码](https://github.com/rw404/DCDN/tree/fcc5926db2a7a4ca1683340e4d4bc930b7d29ccb)，已核固定提交与源码树。 |
| 本地 adapter / key | `adapter: null`, `dcdn-cross`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/cross_division.py` · `tests/test_dec18_review_supplement.py` |

## 原始论文总结

### 背景与主要改动

工业 ranker 预先生成大量比值会放宽输入维数。DCDN 在 DCNv2 的显式乘积交叉上新增原始输入倒数分支。

~~~mermaid
flowchart LR
    A["原始与当前特征"] --> B["两路仿射投影"]
    B["两路仿射投影"] --> C["乘积与受掩码倒数"]
    C["乘积与受掩码倒数"] --> D["残差相加"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2611.27514v1#page=3)，版权归原作者所有。Figure 1，PDF 第 3 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
x_{l+1}=x_l+x_0\odot(W_lx_l+b_l)+m\odot\rho_\epsilon(x_0)\odot(\widetilde W_lx_l+\widetilde b_l),\quad \rho_\epsilon(x)=\mathrm{sgn}(x)/\max(|x|,\epsilon).
$$

Eq. 3 保留原始锚点并递归叠加，实践只在合法分母维启用倒数，epsilon=.01。零的 sign 为零。理想 Laurent 指数界假设各输入非零且未截断。

### 论文离线与线上效果

§6.3 和 Table 6 两周生产对照报告点赞 +3.25%、分享 +16.26%、观看时间 +0.33%、全屏点击 +0.38%、展示视频 -0.24%；移除人工比值输入后特征数减少 40.1%。

## 本地复现与边界

### 数据协议与代码映射

NumPy 双支路按给定权重执行 Eq. 3，负控覆盖正负分母、零、近零、分母掩码与残差。没有训练 ranker、上线或 fused Triton 性能验证。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cross_division import diagnostic; print(diagnostic(42, device="cpu"))'
```


### 结果、负控与边界

42、43、44 三种子控制项全部通过。

| 种子 42 指标 | 实际值 |
| --- | --- |
| `positive_ratio` | 2.16093407 |

product、ratio、signed_clamp、denominator_mask、zero_weights_residual.

[三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

四个公开排序数据集、容量/完整特征对照、A100 训练及 VK 私有多任务排名的两周线上实验。 完整实验成本过高，不复现（审查 DONE）。

### 同主题比较与边界

DCN-V2 通过低秩专家显式交叉产生普通多项式项；DCDN 增加原始锚点的受控负幂，能直接产生 x_a/x_b。 [同主题参照](../../reproductions/2008.13535-dcn-v2/README.md)。
