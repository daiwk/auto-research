# When Images Speak with Titles: Cooperative Diffusion and Autoregressive Models for Multimodal Advertisement Generation

[English](README-en.md)

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [arXiv v1](https://arxiv.org/abs/2612.44930v1) · [PDF v1](https://arxiv.org/pdf/2612.44930v1) |
| 公司或作者机构 | Wenhong Huang · Sun Yat-sen University / JD.COM / Guangdong Provincial Key Laboratory of Information Security Technology |
| 原始发布日期 · 首次公告（— 表示未观测） · 修订（如有） | 2026-12-28 14:37:28 UTC (arXiv v1) · — |
| 原作者代码 | [CoDiA](https://github.com/JD-GenX/CoDiA) · [`fb2974427a866a58658ecaa7d720f4332c95c5ba`](https://github.com/JD-GenX/CoDiA/commit/fb2974427a866a58658ecaa7d720f4332c95c5ba) |
| 本地 adapter / key | `adapter: null` · `codia` · review-only |
| 本地复现代码 | 未实现，无本地代码目录。 |

## 原始论文总结

### 背景与主要改动

标题和主图分别优化时容易重复卖点，甚至传达矛盾信息。CoDiA 先规划标题和视觉内容，再按图文组合的预期点击表现调整两个生成模块。

~~~mermaid
flowchart LR
    A["规划标题与视觉先验"] --> B["扩散渲染图片"] --> C["排序同商品图文组合"] --> D["共享优势更新两端"]
~~~

<!-- paper-figure:start -->
### 原论文关键图

![原论文图 2](assets/paper-figure-01.png)

图片来自[原论文](https://arxiv.org/pdf/2612.44930v1#page=4)第 4 页图 2，版权归原作者所有。[原图出处与校验值](assets/provenance.json)
<!-- paper-figure:end -->

### 核心公式

图 2 中自回归规划器输出标题和视觉先验，扩散渲染器据此生成图片。奖励模型对同一商品的四个图文组合排序，式 2 让文字生成和去噪步骤共享组内优势，各自计算裁剪后的更新。

### 论文离线与线上效果

图 4b 报告京东随机抽取 5% 流量，统一投放一周，超 8500 件商品、超 1000 万次曝光。完整 CoDiA 的 CTR 为 1.441%，对照为去掉 MGRPO 的 1.378%，相对提升 4.6%。独立的 CTOP 加 AutoPP 为 1.376%。作者未说明各臂随机分配单元。

## 本地复现

本地核实论文与作者源码版本，未运行联合训练或线上投放。单算归一化奖励无法验证文字与扩散模型共享的梯度路径，也无法验证点击收益。

## 同主题比较与边界

MAPS 根据交互反馈判断该更新用户画像还是视频脚本。CoDiA 的奖励面向完整图文对，同一个优势同时进入文字和图像策略的更新。

## 高成本完整实验

第 5 页在 B200 上训练规划器约 2 小时，扩散两阶段约 72 和 36 小时，奖励模型约 72 小时，MGRPO 约 50 小时。联合训练与京东线上投放超出本地预算。 成本过高，不复现（审查 DONE）。本批未运行完整模型、线上实验或 CUDA，不进入自动重试或 Evolve 晋级。
