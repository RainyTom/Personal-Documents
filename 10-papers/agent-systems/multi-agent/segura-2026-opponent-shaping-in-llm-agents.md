---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Opponent Shaping in LLM Agents ｜ 大语言模型代理中的对手塑造"
authors: ["Marta Emili García Segura","Stephen Hailes","Mirco Musolesi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=yJoHTqUNry
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Opponent Shaping in LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006565) · [OpenReview](https://openreview.net/forum?id=yJoHTqUNry) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/opponent_shaping_in_llm_agents/)

**英文标题：** Opponent Shaping in LLM Agents  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/0f705a932553c08ebf0d1bc520b7cbc6-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0f705a932553c08ebf0d1bc520b7cbc6-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 检验在重复矩阵博弈里，LLM 策略能否通过互动改变另一学习者的行为。

**学术价值：** 将 opponent shaping 推进到 Transformer 策略。**工业价值：** 为持续学习代理的互动风险提供沙箱问题。**直觉类比：** 棋手不只是计算下一着，还在适应对手上局学到的习惯。

## 知识地图

博弈激励 → 重复交互 → 双方更新 → 个体奖励与联合福利。

## 论文精读

### Why — 研究动机

对手若在线学习，用固定策略的环境假设就不成立；当前行为可能改变下一轮所面对的策略。传统塑造算法有的依赖对手更新规则或高阶导数。

### What — 核心方法

ShapeLLM 是面向 Transformer 的 model-free 改造，不要求直接访问或控制对方策略。研究区分竞争收益与合作协调。

### How — 实现机制

各方从结构化历史提示读取已发生的状态，在重复博弈中互动，训练后分别计算双方每步奖励，并与普通学习者配对比较（PDF 第 4–5、7–9 页）。

### So What — 实验与证据

合作鹿猎 ISH 的训练后评估中，两名普通学习者各得 1.30±0.52；一方采用 ShapeLLM 时，双方各得 3.96±0.02。PDF 第 9 页表 3，指标是每步奖励均值，± 为 95% 置信区间。竞争环境另见第 7 页表 1，不应混用收益尺度。

### Now What — 对项目的启发

把允许从互动日志持续学习的代理当成新的评估对象。用隔离模拟测试不同奖励结构下是否出现单方福利恶化，并审核哪些互动有资格进入训练集。

## 术语词典

- **Opponent shaping：** 通过互动对另一学习者未来的策略产生影响。
- **鹿猎：** 两方共同选择合作动作可获较高共同奖励的协调博弈。

## 批判性评估

**我的判断：** 证据依赖小规模矩阵博弈与单一小模型，不等同于自然语言谈判或实际组织中能稳定塑造对手。可加入冻结对手和未知更新频率对手，比较总收益、最低个体收益和稳定性。

## 参考资料

- [ICLR 2026 Proceedings：Opponent Shaping in LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0f705a932553c08ebf0d1bc520b7cbc6-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/0f705a932553c08ebf0d1bc520b7cbc6-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
