# Memryoshka：让视频证据逐渐变粗，而非一次删除

[English](README-en.md)

> **复现级别：CPU L1 核心机制诊断。** 只执行给定数值的渐进编码和价格分配；没有视觉编码器、视频问答或模型能力结果。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Memryoshka: Adaptive-Fidelity Video Memory for Streaming VLMs](https://arxiv.org/abs/2611.35456v1) |
| 公司/作者机构 | 一作 Ahmadreza Jeddi：University of Toronto / Vector Institute / University Health Network；合作机构含 UBC、Stanford、Waterloo、Samsung AI Center Toronto、York、NVIDIA |
| 原始首次公开日期 | 2026-11-26 03:06:29 UTC（v1）；本轮11月30日新捕获，不是11月30日首发 |
| 原作者开源代码 | 截至2026-11-30，固定v1与[项目页](https://armenjeddi.github.io/memryoshka/)未找到可核实的作者方法源码；项目演示不是已发布完整实现的证据 |
| 本地 Adapter / 方法键 | `memryoshka`；无注册Adapter、无Evolve集成 |
| 本地复现代码目录 | [`src/auto_research/foundation_models/`](https://github.com/daiwk/auto-research/tree/main/src/auto_research/foundation_models/)，模块 `memryoshka.py` |

## 原始论文总结

### 背景与主要改动

流式视频中，未来问题未知，存储预算与问答读出预算也不同。Memryoshka先把视觉token投影到固定PCA基，做可截断的嵌套编码；共享bit价格同时决定保留哪些帧、哪些token及其精度。涨价只截断或删除旧码，不回看旧帧重新编码。问答时再由文本检索选择已保留证据。

```mermaid
flowchart LR
    V[已编码视觉token] --> P[PCA与8bit量化]
    P --> N[按方差增益排序的嵌套码]
    N --> W[共享价格写入器]
    W --> M[有预算的帧与token前缀]
    Q[问题 embedding] --> R[只读检索]
    M --> R --> D[解码已保存前缀]
    D --> L[冻结VLM回答]
```

<!-- paper-figure:start -->
### 原论文关键图

[![原论文 Figure 2：编码、写入与读出](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.35456v1#page=4)

> 原文 Figure 2，固定v1第4页裁图，非本地结果；版权归原作者。[提取与指纹](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

标准化坐标 $z=W^\top(v-\mu)/\sigma$；量化 $j=\operatorname{clip}(\lfloor256(z+3)/6\rfloor,0,255)$。第$p$个bit的期望收益为 $\sigma_k^2\gamma(p)$，按收益降序、再按分量/bit编号破平局。解码用Gaussian区间**条件均值**，外侧区间延伸到无穷；不是区间中点。第一bit收益为$2/\pi$。前缀值$e(r)$是已恢复PCA基内方差比例，不是问答正确概率。

写入选项最大化 $\alpha_i\nu_t(e(r)-e_0)-\theta(r+b_{tok})$；没有正剩余就丢弃，平局选短码。帧仅在token剩余总和严格大于$\theta\beta$时保留。旧码只允许不长于当前长度的选项。超预算时按附录A.2扩上界并做60次log-price二分，保留可行端与10%余量。

### 论文离线与线上效果

原文Table 1在7.2MB存储、1000位置读出下报告六基准均值59.7，Full-Memory同读出预算为59.4；另加4近期帧为62.0，不能混成同一配置。存储约千倍下降针对一小时视觉token的6.6GB参照，不是整机显存或端到端加速。未报告线上A/B。

## 本地复现

### 数据协议与代码映射

`ProgressiveCodec`读取显式PCA基、均值和标准差，执行真实量化bit序列、任意前缀截断与区间均值解码；`allocate_at_price`执行固定价token/frame判定；`fit_price`计算格式字节并涨价。importance和novelty是外部数值输入，不伪装为运行过视觉attention或LongCLIP。未实现检索reader、模型PCA拟合、完整memory文件读写或真实压缩部署。

预算算术包含24-bit token header、4152-bit frame信息、84-byte总header、4112-byte novelty buffer及每保留帧29-byte record。这里是论文格式大小计算，不是Python进程RAM或实际packed文件测量。

### 结果、负控与边界

[正式三seed指标](metrics/component-cpu-seeds42-44.json)来自源码commit `3f4482ef714cfd713362e4269367603c731c70b3` 的[统一CPU执行](../../research-audits/nov30-latest/raw-cpu.json)：seed42/43/44全部机制检查通过，教学格式大小均为4391bytes。9个CPU组件×3seed的总耗时为0.187439秒，**不是本篇单独耗时，也不是视频处理速度**。测试另独立枚举每个bit预算的最优分量分配、固定价格utility最优及平局；检验只截断、不复活、真实header余量与非有限输入拒绝。seed仅改变小数值fixture，不是独立问答实验。CPU-only，拒绝CUDA/MPS；无能力对比和Evolve晋级。

### 同主题比较与边界

[ViMoD](../../multimodal-models/2610.12060-vimod/README.md)保留原始Fine KV供TRACE在生成中回取；Memryoshka真正截去旧码bit，未保存部分不能再恢复。前者约束活动细节工作集，后者在未来问题未知时分配长期存储。不能把可恢复Fine KV当零成本，也不能把PCA期望误差最优说成QA最优。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。原文Qwen2.5-VL-7B、LongCLIP、L40S 48GB；PCA来自2000帧/504000token，评估六个长视频/流式基准，含30–140分钟LVBench与最长180分钟TimeScope及多预算/额外backbone矩阵。单A100/A30或Mac不承担此完整读取/生成矩阵。依据固定v1 §4、附录B/C/E；未估造总费用/时长。无模型/数据下载、不探跑、不自动重试。
