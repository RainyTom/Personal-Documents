---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Language Agents for Hypothesis-driven Clinical Decision Making with Reinforcement Learning ｜ 强化学习驱动的假设式临床决策语言代理"
authors: ["David Bani-Harouni","Chantal Pellegrini","Ege Özsoy","Nassir Navab","Matthias Keicher"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=7vHUQCMAzG
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Language Agents for Hypothesis-driven Clinical Decision Making with Reinforcement Learning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011252) · [OpenReview](https://openreview.net/forum?id=7vHUQCMAzG) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/language_agents_for_hypothesis-driven_clinical_decision_making_with_reinforcemen/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/fcedb4cd8eea1ac0f139228376e4348d-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：LA-CDM 在回顾性病例模拟中边取证边更新诊断。学术价值在于把假设准确性、置信度和检查决策分开训练；实际可用于研究决策支持系统的复盘指标，不是临床使用建议。类比：先列出最可能解释，再决定哪份材料值得补。

## 知识地图

已有病例信息 → 假设与口述置信度 → 決定停下或索取检查 → 更新状态（PDF pp. 2、5，图 1–2）。

## 论文精读

### Why — 研究动机

一次性提供完整病历会跳过关键问题：信息不齐时是继续收集还是收束判断？固定提示也未必会让模型主动权衡检查成本。

### What — 核心方法

Hypothesis Agent 输出候选诊断和不确定性；Decision Agent 接收当前证据及假设，选择给出诊断或继续取证。

### How — 实现机制

1. 用监督微调训练假设生成；2. 用与判断正误和置信度联动的强化学习奖励训练口述置信度；3. 在回顾性环境中训练决策代理，纳入最终诊断回报，可额外加入检查成本（PDF pp. 4–6，§4）。

### So What — 实验与证据

MIMIC-CDM 四类腹部疾病的回顾性评测（PDF p. 9）：

| 同任务消融 | 类别准确率均值 | 每病例平均检查成本 |
|---|---:|---:|
| 不含成本奖励 / 含成本奖励（表 2） | 82.3% / 81.3% | $1427.85 / $1295.61 |
| 仅决策代理 / 双代理，均无成本奖励（表 3） | 78.5% / 82.3% | $1410.01 / $1427.85 |

这里的费用是作者的评估口径，并非真实临床节省；表 1 的 OASST 来自不同测试集和框架，不作直接比较。

### Now What — 对项目的启发

**我的判断：** 先把试验中的取证顺序和停止理由保存为审阅记录，再讨论是否优化策略；成本、错误和校准应分别报告。

## 术语词典

- **口述置信度**：语言模型输出的自报确信程度；需要在样本层面检验其与实际正确率是否一致。
- **测试路径**：一次模拟中被依次索取的证据序列。

## 批判性评估

**我的判断：** 主要假设是历史病例的已做检查足以覆盖有意义的策略。缺失检查受到原医生的选择影响，无法从该离线试验回答改变检查路径后患者会怎样。宜先在独立机构的数据做锁定策略的静默验证，分人群报告校准与遗漏成本。

## 参考资料

- [Language Agents for Hypothesis-driven Clinical Decision Making with Reinforcement Learning：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/fcedb4cd8eea1ac0f139228376e4348d-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
