#!/usr/bin/env python3
"""Generate post-training and Agent browse catalogs from their canonical tables."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
sys.path.insert(0, str(ROOT / "src"))

from auto_research.reproductions.registry import list_adapters
BACKGROUND_HEADING = "### 背景与主要改动"
BROWSE_INTROS = {
    "organization": (
        "按论文一作的第一署名单位聚合；单位内按首次公开日期倒序排列。每篇论文同时"
        "显示一作姓名，并附一至两句中文方法简介。联合工作不会重复归入所有合作单位。"
    ),
    "topic": (
        "采用“研究方向 → 方法簇 → 论文”的两级结构。一级用于快速定位研究范式，"
        "二级保留可比较的方法族；每篇论文独占一行，实验结果与复现边界请进入详情页查看。"
    ),
    "year": (
        "按首次公开年份浏览；同年论文按日期倒序排列，每篇独占一行并附主要方法简介。"
    ),
}


AFFILIATION_ALIASES = {
    "UCLA": "University of California, Los Angeles",
    "UC San Diego": "University of California, San Diego",
    "Stanford": "Stanford University",
    "Princeton": "Princeton University",
    "UIUC": "University of Illinois Urbana-Champaign",
    "USTC": "University of Science and Technology of China",
    "Zhejiang": "Zhejiang University",
    "Peking": "Peking University",
    "Tsinghua": "Tsinghua University",
    "NUS": "National University of Singapore",
    "Independent researcher": "Independent researchers",
}


INVALID_AFFILIATION_MARKERS = (
    "按一作归档",
    "作者团队",
    "机构详见",
    "等（",
)


# The canonical catalog needs a precise single-label topic for auditing, but a
# browse page is easier to read when adjacent mechanisms are collected into a
# small, stable hierarchy. Keep this mapping here instead of duplicating it in
# every generated page. Unknown future labels remain visible under “其他”.
TOPIC_HIERARCHY = {
    "post-training": {
        "espot": ("奖励、信用与课程", "优势估计与多目标优化"),
        "dga": ("奖励、信用与课程", "优势估计与多目标优化"),
        "live-opd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "opd-signs": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "kpop-combined": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "cs-opd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "flex-failure": ("策略优化", "rollout 预算分配"),
        "in-context-shapley": ("奖励、信用与课程", "优势估计与多目标优化"),
        "cfa-anchors": ("在线强化学习与稳定性", "约束与安全预算"),
        "selective-rl-transfer": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "cox-opd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "rtr-davpo": ("奖励、信用与课程", "步骤奖励与信用分配"),
        "self-training-efficiency": ("策略优化", "rollout 预算分配"),
        "react-opsd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "commitment-tuning": ("在线强化学习与稳定性", "步骤奖励与信用分配"),
        "trait-selection-decomposition": ("奖励、信用与课程", "优势估计与多目标优化"),
        "sampler-replay": ("在线强化学习与稳定性", "训练推理一致性"),
        "suffice": ("蒸馏与训练闭环", "上下文压缩与行为保持"),
        "no-reset": ("在线强化学习与稳定性", "Agentic RL 与教师调度"),
        "tap": ("在线强化学习与稳定性", "约束与安全预算"),
        "hybrid-certified": ("偏好建模与监督", "独立校验与部署门"),
        "add-opd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "fade": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "phygdpo": ("奖励、信用与课程", "优势估计与多目标优化"),
        "abstention-opsd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "cafa": ("偏好建模与监督", "偏好评测与校准"),
        "elpsd": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "luce-similarity-audit": ("偏好建模与监督", "偏好评测与校准"),
        "calibrated-judges-protocol": ("偏好建模与监督", "偏好评测与校准"),
        "lgpo": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "safety-budget-cgrpo": ("在线强化学习与稳定性", "约束与安全预算"),
        "bait-reward-defense": ("奖励、信用与课程", "奖励构造与排序信号"),
        "多轮反馈与社会元学习": ("蒸馏与训练闭环", "交互反馈与元学习"),
        "隐私保护数据构建": ("奖励、信用与课程", "隐私保护合成与数据选择"),
        "教师与上下文": ("偏好建模与监督", "训练使用审计与隐私"),
        "奖励与信用分配": ("奖励、信用与课程", "元认知反馈与不确定性"),
        "策略优化": ("在线强化学习与稳定性", "步骤奖励与信用分配"),
        "知识蒸馏": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "自置信轨迹过滤": ("奖励、信用与课程", "课程与能力边界"),
        "偏好图信用分配": ("奖励、信用与课程", "奖励构造与排序信号"),
        "on-policy-self-distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "RLVR data synthesis": ("奖励、信用与课程", "课程与能力边界"),
        "Proximal policy optimization": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "Trajectory-aware policy optimization": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "Synthetic self-distillation": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "Self-correction": ("奖励、信用与课程", "过程 / token 信用分配"),
        "Source-aware RL": ("在线强化学习与稳定性", "Agentic RL 与教师调度"),
        "GRPO difficulty curriculum": ("奖励、信用与课程", "课程与能力边界"),
        "Monte Carlo reasoning tree": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "On-policy distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "Cross-tokenizer distillation": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "Multi-teacher distillation": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "Capability boundary": ("奖励、信用与课程", "课程与能力边界"),
        "组相对策略优化": ("在线强化学习与稳定性", "PPO、REINFORCE 与 group RL"),
        "KL 校准": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "学习信号诊断": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "剪枝恢复": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "轨迹到步骤信用分配": ("在线强化学习与稳定性", "步骤奖励与信用分配"),
        "教师前缀约束蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "后验集中与长度约束": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "极稀疏 On-policy distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "几何约束 RL": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "AI 反馈安全对齐": ("偏好建模与监督", "安全对齐与可控监督"),
        "直接偏好优化": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "二元反馈对齐": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "单阶段偏好": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "偏好正则": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "Reference-free 偏好": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "全排序偏好": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "序列概率校准": ("偏好建模与监督", "成对、单样本与排序偏好"),
        "多属性可控 SFT": ("偏好建模与监督", "安全对齐与可控监督"),
        "Reward 选优微调": ("偏好建模与监督", "选优微调与自博弈"),
        "自博弈微调": ("偏好建模与监督", "选优微调与自博弈"),
        "经典 RLHF": ("在线强化学习与稳定性", "PPO、REINFORCE 与 group RL"),
        "在线推理 RL": ("在线强化学习与稳定性", "PPO、REINFORCE 与 group RL"),
        "长推理 RL": ("在线强化学习与稳定性", "PPO、REINFORCE 与 group RL"),
        "稳定序列 RL": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "GRPO 聚合偏置": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "长度无偏 RL": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "分布保持 RL": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "几何信任域": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "梯度保留 clip": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "Critic PPO": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "全局优势估计": ("在线强化学习与稳定性", "优势估计与多目标优化"),
        "多目标 RL": ("在线强化学习与稳定性", "优势估计与多目标优化"),
        "训推失配校正": ("训推一致性与高效 rollout", "重要性采样与引擎失配"),
        "MoE 训推失配": ("训推一致性与高效 rollout", "重要性采样与引擎失配"),
        "异步训推失配": ("训推一致性与高效 rollout", "重要性采样与引擎失配"),
        "纯在线训推校正": ("训推一致性与高效 rollout", "重要性采样与引擎失配"),
        "On-policy distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "经典 On-policy distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "On-policy self-distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "自适应自蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "无监督自蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "推理枢纽蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "持续一致性蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "教师奖励重权重": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "多教师能力整合": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "AR-to-Diffusion 蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "回报相关奖励塑形": ("奖励、信用与课程", "过程 / token 信用分配"),
        "多模态证据归因蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "Context distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "Reverse-KL distillation": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "Reference anchor": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "SFT-RL 动态混合": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "过程奖励": ("奖励、信用与课程", "过程 / token 信用分配"),
        "Token-level credit assignment": ("奖励、信用与课程", "过程 / token 信用分配"),
        "Token 信用校准": ("奖励、信用与课程", "过程 / token 信用分配"),
        "能力边界课程": ("奖励、信用与课程", "课程与能力边界"),
        "AI 反馈": ("偏好建模与监督", "安全对齐与可控监督"),
        "过程监督": ("奖励、信用与课程", "过程 / token 信用分配"),
        "自动过程奖励": ("奖励、信用与课程", "过程 / token 信用分配"),
        "自奖励": ("偏好建模与监督", "选优微调与自博弈"),
        "离策略推理 RL": ("在线强化学习与稳定性", "PPO、REINFORCE 与 group RL"),
        "测试时强化学习": ("在线强化学习与稳定性", "优势估计与多目标优化"),
        "零数据自博弈": ("奖励、信用与课程", "课程与能力边界"),
        "自置信奖励": ("奖励、信用与课程", "课程与能力边界"),
        "长上下文 RL": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "自博弈课程": ("奖励、信用与课程", "课程与能力边界"),
        "对比序列 RL": ("在线强化学习与稳定性", "序列目标、长度与聚合偏置"),
        "Entropy 稳定": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "异步 off-policy": ("训推一致性与高效 rollout", "重要性采样与引擎失配"),
        "稳定 MoE RL": ("训推一致性与高效 rollout", "重要性采样与引擎失配"),
        "生成式奖励模型": ("奖励、信用与课程", "奖励构造与排序信号"),
        "rollout 预算分配": ("训推一致性与高效 rollout", "预算分配与 speculative rollout"),
        "反思式 token 信用": ("奖励、信用与课程", "过程 / token 信用分配"),
        "输入侧 Query-KL": ("在线强化学习与稳定性", "信任域、clip 与梯度稳定"),
        "RL rollout 加速": ("训推一致性与高效 rollout", "预算分配与 speculative rollout"),
        "搜索增强 OPD + RL": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "可验证奖励 OPD": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "多模态 rubric RL": ("奖励、信用与课程", "多模态与结构化 reward"),
        "长视频特权视图 OPD": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "混合策略知识注入 RL": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "奖励引导参数插值": ("偏好建模与监督", "模型融合与推理效率"),
        "弱模型前缀探索": ("在线强化学习与稳定性", "优势估计与多目标优化"),
        "弱到强反向蒸馏": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "概率传输 OPD": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "跨模型族 OPD": ("蒸馏与训练闭环", "教师锚点与 SFT-RL 混合"),
        "代码测试时 RL": ("在线强化学习与稳定性", "优势估计与多目标优化"),
        "Advisor": ("蒸馏与训练闭环", "Advisor 与 targeted self-distillation"),
        "Agentic RL": ("在线强化学习与稳定性", "Agentic RL 与教师调度"),
        "策略蒸馏": ("蒸馏与训练闭环", "on-policy / context 蒸馏"),
        "Flow map": ("蒸馏与训练闭环", "生成模型蒸馏"),
    },
    "agent-research": {
        "solar-ma": ("规划、搜索与反思", "计划验证与最优性"),
        "speedcua": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "engram-sql": ("记忆、技能与持续学习", "记忆检索与表示"),
        "rolt-action": ("Agentic RL 与后训练", "语言指令与具身控制"),
        "stagegate-rsi": ("规划、搜索与反思", "Harness 与自我改进"),
        "tether-policy": ("评测、安全与可靠性", "安全与权限边界"),
        "bounded-judge-cmle": ("评测、安全与可靠性", "主动评测与性能估计"),
        "dric-control": ("评测、安全与可靠性", "证据定位与科学评测"),
        "shibboleth-metrics": ("评测、安全与可靠性", "安全与权限边界"),
        "shared-memory-world": ("工具使用与多 Agent 协作", "多 Agent 协作与通信"),
        "s1-logit-shap": ("评测、安全与可靠性", "主动评测与性能估计"),
        "frame-cache-replay": ("记忆、技能与持续学习", "上下文、状态与分支管理"),
        "creative-trace": ("评测、安全与可靠性", "证据定位与科学评测"),
        "fab-prover-verifier": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "artrl-online": ("Agentic RL 与后训练", "Harness 与运行时策略"),
        "proofevolve": ("规划、搜索与反思", "树搜索与自我改进"),
        "in-context-continual-learning": ("记忆、技能与持续学习", "上下文、状态与分支管理"),
        "oscp": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "peer-governance": ("评测、安全与可靠性", "安全与权限边界"),
        "mini-frontier-lab": ("评测、安全与可靠性", "证据定位与科学评测"),
        "rankcert": ("评测、安全与可靠性", "独立校验与部署门"),
        "crossirt": ("评测、安全与可靠性", "主动评测与性能估计"),
        "x-harness": ("规划、搜索与反思", "Harness 与自我改进"),
        "branchcert": ("规划、搜索与反思", "Harness 与自我改进"),
        "scientific-dataset-curation": ("规划、搜索与反思", "科学发现与实验闭环"),
        "citation-antigravity": ("评测、安全与可靠性", "证据定位与科学评测"),
        "multiverse-scoring": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "ids": ("规划、搜索与反思", "Harness 与自我改进"),
        "tame": ("规划、搜索与反思", "Harness 与自我改进"),
        "memory-descendant": ("记忆、技能与持续学习", "上下文、状态与分支管理"),
        "swe-sweep": ("评测、安全与可靠性", "自主软件缺陷发现与修复"),
        "apex-prompt": ("规划、搜索与反思", "Harness 与自我改进"),
        "habitats": ("规划、搜索与反思", "Harness 与自我改进"),
        "compaction-authorization": ("评测、安全与可靠性", "安全与权限边界"),
        "budgeted-submapl": ("工具使用与多 Agent 协作", "多 Agent 协作与通信"),
        "askalcf-protocol": ("工具调用与环境执行", "检索归因与受控修复"),
        "prodpilot-protocol": ("多 Agent 与软件工程", "独立校验与部署门"),
        "coremem": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "ace-rl": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "caplite": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "multiloop": ("规划、搜索与反思", "Harness 与自我改进"),
        "stellar-colosseum": ("规划、搜索与反思", "树搜索与自我改进"),
        "leap-formal-math": ("规划、搜索与反思", "树搜索与自我改进"),
        "规划与推理": ("规划、搜索与反思", "计划验证与最优性"),
        "选择与澄清": ("规划、搜索与反思", "信息澄清与交互决策"),
        "多智能体协作评测": ("规划、搜索与反思", "多 Agent 协作与通信"),
        "策略记忆与授权修正": ("记忆、技能与持续学习", "安全策略记忆"),
        "生成式视频 Agent": ("工具调用与环境执行", "创意媒体生成与工具编排"),
        "语言指令与世界模型控制": ("Agentic RL 与后训练", "语言指令与具身控制"),
        "Agent自我进化": ("规划、搜索与反思", "Harness 与自我改进"),
        "自进化与工作流": ("规划、搜索与反思", "Harness 与自我改进"),
        "工具与环境交互": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "Agent 训练与策略优化": ("Agentic RL 与后训练", "在策略蒸馏与上下文探索"),
        "RSI": ("规划、搜索与反思", "Harness 与自我改进"),
        "递归自改进": ("规划、搜索与反思", "Harness 与自我改进"),
        "多 Agent 协作": ("规划、搜索与反思", "多 Agent 协作与通信"),
        "长期记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "工具使用与路由": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "工具调用与环境执行": ("工具调用与环境执行", "安全准入与可验证执行"),
        "公共评测与协议": ("工具调用与环境执行", "公共协议与状态审计"),
        "可验证能力组合": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "Agent记忆与上下文": ("记忆、技能与持续学习", "上下文压缩与精确恢复"),
        "形式化数学 Agent": ("工具调用与环境执行", "形式化数学与独立验证"),
        "agentic-rl": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "memory-retrieval": ("记忆、技能与持续学习", "记忆检索与表示"),
        "skill-retrieval": ("记忆、技能与持续学习", "技能获取、检索与调用"),
        "agent-evolution": ("Agentic RL 与后训练", "Harness 与运行时策略"),
        "recursive-self-improvement": ("规划、搜索与反思", "Harness 与自我改进"),
        "autonomous-research": ("规划、搜索与反思", "环境模拟与前瞻决策"),
        "long-term-memory": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "tool-retrieval": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "agent-evaluation": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "模拟前瞻与动作选择": ("规划、搜索与反思", "环境模拟与前瞻决策"),
        "因果检索干预": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "本地 Agent 运行框架": ("工具调用与环境执行", "本地工具与完成验收"),
        "Agentic recommendation memory": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "Hierarchical skill coevolution": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "Structure-preserving verifier and reward": ("工具调用与环境执行", "安全准入与可验证执行"),
        "Multi-harness RL audit": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "动作级技能优化": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "Agent RL": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "环境 rehearsal / Agent RL": ("Agentic RL 与后训练", "环境模型与 world rehearsal"),
        "Agent group credit": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "Step-aligned Agent RL": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "Agentic RL / hindsight skill": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "Agentic RL / turn-level credit": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "递归 turn 信用": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "观测校准蒸馏": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "Agentic OPD / rollout budgeting": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "多轮 Agent RL": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "长时程 Agent RL": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "网页 Agent RL": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "多轮用户 Agent RL": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "规划强化学习": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "推理与行动": ("规划、搜索与反思", "交替推理与任务分解"),
        "解耦规划": ("规划、搜索与反思", "交替推理与任务分解"),
        "推理搜索": ("规划、搜索与反思", "树搜索与自我改进"),
        "Agent 搜索": ("规划、搜索与反思", "树搜索与自我改进"),
        "自我反思": ("规划、搜索与反思", "树搜索与自我改进"),
        "自我迭代": ("规划、搜索与反思", "树搜索与自我改进"),
        "工具学习": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "工具反馈": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "自动工具推理": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "程序推理": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "神经符号路由": ("工具调用与环境执行", "专家路由与具身 / 浏览环境"),
        "专家模型编排": ("工具调用与环境执行", "专家路由与具身 / 浏览环境"),
        "浏览问答": ("工具调用与环境执行", "专家路由与具身 / 浏览环境"),
        "具身规划": ("工具调用与环境执行", "专家路由与具身 / 浏览环境"),
        "主动记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "可验证统一记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "检索—记忆共进化": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "过程记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "工具记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "记忆与反思": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "虚拟上下文": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "Hierarchical skill memory": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "Continual agent memory": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "跨任务技能进化": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "终身学习": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "多 Agent": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "多 Agent 软件工程": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "软件工程 ACI": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "通用软件 Agent": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "成本感知工具停止": ("多 Agent 与软件工程", "运行成本与工具暴露控制"),
        "CUA Reward 评测": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "Harness 即时生成与进化": ("规划、搜索与反思", "Harness 与自我改进"),
        "ML 开发轨迹规划": ("多 Agent 与软件工程", "ML / 软件开发轨迹"),
        "视频研究自适应工具与反思": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "工作流 Prefix-State 调度": ("多 Agent 与软件工程", "运行成本与工具暴露控制"),
        "反事实因果技能图": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "在线进展成本路由": ("多 Agent 与软件工程", "运行成本与工具暴露控制"),
        "深度研究 RL": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "推理中工具调用": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "工具强化学习": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "技能库强化学习": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "记忆技能": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "技能设计": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "策略—工具图共进化": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "零数据多 Agent": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "Agentic RL 基础设施": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "通用 Agent 评测": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "工具指令与评测": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "多 Agent 协作": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "Harness policy RL": ("Agentic RL 与后训练", "Harness 与运行时策略"),
        "Agent 检索": ("规划、搜索与反思", "树搜索与自我改进"),
        "语料感知查询扩展": ("规划、搜索与反思", "树搜索与自我改进"),
        "AI 研究 Agent": ("多 Agent 与软件工程", "ML / 软件开发轨迹"),
        "异步进化": ("多 Agent 与软件工程", "ML / 软件开发轨迹"),
        "隐藏一致评测": ("多 Agent 与软件工程", "ML / 软件开发轨迹"),
        "个性化 Agent": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "显式记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "双通道反馈": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "开放式进化": ("规划、搜索与反思", "Harness 与自我改进"),
        "元认知自修改": ("规划、搜索与反思", "Harness 与自我改进"),
        "技能进化安全": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "全局技能进化": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "搜索 Agent RL": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "环境派生中训练": ("Agentic RL 与后训练", "环境模型与 world rehearsal"),
        "Harness 优化评测": ("工具调用与环境执行", "电脑操作与 reward 评测"),
        "代码检索 Agent": ("多 Agent 与软件工程", "角色协作与软件开发"),
        "端到端 Agent 记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "搜索轨迹 hindsight": ("Agentic RL 与后训练", "搜索、网页与多轮交互 RL"),
        "高斯 guidance Agent RL": ("Agentic RL 与后训练", "技能、turn 与 rollout credit"),
        "Harness 自动优化": ("Agentic RL 与后训练", "Harness 与运行时策略"),
        "异步单流 Agent RL": ("Agentic RL 与后训练", "通用轨迹与 credit assignment"),
        "可验证技能锻造": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "环境反馈提示训练": ("Agentic RL 与后训练", "环境模型与 world rehearsal"),
        "多维验证工具自进化": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "软件轨迹筛选": ("多 Agent 与软件工程", "ML / 软件开发轨迹"),
        "行为相关 Harness 验证": ("规划、搜索与反思", "Harness 与自我改进"),
        "可训练协同记忆": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "Agent 技能预训练": ("记忆、技能与持续学习", "技能图与跨任务积累"),
        "自进化程序图": ("规划、搜索与反思", "Harness 与自我改进"),
        "事件树记忆压缩": ("记忆、技能与持续学习", "主动 / 长期记忆"),
        "环境反馈脚手架": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "持久化优化规划": ("规划、搜索与反思", "Harness 与自我改进"),
        "Agent 推理": ("规划、搜索与反思", "元推理与预算控制"),
        "上下文管理": ("记忆、技能与持续学习", "上下文、状态与分支管理"),
        "Harness 设计": ("规划、搜索与反思", "Harness 与自我改进"),
        "Harness 优化": ("规划、搜索与反思", "Harness 与自我改进"),
        "自我进化": ("规划、搜索与反思", "Harness 与自我改进"),
        "检索与工具": ("工具调用与环境执行", "工具选择、反馈与程序执行"),
        "Agent运行时": ("记忆、技能与持续学习", "上下文、状态与分支管理"),
        "科学研究与实验闭环": ("规划、搜索与反思", "科学发现与实验闭环"),
        "科学研究 Agent": ("规划、搜索与反思", "科学发现与实验闭环"),
        "数据科学 Agent": ("多 Agent 与软件工程", "ML / 软件开发轨迹"),
        "环境与Agent共同进化": ("工具调用与环境执行", "环境设计与任务组合"),
    },
}


# 纯 LLM adapter 仍保留原有详情 URL，但从工业搜广推浏览页移出。训练后算法进入
# post-training 研究域；其余方法由基础模型目录承载。显式映射使每篇论文只落在一个
# 主要方法簇中，避免仅凭 topics 关键词产生不稳定分类。
POST_TRAINING_REPRODUCTION_KEYS = {
    "dynamic-rubric",
    "off-context-grpo",
    "recursive-opsd",
    "sis",
}
FOUNDATION_TOPIC_HIERARCHY = {
    "sourcekv": ("推理与系统效率", "KV cache 与上下文压缩"),
    "rank1-first": ("推理与系统效率", "主动评测与性能估计"),
    "calibflow": ("网络架构", "权重空间编程与审计"),
    "inferential-distance": ("推理与系统效率", "能力评测与推理协议"),
    "loo-ridge": ("推理与系统效率", "主动评测与性能估计"),
    "rebasis-compression": ("注意力与长上下文", "循环状态与低秩压缩"),
    "closed-book-thinking": ("推理与系统效率", "长上下文与可见性控制"),
    "contention-aware-kv": ("推理与系统效率", "KV cache 与上下文压缩"),
    "function-coordinate-forecast": ("预训练与数据", "训练预算与扩展规律"),
    "ark-attention": ("注意力与长上下文", "线性注意力与状态空间"),
    "grid-masked-decoding": ("推理与系统效率", "扩散解码与缓存"),
    "unwrite": ("注意力与长上下文", "线性注意力与状态空间"),
    "spanner": ("网络架构", "权重空间编程与审计"),
    "pairwise-eprocess-ranking": ("推理与系统效率", "主动评测与性能估计"),
    "seese3": ("多模态基础模型", "视觉几何探针与冻结表征"),
    "mobilellm-r2": ("预训练与数据", "预训练与后训练协同"),
    "step-jepa": ("网络架构", "JEPA 与几何表征"),
    "memryoshka": ("多模态基础模型", "渐进视觉记忆与证据预算"),
    "four-token-waldo": ("多模态基础模型", "渐进视觉记忆与证据预算"),
    "fisher-allocation": ("推理与系统效率", "动态计算与模型压缩"),
    "universal-scaling": ("预训练与数据", "训练预算与扩展规律"),
    "serf": ("预训练与数据", "图像Flow模型的奖励后训练"),
    "conformal-unlearning": ("推理与系统效率", "推理时遗忘与验证器可靠性"),
    "mage-rulers": ("多模态基础模型", "度量四维感知与几何重建"),
    "scale4d": ("多模态基础模型", "度量四维感知与几何重建"),
    "integral-deltanet": ("注意力与长上下文", "线性注意力与状态空间"),
    "deco-attention": ("推理与系统效率", "量化与数值补偿"),
    "rap": ("推理与系统效率", "表征压缩与几何"),
    "duomi": ("网络架构", "MoE 与动态路由"),
    "jepa-eu": ("多模态基础模型", "世界模型与具身控制"),
    "udvr": ("预训练与数据", "优化器与训练稳定性"),
    "thresholded-longce": ("注意力与长上下文", "线性注意力与状态空间"),
    "criticjepa": ("网络架构", "JEPA 与几何表征"),
    "deep-cross-attention": ("网络架构", "MoE、状态空间与残差路径"),
    "stablekl": ("预训练与数据", "优化器与训练稳定性"),
    "aimuon": ("预训练与数据", "优化器与训练稳定性"),
    "spot-bench": ("多模态基础模型", "多模态评测与表示学习"),
    "disco": ("推理与系统效率", "能力评测与推理协议"),
    "frontier-replay": ("推理与系统效率", "推测解码与 KV cache"),
    "mv-jepa": ("网络架构", "JEPA 与几何表征"),
    "e-rwsc": ("推理与系统效率", "能力评测与推理协议"),
    "hisa": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "canon-layers-scale": ("网络架构", "卷积与局部混合"),
    "kernel-ridge-attention": ("注意力与长上下文", "线性注意力与状态空间"),
    "narrow-spec": ("推理与系统效率", "推测解码与 KV cache"),
    "loopcache-interface": ("推理与系统效率", "推测解码与 KV cache"),
    "counterfactual-wm": ("网络架构", "JEPA 与几何表征"),
    "vishead-spec": ("多模态基础模型", "视觉语言适配与高效推理"),
    "spool": ("注意力与长上下文", "线性注意力与状态空间"),
    "infuseloop": ("网络架构", "循环与弹性深度"),
    "echomoe": ("网络架构", "MoE 与动态路由"),
    "wm-quant": ("推理与系统效率", "量化"),
    "fm-mamba": ("注意力与长上下文", "线性注意力与状态空间"),
    "lara-plus-plus": ("注意力与长上下文", "线性注意力与状态空间"),
    "gaugerope": ("注意力与长上下文", "KV cache 与上下文压缩"),
    "risa": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "cascadejepa": ("多模态基础模型", "JEPA与物理态监督"),
    "beyond-bitwidth": ("推理与系统效率", "量化"),
    "latent-feedback-scaling": ("网络架构", "循环与弹性深度"),
    "simq": ("推理与系统效率", "向量索引与聚类训练"),
    "unigraph": ("推理与系统效率", "向量索引与聚类训练"),
    "dealrank": ("推理与系统效率", "基础模型检索与排序"),
    "efficient-evals-tensor": ("推理与系统效率", "能力评测与推理协议"),
    "hvmap": ("网络架构", "检索与生成共享表征"),
    "mixed-signals-weights": ("网络架构", "权重空间编程与审计"),
    "stratified-retention-protocol": ("预训练与数据", "持续适应与评测协议"),
    "tokenization-premium": ("预训练与数据", "多语言tokenization与评测成本"),
    "runway-inference-protocol": ("推理与系统效率", "推理测量与证据协议"),
    "smart-model-routing": ("推理与系统效率", "模型路由与级联预算"),
    "unbundling-vision": ("多模态基础模型", "视觉语言适配与表征"),
    "archspace": ("预训练与数据", "训练预算与扩展规律"),
    "d-jepa": ("网络架构", "JEPA 与几何表征"),
    "duojepa": ("网络架构", "JEPA 与几何表征"),
    "spectral-ghost": ("预训练与数据", "自监督表征与正则化"),
    "rosetta-unification": ("预训练与数据", "跨语言知识迁移与表征统一"),
    "lidas": ("网络架构", "深度生长与层复制"),
    "thinking-to-recall": ("推理与系统效率", "参数知识召回与潜在泛化"),
    "latent-generalization": ("推理与系统效率", "参数知识召回与潜在泛化"),
    "llm-stochasticity": ("推理与系统效率", "随机性与统计可靠性评测"),
    "ecg-rag": ("网络架构", "检索与生成共享表征"),
    "continuousbench": ("预训练与数据", "合成数据与隐私评测"),
    "qe-length-normalization": ("推理与系统效率", "翻译指标与长度偏差"),
    "cultural-cue": ("推理与系统效率", "可解释文化表征与干预"),
    "decoding-constrained-beam": ("推理与系统效率", "近逐字提取风险"),
    "storyscope": ("推理与系统效率", "可解释生成文本检测"),
    "prism-1": ("推理与系统效率", "结构化决策与自适应推理"),
    "langdit": ("网络架构", "扩散与生成式模型"),
    "muon-paired-budget": ("预训练与数据", "优化器与训练稳定性"),
    "drop-kv": ("推理与系统效率", "推测解码与 KV cache"),
    "mirror-moe": ("网络架构", "MoE 与动态路由"),
    "bit-sparse": ("预训练与数据", "训练框架与可组合实验"),
    "lct": ("预训练与数据", "训练框架与可组合实验"),
    "roleq": ("推理与系统效率", "量化"),
    "hardware-diversity": ("预训练与数据", "训练框架与可组合实验"),
    "oob-regularization": ("预训练与数据", "自监督表征与正则化"),
    "pn-mix": ("推理与系统效率", "量化"),
    "smrc-pmrc": ("预训练与数据", "优化器与训练稳定性"),
    "jepa-prediction-planning": ("多模态基础模型", "世界模型与具身控制"),
    "ev-jepa": ("多模态基础模型", "视频表征与弹性跨设备推理"),
    "doublecat-semicat": ("网络架构", "扩散与生成式模型"),
    "oal": ("注意力与长上下文", "线性与可分离注意力"),
    "replayssm": ("推理与系统效率", "状态缓存与低精度回放"),
    "lewam": ("多模态基础模型", "世界模型与具身控制"),
    "smolwam": ("多模态基础模型", "世界模型与具身控制"),
    "msar": ("网络架构", "MoE、状态空间与残差路径"),
    "orthros": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "dualquant": ("推理与系统效率", "量化"),
    "sas-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "beaconkv": ("推理与系统效率", "推测解码与 KV cache"),
    "kvmem": ("推理与系统效率", "推测解码与 KV cache"),
    "random-attention": ("推理与系统效率", "推测解码与 KV cache"),
    "lngram-v2": ("网络架构", "条件记忆与知识注入"),
    "pace-vlm": ("多模态基础模型", "视觉 token 与跨模态检索"),
    "twinkv": ("注意力与长上下文", "KV cache 与上下文压缩"),
    "vbvr-pro": ("多模态基础模型", "可验证视觉推理与评测"),
    "mllmclip": ("多模态基础模型", "视觉 token 与跨模态检索"),
    "wemm-embedding": ("多模态基础模型", "对比预训练与自蒸馏"),
    "tcab": ("预训练与数据", "训练框架与可组合实验"),
    "olmpool-long-context": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "distillcache": ("推理与系统效率", "推测解码与 KV cache"),
    "autonomy-heads": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "physics-mm-pretraining": ("多模态基础模型", "对比预训练与自蒸馏"),
    "ttcd": ("注意力与长上下文", "位置编码与 KV 压缩"),
    "dart": ("网络架构", "递归与 latent computation"),
    "transmem": ("网络架构", "条件记忆与知识注入"),
    "c2kv": ("推理与系统效率", "推测解码与 KV cache"),
    "rare": ("网络架构", "MoE、状态空间与残差路径"),
    "macro": ("网络架构", "动态层路由与残差路径"),
    "hilp": ("预训练与数据", "latent 与多步预测"),
    "qevict": ("推理与系统效率", "推测解码与 KV cache"),
    "bakron": ("推理与系统效率", "量化"),
    "dblast": ("推理与系统效率", "推测解码与 KV cache"),
    "switch-transformer": ("网络架构", "MoE、状态空间与残差路径"),
    "mamba": ("网络架构", "MoE、状态空间与残差路径"),
    "mhc": ("网络架构", "MoE、状态空间与残差路径"),
    "naju": ("网络架构", "MoE、状态空间与残差路径"),
    "penelope": ("网络架构", "递归与 latent computation"),
    "conv-llm": ("网络架构", "递归与 latent computation"),
    "engram": ("网络架构", "条件记忆与知识注入"),
    "memory-grafting": ("网络架构", "条件记忆与知识注入"),
    "native-sparse-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "minimax-sparse-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "gzip-sparse-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "gated-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "switch-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "mobius-rope": ("注意力与长上下文", "位置编码与 KV 压缩"),
    "looped-latent-attention": ("注意力与长上下文", "位置编码与 KV 压缩"),
    "data-orchestra": ("预训练与数据", "数据清洗、编排与选择"),
    "ppl-factory": ("预训练与数据", "数据清洗、编排与选择"),
    "muon": ("预训练与数据", "优化器与训练效率"),
    "retoken": ("多模态基础模型", "视觉 token 与跨模态检索"),
    "rd-attnres": ("网络架构", "MoE、状态空间与残差路径"),
    "open-language-model": ("预训练与数据", "训练框架与可组合实验"),
    "adadsf": ("推理与系统效率", "动态计算与模型压缩"),
    "wide": ("推理与系统效率", "动态计算与模型压缩"),
    "gaugequant": ("推理与系统效率", "量化"),
    "windowed-mtp": ("推理与系统效率", "推测解码与 KV cache"),
    "rope": ("注意力与长上下文", "位置编码与 KV 压缩"),
    "alibi": ("注意力与长上下文", "位置编码与 KV 压缩"),
    "gqa": ("注意力与长上下文", "位置编码与 KV 压缩"),
    "hymba": ("网络架构", "MoE、状态空间与残差路径"),
    "moba": ("注意力与长上下文", "稀疏、门控与动态注意力"),
    "blt": ("网络架构", "递归与 latent computation"),
    "doremi": ("预训练与数据", "数据清洗、编排与选择"),
    "data-mixing-laws": ("预训练与数据", "数据清洗、编排与选择"),
    "clip": ("多模态基础模型", "视觉 token 与跨模态检索"),
    "blip2": ("多模态基础模型", "跨模态连接器与冻结骨干"),
    "llava": ("多模态基础模型", "视觉 token 与跨模态检索"),
    "siglip2": ("多模态基础模型", "对比预训练与自蒸馏"),
    "smolvlm": ("多模态基础模型", "高效视觉 token 压缩"),
    "gas": ("多模态基础模型", "生成辅助监督与理解增强"),
    "speculative-decoding": ("推理与系统效率", "推测解码与 KV cache"),
    "awq": ("推理与系统效率", "量化"),
    "medusa": ("推理与系统效率", "推测解码与 KV cache"),
}
FOUNDATION_DOMAIN_ORDER = (
    "网络架构",
    "注意力与长上下文",
    "预训练与数据",
    "多模态基础模型",
    "推理与系统效率",
)
MULTIMODAL_ADAPTER_KEYS = {"clip", "blip2", "llava", "siglip2", "smolvlm", "gas"}


def read_method_summary(module: str, link: str) -> str:
    """Read the canonical Chinese method summary from a paper detail page."""

    page = DOCS / module / link
    text = page.read_text(encoding="utf-8")
    if BACKGROUND_HEADING not in text:
        raise ValueError(f"{page} missing {BACKGROUND_HEADING}")

    paragraph: list[str] = []
    for line in text.split(BACKGROUND_HEADING, 1)[1].splitlines():
        stripped = line.strip()
        if not stripped:
            if paragraph:
                break
            continue
        if stripped.startswith(("#", "```", "<!--")):
            if paragraph:
                break
            continue
        paragraph.append(stripped)

    summary = re.sub(r"\s+", " ", " ".join(paragraph)).strip()
    # Markdown source wraps Chinese prose across physical lines. Joining those
    # lines with a normal space must not leave artifacts such as “执行记录 成”.
    summary = re.sub(
        r"(?<=[\u3400-\u4dbf\u4e00-\u9fff]) "
        r"(?=[\u3400-\u4dbf\u4e00-\u9fff])",
        "",
        summary,
    )
    summary = re.sub(r"(?<=[，。；：、！？]) +", "", summary)
    summary = re.sub(r" +(?=[，。；：、！？])", "", summary)
    # Browse pages should stay scannable like the recommendation catalog:
    # retain the problem statement and the main mechanism, not the full section.
    sentences = re.findall(r"[^。]+(?:。|$)", summary)
    summary = "".join(sentences[:2]).strip()
    if not summary:
        raise ValueError(f"{page} has no method summary below {BACKGROUND_HEADING}")
    if len(summary) < 35:
        summary += "本地实现保留决定性状态转换，并输出统一预算下可审计的中间量。"
    return summary


def high_cost_notice(paper: dict) -> str:
    if paper.get("implementation_status") != "deferred_high_cost":
        return ""
    if paper.get("review_done") is True:
        return "成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。"
    return "成本过高，暂不复现；待验收，未注册可执行入口。"


def research_only_notice(paper: dict) -> str:
    """Do not turn research-only keys into runnable adapter claims or fake costs."""
    if paper.get("implementation_status") != "review_only":
        return high_cost_notice(paper)
    if paper.get("full_experiment_status") == "not_reproduced_private_assets":
        return "私有资产缺失，不复现（审查 DONE）；成本未知，无可执行入口。"
    if paper.get("full_experiment_status") == "not_reproduced_high_cost":
        return "成本过高，不复现（审查 DONE）；仅研究资料，无可执行入口。"
    return "仅研究资料，未复现；无可执行入口。"


def read_rows(module: str, domain: str | None = None) -> list[dict[str, str]]:
    manifest = json.loads(
        (DOCS / "research-manifest.json").read_text(encoding="utf-8")
    )
    rows = []
    for paper in manifest["papers"]:
        if paper["domain"] != (domain or module):
            continue
        detail_path = paper["detail_path"]
        link = (
            detail_path.removeprefix(f"{module}/")
            if detail_path.startswith(f"{module}/")
            else f"../{detail_path}"
        )
        page_metadata = _paper_page_metadata(module, link)
        date = paper.get("published") or "未标注"
        author = paper.get("first_author")
        organization = paper.get("first_author_affiliation")
        if module in {"post-training", "agent-research"} and (
            not author or not organization
        ):
            raise ValueError(f"{module}/{paper['key']} has incomplete author metadata")
        adapter = paper.get("adapter")
        if not organization and isinstance(adapter, dict):
            organization = adapter.get("organization")
        if date == "未标注":
            candidate = page_metadata.get("首次公开日期", "")
            match = re.match(r"(\d{4}-\d{2}-\d{2})(?!\d)", candidate)
            if match:
                date = match.group(1)
        organization = organization or page_metadata.get("公司/机构")
        author = author or "未单独登记"
        organization = organization or "未标注机构"
        topic = (paper.get("topic") or ["其他"])[0]
        if module == "reproductions":
            topic = _recommendation_primary_topics().get(
                Path(paper["detail_path"]).parent.name, topic
            )
        elif module == "foundation-models":
            topic = FOUNDATION_TOPIC_HIERARCHY.get(
                paper["key"], (topic, topic)
            )[0]
        rows.append({
            "topic": topic,
            "title": paper["title"],
            "paper_url": paper["paper_url"],
            "link": link,
            "info": f"{organization}，{date}",
            "code": paper.get("code") or "未发现官方代码",
            "code_note": paper.get("code_status") or paper.get("code_license") or "",
            "key": paper["key"],
            "year": date[:4] if date != "未标注" else date,
            "date": date,
            "institution": organization,
            "first-author": author,
            "organization": organization,
            "summary": read_method_summary(module, link) + (
                f" **{research_only_notice(paper)}**"
                if paper.get("implementation_status") in {"deferred_high_cost", "review_only"} else ""
            ),
            "execution_label": (
                f"资料键 `{paper['key']}`：{research_only_notice(paper)}"
                if paper.get("implementation_status") == "review_only"
                else
                f"计划键 `{paper['key']}`：{research_only_notice(paper)}"
                if paper.get("implementation_status") == "deferred_high_cost"
                else f"`{paper['key']}`：CPU 评测接口，不执行模型"
                if paper.get("implementation_status") == "evaluation_protocol_interface"
                else f"`{paper['key']}`：仅低成本组件，完整实验不复现"
                if paper.get("implementation_status") == "component_only"
                else f"`{paper['key']}`"
            ),
        })
    return rows


def _paper_page_metadata(module: str, link: str) -> dict[str, str]:
    page = DOCS / module / link
    text = page.read_text(encoding="utf-8")
    values = {}
    for field in ("公司/机构", "首次公开日期"):
        match = re.search(
            rf"^\|\s*{re.escape(field)}\s*\|\s*([^|]+?)\s*\|$",
            text,
            re.MULTILINE,
        )
        if match:
            values[field] = match.group(1).strip()
    return values


@lru_cache(maxsize=1)
def _recommendation_primary_topics() -> dict[str, str]:
    """Use the first high-level Chinese browse topic as the compact index label."""

    topics = {}
    heading = "其他"
    for line in (
        DOCS / "reproductions" / "catalog" / "by-topic.md"
    ).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            heading = line.removeprefix("## ").strip()
            continue
        match = re.search(r"\]\(\.\./([^/]+)/README\.md\)", line)
        if match:
            topics.setdefault(match.group(1), heading)
    return topics


def render_method_index(
    module: str, label: str, domain: str | None = None
) -> str:
    """Generate the compact method table from the unified manifest."""

    organization_heading = (
        "一作机构与日期"
        if module in {"post-training", "agent-research"}
        else "机构与日期"
    )
    lines = [
        f"# {label}论文与资料索引",
        "",
        "本页由统一论文规格生成的 `docs/research-manifest.json` 构建；元数据维护入口是",
        "打包的 `paper.yaml` 和按领域保存的 catalog 规格，不直接编辑生成产物。",
        "背景、架构、公式、原文效果和本地实验请进入独立详情页。",
        "",
        "## 论文实现与研究资料",
        "",
        '<div class="ar-method-index" markdown>',
        "",
        f"| 方向 | 方法 | {organization_heading} | 原作者代码 | 本地入口 |",
        "|---|---|---|---|---|",
    ]
    for row in _date_descending(read_rows(module, domain)):
        code = row["code"]
        if code.startswith("http"):
            label = "原作者入口" if row["code_note"] else "已开源"
            code = f"[{label}]({code})"
            if row["code_note"]:
                code += f"；{row['code_note']}"
        link = f"../{row['link']}" if module == "reproductions" else row["link"]
        lines.append(
            f"| {row['topic']} | [{row['title']}]({link}) | "
            f"{row['institution']}，{row['date']} | {code} | {row['execution_label']} |"
        )
    lines.extend(["", "</div>"])
    browse_links = (
        (
            "- [按公司](by-company.md)",
            "- [按主题](by-topic.md)",
            "- [按年月](by-month.md)",
        )
        if module == "reproductions"
        else (
            "- [按机构/公司/学校](catalog/by-organization.md)",
            "- [按主题](catalog/by-topic.md)",
            "- [按年份](catalog/by-year.md)",
        )
    )
    lines.extend(["", "分类浏览：", "", *browse_links, ""])
    return "\n".join(lines)


def _normalize_affiliation(value: str) -> str:
    value = value.strip()
    return AFFILIATION_ALIASES.get(value, value)


def render(module: str, dimension: str, title: str) -> str:
    if dimension == "topic":
        return render_topic_hierarchy(module, title)

    groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in read_rows(module):
        groups[row[dimension]].append(row)
    lines = [
        f"# {title}",
        "",
        BROWSE_INTROS[dimension],
        "",
    ]
    group_order = (
        sorted(groups, key=lambda group: (group.isdigit(), group), reverse=True)
        if dimension == "year" else sorted(groups)
    )
    for group in group_order:
        lines.extend([f"## {group}", ""])
        ordered = _date_descending(groups[group])
        for row in ordered:
            date_prefix = (
                f"{row['date'][:7]} · "
                if dimension == "year"
                else f"{row['date']} · 一作：{row['first-author']} · "
            )
            lines.append(
                f"- {date_prefix}[{row['title']}](../{row['link']})"
                f"（`{row['key']}`）："
                f"{row['summary']}"
            )
        lines.append("")
    return "\n".join(lines)


def render_topic_hierarchy(module: str, title: str) -> str:
    """Render a compact two-level topic hierarchy for the browse page."""

    hierarchy: dict[str, dict[str, list[dict[str, str]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    mapping = TOPIC_HIERARCHY[module]
    for row in read_rows(module):
        domain, cluster = mapping.get(row["key"], mapping.get(row["topic"], ("其他", row["topic"])))
        hierarchy[domain][cluster].append(row)

    lines = [f"# {title}", "", BROWSE_INTROS["topic"], ""]
    for domain, clusters in hierarchy.items():
        lines.extend([f"## {domain}", ""])
        for cluster, rows in clusters.items():
            lines.extend([f"### {cluster}", ""])
            for row in _date_descending(rows):
                lines.append(
                    f"- [{row['title']}](../{row['link']})"
                    f"（`{row['key']}`）：{row['summary']}"
                )
            lines.append("")
    return "\n".join(lines)


def _date_descending(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Newest first, with title ascending as a deterministic same-day tie-break."""

    ordered = sorted(rows, key=lambda item: item["title"].lower())
    return sorted(ordered, key=lambda item: item["date"]
                  if re.fullmatch(r"\d{4}(?:-\d{2}){0,2}", item["date"]) else "", reverse=True)


