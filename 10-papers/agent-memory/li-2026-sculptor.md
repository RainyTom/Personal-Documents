---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Sculptor: Empowering LLMs with Cognitive Agency via Active Context Management ｜ Sculptor：通过主动上下文管理赋能大语言模型的认知能动性"
authors: ["Mo Li","L.H. Xu","Qitai Tan","Long Ma","Flood Sung","Ting Cao","Yunxin Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=HPeiH7da0Z
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Sculptor: Empowering LLMs with Cognitive Agency via Active Context Management

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010394) · [OpenReview](https://openreview.net/forum?id=HPeiH7da0Z) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/sculptor_empowering_llms_with_cognitive_agency_via_active_context_management/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/f9155a06ba1b20e40c38bf8541db456f-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：把当前上下文变成 Agent 可以编辑的工作区。
- 学术价值：将注意力管理从隐式行为变成可观测工具操作。
- **我的判断：** 适合与被动截断、外部检索分别对照。
- 类比：编辑器折叠章节，必要时按关键字搜索，再展开段落。

## 知识地图

原始上下文 → 分片 → 摘要/隐藏或搜索 → 按需恢复 → 作答。

## 论文精读

### Why — 研究动机

新增有效信息可能被旧上下文干扰。即使外部数据库存得好，太多旧信息挤在工作区里，模型还是要分辨。

### What — 核心方法

Active Context Management 提供分片、摘要/隐藏/恢复、精确搜索工具；模型自己决定当前可见信息。

### How — 实现机制

工具先为上下文建立可寻址片段；模型可折起原文并保留摘要，按搜索结果恢复原片段；训练方案进一步用适配动态上下文的 GSPO 优化（PDF 第 2 页图 1、第 8 页表 2 说明）。

### So What — 实验与证据

| Claude-4-Sonnet 平均分（%） | Baseline | 使用 ACM |
|---|---:|---:|
| NeedleBench-M-RS | 67.0 | 94.0 |
| PI-LLM | 84.04 | 89.94 |

PDF 第 7 页表 1，两项分别按针数量和更新次数／上下文长度分组；PI-LLM 的较短组并非都提高。

### Now What — 对项目的启发

**我的判断：** 实际接入时先保存可展开的原文引用，再比较生成 token、工具轮次和答案质量。

## 术语词典

- 主动上下文管理：模型主动调整后续推理时能看到的历史。
- 前摄干扰：先读到的内容干扰对更新信息的处理。

## 批判性评估

**我的判断：** 精确搜索依赖模型能猜到查询词；词形变换或改名可能让隐藏证据难以恢复。可设计同义改写对照，并区分未找到和找到后仍答错。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/f9155a06ba1b20e40c38bf8541db456f-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10010394)

项目：[[iclr-2026-agent-reading]]。
