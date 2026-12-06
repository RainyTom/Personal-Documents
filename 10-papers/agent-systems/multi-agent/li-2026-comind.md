---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "CoMind: Towards Community-Driven Agents for Machine Learning Engineering ｜ CoMind：面向机器学习工程社区驱动智能体"
authors: ["Sijie Li","Weiwei Sun","Shanda Li","Ameet Talwalkar","Yiming Yang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=P479BoN8BD
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# CoMind: Towards Community-Driven Agents for Machine Learning Engineering

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009716) · [OpenReview](https://openreview.net/forum?id=P479BoN8BD) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/comind_towards_community-driven_agents_for_machine_learning_engineering/)

**英文标题：** CoMind: Towards Community-Driven Agents for Machine Learning Engineering  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/61089463148cdbfe3f10d113af939285-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/61089463148cdbfe3f10d113af939285-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 让代理不仅跑训练，还能阅读社区讨论与代码并分支验证。

**学术价值：** 把社区信息作为工程评测的环境变量。**工业价值：** 可用于管理实验复用和向团队共享结果。**直觉类比：** 实验室晨会收集线索，下午几个小组各跑一个方案。

## 知识地图

社区帖子与代码 → 分析报告 → 多份实验方案 → 并行实现与验证 → 社区回写。

## 论文精读

### Why — 研究动机

隔离式代理每次从空白起步，难以复用其他工程师已经验证的技巧。只加一个检索步骤又可能让模型照搬不适用的方案。

### What — 核心方法

MLE-Live 模拟 Kaggle 社区；CoMind 把读取社区与多条实验线结合，逐轮平衡探索宽度与实现深度。

### How — 实现机制

Coordinator 取样社区代码与讨论；Analyzer 评估新颖、可行、有效及高效；Idea Proposer 结合历史提出方案；Coder 并行跑实验，Coordinator 汇总并回写成功经验（PDF 第 4–5 页）。

### So What — 实验与证据

PDF 第 6 页表 1：在 MLE-Bench 的 75 项历史竞赛上，o4-mini CoMind 的 Any Medal 为 36.00%，公开榜单 Neo 为 34.22%，AIDE o1-preview 为 16.90%。Any Medal 衡量达到奖牌门槛，非模型本身的预测准确率；对照系统 backbone 不同。论文也向进行中的 Kaggle 竞赛提交了预测（第 6–7 页）。

### Now What — 对项目的启发

先给项目实验库定义可追溯记录：方案来源、可用数据、验证分割、运行失败与复用限制。对外部代码做许可与来源检查，再决定能否复用。

## 术语词典

- **Any Medal：** 按竞赛成绩门槛判断能否取得任一奖牌。
- **并行探索：** 在同轮验证不同方案，而非顺序重复同一提示。

## 批判性评估

**我的判断：** 系统假定社区信息既可用又与当前验证协议兼容。历史成绩没分离社区、模型和计算资源各项贡献。可固定同一模型与 GPU 时限，比较无社区、只读社区、允许回写三种配置，同时锁定信息截止日。

## 参考资料

- [ICLR 2026 Proceedings：CoMind: Towards Community-Driven Agents for Machine Learning Engineering](https://proceedings.iclr.cc/paper_files/paper/2026/hash/61089463148cdbfe3f10d113af939285-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/61089463148cdbfe3f10d113af939285-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
