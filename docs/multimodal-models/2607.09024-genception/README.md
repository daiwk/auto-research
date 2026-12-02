# GenCeption：把视频生成预训练转为单步通用视觉感知

[English](README-en.md)

> 历史论文资料补录，`review_only`。成本过高，不复现（审查 DONE）；无本地DiT、RGB任务替身、CPU能力指标或Evolve算子。

## 论文信息

| 字段 | 内容 |
| --- | --- |
| 论文链接 | [Video Generation Models are General-Purpose Vision Learners](https://arxiv.org/abs/2607.09024v1)，方法GenCeption；[固定v1全文](https://arxiv.org/html/2607.09024v1) |
| 公司/作者机构 | Letian Wang（Google DeepMind/University of Toronto）等12位；团队含Google DeepMind、Toronto、UCL、Oxford、MIT、Lund。Steven Waslander仅Toronto，按PDF首页编号，不因HTML解析重复归错机构 |
| 原始首次公开日期 | **2026-07-10 01:09:06 UTC**，arXiv v1；PDF页眉2026-07-13不是首次公开；2026-12-02为历史补录 |
| 原作者开源代码 | [作者项目](https://genception.github.io/)链接[google-deepmind/representations4d](https://github.com/google-deepmind/representations4d)；已捕获作者README列GenCeption/demo及1.3B/14B权重。仅核发布来源，未安装/运行，不把仓库链接等同本库实现 |
| 本地 Adapter / 方法键 | `adapter: null`；`genception`；`local_operator: null`，无Evolve集成 |
| 本地复现代码目录 | 无：review-only资料页，不创建模型或loss proxy目录 |

## 原始论文总结

### 背景与主要改动

GenCeption不是靠context示例给现成视频生成器临时指定新任务，而是对WAN2.1视频生成backbone做监督多任务后训练。核心是尽量保留原生VAE/text/DiT结构，把迭代生成改成单步感知，并把不同目标统一到可训练的表示与L2目标。只写RGB拼图或一个取负函数不能替代该已训练网络。

```mermaid
flowchart LR
 V[输入RGB视频] --> E[冻结VAE编码]
 E --> D[监督后训练DiT clean latent t0]
 T[任务文字prompt] --> D
 D --> N[取负velocity输出]
 N --> R[共享VAE解码dense任务]
 Q[每帧learnable tokens] --> D
 D --> M[稀疏token加MLP输出坐标]
```

<!-- paper-figure:start -->
### 原论文关键图

[![GenCeption原始Figure4：dense与sparse统一结构](assets/paper-figure-01.png)](https://arxiv.org/pdf/2607.09024v1#page=6)

图片来自[原论文](https://arxiv.org/abs/2607.09024v1)，版权归原作者所有。固定v1第6页完整Figure4和图注直接渲染并目视核验；[来源、裁剪与SHA256](assets/provenance.json)。模型图不表示本地已实现网络。
<!-- paper-figure:end -->

### 核心公式与训练合同

§3.2沿原Rectified Flow约定 $v=\epsilon-x_0$；输入干净视频latent，固定t=0并只前向一次，随后取负DiT输出。该符号/时间约定不是任意diffusion模型通用接口：

$$
z_{in}=E_{VAE}(V),\qquad \hat z=-\mathrm{DiT}_{\theta}(z_{in},t=0,e_{text}),\qquad \hat Y=D_{VAE}(\hat z).
$$

dense任务把深度/分割/法线等编码到三通道RGB空间，dense监督直接在latent上用L2。相机6通道raymap用中心/外围空间布局装入三通道，不能直接丢三维。sparse任务每帧增加learnable token，经MLP预测坐标；空间RoPE位置可学习，时间位置插值到压缩后latent时间范围，仍用输出空间L2。

深度先按每video场景median归一，再做 $d'=\mathrm{clip}(\alpha\log(d+1),0,1)$，任务特性移入表示与数据混合，而不是偷偷加入专用scale-invariant loss。相对尺度归一深度不是无条件米制预测；未知真实数据编码时不能用任意常数顶替。训练包含gradient clipping和dropping，后者丢弃梯度过大的batch。

### 论文离线与线上效果

作者比较dense/sparse感知任务与不同预训练范式，报告单次前向、多任务迁移与初步数据/模型scaling趋势；摘要的7–500倍少训练数据指特定下游比较，不包括底座预训练的总成本，不可当“总数据少500倍”。合成人体训练到真实视频/动物的零样本迁移是训练后OOD泛化，不等于没有感知后训练，也不是推理期few-shot ICL。未报告生产线上A/B，未产生本地结果。

## 本地复现

### 数据协议与代码映射

仅资料、来源、公式与成本审查。无checkpoint、VAE、DiT、稀疏token训练、合成数据生成或评估器；无run命令与metrics。不会用RGB图变换、伪latent或缺失backbone fixture冒充定义算法。

### 同主题比较与边界

[Video models are zero-shot learners and reasoners](../2509.20328-video-zero-shot/README.md)固定Veo权重、通过prompt与视频生成尝试任务；GenCeption通过监督后训练改变权重并改成单步感知。[后续视频ICL](https://arxiv.org/abs/2611.40122v1)的输入输出示例在context而非梯度里，VIPE则调用编辑工具改变任务图。四者同属生成式视觉任务求解，但权重更新、模型调用链和选择器信息条件必须分别说明，不用不同表格数字排名。

### 完整实验与成本决定

**成本过高，不复现（审查 DONE）**。固定v1实施段使用256张v6e TPU、batch64、15,000 steps，输入81帧、480×832、24FPS，底座WAN2.1。合成流程使用800个RenderPeople资产、200种CMU动作生成7,500个视频，另加TartanAir、VirtualKITTI、MVSSynth、表达分割等数据；资产权利与数据准备也有成本。作者未报本地可直接折算的总GPU小时/美元，不捏造。单A100/A30或Mac下不下载模型/资产/数据、不探跑、不自动重试；review已终态，不是等待实现的TODO。

### 来源与审读范围

选读固定v1 §3.1–3.5、实施/数据/scaling讨论，核对PDF首页和Figure4；非所有19页逐表重评。机构按PDF修正HTML误关联，abs首发与PDF排版日期分开。来源SHA与8项有界关联审计在 `docs/research-audits/video-icl-backfill/`。
