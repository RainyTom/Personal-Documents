---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Look Back to Reason Forward: Revisitable Memory for Long-Context LLM Agents ｜ 回顾以推演未来：可重访的记忆用于长上下文LLM智能体"
authors: ["Yaorui Shi","Yuxin Chen","Siyuan Wang","Sihang Li","Hengxing Cai","Qi GU","Xiang Wang","An Zhang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=1cymflI2Lh
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Look Back to Reason Forward: Revisitable Memory for Long-Context LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011811) · [OpenReview](https://openreview.net/forum?id=1cymflI2Lh) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/look_back_to_reason_forward_revisitable_memory_for_long-context_llm_agents/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/7e0dc9ccba0f1333be13a3f9dc2b3138-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：线性扫描照旧，但让 Agent 能召回旧的记忆状态。
- 学术价值：把记忆版本回访与过程奖励纳入长文问答。
- **我的判断：** 适合参考到批量文档扫描，而不是直接替代原文索引。
- 类比：改摘要时保留几版草稿，读到新线索后还能回头。

## 知识地图

文档块 → 当前记忆 → 旧记忆状态回调 → 更新当前状态 → 作答。

## 论文精读

### Why — 研究动机

早期证据的重要性可能在后文才显现。线性覆写一旦丢失线索，最终答案得分很难指出是哪一步出错。

### What — 核心方法

ReMemR1 把历史记忆当成可回访对象，让当前更新不只依赖最后一个缓冲状态；训练同时评分最终答案和中间记忆行为。

### How — 实现机制

顺序读块，维护模型生成的紧凑摘要；更新时可检索旧记忆状态并纳入当前推理，最后从累计信息生成答案（PDF 方法节、第 9 页成本分析）。

### So What — 实验与证据

| 3B，6,400 个上下文文档，准确率（%） | MemAgent | ReMemR1 |
|---|---:|---:|
| HotpotQA（同分布） | 58.8 | 66.1 |
| 2WikiMultiHopQA（分布外） | 25.9 | 37.8 |

来源：PDF 第 7 页表 1。第 9 页表 2 另报训练每步时间和峰值显存，不能用推理开销替代。

### Now What — 对项目的启发

**我的判断：** 记录证据最早出现在哪一块、第一次进入记忆在哪一步、何时被找回，才能判断回访实际救了什么。

## 术语词典

- 回访：检索历史记忆状态，而非必然重读原始块。
- 密集过程奖励：除最终结果外，对中间步骤给学习信号。

## 批判性评估

**我的判断：** 如果原证据从未进入任何历史摘要，回访也救不回来。可放置晚显关键证据，比较回访摘要与按需取回原文的差异。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7e0dc9ccba0f1333be13a3f9dc2b3138-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10011811)

项目：[[iclr-2026-agent-reading]]。
