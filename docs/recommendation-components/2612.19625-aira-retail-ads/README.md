# Google AIRA：离线提示改进与线上卖点选择

[English](README-en.md)

> CPU L1：盲评胜率驱动的三连败熔断，以及公开的 pCTR/pLPE 计分臂。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.19625v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.19625v1) · [HTML 正文](https://arxiv.org/html/2612.19625v1) |
| 公司 / 作者机构 | 一作 Pradyumna Narayana 署 Google；机构：Google |
| 首次公开日期 | **2026-12-12 04:09:54 UTC**，arXiv v1，2026-12-15 公告 |
| 原作者代码 | 截至 2026-12-18 固定论文及有界作者仓库检索未找到公开专用源码。 |
| 本地 adapter / key | `adapter: null`, `aira-retail-ads`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/aira_retail_ads.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

商品广告的标题需要适配查询，实时调用 LLM 会增加拍卖延迟。AIRA 把多角色提示词辩论 MAD、Oracle 蒸馏与 PASS 预计算放到离线，在线对候选标题和原商家标题用精确查询重打分。MAD 用独立盲评选择提示；连续停滞时从局部遣词改向结构重写。

~~~mermaid
flowchart LR
    A["目录与历史查询"] --> B["MAD 候选生成与盲评"]
    B["MAD 候选生成与盲评"] --> C["Oracle 完整性校验"]
    C["Oracle 完整性校验"] --> D["PASS 预计算候选"]
    D["PASS 预计算候选"] --> E["线上标题评分与拍卖"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 1](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.19625v1#page=3)，版权归原作者所有。Figure 1，PDF 第 3 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
E_{\rm rel}=\frac{\widehat{\rm CTR}-\rm CTR}{\widehat{\rm CTR}},\qquad
s_0=p_{\rm CTR},\quad s_1=p_{\rm CTR}+p_{\rm LPE},\quad s_2=p_{\rm CTR}p_{\rm LPE}.
$$

§4 MAD 保留旧提示和盲评记录，候选未提升 side-by-side 胜率时回退；连续三轮未提升触发结构性改写。§7 Eq. (2) 定义获胜标题的相对校准误差。Table 5 披露 pCTR 控制、相加与相乘臂，非线性及最终部署的 pool-relative pLPE-aware 精确变换、权重和商业排名受限未公开。

### 论文离线与线上效果

作者离线用冻结历史样本比较四条大型生成路径与单条较小生成路径，预测 CTR lift 比率为 2.00 倍，catalog accelerator-hours 降低 97.5%。§7.1 Figure 2(B) 是固定服务与评分的随机线上库存扩展对照，在两臂生成标题获胜的子片中校准误差由归一化 1.0 到 2.0（增加 100%，候选数量与构成一起变化）。Figure 2(A) 的 2.9 倍来自观察性赢者分片。Table 5 五臂随机试验报告部署者降低短点击及接近零的 pCTR 选择偏差，商业指标绝对幅度和分流比例未披露。

## 本地复现与边界

### 数据协议与代码映射

`PromptState` 与 `observe_prompt` 保存当前提示 ID 和外部盲评胜率，严格提升才更新。三连败发出结构重写标志；实现选择在标志发出后清零计数，避免重复发同一停滞事件。 `public_title_scores` 接收已给定预测概率，输出三个披露臂。完整标题生成、盲评专家、PASS 实时服务与私有部署变换在本地范围之外。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.aira_retail_ads import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

三个种子使用失败、并列、失败、提升、再失败的轨迹验证第三次熔断、回退和成功后重置；给两个预测向量核对 pCTR-only 与乘积/和臂的排序反转。记录的提示状态和预测分数都是构造输入。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

§3–7 涉及数百万商品、数十亿历史 query-product 对与线上曝光、最多二十轮 prompting、多模型盲评及私有校准模型/拍卖服务。论文给出相对计算量和在线随机对照，完整复运行的绝对资源未公开。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

淘宝 PG 将特征配置、预处理与 token 压缩的解释协议贯穿训练和 serving。AIRA 把待展示标题作为离线被评价的资产，提示改动按盲评验收，实时侧只选标题；两种 prompt 的改进对象和验收链路不同。 [同主题参照](../../reproductions/2607.11326-prompt-generation/README.md).
