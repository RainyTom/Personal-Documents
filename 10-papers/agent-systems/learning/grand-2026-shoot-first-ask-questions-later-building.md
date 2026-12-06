---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Shoot First, Ask Questions Later? Building Rational Agents that Explore and Act Like People ｜ 先开枪，后提问？构建像人一样探索和行动的理性智能体"
authors: ["Gabriel Grand","Valerio Pepe","Joshua B. Tenenbaum","Jacob Andreas"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=EQhUvWH78U
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Shoot First, Ask Questions Later? Building Rational Agents that Explore and Act Like People

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010679) · [OpenReview](https://openreview.net/forum?id=EQhUvWH78U) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/shoot_first_ask_questions_later_building_rational_agents_that_explore_and_act_li/)

**英文题名：** Shoot First, Ask Questions Later? Building Rational Agents that Explore and Act Like People  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/2720270c315bd769b1ecb8513f865c1c-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：在有限回合的协作桌游里，把问什么、如何利用回答以及何时行动拆成三个可检验的问题。学术价值是展示高信息量不必然等于高行动收益。**我的判断：** 这像限时猜图：问得再好，如果不会把答案变成下一步选择，也拿不到分。

## 知识地图

隐藏棋盘、带噪回答 → 棋盘概率分布 → 候选问题的信息增益排序／棋盘格的占据概率排序 → 比较现在行动与问完再行动（第 3–4 页 §3）。

## 论文精读

### Why — 研究动机

只评估回答正确率，看不出智能体能否主动缩小不确定性；只评估信息量，又看不出是否会把线索转化为有效行动。游戏在同一回合预算下同时测两者。

### What — 核心方法

Collaborative Battleship 是语言协作桌游：Captain 看不见完整棋盘，通过询问 Spotter 或提交格子选择来完成游戏。作者为候选问题、落格选择和两者间切换分别设计 QBayes、MBayes、DBayes。

### How — 实现机制

1. 用加权棋盘粒子近似信念；按含比特翻转噪声的回答模型更新粒子，而不是把一条可能答错的线索当硬约束。
2. 让 LLM 提议多种是非题，QBayes 选预期信息增益高的；MBayes 按加权粒子给各候选格算占据概率。
3. DBayes 对可能答案做一步前瞻，把提问后的预期最佳命中概率折扣后同当前最佳行动比较。Spotter 的回答质量另用 SpotterQA 评估（第 4–7 页 §3.1、§4）。

### So What — 实验与证据

第 8 页图 4b：增加 QBayes 的问题候选数，信息增益最高改善 0.227 bits；但 Llama-4-Scout 和 GPT-4o 只用 QBayes 时，目标选择 F1（衡量猜中格子的精确率与召回率）只增加 0.021–0.026（第 8 页 §4.3.1）。迁移到 Guess Who? 时，QBayes 加 MBayes 使同任务下 Llama-4-Scout 的成功率从 30.0% 到 72.4%，GPT-4o 从 61.7% 到 90.0%（第 8 页图 5）。

### Now What — 对项目的启发

**我的判断：** 对任何澄清后要执行任务的助手，把「问题减少多少歧义」和「知道答案后能否选对」分开测。一个问题占用回合的代价，应该与它改变下步决策的收益一起看。

## 术语词典

- **序贯 Monte Carlo**：用带权候选状态反复近似新证据下的后验。
- **一步前瞻**：比较现在行动和先取一次信息再行动的预期价值。

## 批判性评估

**我的判断：** 棋盘实验依赖可计算的问题谓词、已知的结构先验和均一的回答噪声。在现实需求澄清中，信息来源可能反复误解同类问题。可给猜图答复注入按问题类别相关的噪声，比较均一噪声模型、学习校准的模型和纯 LLM 在同问询预算下的终局质量。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/2720270c315bd769b1ecb8513f865c1c-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2720270c315bd769b1ecb8513f865c1c-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