def _paper_date(link: str) -> str:
    page = DOCS / "reproductions" / link.removeprefix("../")
    # Standalone components use the canonical catalog metadata, not a guessed
    # Markdown table label. Their pages are not legacy model-adapter READMEs.
    detail = page.resolve().relative_to(DOCS.resolve()).as_posix()
    if detail.startswith("recommendation-components/"):
        manifest = json.loads((DOCS / "research-manifest.json").read_text())
        matches = [row for row in manifest["papers"] if row["detail_path"] == detail]
        if len(matches) != 1 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", matches[0].get("published", "")):
            raise ValueError(f"{page} missing unique canonical first-publication date")
        return matches[0]["published"]
    text = page.read_text(encoding="utf-8")
    match = re.search(r"^\| 首次公开日期 \| (\d{4}-\d{2}-\d{2})", text, re.MULTILINE)
    if not match:
        raise ValueError(f"{page} missing exact first-publication date")
    return match.group(1)


def reproduction_doc_links() -> dict[str, str]:
    """Map adapter keys to their stable reproduction README paths."""

    text = (DOCS / "reproductions" / "README.md").read_text(encoding="utf-8")
    links = dict(
        re.findall(
            r"`([^`]+)` · \[[^\]]+\]\(([^)]+/README\.md)\)",
            text,
        )
    )
    adapters = {adapter.key for adapter in list_adapters()}
    missing = adapters - links.keys()
    if missing:
        raise ValueError(f"reproduction overview missing adapter links: {sorted(missing)}")
    return links


