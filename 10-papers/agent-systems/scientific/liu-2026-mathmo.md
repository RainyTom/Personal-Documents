---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MATHMO: Automated Mathematical Modeling Through Adaptive Search ｜ MATHMO：自适应搜索驱动的自动数学建模"
authors: ["Tennison Liu","Mihaela van der Schaar"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=t2fZ2GOwAT
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MATHMO: Automated Mathematical Modeling Through Adaptive Search

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007016) · [OpenReview](https://openreview.net/forum?id=t2fZ2GOwAT) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mathmo_automated_mathematical_modeling_through_adaptive_search/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ebada9442de260501b3305a489a3cc2b-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：先搜建模框架，再搜框架内部候选，在多个目标之间保留可选模型。学术价值是把表示层选择与模型细化放进同一个序贯过程；实际适合显式展示成本、质量与可解释性的取舍。类比：先选交通方式，再比较该方式下的线路，而不是给所有路线硬塞同一个总分。

## 知识地图

问题与目标 → 框架级 Pareto-UCB → 框架内候选 → 代理预测及执行评价 → 更新 Pareto 前沿（PDF pp. 4–6）。

## 论文精读

### Why — 研究动机

同个问题可用不同框架表达，选错框架后即使把参数调得很好，也可能只能在一个不合适的空间里优化；主观目标也难以硬编码。

### What — 核心方法

上层选择值得探索的建模框架，下层探索该框架内的模型—算法对；LLM 充当候选生成器与评价代理，MOSE 用于主观指标。

### How — 实现机制

1. 从自然语言问题提出候选框架；2. 为各框架计算多目标置信上界，从非支配集合中选一个；3. 生成局部候选并用代理估计目标，挑选预计超体积较高的候选；4. 用执行反馈更新客观指标与搜索记录（PDF pp. 4–7）。

### So What — 实验与证据

PDF p. 8 表 1：TSP 超体积，MATHMO 0.998、平坦搜索消融 0.987、随机选框架消融 0.972；JSS 的对应值为 0.994、0.945、0.948。超体积反映同任务的多目标覆盖，不是某个单独目标的最佳值；同表也有平坦消融在一个任务达到 1.000 的反例。

### Now What — 对项目的启发

**我的判断：** 交付候选时并排显示可解释的目标向量与验证结果，允许使用者选折中，不必把偏好隐在一个固定权重里。

## 术语词典

- **Pareto 支配**：所有目标不差且至少一个更好。
- **超体积**：候选前沿与指定参考点所覆盖的目标空间体积。
- **MOSE**：用模型近似主观评价的评分机制。

## 批判性评估

**我的判断：** 搜索依赖 LLM 能提出有效框架、且代理评分排序有一定可信度；超体积消融不能单独验证专家是否认同主观评分。可在固定执行预算下，按框架分层盲评主观指标，再预先改变参考点做敏感性试验。

## 参考资料

- [MATHMO: Automated Mathematical Modeling Through Adaptive Search：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/ebada9442de260501b3305a489a3cc2b-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
