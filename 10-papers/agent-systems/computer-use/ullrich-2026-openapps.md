---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "OpenApps: Simulating Environment Variations to Measure UI Agent Reliability ｜ OpenApps：模拟环境变化以衡量UI代理可靠性"
authors: ["Karen Ullrich","Jingtong Su","Claudia Shi","Arjun Subramonian","Amir Bar","Ivan Evtimov","Nikolaos Tsilivis","Randall Balestriero","Julia Kempe","Mark Ibrahim"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=cj1MAx7lKs
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# OpenApps: Simulating Environment Variations to Measure UI Agent Reliability

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008476) · [OpenReview](https://openreview.net/forum?id=cj1MAx7lKs) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/openapps_simulating_environment_variations_to_measure_ui_agent_reliability/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/bffc719468c22f9ba53e73696dd71858-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：让界面外观与内容可配置，量化同一智能体在多个版本中的波动。学术价值是把随机运行不稳定和环境变化分成两层；工业价值是让 UI 更新纳入回归。像同一道题换教材排版和人名，再看答题者是否仍能做对。

## 知识地图

同一任务 → 固定版本重复运行 → 多个界面版本重复运行 → 对比成功波动。

## 论文精读

### Why — 研究动机

固定克隆只能回答智能体在该版本上是否可靠。上线后，布局、风格和内容变化可能让这项估计过于乐观。

### What — 核心方法

OPENAPPS 提供外观和内容可控的应用族，包含日历、消息等应用；评估将任务固定，将应用版本作为变量（PDF 第 4 页图 2、第 5 页图 3）。

### How — 实现机制

先定义任务及奖励；对同一版本以不同种子重复，再把任务和种子循环扩展到其他版本；对照固定版本内部的成功波动与包含版本变化的总体波动（第 7–8 页图 4–5）。

### So What — 实验与证据

论文在图 4 说明，固定任务跨版本的平均成效会变化；图中筛掉了该代理在所有版本均失败的任务。第 7–8 页图 5 对比回报标准差：Qwen2.5-VL、Kimi-VL、UI-TARS 等例子跨版本的标准差超过固定版本内部的两倍。这里是波动，不是平均成功率翻倍。

### Now What — 对项目的启发

**我的判断：** 发布门槛可以同时看普通版成功率和跨主题、语言、布局等变体的波动，避免均值掩盖对某一页面的依赖。

## 术语词典

固定版本偏差：相同应用配置下的多次运行波动。总体偏差：同时纳入跨版本波动。

## 批判性评估

**我的判断：** 这里默认可参数化的变化能代表部署差异；真实更新可能一并改变流程语义或权限。可收集历史版本，比较合成变体与真实升级测出的退化是否一致。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/bffc719468c22f9ba53e73696dd71858-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/bffc719468c22f9ba53e73696dd71858-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