def reproduction_summary(link: str) -> str:
    """Read the concise Chinese mechanism summary from a reproduction page."""

    page = DOCS / "reproductions" / link
    text = page.read_text(encoding="utf-8")
    if BACKGROUND_HEADING not in text:
        raise ValueError(f"{page} missing {BACKGROUND_HEADING}")
    paragraph: list[str] = []
    for line in text.split(BACKGROUND_HEADING, 1)[1].splitlines():
        stripped = line.strip()
        if not stripped:
            if paragraph:
                break
            continue
        if stripped.startswith(("#", "```", "<!--")):
            if paragraph:
                break
            continue
        paragraph.append(stripped)
    summary = re.sub(r"\s+", " ", " ".join(paragraph)).strip()
    summary = re.sub(
        r"(?<=[\u3400-\u4dbf\u4e00-\u9fff]) (?=[\u3400-\u4dbf\u4e00-\u9fff])",
        "",
        summary,
    )
    sentences = re.findall(r"[^。]+(?:。|$)", summary)
    return "".join(sentences[:2]).strip()


def detail_summary(path: str) -> str:
    """Read the same concise summary from any manifest-backed detail page."""

    page = DOCS / path
    text = page.read_text(encoding="utf-8")
    paragraph = []
    for line in text.split(BACKGROUND_HEADING, 1)[1].splitlines():
        stripped = line.strip()
        if not stripped:
            if paragraph:
                break
            continue
        if stripped.startswith(("#", "```", "<!--")):
            if paragraph:
                break
            continue
        paragraph.append(stripped)
    return re.sub(r"\s+", " ", " ".join(paragraph)).strip()


