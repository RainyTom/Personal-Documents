---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "TusoAI: Agentic Optimization for Scientific Methods ｜ TusoAI：科学方法代理优化"
authors: ["Alistair Turcan","Kexin Huang","Lei Li","Martin Jinye Zhang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=0M6BfcAVMW
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# TusoAI: Agentic Optimization for Scientific Methods

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011945) · [OpenReview](https://openreview.net/forum?id=0M6BfcAVMW) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/tusoai_agentic_optimization_for_scientific_methods/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/522cc00c26345fa54815ed6262f13a63-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** TusoAI 把文献中的领域知识整理成优化指令树，用评价器和诊断反馈迭代计算方法。 **学术价值：** 比较结构化知识与通用代码优化。 **工业价值：** 可借鉴于有离线评分器的建模研发。 **直觉类比：** 不是每轮都说「把分数提高」，而是按研究手册挑有依据的假设，并保留实验记录。

## 知识地图

任务、数据、评价器 → 文献摘要与知识树 → 挑选候选程序和优化方向 → 运行评估 / 诊断 → 更新方向采样权重（算法 1）。

## 论文精读

### Why — 研究动机

执行已有分析方法与发明更好的计算方法是两类工作。后者要吸收领域经验、尝试模型假设，并把反馈变成下一次可验证的代码修改。

### What — 核心方法

知识树按「优化策略类别 → 具体指令」组织，并额外保留诊断类别；搜索在候选池中反复选择、修改和评估，而不是始终沿单一最佳候选前进（§3）。

### How — 实现机制

1. 摘要化相关论文，再用摘要辅助拟定并收敛知识树内容。
2. 建立初始候选池，从评分较好且有差异的候选出发，选择修改指令或诊断流程。
3. 比较新版与父候选；用结果反馈避免重复，并以 Bayesian 风格更新类别的采样偏好（算法 1，PDF 第 3–5 页）。

### So What — 实验与证据

在表 2（PDF 第 7 页）的科学深度学习评估中，Satellite 的归一分数（越高越好）为 TusoAI 0.89、AIDE 0.83；NinaPro 则为 TusoAI 0.90、WRN default 0.93，说明相对表现随任务而变。论文对表中非代理方法采用 NASBENCH-360 汇报结果并统一方向和尺度，不能据此推断严格同算力比较。表 3（PDF 第 8 页）还在作者设置下报告去掉知识树相关部件或诊断后的消融。

### Now What — 对项目的启发

**我的判断：** 先在天气或公开遥感等非敏感任务上试验：把文献启发、代码 diff、验证收益和失败原因绑定到同一条候选记录，区分「提案多样」与「改动有效」。

## 术语词典

- **知识树：** 按类别索引优化指令的分层表示，不是已有方法的搜索结果树。
- **诊断反馈：** 用误差或模型行为日志定位下一步，再决定具体修改。

## 批判性评估

**我的判断：** 搜索依赖评价器体现真实研究目标，否则反复优化可能只适应验证分数；汇总分数不回答迁移稳定性。后续在公开遥感数据上按地区做锁定外测集，等时间和模型调用预算下比较知识树、平铺知识和无知识策略。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/522cc00c26345fa54815ed6262f13a63-Paper-Conference.pdf)：§3、算法 1、表 2–3。本文用非敏感任务讨论评估，不展开生物应用实现。

项目：[[iclr-2026-agent-reading]]。
