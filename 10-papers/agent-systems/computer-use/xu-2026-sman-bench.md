---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "SMAN-Bench: A Cross-System Benchmark for Mobile Agents under Single- and Multi-path, Ambiguous, and Noisy Tasks ｜ SMAN-Bench：单路径、多路径、模糊和噪声任务下移动代理的跨系统基准测试"
authors: ["Weikai Xu","Zhizheng Jiang","Yuxuan Liu","Pengzhi Gao","Wei Liu","Jian Luan","Yunxin Liu","Yuanchun Li","Bin Wang","Bo An"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=IWDpCaSF9Q
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# SMAN-Bench: A Cross-System Benchmark for Mobile Agents under Single- and Multi-path, Ambiguous, and Noisy Tasks

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010294) · [OpenReview](https://openreview.net/forum?id=IWDpCaSF9Q) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/sman-bench_a_cross-system_benchmark_for_mobile_agents_under_single-_and_multi-pa/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1b4279dc1ec8d0183c22528664d84459-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：不仅考标准路径，还考替代路径、界面噪声和含糊指令。学术价值是让步骤评分兼容多种解法，并区分执行和澄清；工业价值是让手机代理的回归测试不再只有一份标准录屏。像给导航系统验收多条可以到达的路线。

## 知识地图

移动界面图 → 采样多条起终点路径 → 槽位指令 → 普通、噪声与歧义切分 → 过程与末态评分。

## 论文精读

### Why — 研究动机

在线终态奖励往往难以提供细粒度诊断；单轨迹离线评分却可能把另一条有效路径当错误，且两者都可能忽略噪声和指令歧义。

### What — 核心方法

基准从跨系统的移动界面数据构造任务，允许固定起终点间多条参考路径，并把噪声与歧义作为单独的测试条件（PDF 第 3–5 页图 1–3）。

### How — 实现机制

先从 GUI 图采样起终界面间的多条路径，再标注界面并推断动作意图；从界面变化抽取槽位填入模板，去重简化；离线多路径评估同时检查过程与末态（第 5 页图 3）。

### So What — 实验与证据

第 8 页表 2 把单路径动作类型与多路径的 SE 指标分开，并列逐步准确率和终态成功率；第 9 页表 3 进一步按持续预训练、RL 及推理型移动代理报告分题型表现。设计重点是用不同切分定位失败，不把所有题压成一个准确率。

### Now What — 对项目的启发

**我的判断：** 指令含糊时，询问缺失约束应单独验收，而不应记作一次执行失败，也不宜奖励未经确认的操作。

## 术语词典

槽位：任务模板里需要从界面和动作实例填入的字段。多路径评分：允许到达同目标的不同操作序列。

## 批判性评估

**我的判断：** 已采样的图路径仍只覆盖部分可行解；代理创新路线可能被离线判错。可抽取被判错的终态成功案例，在授权测试设备上双盲复核其路径及副作用。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/1b4279dc1ec8d0183c22528664d84459-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b4279dc1ec8d0183c22528664d84459-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