def manifest_domain_rows(domain: str, hierarchy: dict[str, tuple[str, str]]) -> list[dict[str, str]]:
    payload = json.loads((DOCS / "research-manifest.json").read_text(encoding="utf-8"))
    rows = []
    for paper in payload["papers"]:
        if paper["domain"] != domain:
            continue
        cluster = hierarchy.get(paper["key"])
        if cluster is None:
            continue
        rows.append({
            "key": paper["key"], "title": paper["title"],
            "link": paper["detail_path"], "href": f"../../{paper['detail_path']}",
            "index_href": f"../{paper['detail_path']}",
            "organization": _normalize_affiliation(paper["first_author_affiliation"].split(" / ", 1)[0]),
            "date": paper["published"],
            "summary": detail_summary(paper["detail_path"]) + (
                f" **{research_only_notice(paper)}**"
                if paper.get("implementation_status") in {"deferred_high_cost", "review_only"} else ""
            ),
            "domain": cluster[0], "cluster": cluster[1],
            "implementation_status": paper.get("implementation_status", ""),
        })
    return rows


def foundation_rows() -> list[dict[str, str]]:
    links = reproduction_doc_links()
    manifest = json.loads((DOCS / "research-manifest.json").read_text(encoding="utf-8"))
    domains = {paper["key"]: paper["domain"] for paper in manifest["papers"]}
    rows = []
    for adapter in list_adapters():
        paper = adapter.paper
        # A shared LLM runtime is not a research-domain assignment. The canonical
        # catalog owns routing, including Agent and multimodal checkpoint methods.
        if paper.track != "llm" or domains.get(adapter.key) != "foundation-models":
            continue
        try:
            domain, cluster = FOUNDATION_TOPIC_HIERARCHY[adapter.key]
        except KeyError as error:
            raise ValueError(
                f"foundation adapter {adapter.key} missing topic hierarchy"
            ) from error
        link = links[adapter.key]
        rows.append(
            {
                "key": adapter.key,
                "title": paper.title,
                "link": link,
                "href": f"../../reproductions/{link}",
                "organization": foundation_first_author_affiliation(
                    adapter.key, paper.organization or "作者团队"
                ),
                "date": _paper_date(link),
                "summary": reproduction_summary(link),
                "domain": domain,
                "cluster": cluster,
            }
        )
    extra = manifest_domain_rows("foundation-models", {
        "sourcekv": FOUNDATION_TOPIC_HIERARCHY["sourcekv"],
        "rank1-first": FOUNDATION_TOPIC_HIERARCHY["rank1-first"],
        "calibflow": FOUNDATION_TOPIC_HIERARCHY["calibflow"],
        "inferential-distance": FOUNDATION_TOPIC_HIERARCHY["inferential-distance"],
        "loo-ridge": FOUNDATION_TOPIC_HIERARCHY["loo-ridge"],
        "rebasis-compression": FOUNDATION_TOPIC_HIERARCHY["rebasis-compression"],
        "closed-book-thinking": FOUNDATION_TOPIC_HIERARCHY["closed-book-thinking"],
        "contention-aware-kv": FOUNDATION_TOPIC_HIERARCHY["contention-aware-kv"],
        "cap-track": ("推理与系统效率", "推测解码与 KV cache"),
        "kv2-cache": ("推理与系统效率", "推测解码与 KV cache"),
        "task-operators": ("注意力与长上下文", "稀疏、门控与动态注意力"),
        "function-coordinate-forecast": FOUNDATION_TOPIC_HIERARCHY["function-coordinate-forecast"],
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in ("ark-attention", "grid-masked-decoding")},
        "unwrite": FOUNDATION_TOPIC_HIERARCHY["unwrite"],
        "spanner": FOUNDATION_TOPIC_HIERARCHY["spanner"],
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "pairwise-eprocess-ranking", "seese3", "mobilellm-r2", "step-jepa",
        )},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "memryoshka", "four-token-waldo", "fisher-allocation", "universal-scaling",
            "serf", "conformal-unlearning", "mage-rulers", "scale4d",
        )},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in ("integral-deltanet", "deco-attention", "rap", "duomi", "jepa-eu")},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in ("udvr", "thresholded-longce", "criticjepa")},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in ("deep-cross-attention", "stablekl")},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in ("aimuon", "spot-bench", "disco", "frontier-replay", "mv-jepa", "e-rwsc")},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in ("hisa", "canon-layers-scale")},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "kernel-ridge-attention", "narrow-spec", "loopcache-interface", "counterfactual-wm",
        )},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "vishead-spec", "spool", "infuseloop", "echomoe", "wm-quant", "fm-mamba",
            "lara-plus-plus", "gaugerope", "risa", "cascadejepa", "beyond-bitwidth", "latent-feedback-scaling",
            "simq", "unigraph", "dealrank", "efficient-evals-tensor",
        )},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "hvmap", "mixed-signals-weights", "stratified-retention-protocol",
            "tokenization-premium", "runway-inference-protocol", "smart-model-routing",
        )},
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "unbundling-vision", "archspace", "d-jepa", "duojepa", "spectral-ghost",
        )},
        "real-loss": ("推理与系统效率", "推测解码与 KV cache"),
        "adindex": ("注意力与长上下文", "稀疏、门控与动态注意力"),
        "b3": ("推理与系统效率", "扩散解码与缓存"),
        "stochastic-rounding": ("预训练与数据", "优化器与训练稳定性"),
        "convpe": ("注意力与长上下文", "卷积位置偏置"),
        "ginger": ("推理与系统效率", "量化近邻图检索"),
        "e-means": ("推理与系统效率", "向量索引与聚类训练"),
        "pipnn-ii": ("推理与系统效率", "量化近邻图构建"),
        "semantic-block-sparse-attention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
        "anchor-kv": ("注意力与长上下文", "跨层共享状态与测试时训练"),
        "multi-layer-indexer": ("推理与系统效率", "稀疏注意力选择与服务重叠"),
        "proland": ("预训练与数据", "优化器与参数高效微调"),
        "gavagai": ("多模态基础模型", "词语与区域对齐"),
        "xla-trenches": ("推理与系统效率", "编译器正确性与分层故障隔离"),
        "merlin": ("注意力与长上下文", "多状态线性注意力"),
        "fold-bias": ("推理与系统效率", "KV cache 与上下文压缩"),
        "swim": ("网络架构", "JEPA 与决策表征"),
        "rescom": ("推理与系统效率", "量化与残差补偿"),
        "hope-hilbert": ("推理与系统效率", "结构剪枝与可逆压缩"),
        "select-ttt": ("注意力与长上下文", "查询条件测试时训练"),
        "sleep-lti": ("预训练与数据", "持续学习与记忆巩固"),
        "gui-jepa": ("网络架构", "JEPA 与决策表征"),
        "detector-scope": ("推理与系统效率", "可审计检测与激活解释"),
        "dt-jepa": ("网络架构", "JEPA 与决策表征"),
        "editjev": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "lazyflash": ("注意力与长上下文", "注意力内核与反向传播"),
        "pathjev": ("多模态基础模型", "医学图像与结构化视觉决策"),
        "taskpress": ("注意力与长上下文", "任务引导 KV cache 压缩"),
        "combinatorial-watermark": ("推理与系统效率", "生成水印与编辑检测"),
        "interpolated-null-calibration": ("推理与系统效率", "检索与重排序校准"),
        "xlgobench": ("推理与系统效率", "多语言算法评测协议"),
        "mechanistic-etm": ("网络架构", "机制解释与主题模型"),
        "cross-lingual-exploration": ("推理与系统效率", "多语言知识探索"),
        "inside-jepa": ("网络架构", "JEPA 与关系表征"),
        "ttr-compressor": ("注意力与长上下文", "序列压缩与可微测试时回归"),
        "gemma-priority-protocol": ("推理与系统效率", "能力评测与推理协议"),
        "rkl-policy-distillation": ("预训练与数据", "蒸馏理论与有限策略学习"),
        "openattention": ("注意力与长上下文", "稀疏、门控与动态注意力"),
        "moezip": ("推理与系统效率", "MoE路由与 KV cache"),
        "jev-dlc": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "alps": ("网络架构", "JEPA 与几何表征"),
        "right-on-q": ("推理与系统效率", "量化"),
        "jev-multicorrect": ("推理与系统效率", "System One / JEV 检索评测协议"),
        "deepsea": ("推理与系统效率", "多语言评测与评分协议"),
        "flint": ("推理与系统效率", "多向量检索与固定预算池化"),
        "stratified-sparse-attention": ("注意力与长上下文", "稀疏采样与估计"),
        "race-rope-compression": ("注意力与长上下文", "RoPE 与原生维度压缩"),
        "locale-jepa": ("网络架构", "JEPA 与几何表征"),
        "esc": ("多模态基础模型", "几何一致新视角生成"),
        "me-pois": ("多模态基础模型", "移动轨迹与地点表征"),
        "modular-robust-generative": ("网络架构", "生成专家与鲁棒门控"),
        "data-quality-lsa": ("预训练与数据", "预训练与后训练协同"),
        "activation-model-scanner": ("推理与系统效率", "安全结构与激活诊断"),
        "proeval": ("推理与系统效率", "主动评测与性能估计"),
        "hfe": ("推理与系统效率", "能力评测与推理协议"),
        "mild": ("推理与系统效率", "模型路由与动态计算"),
        "video-encoder-selection": ("多模态基础模型", "视频理解与 token 压缩"),
        "adamw4bit": ("预训练与数据", "优化器与训练稳定性"),
        "af-muon": ("预训练与数据", "优化器与训练稳定性"),
        "agentkv": ("推理与系统效率", "Agent 推理与 KV cache"),
        "aspire": ("推理与系统效率", "推测解码与 KV cache"),
        "chinese-jev": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "criticl": ("推理与系统效率", "上下文学习与自适应推理"),
        "dqwen35": ("网络架构", "扩散与生成式模型"),
        "eco-optimizer": ("预训练与数据", "优化器与训练稳定性"),
        "frac-ssm": ("注意力与长上下文", "线性注意力与状态空间"),
        "frames-on-demand": ("多模态基础模型", "视频理解与 token 压缩"),
        "fuse-verifiers": ("推理与系统效率", "验证器与结果集成"),
        "gemini-for-google": ("预训练与数据", "企业数据与领域适配"),
        "gliclass": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "hawk": ("多模态基础模型", "视觉语言适配与高效推理"),
        "irekogpt": ("推理与系统效率", "动态计算与模型压缩"),
        "jev-regional-transfer": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "jev-request-audit": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "leapquant": ("推理与系统效率", "量化"),
        "lift-feedback": ("网络架构", "循环与弹性深度"),
        "llm2jev": ("推理与系统效率", "System One / JEV 与结构化决策"),
        "loopspec": ("推理与系统效率", "推测解码与 KV cache"),
        "metaencoder": ("多模态基础模型", "自然语言决策编码器"),
        "ms-gla": ("注意力与长上下文", "线性注意力与状态空间"),
        "musec": ("预训练与数据", "优化器与训练稳定性"),
        "mwop": ("多模态基础模型", "视觉语言适配与高效推理"),
        "oda": ("注意力与长上下文", "KV cache 与上下文压缩"),
        "anycontrast": ("多模态基础模型", "视觉 token 与跨模态检索"),
        "omni-embed-mini": ("多模态基础模型", "视觉 token 与跨模态检索"),
        "omnikvquant": ("推理与系统效率", "量化"),
        "r4t": ("推理与系统效率", "生成式检索与结构化决策"),
        "rea": ("注意力与长上下文", "KV cache 与上下文压缩"),
        "repeat-aware-moe": ("网络架构", "MoE 与动态路由"),
        "sensenova-u1-5": ("多模态基础模型", "视觉生成与理解"),
        "stepquant": ("推理与系统效率", "量化"),
        "swrouter": ("推理与系统效率", "模型路由与动态计算"),
        "taco-optimizer": ("预训练与数据", "优化器与训练稳定性"),
        "telescopic-lm": ("网络架构", "循环与弹性深度"),
        "triadic-linear-attention": ("注意力与长上下文", "线性注意力与状态空间"),
        "veto": ("多模态基础模型", "视频理解与 token 压缩"),
        "t-muon": ("预训练与数据", "优化器与训练稳定性"),
        "time-jepa": ("多模态基础模型", "JEPA与物理态监督"),
        "kronlstm": ("网络架构", "循环记忆与序列混合"),
        "muse-glimmer-30b": ("网络架构", "端侧多模态Agent模型"),
        "ego-p2c": ("多模态基础模型", "角色协作与策略蒸馏"),
        "bmuon": ("预训练与数据", "优化器与训练稳定性"),
        "sink-sparse": ("注意力与长上下文", "稀疏注意力与视频生成"),
        "ppmem": ("多模态基础模型", "世界模型与具身控制"),
        "jev-portuguese-ir": ("推理与系统效率", "System One / JEV 检索评测协议"),
        "fpot": ("推理与系统效率", "量化"),
        "lamp": ("多模态基础模型", "视觉语言适配与表征"),
        "gen4p": ("多模态基础模型", "世界模型与具身控制"),
        "memory-mosaics-plus": ("网络架构", "条件记忆与知识注入"),
        "mjev-spatial": ("多模态基础模型", "空间理解与结构化视觉推理"),
        "adaloop-vision": ("多模态基础模型", "循环视觉编码与自适应计算"),
        "rr-vlm": ("多模态基础模型", "循环视觉编码与自适应计算"),
        "softcache": ("推理与系统效率", "扩散解码与缓存"),
        "gazewam": ("多模态基础模型", "世界模型与具身控制"),
        "egojepa": ("多模态基础模型", "世界模型与具身控制"),
        "remote-kv-tiers": ("推理与系统效率", "并行服务与 KV cache"),
        **{key: FOUNDATION_TOPIC_HIERARCHY[key] for key in (
            "prism-1", "langdit", "muon-paired-budget",
            "drop-kv", "mirror-moe", "bit-sparse", "lct", "roleq", "hardware-diversity",
            "rosetta-unification", "lidas", "thinking-to-recall", "latent-generalization",
            "llm-stochasticity", "ecg-rag", "continuousbench", "qe-length-normalization",
            "cultural-cue", "decoding-constrained-beam", "storyscope",
        )},
        "selective-reasoning": ("推理与系统效率", "结构化决策与自适应推理"),
        "jepa-prediction-planning": FOUNDATION_TOPIC_HIERARCHY["jepa-prediction-planning"],
        "ev-jepa": FOUNDATION_TOPIC_HIERARCHY["ev-jepa"],
        "data-space-iteration": ("网络架构", "扩散与生成式模型"),
        "vfold": ("推理与系统效率", "推测解码与 KV cache"),
        "sparse-decoding": ("推理与系统效率", "动态计算与模型压缩"),
        "elastic-expert-routing": ("网络架构", "MoE 与动态路由"),
        "jev-capability": ("推理与系统效率", "能力评测与推理协议"),
        "tess": ("预训练与数据", "数据选择与质量估计"),
        "echo": ("推理与系统效率", "推测解码与 KV cache"),
        "open-1b-audit": ("预训练与数据", "训练框架与可组合实验"),
        "persistent-recurrent-memory": ("网络架构", "条件记忆与知识注入"),
        "register-tokens-dllm": ("注意力与长上下文", "稀疏、门控与动态注意力"),
        "vjepa-policy": ("多模态基础模型", "世界模型与具身控制"),
        "ce-guided-moe": ("网络架构", "MoE 与动态路由"),
        "tadm": ("推理与系统效率", "扩散解码与缓存"),
        "pumba": ("预训练与数据", "扩散语言模型训练"),
        "splash": ("推理与系统效率", "并行服务与 KV cache"),
        "novelty-patching": ("预训练与数据", "字节级建模与因果分块"),
        "rope-relay": ("推理与系统效率", "推测解码与 KV cache"),
        "cots": ("推理与系统效率", "结构化决策与自适应推理"),
    })
    combined = rows + extra
    expected = {paper["key"] for paper in manifest["papers"] if paper["domain"] == "foundation-models"}
    observed = {row["key"] for row in combined}
    if expected != observed or len(combined) != len(observed):
        raise ValueError(f"foundation browse coverage differs from manifest: missing={sorted(expected - observed)}, "
                         f"extra={sorted(observed - expected)}; each key must occur once")
    return _date_descending(combined)


