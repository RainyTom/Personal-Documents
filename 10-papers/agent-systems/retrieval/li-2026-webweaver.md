---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "WebWeaver: Structuring Web-Scale Evidence with Dynamic Outlines for Open-Ended Deep Research ｜ WebWeaver：通过动态大纲构建网络规模证据以支持开放式深度研究"
authors: ["Zijian Li","Xin Guan","Bo Zhang","Shen Huang","Houquan Zhou","Shaopeng Lai","Ming Yan","Yong Jiang","Pengjun Xie","Fei Huang","Jun Zhang","Jingren Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=MtNCJjlrKt
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# WebWeaver: Structuring Web-Scale Evidence with Dynamic Outlines for Open-Ended Deep Research

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009906) · [OpenReview](https://openreview.net/forum?id=MtNCJjlrKt) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/webweaver_structuring_web-scale_evidence_with_dynamic_outlines_for_open-ended_de/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/07fa611a88be1832f4c6a96f044ebede-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** 把深度研究写作拆成迭代规划与定向取证写作。**学术价值：** 分开解决研究议程修订与长上下文干扰。**工业价值：** 章节可绑定来源、按需重写。**直觉类比：** 研究员随阅读更新提纲，执笔时每节只调阅相关卷宗。

## 知识地图

用户题目 → Planner 搜集证据并修订大纲 → 带引用的章节任务 → Writer 按 ID 取证、合成、清理上下文。

## 论文精读

### Why — 研究动机

静态大纲容易锁定早期搜索视角；先搜齐再一次性投喂又会将大量无用页面带进写作上下文。开放式长报告既需要探索性，也需要引用可核查。

### What — 核心方法

Planner 与 Writer 的交接物是带证据标识的大纲以及证据存储，而非未经筛选的一摞网页。大纲可以因新证据调整层级与内容。

### How — 实现机制

先迭代搜索、阅读和保存证据，并重排大纲。写作时逐节从大纲读取引用 ID，调取相关证据，与已写部分协调，完成后从当前上下文移除这一节的源材料、保留正文，再处理下一节（PDF 第 4–6 页图 4、§3）。

### So What — 实验与证据

在 DeepResearch Bench 的三轮优化样本子集，作者采用相同写作策略，对照使用第 1、2、3 轮大纲的 RACE 总分分别为 48.15、49.26、49.55（PDF 第 8 页图 6）。RACE 聚合覆盖、洞见、指令遵循和可读性（第 6 页表 1）；这一对照中首轮方案不引导搜索，因此不是只改变大纲文本的一因素实验。

### Now What — 对项目的启发

**我的判断：** 项目里可把“章节主张 → 证据 ID → 证据原文”作为交接契约；资料更新时只重跑受影响章节，但要同步检查跨章节冲突。

## 术语词典

- **Evidence memory bank：** 供规划与写作引用、按标识调取的证据库。
- **FACT：** DeepResearch Bench 的引用评估，报告有效引用与准确率。

## 批判性评估

**我的判断：** 分节取证假设关键跨节证据会在大纲中留下引用；早期遗漏的反证可能直到成稿也不出现。可固定检索结果池，通过注入高相关反证，比较冻结大纲、迭代大纲与增加反证审读的主张可追溯性。

## 参考资料

- [WebWeaver: Structuring Web-Scale Evidence with Dynamic Outlines for Open-Ended Deep Research · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/07fa611a88be1832f4c6a96f044ebede-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
