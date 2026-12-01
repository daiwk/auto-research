# MT-STAR: Spatio-Temporally Aware Generative Recommendation for Meituan's Local-Life Services

[English](README-en.md)

> L1 CPU机制组件；不是完整模型能力复现，不进入Evolve晋级。

## 论文信息

| 项目 | 内容 |
| --- | --- |
| 论文链接 | [arXiv 2611.36946v1](https://arxiv.org/abs/2611.36946v1) |
| 一作所属机构/公司/学校 | Yingbin Mo，Meituan；合作者详原文首页 |
| 首次公开日期 | 2026-11-27T06:00:17Z（arXiv v1）；公告日期2026-11-30 |
| 原文开源代码 | 固定v1/arXiv与本轮有界作者源码检索中未找到已核实专属仓库；不等同确认从未发布。 |
| Adapter | 无完整adapter；CPU组件 `mt-star` |
| 本地复现代码 | [`src/auto_research/reproductions/mt_star_bgpo.py`](https://github.com/daiwk/auto-research/blob/main/src/auto_research/reproductions/mt_star_bgpo.py) |

## 原始论文总结

### 背景与主要改动

本地生活商品能否推荐与当前时间、位置及服务半径相关，语义相近不保证可以履约。MT-STAR先构建时空语义ID和课程训练，再用BGPO处理生成树上负路径：路径级信用影响整条序列，token级信用只归给首次离开合法正前缀的位置，地理损失约束远距离负候选。

### 核心公式

记旧策略正负路径log概率差的sigmoid偏好损失为L_p，路径信用来自其负梯度；首次分叉的合法/错误token同理构造L_t。信用从冻结旧策略算出，再由当前策略ratio更新：

$$
r_{i,t}=\exp(\log\pi_\theta(y_{i,t}|y_{i,<t})-\log\pi_{old}(y_{i,t}|y_{i,<t})).
$$

$$
L_{BGPO}=-\operatorname{mean}\min(rA,\operatorname{clip}(r,1-\epsilon,1+\epsilon)A)+\lambda_{nll}L_{positive}+\lambda_{geo}L_{GA}.
$$

GA以所有有效地理候选为分母，而非只数越界项；正样本不受地理负惩罚。多条正路径存在多个合法分叉token时，本地接口要求调用方明确选择，论文没有给唯一tie规则；空正集合不伪造偏好对。

### 论文结果与生产证据

§5.2/Table7真实线上A/B报告OC +1.74%、UV_CTCVR +.26%，两项p<.05。流量比例、实验持续天数与对照系统细节未披露，本页不补造。离线OrderRecall@30从DSSM的64.96%到88.21%（相对+35.79%），FarRatio从6.43%降到2.57%。直接距离过滤可到2.55%但Recall88.13%，不能只挑最低越界率或混淆绝对百分点与相对增益。

## 本地复现

### 数据协议与代码映射

`positive_prefixes/first_divergences`建立合法前缀和首个错误选择；`preference_credits`只用旧策略得到detached信用；`bgpo_loss`执行clipped ratio、正NLL与GA。诊断用共享因果prefix-logit参数，使相同前缀有相同策略分布，再实际反向，不把每条路径的独立自由数值冒充同一个actor。输入距离与valid mask由外部给定，未从测试答案构造策略。

### 结果与负控

CPU检查信用符号、首分叉唯一归因、旧策略无梯度、共享prefix反向和正样本地理豁免。负控区分全有效分母与仅越界均值、路径信用与token信用。没有训练RQ-VAE/生成骨干、beam search或服务范围估计器，也没有复现Meituan线上收益或完整RL训练。

<!-- paper-figure:start -->
### 原论文关键图

[![mt-star 原论文 Figure 2](assets/paper-figure-01.png)](https://arxiv.org/pdf/2611.36946v1)

原论文Figure 2，完整图例及图注已目视核对；[提取坐标、许可与SHA](assets/provenance.json)。版权归原作者。
图片来自[原论文](https://arxiv.org/abs/2611.36946v1)，版权归原作者所有；提取方式及限制见上方说明与来源指纹。
<!-- paper-figure:end -->

## 运行、成本与复现边界

§4.1私有15M训练/200k测试、0.5B生成模型（8层、d1536、24 heads/12 KV heads），课程训练16 A100、BGPO32 A100及生产A/B；完整实验成本过高，不复现（审查DONE）。

本地统一执行[冻结命令与预检](../../research-audits/dec01-latest/preflight.json)，不下载模型、不训练完整网络、不调用API，CPU42/43/44仅检查机制。[三seed结构化指标](metrics/component-cpu-seeds42-44.json)绑定冻结源码与原始结果，不作为能力排行。

```bash
PYTHONPATH=src python -c 'from auto_research.reproductions.mt_star_bgpo import diagnostic; print(diagnostic(42, device="cpu"))'
```
