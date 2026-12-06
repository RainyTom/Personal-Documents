---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "C-Evolve: Consensus-based Evolution for Prompt Groups ｜ C-Evolve：基于共识的提示词群演化"
authors: ["Tiancheng Li","Yuhang Wang","Zhiyang Chen","Zijun Wang","Liyuan Ma","Guo-Jun Qi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=iyxRqYiCbF
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# C-Evolve: Consensus-based Evolution for Prompt Groups

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007921) · [OpenReview](https://openreview.net/forum?id=iyxRqYiCbF) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/c-evolve_consensus-based_evolution_for_prompt_groups/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/3f1351a10a3f904e6f3845a94275a909-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 在提示词演化时就按组内表现筛选，而不是找完强单体再投票。
- **学术价值：** 将适应度从单 prompt 准确率改为跨组的共识表现。
- **工业价值：** 为无法改权重的模型服务提供一种分角色集成路径，但需要为多次生成付费。
- **直觉类比：** 组评审团不只看每个人的分数，还看他们是否会在不同题上互补。

## 知识地图

个体预热 → 多岛维持差异 → 跨岛组队与聚合 → 组反馈驱动演化 → 固定成员完成推理。

## 论文精读

### Why — 研究动机

若优秀提示词经常犯同一种错，多跑几个版本未必能帮到最终答案。传统单体适应度并不衡量成员加入后能否改善集体输出。

### What — 核心方法

C-Evolve 在多个岛中维护候选群体，从不同岛选提示词组队；闭合答案可以多数投票，开放答案用 LLM 聚合。候选按参与的群体共识得分演化，而非只按自身答案打分（PDF pp. 5–6，图 2）。

### How — 实现机制

1. 先按个体表现预热，为投票阶段初始化适应度。
2. 跨岛采样分组，把每位成员答案、共识、参考答案及判分反馈给演化器，生成变体。
3. 用指数移动平均更新个体的投票得分、淘汰低分成员，终局从各岛选最高分个体，部署时聚合它们的输出（PDF p. 6，式 4）。

### So What — 实验与证据

IFBench、Qwen3-8B（PDF p. 8，表 1–2）：按单体表现演化的 AlphaEvolve，最好单体与把各岛选中成员直接聚合均为 41.15%；C-Evolve 三个入选单体准确率为 40.47%、39.79%、38.77%，聚合为 43.88%。这里支持的是「把聚合纳入优化」的价值，不能从一个数据集推断所有任务都适合共识。

### Now What — 对项目的启发

**我的判断：** 当任务有稳定评分器时，在相同调用预算内对比单 prompt、多次同提示采样、独立演化后聚合及按组演化；同时量化成员的共错率。

## 术语词典

- **岛模型：** 将候选分为多个群体分别演化，以免过早收敛于同一风格。
- **投票得分：** 衡量候选所在组的共识表现，不等于独立准确率。
- **EMA：** 给予近期群体表现更高权重的滑动汇总。

## 批判性评估

**我的判断：** 成立条件是成员错误有可利用的差异，且聚合器能识别这些差异；组分数也可能让弱成员搭便车。可在同样的成员调用和聚合预算下做逐成员替换，并加入相同 prompt 多次采样，对比分工互补与纯采样收益。

## 参考资料

- Li 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/3f1351a10a3f904e6f3845a94275a909-Paper-Conference.pdf)，图 2、表 1–5。

项目：[[iclr-2026-agent-reading]]。
