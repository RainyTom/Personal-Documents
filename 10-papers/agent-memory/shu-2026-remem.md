---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "REMem: Reasoning with Episodic Memory in Language Agent ｜ REMem：语言智能体中的情景记忆推理"
authors: ["Yiheng Shu","Saisri Padmaja Jonnalagedda","Xiang Gao","Bernal Jiménez Gutiérrez","Weijian Qi","Kamalika Das","Huan Sun","Yu Su"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=fugnQxbvMm
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# REMem: Reasoning with Episodic Memory in Language Agent

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008195) · [OpenReview](https://openreview.net/forum?id=fugnQxbvMm) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/remem_reasoning_with_episodic_memory_in_language_agent/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5b93eda3b396a7f665a26fbf53655adc-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：以带时间的 gist 和事实组成混合图，支持逐步追溯事件。
- 学术价值：明确区分单事件回忆与跨事件推理。
- **我的判断：** 可为需要回看历史的助手设计更可审查的证据路径。
- 类比：事件卡保留事情经过，事实卡做人物、物品和事件之间的索引。

## 知识地图

交互 → gist／事实 → 时间感知混合图 → 搜索 → 邻接探索 → 回答或拒答。

## 论文精读

### Why — 研究动机

语义相似并不等于同一事件。次数、顺序和相对时间等问题需要组合多个情境，而非命中一句相似文本。

### What — 核心方法

用自由文本 gist 留住具体事件及上下文，用事实链接不同事件；推理 Agent 以时间限定搜索和图探索获取证据。

### How — 实现机制

索引阶段转换交互并建立图；推理阶段可做语义或词法检索，根据 gist 与 fact 的链接扩展，再以所得上下文作答（PDF 第 4 页表 1、第 5 页协议）。

### So What — 实验与证据

PDF 第 8 页表 5 及 §6.1：LoCoMo 的 LLM-as-judge 分数，完整 REMem 为 76.2，移除 gist 为 48.9；Complex-TR 的对应对照中，完整为 89.6，移除事实为 87.2。两项只用于各自数据集的消融，不直接比较。第 6 页表 3–4 区分回忆与推理。

### Now What — 对项目的启发

**我的判断：** 把时间运算符做成显式过滤并在响应中保存证据节点，方便检查是否混淆相近事件。

## 术语词典

- Gist：保留时空情境的事件概括。
- LLM-J：模型评审预测答案与参考答案是否匹配。

## 批判性评估

**我的判断：** 事件抽取和时间归一准确是前提；图上的错误边会被多跳检索放大。可扰动跨会话日期与实体别名，以边错误率和拒答准确率定位失效。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/5b93eda3b396a7f665a26fbf53655adc-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10008195)

项目：[[iclr-2026-agent-reading]]。