def foundation_first_author_affiliation(key: str, organization: str) -> str:
    """Use the first affiliation listed in the foundation paper metadata."""

    overrides = {
        "penelope": "论文未列机构",
        "rd-attnres": "论文未列机构",
        "mobius-rope": "Independent researchers",
        "naju": "Independent researchers",
    }
    if key in overrides:
        return overrides[key]
    if any(marker in organization for marker in INVALID_AFFILIATION_MARKERS):
        raise ValueError(f"foundation/{key} needs a verified first-author affiliation")
    return _normalize_affiliation(organization.split(" / ", 1)[0])


def render_foundation_catalog(dimension: str) -> str:
    rows = foundation_rows()
    titles = {
        "organization": "基础模型：按机构/公司/学校",
        "topic": "基础模型：按主题",
        "year": "基础模型：按年份",
    }
    intros = {
        "organization": (
            "按论文一作的第一署名单位聚合；单位内按首次公开日期倒序排列。"
            "联合工作只归入一作的第一署名单位，不会重复归入全部合作单位。"
        ),
        "topic": (
            "采用“研究方向 → 方法簇 → 论文”的两级结构，覆盖架构、预训练、多模态"
            "和推理效率；训练后算法进入独立的 LLM 后训练研究域。"
        ),
        "year": "按首次公开年份浏览；同年论文按日期倒序排列。",
    }
    lines = [f"# {titles[dimension]}", "", intros[dimension], ""]
    if dimension == "topic":
        hierarchy: dict[str, dict[str, list[dict[str, str]]]] = defaultdict(
            lambda: defaultdict(list)
        )
        for row in rows:
            hierarchy[row["domain"]][row["cluster"]].append(row)
        for domain in FOUNDATION_DOMAIN_ORDER:
            clusters = hierarchy[domain]
            lines.extend([f"## {domain}", ""])
            for cluster, papers in clusters.items():
                lines.extend([f"### {cluster}", ""])
                for row in _date_descending(papers):
                    lines.append(
                        f"- [{row['title']}]({row['href']})"
                        f"（`{row['key']}`）：{row['summary']}"
                    )
                lines.append("")
        return "\n".join(lines)

    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        group = row["date"][:4] if dimension == "year" else row["organization"]
        grouped[group].append(row)
    for group in sorted(grouped, reverse=dimension == "year"):
        lines.extend([f"## {group}", ""])
        for row in _date_descending(grouped[group]):
            prefix = f"{row['date'][:7]} · " if dimension == "year" else f"{row['date']} · "
            lines.append(
                f"- {prefix}[{row['title']}]({row['href']})"
                f"（`{row['key']}`）：{row['summary']}"
            )
        lines.append("")
    return "\n".join(lines)


