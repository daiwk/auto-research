# Meta DeFormer：多音轨潜表示和存在感知正则

[English](README-en.md)

> CPU L1：给定音轨和 mel 功率的有轨混音、空轨泄漏及已给解码器的加性聚合。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.27220v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.27220v1) · [HTML 正文](https://arxiv.org/html/2612.27220v1) |
| 公司 / 作者机构 | 一作 Or Tal 署 FAIR at Meta / The Hebrew University of Jerusalem；机构：Meta、The Hebrew University of Jerusalem |
| 首次公开日期 | **2026-12-16 18:59:00 UTC**，arXiv v1，2026-12-17 公告 |
| 原作者代码 | [公开作者代码](https://github.com/facebookresearch/DeFormer/tree/5adac7a7b51dab825457565a207fcfaae3d838cd)。公开仓库创建于 2026-12-15T16:28:11Z，固定源码与 README 已核。 |
| 本地 adapter / key | `adapter: null`, `deformer`, CPU L1 |
| 本地复现代码 | `src/auto_research/multimodal_models/deformer_losses.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

音乐拆分不只包括 bass、drums、vocals 和 other。DeFormer 把原先的四轨捷径扩张到十二类音轨，在 bottleneck 构造每轨潜表示并用 Fusion 与 De-Mix 在解码时交互。训练时每首曲目只包含部分目标轨，稀少乐器既容易输出静音，也容易成为残差泄漏位置。

~~~mermaid
flowchart LR
    A["混合音频 STFT"] --> B["共享编码及每轨潜表示"]
    B["共享编码及每轨潜表示"] --> C["De-Mix 与 Fusion"]
    C["De-Mix 与 Fusion"] --> D["有轨重混与空轨正则"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 3](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.27220v1#page=5)，版权归原作者所有。Figure 3，PDF 第 5 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
\hat\omega=\sum_{i\in\mathcal P}\hat\omega_i,\quad
\mathcal L_{abs}=\frac{\alpha_{abs}}{|\mathcal A|}\sum_{j\in\mathcal A}
\frac{\|P_{1024}(\hat\omega_j)\|_1}{\|P_{1024}(\omega)\|_1},
$$

$$
\hat\omega_\Sigma=\frac1{|\mathcal P|}\sum_{i\in\mathcal P}\operatorname{Dec}_i\left(\sum_{j\in\mathcal P}z_j\right).
$$

§4.3.2 Eq. (6)–(8) 用在场 stem 集合 P 重混，空轨集合 A 的 mel 功率（1024、64 bands）相对总混音能量平均；加性分支将同一在场潜表示总和交给各在场解码器后取平均。原文完整损失还包含三种重建项、相对梯度平衡和对抗 refinement。

### 论文离线与线上效果

§5 Table 1 中十二类 internal 评测 cSDR 汇总，DeFormer 6.59 dB、adv FT 后 6.98 dB，BS-RoFormer 5.53 dB；MoisesDB 十一可评分类型分别为 4.40、4.61、3.82 dB。internal artist-disjoint，MoisesDB 未参与选型。均为作者音轨分离结果，未报告生产 A/B。

## 本地复现与边界

### 数据协议与代码映射

`remix_waveforms` 按布尔 mask 加和已估计音轨。`absent_mel_leakage` 直接接收已计算的非负 mel 功率数组和混音功率，全在场时空轨项为零；有空轨时要求非零混音能量。`latent_additive_waveform` 给每个在场解码器同一个潜总和，平均其输出。FFT/mel 变换、训练 decoder、分离 backbone 与完整平衡目标不在实现范围。

```bash
PYTHONPATH=src python -c 'from auto_research.multimodal_models.deformer_losses import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

用两个在场槽和一个高幅不在场槽检查重混排除；空轨功率是混音的四分之一、权重 2 时损失 0.5。人工给定的两条线性解码映射用来验证在场潜变量总和与平均顺序，所有输入都是合成数组。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

Appendix E 报 156M 参数、150,000 次更新、batch 256 和四秒切片，训练日志约 11,000 H100 GPU-hours，另有 50,000 步对抗微调。官方仓库给模型与评测配置，完整训练含内部数据。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

GSLM2 的多流离散语音单元把不同语音层变化对齐并分流打分。DeFormer 的流对应音源的连续潜变量，并在解码时控制重混和空槽能量。前者的 score mask 处理时间事件，后者的 presence mask 处理目标音轨。 [同主题参照](../2611.01143-gslm2/README.md).
