---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "AlphaAgentEvo: Evolution-Oriented Alpha Mining via Self-Evolving Agentic Reinforcement Learning ｜ AlphaAgentEvo：通过自我演化智能强化学习实现的进化导向式Alpha采矿"
authors: ["Ziyi Tang","Xuexiong Yin","Weixing Chen","Zechuan Chen","Yongsen Zheng","Wenxuan Ye","Keze Wang","Liang Lin"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=lNmZrawUMu
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# AlphaAgentEvo: Evolution-Oriented Alpha Mining via Self-Evolving Agentic Reinforcement Learning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007685) · [OpenReview](https://openreview.net/forum?id=lNmZrawUMu) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/alphaagentevo_evolution-oriented_alpha_mining_via_self-evolving_agentic_reinforc/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/741aab8b41a2987867acc9939ad50383-Paper-Conference.pdf) · [正式条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/741aab8b41a2987867acc9939ad50383-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** AlphaAgentEvo 将量化因子演化建模为多轮、带工具反馈的强化学习。 **学术价值：** 用任务进展而非终点得分作为训练信号。 **工业价值：** 可借鉴其机制构建离线研究的候选筛选器，不代表可以直接实盘。 **直觉类比：** 每轮实验都留下结果和下一步方向，不是跑完失败就从头重来。

## 知识地图

种子因子 → 生成候选表达式 → 统一回测 → 根据反馈调整搜索 → 用轨迹奖励训练模型（§2–3）。

## 论文精读

### Why — 研究动机

遗传搜索可以改写表达式，但不能直接吸收语言约束或解释失败；通用多代理反复试错也可能只是在重复相近候选。本文考察如何学习连续搜索行为。

### What — 核心方法

强化学习的对象是调用工具、比较子代与更新因子的整条轨迹。奖励兼顾有效调用、探索差异、因子表现和连续进步，以区别偶然高分与可延续的搜索。

### How — 实现机制

1. 给定种子和约束，每轮生成多个表达式并送统一回测器。
2. 使用工具反馈继续改写；用表达式抽象语法树的重叠衡量候选之间的相似度。
3. 对各奖励分量设上限，并给调用计成本；用因子信息比率与连续进步奖励指导训练（PDF 第 4–5 页）。

### So What — 实验与证据

在 AlphaEvo500 的 HS300 评测中，AlphaAgentEvo-4B 的 Pass@3 为 0.97，使用同一回测工具与调用预算的 GEPA（GPT-5-mini）为 0.87、基础 Qwen3-4B-thinking 为 0.36（PDF 第 6 页，表 1）。Pass@3 按种子统计，要求第三轮前找到信息比率非负且优于种子的候选（PDF 第 5–6 页，§3.1）；这是回测搜索通过率，不是收益率。

### Now What — 对项目的启发

**我的判断：** 有工具评估器的搜索任务，可先记录「无效调用」「重复候选」「只在最后碰巧改善」三类行为，再决定是否值得用轨迹奖励替代终点奖励。

## 术语词典

- **Alpha 因子：** 对资产排序或收益预测有用的计算信号。
- **信息比率（IR）：** 单位主动风险对应的超额收益，用于本文回测评分。

## 批判性评估

**我的判断：** 回测反馈可指导搜索，但假设反复使用反馈不会使策略对时期特性过拟合。应在完全不反馈的后移窗口冻结表达式，加入统一费用与滑点，并分别比较种子改进率、候选相关性和组合表现。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/741aab8b41a2987867acc9939ad50383-Paper-Conference.pdf)：式 4–5、表 1。

项目：[[iclr-2026-agent-reading]]。
