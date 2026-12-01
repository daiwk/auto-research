# PhyGDPO：用真实视频作组内胜者的物理偏好后训练

[English](README-en.md)

> `review_only`。2025 年首发、当前 v6 的固定稿审查；完整实验成本过高，不复现（审查 DONE）。没有视频生成、VLM 打分、LoRA/损失夹具、指标或 Evolve 算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [PhyGDPO: Physics-Aware Groupwise Direct Preference Optimization for Physically Consistent Text-to-Video Generation](https://arxiv.org/abs/2512.24551v6)；[固定 v6 全文](https://arxiv.org/html/2512.24551v6) |
| 公司 / 作者机构 | 一作 Yuanhao Cai：Meta Superintelligence Labs / Johns Hopkins；作者含 Meta BizAI、CUHK、Tencent Hunyuan。星号声明工作在 Meta MSL 完成，固定 PDF 首页核实 |
| 原始首次公开日期 | 2025-12-31 01:19:14 UTC；v6 更新 2026-11-29 05:46:29 UTC；不把 README 2026-01-04 新闻或本次修订当首次公开，也不声称完成所有版本差分 |
| 原作者开源代码 | [Open-PhyGDPO](https://github.com/caiyuanhao1998/Open-PhyGDPO)，默认 `master`，非 `main`；作者明确是公开数据/代码重新训练的版本，含 PhyAugPipe、DiffSynth-Studio；并非完整 Meta 内部管线 |
| 本地 Adapter / 稳定键 | `adapter: null`；`phygdpo`；无 operator |
| 本地复现代码目录 | 未建立；仅本目录文献审查 |

## 原始论文总结

### 背景与主要改动

生成视频的视觉质量高，并不保证身体运动或物体交互合理。PhyAugPipe 用 VLM CoT 筛选含物理交互的视频，再按动作簇和物理难度重采样。PhyGDPO 用真实视频作 winning case，多条生成视频作 losing group；以组式 Plackett–Luce 目标推导高效上界，结合 VLM 的语义/物理得分调权。LoRA-SR 在同一冻结 backbone 上切换参考/动作模式，省掉一份完整参考权重，不代表省掉参考前向。

```mermaid
flowchart LR
 V[原始真实视频] --> F[VLM筛选和动作簇重采样]
 F --> W[真实胜者视频]
 P[同prompt生成视频组] --> L[物理困难负例]
 W --> G[组式偏好上界]
 L --> G
 B[冻结backbone参考模式] --> G
 G --> A[仅更新LoRA动作模式]
```

<!-- paper-figure:start -->
### 原论文关键图

[![PhyGDPO Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2512.24551v6#page=3)

固定 v6 第 3 页 Figure 2，保留原图及完整图注，已目视核对；版权归作者，[来源指纹](assets/provenance.json)。VLM/数据链未在本地执行。
图片来自[原论文](https://arxiv.org/abs/2512.24551v6)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

### 核心公式

§2.2 Eq.4 组目标为 $L=\log(1+\sum_j\exp[\beta(f_l^j-f_w)])$，$f$ 为动作/参考 log-ratio。Eqs.6–8 先对时间采样作 Jensen 上界，再用 $0<\alpha_j\le1,\gamma_j\ge1/\alpha_j$ 推导可随机抽取单个负例的上界；这不是随意独立计算所有 pairwise DPO 的同一精确目标。

Eq.13 用真实 flow velocity 误差差值构成 margin，并由物理得分改变 $\alpha_j,\gamma_j$。Eq.14 的动作开关为 $Y=X(W+\mathbf1_{action}\,\alpha BA/r)^\top$。真实视频作为物理正确胜者是数据假设，不能把它理解成对每个视频语义、剪辑或所有物理属性的独立认证。

### 论文离线与线上效果

Table 1 的 VideoPhy2 overall：Wan2.1-14B 0.1288、PhyGDPO 0.1627；PhyGenBench 平均 0.40→0.55，但 material 子项不是全表最优。人类偏好表和在线 demo 不是生产流量 A/B。作者 README 另称方法用于 MovieGen/Muse Video/Gemini Omni Flash 后训练；这只是作者部署/采用声明，固定稿没有可提取的受控生产 A/B 流量、时长和量化 lift，不补造证据。

## 本地复现

### 数据协议与代码映射

只读固定论文与公开作者源码入口，不下载数据/权重、不生成视频、不接付费 VLM。没有用普通 sigmoid loss 或开关矩阵验证冒充已运行 PhyGDPO。

### 同主题比较与边界

已实读 [DPO](../2305.18290-dpo/README.md)。DPO 的单对相对 log-ratio 与 PhyGDPO 的多负例组概率/双上界不同；后者还需要带真实物理监督的视频数据与 flow 模型误差。仅复用一段二分类损失既不能验证数据假设，也不能验证物理生成。

### 完整实验与成本决定

§3 implementation details：Wan2.1-14B，8 H100 训练 6 天、10k steps、batch 8、480×832，LoRA rank/scale 48。先从 1M 视频对筛出 135k，再抽 17k prompts 多 seed 生成并用 VideoCon-Physics 打分；还有基线、消融与 image-to-video。仅主训练即作者报告 1152 GPU-hours（8×6×24 的配置算术，非本地测量）。单 A100/A30 或 Mac 不承接完整链，`not_reproduced_high_cost`、审查 DONE，不自动重试。1.3B 消融所报 25.3GB 显存不证明整个 campaign 成本可接受。

### 来源核对

固定 v6 PDF SHA256：`940a98f602fa297e86b2231fd2f0ce4737315f2a05b67e88a5f21f46b37cdd7a`。阅读 §2–3、Eqs.1–14、Tables 1–2、机构与 submission history；源码入口 `main` 404 后按官方仓库默认 `master` 纠正，不当作未开源。
