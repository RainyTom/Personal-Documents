---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions ｜ 通过增量式多轮交互评估大语言模型代理的记忆能力"
authors: ["Yuanzhe Hu","Yu Wang","Julian McAuley"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=DT7JyQC3MR
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Evaluating Memory in LLM Agents via Incremental Multi-Turn Interactions

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010781) · [OpenReview](https://openreview.net/forum?id=DT7JyQC3MR) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/evaluating_memory_in_llm_agents_via_incremental_multi-turn_interactions/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/fd1eff9dd295df50a41f2521942fa31d-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：让 Agent 分轮接收历史，用四种不同能力评测记忆。
- 学术价值：把常混为一谈的记忆能力拆开。
- **我的判断：** 适合作为记忆模块评测设计的参考。
- 类比：不仅考开卷查书，也考读懂全篇、学规则、划掉作废勘误。

## 知识地图

逐轮读入 → 准确检索（AR）／测试时学习（TTL）／长程理解（LRU）／选择性遗忘（SF）。

## 论文精读

### Why — 研究动机

静态长文问答把输入一次性呈现，无法充分反映系统在接收新信息时的更新策略。

### What — 核心方法

MemoryAgentBench 将既有数据改写为增量多轮格式，加入 EventQA 和 FactConsolidation，对应事件检索和冲突事实整合。

### How — 实现机制

将历史切成输入轮次并依序交付；在问答阶段执行各子集原有或新增的评分。通过长上下文、RAG 与外部记忆 Agent 基线比较不同存储和读取范式（PDF 第 5–8 页）。

### So What — 实验与证据

PDF 第 5 页表 2 中，AR 的 SH-Doc QA 用准确率衡量单跳检索问答，平均历史 197K token；SF 的 FactConsolidation-SH 平均历史 262K token，使用准确率衡量事实判断，长度用 GPT-4o-mini tokenizer。第 8 页表 3 并列给出四类基线结果，论文结论是现有方法未同时掌握全部能力。

### Now What — 对项目的启发

**我的判断：** 冲突事实需要同时测试当前事实和历史事实查询，不能把答出最新版当作删除旧记录的证据。

## 术语词典

- 选择性遗忘：旧信息被修正后，不再在不适用时误用。
- 测试时学习：不更新模型权重，从交互中新学规则或信息。

## 批判性评估

**我的判断：** 分轮输入依然是基准构造，不能代表用户随时插问并改变任务。可在更新序列中随机插入时间限定查询，评估当前值、旧值和未知值三类错误。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/fd1eff9dd295df50a41f2521942fa31d-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10010781)

项目：[[iclr-2026-agent-reading]]。
