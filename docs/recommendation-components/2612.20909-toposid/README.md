# TopoSID：语义 ID 的纯阶拓扑对齐

[English](README-en.md)

> CPU L1：多重集合 walk 计数、纯阶相似、所选 codebook 向量余弦与 margin 损失。 成本过高，不复现（审查 DONE）。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [原始 v1](https://arxiv.org/abs/2612.20909v1) · [固定正文 PDF](https://arxiv.org/pdf/2612.20909v2) · [HTML 正文](https://arxiv.org/html/2612.20909v2) |
| 公司 / 作者机构 | 一作 Sirui Chen 署 Zhejiang University；机构：Zhejiang University、Alibaba Group、Hangzhou High-Tech Zone (Binjiang) Institute of Blockchain and Data Security |
| 首次公开日期 | **2026-12-13 15:59:04 UTC**，arXiv v1，固定 v2 修订 2026-12-15 09:59:02 UTC，2026-12-15 公告 |
| 原作者代码 | 论文链接[作者仓库](https://github.com/StupidThree/TopoSID)，截至 2026-12-18 仓库 size=0、无分支且 README 404，尚未核到可用作者源码。 |
| 本地 adapter / key | `adapter: null`, `toposid`, CPU L1 |
| 本地复现代码 | `src/auto_research/reproductions/toposid.py` · `tests/test_dec18_components.py` |

## 原始论文总结

### 背景与主要改动

生成式推荐先把 item 映射为离散 SID，再预测这些符号的序列。单点重建训练忽略 item 间协同行为和属性图关系。TopoSID 分别创建用户–item 交互图和 item–属性图，计算纯阶 walk 端点相似，并把相似监督伸入 SID codebook 的组合空间。

~~~mermaid
flowchart LR
    A["训练交互/属性二部图"] --> B["k-hop 端点多重集合"]
    B["k-hop 端点多重集合"] --> C["扣除共享低阶重合"]
    C["扣除共享低阶重合"] --> D["纯阶加权相似"]
    D["纯阶加权相似"] --> E["SID 余弦的 margin 回归"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![Figure 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.20909v2#page=4)，版权归原作者所有。Figure 2，PDF 第 4 页原图裁剪。[出处与 SHA256](assets/provenance.json)。
<!-- paper-figure:end -->

### 核心公式

$$
f_k(x,y)=\frac{\sum_v n_x^{(k)}(v)n_y^{(k)}(v)}{|\mathcal N_x^{(k)}|\,|\mathcal N_y^{(k)}|},
\qquad
\mathcal M_{x,y}^{(k)}=\biguplus_{z\in \mathcal N_x^{(k-1)}\setminus\mathcal N_y^{(k-1)}}\mathcal N_z^{(1)}.
$$

$$
\widetilde S_G=\alpha_0+\sum_{k=1}^K\alpha_k\widetilde f_k,\qquad
L_G=\frac1{|B|}\sum_{(i,j)\in B}\max(0,|\widetilde S_G-S_{SID}|-\epsilon)^2 .
$$

固定 v2 Methodology Eq. (8)–(16) 将多条 walks 到相同端点的次数全部计入。原始 f_k 是两条独立随机 walk 终点相同的概率。纯阶 k>1 先进行两侧的多重集合差再展开剩余 walk，从而去掉来自已经共享前缀端点的重复贡献。SID 相似由各层选中 codebook 向量拼接后的余弦取值，两类图对齐损失加入 RQ-VAE 目标。

### 论文离线与线上效果

固定 v2 Online Experiments (RQ5) 记录 2026 年 5 月 4–14 日 10 天电商广告 A/B，总计 10% live traffic，以正交哈希分组。控制为 REG4REC+MMQ SIDs，实验只加 TopoSID。广告收入 +1.77%、ROI +2.90%、GMV +4.64%，p<0.05，推理延迟未增加。Table 2 同时列公开 Amazon-M2 和私有工业数据集的离线量化、召回指标。

## 本地复现与边界

### 数据协议与代码映射

`pure_order_similarities` 对给定无向简单图用整数 Counter 保留重数，先差后扩，若任一纯阶端点集合为空则局部约定该阶相似为零。`topology_score` 汇总显式权重，`sid_cosine` 接收已经选定的层向量拼接计算，`alignment_loss` 在样本对上计算 margin 平方。图训练数据分割、tokenizer 训练和实际推荐推理由外部实现负责。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.toposid import diagnostic; print(diagnostic(42, device="cpu"))'
```

### 结果、负控与边界

三个种子的二部玩具图中两项共享一阶端点、各有不同支路，纯 1/2 阶得分都为 0.25。对完全相同一侧，高阶纯集合为空，分数为零；另核对层向量余弦和 margin 内零损失。单测直接枚举四阶 walks 以对照重数算法。 [三种子 CPU 指标](metrics/component-cpu-seeds42-44.json)。

### 高成本完整实验

Appendix E–F 的完整矩阵跨多个 tokenizer、生成推荐 backbone、公开 Amazon 数据与私有工业图，tokenizer 训练报告约 100 分钟（参考 26 分钟），另需真实广告线上流量。论文给出 TopoSID GitHub 链接，但截至本轮 size=0、无分支、README 404，实际作者源码待释出。 成本过高，不复现（审查 DONE）。

### 同主题比较与边界

Don't Rewrite the SID Map 保持动态推荐旧 item 的离散编码，在新 item 加入时控制映射漂移。TopoSID 建立 item 间拓扑监督并训练量化空间的相对几何。前者关注更新的稳定性，后者关注初始训练及量化结构。 [同主题参照](../2610.26105-sid-topology/README.md).
