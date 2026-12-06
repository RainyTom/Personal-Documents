---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Can Language Models Discover Scaling Laws? ｜ 语言模型能否发现缩放定律？"
authors: ["Haowei Lin","Haotian Ye","Wenzheng Feng","Quzhe Huang","Yujun Li","Hubert Lim","Zhengrui Li","Xiangyu Wang","Jianzhu Ma","Yitao Liang","James Zou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=TPTtWC0pGk
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Can Language Models Discover Scaling Laws?

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009315) · [OpenReview](https://openreview.net/forum?id=TPTtWC0pGk) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/can_language_models_discover_scaling_laws/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/636d57c09a5baacd83722639265802f6-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：用进化搜索生成 scaling law 的结构和拟合方法，再在未见尺度上检验。学术价值是以外推而非只看训练点拟合组织发现任务；实际可辅助选择值得进一步验证的训练预算假设。类比：在小风洞构造关系式，再看它对大风洞有没有预测力。

## 知识地图

已有实验点 → 候选公式及参数拟合程序 → 进化迭代 → 未见规模的预测（PDF pp. 3–5，表 1、图 2）。

## 论文精读

### Why — 研究动机

传统定律往往从有限的人工候选开始；但更复杂的关系既可能改善预测，也可能把既有数据里的偶然性写进公式。

### What — 核心方法

SLDBench 正式论文包含八项任务；SLDAgent 把公式计算 Expression 和参数优化程序一并交给进化式编码代理搜索（PDF pp. 3–5）。

### How — 实现机制

1. 用公开文献数据划分可见与未见点；2. 生成表达式和参数求解方法；3. 在可见数据估计参数并筛选候选，用多岛与 MAP-Elites 保留多样性；4. 在未见点报告外推结果（PDF pp. 3–6）。

### So What — 实验与证据

PDF p. 5 表 2：GPT-5 代理在 SLDBench 的八项平均外推 $R^2$，SLDAgent 0.748、OpenCode 0.501；同表人类参考公式 0.517。SLDAgent 的 u_shape 仍为 −0.305，说明总体分领先不等于所有任务的绝对预测质量都高。代理成绩取五次运行均值。

### Now What — 对项目的启发

**我的判断：** 用规模切分的验证集筛候选但另锁定一次真正外推的试验；把复杂度、拟合代价和预测区间一同列在预算建议里。

## 术语词典

- **$R^2$**：相对以均值预测的决定系数；为负意味着平方误差比该参照更大。
- **MAP-Elites**：在不同描述区间保留最优候选以维护解的多样性。

## 批判性评估

**我的判断：** 关键假设是已公开实验的规律对远尺度尚稳定；基准外推仍来自选定文献与数据。下一步可对多个预算区间预注册候选，用新模型族和新训练运行盲测，同时检查单调性及拟合不确定性。

## 参考资料

- [Can Language Models Discover Scaling Laws?：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/636d57c09a5baacd83722639265802f6-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
