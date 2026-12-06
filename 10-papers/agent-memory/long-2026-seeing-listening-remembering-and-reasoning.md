---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Seeing, Listening, Remembering, and Reasoning: A Multimodal Agent with Long-Term Memory ｜ 观察、聆听、记忆与推理：具有长期记忆的跨模态智能体"
authors: ["Lin Long","Yichen He","Wentao Ye","Yiyuan Pan","Yuan Lin","Hang Li","Junbo Zhao","Wei Li"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=PMz29A7Muq
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Seeing, Listening, Remembering, and Reasoning: A Multimodal Agent with Long-Term Memory

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009685) · [OpenReview](https://openreview.net/forum?id=PMz29A7Muq) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/seeing_listening_remembering_and_reasoning_a_multimodal_agent_with_long-term_mem/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/ec370e882e8a02be955679ddbd2731b8-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：让 Agent 把连续视听流转为可检索的实体中心记忆。
- 学术价值：把事件、人物和跨模态推理放在同一实验框架。
- **我的判断：** 对已获授权的长视频证据检索有参考价值。
- 类比：以人物做索引，同时保留事件发生的片段。

## 知识地图

视听流 → 记忆写入（事件／语义）→ 实体对齐 → 多轮检索与推理。

## 论文精读

### Why — 研究动机

长视频中的可见物、说话人和解释语句可能不在同一个片段。整段直接输入并不能明确哪些线索属于同一个人。

### What — 核心方法

M3-Agent 分出记忆工作流与控制工作流：前者累积事件和语义记忆，后者接到问题后逐步搜索。

### How — 实现机制

从片段抽取视听实体和时间事件，关联人物与声音并积累语义记录；控制模型按需要搜索节点或记忆片段，利用返回的证据继续推理（PDF 第 2 页流程图、第 7 页表 3）。

### So What — 实验与证据

| 问答准确率（%，PDF 第 9 页表 4） | Gemini-GPT4o-Hybrid | M3-Agent |
|---|---:|---:|
| M3-Bench-robot | 24.0 | 30.7 |
| M3-Bench-web | 41.2 | 48.9 |
| VideoMME-long | 56.5 | 61.8 |

### Now What — 对项目的启发

**我的判断：** 把跨模态实体对齐做成可独立检验的接口，保留片段时间和模态来源，避免把生成的概括误当作原始证据。

## 术语词典

- 情景记忆：带有时间和情境的具体事件。
- 语义记忆：从事件中抽象、跨片段可使用的知识。

## 批判性评估

**我的判断：** 假设人物声音和视觉特征足以长时关联。多人同声、遮挡和画外音可能系统性污染同一个身份；应在授权数据上分层报告实体链接错误和下游 QA。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ec370e882e8a02be955679ddbd2731b8-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10009685)

项目：[[iclr-2026-agent-reading]]。