def multimodal_rows() -> list[dict[str, str]]:
    """Return paper rows that belong to the dedicated multimodal research view."""

    rows = [row for row in foundation_rows() if row["key"] in MULTIMODAL_ADAPTER_KEYS]
    for row in rows:
        row["index_href"] = f"../reproductions/{row['link']}"
    rows.extend(manifest_domain_rows("multimodal-models", {
        "fuxi-role": ("视觉生成与编辑", "多实例编辑与注意力隔离"),
        "loopmap-stop": ("视觉世界模型与时序推理", "视觉状态转移监督"),
        "deformer": ("多模态基础模型", "音乐音源分离"),
        "gemini-4-audio": ("多模态基础模型", "原生音频与实时交互"),
        "video-zero-shot": ("生成式视觉任务求解", "零样本感知与推理"),
        "visual-prompt-engineering": ("生成式视觉任务求解", "视觉提示工程"),
        "video-icl": ("生成式视觉任务求解", "无权重更新的视频上下文学习"),
        "genception": ("生成式视觉任务求解", "生成骨干的任务适配"),
        "frozen-forecasting": ("视觉世界模型与时序推理", "未来轨迹与分布评测"),
        "ameli": ("多模态检索", "跨模态对齐与检索"),
        "sears": ("多模态奖励与后训练", "持续指令适配与LoRA合成"),
        "weakness-targeted-rwr": ("多模态奖励与后训练", "图文联合生成与奖励后训练"),
        "agentic-longlive": ("视觉生成与编辑", "长视频生成与Agent记忆"),
        "fend-protocol": ("多模态基础模型", "语音事件与人类误报评测"),
        "rslivebench-uav-protocol": ("视觉世界模型与时序推理", "持续航空空间评测"),
        "multimodal-library-protocol": ("多模态检索", "页面检索与系统测量"),
        "pixvid": ("视觉世界模型与时序推理", "视觉状态转移监督"),
        "avmeme-exam": ("多模态基础模型", "音视频文化理解评测"),
        "mmeb-v3": ("多模态检索", "全模态嵌入与模态遵循"),
        "gslm2": ("多模态基础模型", "多流语音单元与打分"),
        "flexglue": ("多模态基础模型", "图像匹配与稀疏对应"),
        "uniaction": ("视觉世界模型与时序推理", "统一动作表示与条件注意力"),
        "cue2narrate-drl": ("多模态奖励与后训练", "音频描述与对比排序"),
        "naijas2st": ("多模态基础模型", "低资源语音翻译评测"),
        "mveb": ("多模态检索", "视频嵌入统一评测"),
        "aw0": ("视觉世界模型与时序推理", "代码、视频与动作联合生成"),
        "mice": ("视觉生成与编辑", "多实例编辑与注意力隔离"),
        "system-one-rerank": ("多模态检索", "单次前向结构化重排"),
        "cv-opd": ("多模态奖励与后训练", "视觉证据约束蒸馏"),
        "woven": ("视觉世界模型与时序推理", "视觉状态转移监督"),
        "umrm": ("多模态奖励与后训练", "冻结中间层探针与验证器自举"),
        "vcola": ("多模态基础模型", "视觉 token 压缩与动态证据恢复"),
        "vimod": ("多模态基础模型", "视觉 token 压缩与动态证据恢复"),
        "videomm": ("多模态基础模型", "视频理解与 token 压缩"),
        "stacktok": ("多模态基础模型", "视觉 token 与跨模态检索"),
        "embedding-gemma2": ("多模态基础模型", "视觉 token 与跨模态检索"),
    }))
    return _date_descending(rows)


