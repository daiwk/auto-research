# Apple Music：相关性门控的个性化排序

[English](README-en.md)

> CPU L1：近期历史均值、相关性门控、发现与播放次数信号。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.26242v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.26242v1) · [HTML 正文](https://arxiv.org/html/2612.26242v1) |
| 公司 / 作者机构 | 一作 Vishalaksh Aggarwal 署 Apple；机构：Apple |
| 首次公开日期 | **2026-12-16 09:47:33 UTC**，arXiv v1，2026-12-17 公告 |
| 原作者代码 | 截至 2026-12-18 固定论文及有界作者仓库检索未找到公开专用源码。 |
| 本地 adapter / key | `adapter: null`, `apple-music-gated`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/apple_music_gated.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

音乐搜索短查询常有多种合理意图。仅根据用户品味提升相似曲目可能压过关键词匹配。Apple Music 用冻结文本编码、音色和统计特征训练 query/item 双塔，将近期播放 item 向量均值作为轻量用户向量，候选随后经过相关性门控后再获得个性化增量。

~~~mermaid
flowchart LR
    A["近期播放向量"] --> B["用户均值与候选余弦"]
    B["用户均值与候选余弦"] --> C["文本匹配及流行度门控"]
    C["文本匹配及流行度门控"] --> D["发现与历史匹配增量"]
    D["发现与历史匹配增量"] --> E["候选重排"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.26242v1#page=2)，版权归原作者所有。Figure 1，PDF 第 2 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
s_{\rm final}=s_{\rm rank}+\gamma(q,i)s_{\rm pers},\qquad
\gamma=\begin{cases}
1&t\geq\tau_\ell\\
\rho t&\tau_0\leq t<\tau_\ell,\ \rho\geq\rho_0\\
\epsilon&\tau_0\leq t<\tau_\ell,\ \rho<\rho_0\\
0&t<\tau_0
\end{cases}.
$$

$$
s_{\rm pers}=f(c)+s_{\rm rank}\frac{\beta_g}{1+\exp(\beta_g-n)},\qquad
f(c)=\begin{cases}\alpha_f2^{\beta_fc}&c>0\\0&c\leq0.\end{cases}
$$

§2 Eq. (1)–(3) 中 t 是 lexical text-match、rho 是流行度，低于阈值 tau0 的任何候选无个性化增量；强匹配完全开放门控，中间区域按流行度乘 t 或固定小权重。品味余弦 c 的发现信号只在正值时使用；历史次数 n 的 sigmoid 随重复播放饱和，n=0 时仍有一个小的基础分比例项。超参数由持出搜索日志选定。无历史时论文回落 cohort 向量。

### 论文离线与线上效果

§3 美国 storefront 的 14 天线上试验有三个各占 20% 流量的臂。获胜臂整体 conversion +0.259%、受影响 session +0.565%，平均点击位置整体 -0.606%、受影响 -1.60%，作者报告双侧 t 检验在 0.05 水平显著。随后扩至美国全流量及全球。线上指标来自原作者。

## 本地复现与边界

### 数据协议与代码映射

`history_embedding` 对调用方已截取的最近 item 向量求均值，空历史必须提供 cohort 向量。`cosine_taste` 计算给定用户/候选余弦；`score` 接收基础分、文本匹配、流行度、品味相似和播放次数，用显式参数执行四分支门控及两个个性化项。双塔训练、召回 shortlist 以及 cohort 构造由外部系统负责。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.apple_music_gated import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

三个种子覆盖门值 0、0.32、0.1、1；对强品味但低词匹配的候选，基础分增量为零。负余弦的发现项为零，大次数历史加分收敛到 beta_g 倍基础分。另用单位向量检验 cohort 输入。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

§2–3 用内部预训练 BERT、128 维嵌入双塔、匿名查询点击/共播历史及持出线上日志选择参数；三个真实流量臂覆盖两周。单 Mac 可运行已给定信号的公式，完整私有数据与线上对照超出资源。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Apple Music ELISE 在候选生成阶段用双塔和倒排匹配，并对 dense 与 token score 做分位数校准。这里的门控发生在个人历史已映射到品味向量之后，限制基础搜索分上所能得到的个性化增量。 [同主题参照](../../reproductions/2607.10239-elise/README.md).
