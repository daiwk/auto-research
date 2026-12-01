# SeeSE3：冻结视觉特征能否支持相机运动的局部线性结构

[English](README-en.md)

> CPU L1 核心数值探针；实际训练小型Siamese Poincaré adapter，但不提取视觉模型特征，不证明视觉模型涌现了三维空间。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [SeeSE3: Emergence of 3D Space in Vision Features](https://arxiv.org/abs/2607.14228v1)；[固定全文](https://arxiv.org/html/2607.14228v1) |
| 公司/作者机构 | Caroline Chen等七位作者均Google DeepMind，按固定v1首页核验 |
| 原始首次公开日期 | 2026-07-15 18:00:31 UTC，arXiv v1；2026-11-30官方仓库新发布，不是新论文首发 |
| 原作者开源代码 | [google-deepmind/seese3](https://github.com/google-deepmind/seese3)，本轮核验初始commit `27978a6f0c92296dbeb0e938ad91dec4fd3cab1e`，2026-11-30 11:04:39 UTC |
| 本地 Adapter / 方法键 | `seese3`；无注册Adapter、无Evolve集成 |
| 本地复现代码目录 | [foundation_models/](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models)，模块 `seese3.py` |

## 原始论文总结

### 背景与主要改动

论文区分“相近视角的特征也相近”和“特征差可线性还原相机运动”。M1比较视觉与pose邻域；M2估计内在维度；M3对原始特征差做线性读出；M4先用共享非线性投影解缠，再用无偏置线性层读出6DoF。本文不把深度回归或一个非线性pair网络误当成特征空间本身的线性结构。

~~~mermaid
flowchart LR
 I[静态场景图像] --> F[冻结视觉encoder]
 F --> Z[逐帧特征]
 Z --> K[M1邻域比较]
 P[相机到世界pose] --> K
 Z --> S[共享phi分别投影]
 S --> D[投影特征之差]
 D --> W[无bias线性W]
 P --> L[body-frame SE3 log]
 L --> T[训练MSE]
 W --> T
 W --> N[伪逆latent navigation]
~~~

<!-- paper-figure:start -->
### 原论文关键图

[![SeeSE3固定v1 Figure 1：特征空间与相机运动](assets/paper-figure-01.png)](https://arxiv.org/html/2607.14228v1/figures/teaser_v2.png)

> 固定v1原始HTML图。PDF图像stream渲染失败，因此使用可核的原HTML资源，不用空白截图替代。[来源与SHA256](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2607.14228v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

$$
\xi_{ab}=\log(P_a^{-1}P_b)^\vee,\quad
\hat\xi_{ab}=W[\phi(z_b)-\phi(z_a)],\quad
g_{next}=g+W^\dagger\Delta P.
$$

pose为camera-to-world，目标是body-frame。SE(3) log中的平移twist是V(ω)⁻¹t，不是直接拼接t和旋转向量；旋转/平移耦合在较大运动时不能省。局部Lie代数可加结构不等于SE(3)全局群同构。伪逆只恢复W行空间投影，rank不足或单位不一致时不保证到达目标pose。

**原文与释码坐标冲突**：固定v1 Eq1写Pa⁻¹Pb及完整SE3 log；官方初始commit的geometry.py::pair_pose_deltas却调用Pb⁻¹Pa，pose_delta_6d直接拼接原始t与SO3 log。当前本地明确实现论文Eq1，不宣称与这份upstream数值一致；测试保留反方向和旋转耦合反例。此差异也阻止把作者报表当成本地相同协议结果。

M1在单个有序scene/window内，对视觉特征和9D world pose（平移及旋转前两列）分别zscore；视觉用cosine邻域、pose用Euclidean邻域，排除采样序列±10位置，计算每帧共享k近邻比例再平均。不是跨scene混合邻居。M4为Linear(d,64)→LayerNorm→GELU→Linear(64,20)，共享phi后差分，再接无bias20→6；AdamW、lr1e−3、wd1e−2、10epochs、batch512、clip1。训练target归一化只fit train。

### 论文离线与线上效果

固定v1 Table3的DINOv2 inverse-Poincaré Hit@0.5为0.741，Identity为0.523；但更低回归MSE不保证更好物理邻域检索。不同scene数据质量差异明显，未报告线上A/B。后来释码文档还报告多seed波动及更大跨房规模，不能混写成固定v1同一实验。

## 本地复现

### 数据协议与代码映射

`relative_twists`执行完整SE3 log；`mutual_neighborhood`实现单scene M1；`PoincareAdapter/train_adapter`实际共享非线性投影训练，`inverse_poincare_step`执行伪逆步。train/validation/test帧集合互斥，best epoch只看validation；相对论文某些test-selected sweep明确改用本库隔离合同。没有M2、多encoder/层扫描、图像下载、ScanNet处理或视觉embedding提取。调用者提供的合成feature不能冒充DINO/V-JEPA/DUSt3R输出。

```bash
PYTHONPATH=src python -c 'from auto_research.foundation_models.seese3 import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

测试含近零/近π旋转、非零平移耦合、全局世界坐标变换不变性、共享Siamese反对称性、非法pose与split泄漏拒绝、真实梯度更新和rank不足伪逆反例。诊断只在显式合成特征上检查机制，不称作自然视觉几何能力。CPU-only拒CUDA/MPS，无Evolve晋级；正式三seed记录由统一执行器生成。

### 同主题比较与边界

[CascadeJEPA](../2611.22686-cascadejepa/README.md)改变视觉预训练目标，用空间耦合预测改善表征；SeeSE3冻结已有encoder，检查其几何可读出性并训练小探针。探针读出提高并不证明backbone已经被改善，不能把二者损失或局部R²直接比较成能力排名。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。作者仓库REPRODUCE.md估算5dataset全矩阵250–300 A100 GPU-h，M1约15h、全层M4 stride约40h，跨房约12.5h；数据含需申请的ScanNet和多种非商用条款。是作者单GPU等价估算，不是本地实测。资源仅单A100/A30或Mac；不下载数据/encoder，不探跑，不自动重试。CPU小探针虽可负担，不能替代完整视觉证据。

### 结构化本地指标

[三seed CPU机制指标](metrics/component-cpu-seeds42-44.json)绑定本批最终冻结源码与原始执行；仅L1诊断，不是模型能力、GPU评测或Evolve晋级证据。
