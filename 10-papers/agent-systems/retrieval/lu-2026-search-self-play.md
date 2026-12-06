---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Search Self-Play: Pushing the Frontier of Agent Capability without Supervision ｜ 搜索自我玩耍：在无监督情况下推动智能体能力前沿"
authors: ["Hongliang Lu","Yuhang Wen","Pengyu Cheng","Ruijin Ding","Jiaqi Guo","Haotian Xu","Chutian Wang","Haonan Chen","xiaoxi jiang","guanjunjiang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=ZmGirmNJqE
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Search Self-Play: Pushing the Frontier of Agent Capability without Supervision

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008777) · [OpenReview](https://openreview.net/forum?id=ZmGirmNJqE) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/search_self-play_pushing_the_frontier_of_agent_capability_without_supervision/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6ac12f42db406e6be14d669884e73212-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** 单一策略扮演出题者和解题者，用搜到的证据检查题目，让对练随着能力增长。**学术价值：** 用共演化代替固定题目难度。**工业价值：** 有答案种子、缺搜索轨迹时可用来扩充训练。**直觉类比：** 同一个人轮流出卷和答题，但出卷前必须证明题目有解。

## 知识地图

答案种子 → proposer 多轮检索反向出题 → 证据验证/筛除 → solver 搜索作答 → 更新同一策略的两种角色。

## 论文精读

### Why — 研究动机

固定合成数据即使规模大，也可能在策略进步后变得过于简单；反过来，如果只奖励让解题者失败，出题者也能靠含混和无解问题取巧。

### What — 核心方法

SSP 用对练提供难度信号，用 RAG 可回答性验证约束出题。所谓无额外监督指不需要人工标注搜索问题和轨迹，并非训练不需要公开答案种子或者评估模型。

### How — 实现机制

（1）给出题者一个答案，让它搜索并生成问题；（2）规则检查排除空、过短、无搜索或显式泄漏答案的问题；（3）用其搜到的文档做 RAG 验题；（4）让解题角色自行搜索作答。Proposer 和 solver 分别用 REINFORCE、GRPO 更新（PDF 第 4–7 页）。

### So What — 实验与证据

Qwen2.5-7B-Instruct 在七个 QA 基准上的平均 Pass@1；由 Qwen2.5-32B-Instruct 判定单次答案（PDF 第 7 页 §4.1、第 9 页表 2）：

| 训练设置 | 平均分 |
|---|---:|
| 初始模型 | 41.5 |
| 只训练 solver | 44.2 |
| 只训练 proposer | 41.7 |
| 完整 SSP | 49.5 |

固定对手变体为共演化的收益提供了直接对照。

### Now What — 对项目的启发

**我的判断：** 扩充题库时应把题目的难度与合法性设成两个独立门槛：答不上不一定是好题，证据可解也不一定对当前模型有训练价值。

## 术语词典

- **RLVR：** 用可验证输出提供强化学习奖励。
- **RAG 验题：** 用出题者收集的资料尝试还原目标答案。

## 批判性评估

**我的判断：** 验题假定判定模型能发现题目的证据歧义，但资料由出题者自己获取，验证与出题仍可能共享偏差。可将参考答案替代表述和反例文档交给独立验证者，并测同预算下有效难题率与新题集表现。

## 参考资料

- [Search Self-Play: Pushing the Frontier of Agent Capability without Supervision · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6ac12f42db406e6be14d669884e73212-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
