# CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking

[English](README-en.md)

> L1 CPU机制组件；不是完整模型能力复现，不进入Evolve晋级。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2611.40710v1](https://arxiv.org/abs/2611.40710v1) |
| 一作所属机构/公司/学校 | Chao Ma，China Mobile / Migu Music；合作者详原文首页 |
| 首次公开日期 | 2026-11-30T08:58:06Z（arXiv v1）；公告日期本轮未核，非猜测 |
| 原文开源代码 | 固定v1/arXiv与本轮有界作者源码检索中未找到已核实专属仓库；不等同确认从未发布。 |
| Adapter | 无完整adapter；CPU组件 `cc-rankmixer` |
| 本地复现代码 | [`src/auto_research/reproductions/cc_rankmixer_components.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/reproductions/cc_rankmixer_components.py) |

## 原始论文总结

### 背景与主要改动

RankMixer给不同feature view独立FFN，保留异构性，但低频view的更新也更孤立。CC-RankMixer只改变训练参数化：共享center负责跨view联动，相对offset保留view差异；参数化不要求服务时共享同一FFN。Figure1明确使用GELU，本地保留该激活，不换成ReLU。

### 核心公式

对view v，权重与偏置为

$$
W_v=C\odot(1+\Delta_v),\qquad b_v=b_c+\delta_v.
$$

令实际权重梯度G_v，普通SGD给

$$
A=\sum_uG_u\odot(1+\Delta_u),\qquad C'=C-\eta_cA,\quad \Delta_v'=\Delta_v-\eta_dC\odot G_v.
$$

因此有限步有效变化包含二阶项：

$$
W'_v-W_v=-\eta_cA\odot(1+\Delta_v)-\eta_dC^2\odot G_v+\eta_c\eta_dA\odot C\odot G_v.
$$

不能把该SGD恒等式直接称为Adagrad更新公式。折叠则与优化器无关：取最终W_v、b_v复制为独立buffer，GELU前向逐元素等价。

### 论文结果与生产证据

§4在线实验在音乐业务做5天用户cohort A/B，T=16、D=768，RankMixer对照。单次播放时长166.49→172.88（+3.83%，p=.1169），每用户时长1437.69→1544.17（+7.41%，p=.1575）。作者业务决策阈值是p<.20，均未达到传统p<.05；达到业务条件后停止，未披露序贯校正。不能写成统计显著的全流量部署收益。离线Taobao-UB存在回退，不是每项benchmark都提升。

## 本地复现

### 数据协议与代码映射

`ViewCenteredFFN`用torch float64在CPU运行两层GELU FFN；`sgd_effective_change`保留有限步交叉项；`fold`复制detached独立权重与偏置。教学诊断实际做一步Adagrad后比较折叠结果，并另用SGD负控检查公式。token mixing只是固定重排，不是attention。诊断损失是显式教学损失，不冒充未完整定义的生产ranking objective。

### 结果与负控

测试覆盖非零offset、bias、GELU、独立buffer、实际反向与有限步恒等式。只比较初始化会漏掉训练后偏移，略去二阶项只在趋近零学习率时近似成立。没有重跑公开推荐训练、CKA分析、私有线上实验或服务测速；中心耦合也不等同证明一定能提升低频view能力。

<!-- paper-figure:start -->
### 原论文关键图

[![cc-rankmixer 原论文 Figure 1](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.40710v1)

原论文Figure 1，完整图例及图注已目视核对；[提取坐标、许可与SHA](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2611.40710v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

## 运行、成本与复现边界

§4完整模型1.19B参数（embedding约1.03B、dense约160M）、私有音乐日志、四数据集多baseline/消融与超参矩阵。全文未给总GPU小时或卡数，不推断无法单卡装载；完整研究链路仍成本过高，不复现（审查DONE）。

本地统一执行[冻结命令与预检](../../research-audits/dec01-latest/preflight.json)，不下载模型、不训练完整网络、不调用API，CPU42/43/44仅检查机制。[三seed结构化指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码与原始结果，不作为能力排行。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.cc_rankmixer_components import diagnostic; print(diagnostic(42, device="cpu"))'
```