def render_multimodal_method_index() -> str:
    lines = [
        "# 多模态大模型方法索引",
        "",
        "本页汇总论文实现与高成本研究资料；收录不等于已实现。公开数据实跑与 GPU 验收状态请查各篇详情和回执。",
        "底座 connector 与论文 genome 的对应关系也在同一处维护。",
        "",
        "## 论文实现与研究资料",
        "",
        '<div class="ar-method-index" markdown>',
        "",
        "| 方法族 | 论文 / 官方模型 | 机构与日期 | Adapter / 独立组件 |",
        "|---|---|---|---|",
    ]
    for row in multimodal_rows():
        entry = "未复现（仅研究资料）" if row.get("implementation_status") == "review_only" else "未复现（高成本资料）" if row.get("implementation_status") == "deferred_high_cost" else f"`{row['key']}`"
        lines.append(
            f"| {row['cluster']} | [{row['title']}]({row.get('index_href', row['link'].removeprefix('multimodal-models/'))}) | "
            f"{row['organization']}，{row['date']} | {entry} |"
        )
    lines.extend([
        "",
        "</div>",
        "",
        "## 可进入 evolve 的论文算子",
        "",
        "| Genome | 来源 | 主要变化 |",
        "|---|---|---|",
        "| `micro_vlm_linear` | CLIP / LLaVA 基础投影 | 保留全部 patch token 的线性连接器 |",
        "| `micro_vlm_mlp` | LLaVA | 两层非线性 projector |",
        "| `micro_vlm_qformer` | BLIP-2 | 可学习 query cross-attention，16→4 token |",
        "| `micro_vlm_pixelshuffle` | SmolVLM | 2×2 space-to-depth，16→4 token |",
        "| `objective:siglip2` | SigLIP 2 | sigmoid 图文目标与 masked-view consistency |",
        "",
        "分类浏览：[按机构/公司/学校](catalog/by-organization.md) · "
        "[按主题](catalog/by-topic.md) · [按年份](catalog/by-year.md)",
        "",
    ])
    return "\n".join(lines)


