---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "CoLLMLight: Cooperative Large Language Model Agents for Network-Wide Traffic Signal Control ｜ CoLLMLight：用于网络级交通信号控制的协作式大型语言模型智能体"
authors: ["Zirui Yuan","Siqi Lai","Hao Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=KeJqoEVOeY
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# CoLLMLight: Cooperative Large Language Model Agents for Network-Wide Traffic Signal Control

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010107) · [OpenReview](https://openreview.net/forum?id=KeJqoEVOeY) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/collmlight_cooperative_large_language_model_agents_for_network-wide_traffic_sign/)

**英文标题：** CoLLMLight: Cooperative Large Language Model Agents for Network-Wide Traffic Signal Control  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/6d7a9f292360193eb530d693f7941c73-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6d7a9f292360193eb530d693f7941c73-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 将较慢的网络协作推理与较快的信号决策解耦，用缓存传递建议。

**学术价值：** 同时研究网络协作、延迟与推理成本。**工业价值：** 为交通仿真中的分层控制提供方案。**直觉类比：** 本路口当班员随时执行，区域调度员后台更新指引。

## 知识地图

路口与邻居状态 → 后台时空协作推理 → 缓存 → 实时信号决策 → 仿真反馈。

## 论文精读

### Why — 研究动机

局部放行不保证下游有空间；如果每个路口为等待网络分析而推迟决策，协作又会撞上控制时限。

### What — 核心方法

CoLLMLight 分为异步时空协作推理 SR 和实时决策 RD，并训练模型按交通复杂度调节推理深度。

### How — 实现机制

后台读取路口互动生成指引，缓存供 RD 结合当前状态使用；优化先调整推理链，再用兼顾路网绩效与推理代价的回报继续训练（PDF 第 4–6 页）。

### So What — 实验与证据

PDF 第 8 页表 2，New York 1 仿真的平均行程时间为异步 SR 1000.4 秒、同步 SR 1005.7 秒、无 SR 1155.1 秒；济南则为 267.9、266.9、267.1 秒。异步收益随数据集而异，这不是道路实地试验，也不是安全性指标。

### Now What — 对项目的启发

先在仿真中规定建议的有效期和缺失时的基准控制；分别记录决策延迟、缓存陈旧率和交通绩效。

## 术语词典

- **ATT：** 平均行程时间。
- **异步 SR：** 不阻塞实时决策的时空协作推理。

## 批判性评估

**我的判断：** 设计假定短时陈旧的指引仍有参考价值。仿真中的均值不能说明事故、突发车流或最坏时延。可在隔离仿真中联合注入突发路况与消息延时，逐段比较排队、尾延迟与稳定性。

## 参考资料

- [ICLR 2026 Proceedings：CoLLMLight: Cooperative Large Language Model Agents for Network-Wide Traffic Signal Control](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6d7a9f292360193eb530d693f7941c73-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6d7a9f292360193eb530d693f7941c73-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