def render_multimodal_catalog(dimension: str) -> str:
    rows = multimodal_rows()
    titles = {
        "organization": "多模态大模型：按机构/公司/学校",
        "topic": "多模态大模型：按主题",
        "year": "多模态大模型：按年份",
    }
    intros = {
        "organization": "按论文一作第一署名单位聚合；单位内按首次公开日期倒序排列。",
        "topic": "按跨模态训练目标、连接器与视觉 token 压缩分组；每篇论文独占一行。",
        "year": "按 arXiv v1 首次公开年份浏览；同年论文按日期倒序排列。",
    }
    lines = [f"# {titles[dimension]}", "", intros[dimension], ""]
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        if dimension == "organization":
            group = row["organization"]
        elif dimension == "year":
            group = row["date"][:4]
        else:
            group = row["cluster"]
        grouped[group].append(row)
    for group in sorted(grouped, reverse=dimension == "year"):
        lines.extend([f"## {group}", ""])
        for row in _date_descending(grouped[group]):
            prefix = f"{row['date']} · " if dimension != "year" else f"{row['date'][:7]} · "
            lines.append(
                f"- {prefix}[{row['title']}]({row['href']})"
                f"（`{row['key']}`）：{row['summary']}"
            )
        lines.append("")
    return "\n".join(lines)


def remove_non_industrial_entries(path: Path, excluded_links: set[str]) -> None:
    """Keep recommendation browse pages focused on industrial applications."""

    lines = path.read_text(encoding="utf-8").splitlines()
    filtered = [
        line
        for line in lines
        if not any(f"../{link}" in line for link in excluded_links)
    ]

    def prune_empty(head_level: int, source: list[str]) -> list[str]:
        marker = "#" * head_level + " "
        parent = "#" * (head_level - 1) + " "
        output: list[str] = []
        index = 0
        while index < len(source):
            if not source[index].startswith(marker):
                output.append(source[index])
                index += 1
                continue
            end = index + 1
            while end < len(source) and not source[end].startswith((marker, parent)):
                end += 1
            block = source[index:end]
            if any(line.startswith("- [") or "](../" in line for line in block):
                output.extend(block)
            index = end
        return output

    filtered = prune_empty(3, filtered)
    filtered = prune_empty(2, filtered)
    path.write_text("\n".join(filtered).rstrip() + "\n", encoding="utf-8")


def sort_reproduction_catalog(path: Path) -> None:
    """Sort paper bullets newest-first inside every company/topic/month section."""

    lines = path.read_text(encoding="utf-8").splitlines()
    output: list[str] = []
    section: list[str] = []

    def flush() -> None:
        if not section:
            return
        papers = [line for line in section if line.startswith("- ") and "](../" in line]
        if not papers:
            output.extend(section)
            section.clear()
            return
        other = [line for line in section if line not in papers and line.strip()]
        output.extend(other)
        if other:
            output.append("")
        papers.sort(key=lambda line: re.sub(r"^.*\[([^]]+)\].*$", r"\1", line).lower())
        papers.sort(
            key=lambda line: _paper_date(re.search(r"\]\((\.\./[^)]+)\)", line).group(1)),
            reverse=True,
        )
        output.extend(papers)
        output.append("")
        section.clear()

    for line in lines:
        if line.startswith("##"):
            flush()
            output.append(line)
        else:
            section.append(line)
    flush()
    path.write_text("\n".join(output).rstrip() + "\n", encoding="utf-8")


def sync_recommendation_component_browse() -> None:
    """Expose standalone industrial components without inventing model adapters.

    Facts/placement come from the same catalog specs as the method index. Existing
    hand-curated adapter sections remain intact; only each component's own link is
    replaced, making regeneration idempotent.
    """
    papers = json.loads((DOCS / "research-manifest.json").read_text())["papers"]
    rows = [row for row in papers if row["domain"] == "recommendation" and row.get("adapter") is None
            and (row.get("implementation_status") in {"component_only", "evaluation_protocol_interface"}
                 or (row.get("implementation_status") in {"deferred_high_cost", "review_only"} and row.get("summary")))]

    def section_end(lines, start, level):
        for index in range(start + 1, len(lines)):
            match = re.match(r"^(#+) ", lines[index])
            if match and len(match[1]) <= level:
                return index
        return len(lines)

    for name in ("by-company.md", "by-topic.md", "by-month.md"):
        path = DOCS / "reproductions/catalog" / name
        lines = path.read_text().splitlines()
        for row in rows:
            link = "../../" + row["detail_path"]
            lines = [line for line in lines if f"]({link})" not in line]
            if name == "by-company.md":
                headings = [row.get("browse_company") or row["first_author_affiliation"]]
            elif name == "by-month.md":
                headings = [row["published"][:7]]
            else:
                headings = row.get("browse_topic") or ["其他工业组件", row["topic"][0]]
            lower, upper = 0, len(lines)
            for level, title in enumerate(headings, 2):
                heading = "#" * level + " " + title
                found = next((i for i in range(lower, upper) if lines[i] == heading), None)
                if found is None:
                    found = upper
                    lines[found:found] = ["", heading, ""]
                    found += 1
                lower = found + 1
                upper = section_end(lines, found, level)
            summary = row["summary"].strip()
            if row.get("implementation_status") in {"deferred_high_cost", "review_only"}:
                summary += f" **{research_only_notice(row)}**"
            lines[lower:lower] = ["", f"- [{row['title']}]({link})：{summary}", ""]
        path.write_text("\n".join(lines).rstrip() + "\n")


def main() -> None:
    for module, label, domain in (
        ("reproductions", "搜广推与 LLM 应用", "recommendation"),
        ("foundation-models", "基础模型", "foundation-models"),
        ("post-training", "LLM 后训练", "post-training"),
        ("agent-research", "Agent 研究", "agent-research"),
    ):
        method_index = (
            DOCS / module / "catalog" / "README.md"
            if module == "reproductions"
            else DOCS / module / "catalog.md"
        )
        method_index.write_text(
            render_method_index(module, label, domain), encoding="utf-8"
        )
        if module in {"reproductions", "foundation-models"}:
            continue
        target = DOCS / module / "catalog"
        target.mkdir(exist_ok=True)
        for dimension, title in (
            ("organization", f"{label}：按机构/公司/学校"),
            ("topic", f"{label}：按主题"),
            ("year", f"{label}：按年份"),
        ):
            (target / f"by-{dimension}.md").write_text(
                render(module, dimension, title), encoding="utf-8"
            )

    foundation_target = DOCS / "foundation-models" / "catalog"
    foundation_target.mkdir(parents=True, exist_ok=True)
    for dimension in ("organization", "topic", "year"):
        (foundation_target / f"by-{dimension}.md").write_text(
            render_foundation_catalog(dimension), encoding="utf-8"
        )

    multimodal_target = DOCS / "multimodal-models" / "catalog"
    multimodal_target.mkdir(parents=True, exist_ok=True)
    (DOCS / "multimodal-models" / "catalog.md").write_text(
        render_multimodal_method_index(), encoding="utf-8"
    )
    for dimension in ("organization", "topic", "year"):
        (multimodal_target / f"by-{dimension}.md").write_text(
            render_multimodal_catalog(dimension), encoding="utf-8"
        )

    links = reproduction_doc_links()
    llm_links = {
        links[adapter.key]
        for adapter in list_adapters()
        if adapter.paper.track == "llm"
    }
    sync_recommendation_component_browse()
    for name in ("by-company.md", "by-topic.md", "by-month.md"):
        path = DOCS / "reproductions" / "catalog" / name
        remove_non_industrial_entries(path, llm_links)
        sort_reproduction_catalog(path)


if __name__ == "__main__":
    main()
