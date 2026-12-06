---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "STARK: Strategic Team of Agents for Refining Kernels ｜ STARK：用于优化内核的策略性智能体团队"
authors: ["Juncheng Dong","Yang Yang","Tao Liu","Yang Wang","Feng Qi","Vahid Tarokh","Kaushik Rangadurai","Shuang Yang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=nWaZTH1JMx
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# STARK: Strategic Team of Agents for Refining Kernels

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007471) · [OpenReview](https://openreview.net/forum?id=nWaZTH1JMx) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/stark_strategic_team_of_agents_for_refining_kernels/)

**英文标题：** STARK: Strategic Team of Agents for Refining Kernels  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/229608737599da1f292d4cf5a18c99f0-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/229608737599da1f292d4cf5a18c99f0-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 让专职代理在实测反馈上并行尝试并回访 GPU kernel 优化方向。

**学术价值：** 将代码生成组织为带测量反馈的搜索。**工业价值：** 可为性能工程师筛选值得复核的候选。**直觉类比：** 不是覆盖昨天的实验，而是保留每条可回到的实验分支。

## 知识地图

原始 kernel → 候选树 → 定位改动、实现、修复 → 正确性与运行时间 → 选下一分支。

## 论文精读

### Why — 研究动机

一次性生成很难处理内存层级、线程调度和硬件差异。线性迭代又容易丢掉早期候选，即使换一个分支可能更好。

### What — 核心方法

STARK 将协作分工、基于代码位置的修改说明、角色专属上下文和持久搜索树组合起来。

### How — 实现机制

规划代理对候选的代码范围提出改动，编码代理落实，调试代理修复有潜力的失败版本；树节点保存编译诊断、正确性和运行时间，再据历史选择要续跑的节点（PDF 第 4–7 页）。

### So What — 实验与证据

KernelBench Level 2、相对 Torch Eager（PDF 第 8 页表 1），STARK 的 Fast1 为 100%，Sampling 为 50%，Reflexion 为 75%；Speed 分别为 2.69×、1.06×、0.88×。Fast1 要求正确且至少与 Torch 参考一样快；Speed 是参考与生成 kernel 的运行时间之比。

### Now What — 对项目的启发

在局部性能实验中保存候选代码、输入形状、设备与测量条件；编译通过不进入上线决策，先过数值正确性门槛。

## 术语词典

- **Grounded instruction：** 明确改动落在哪段代码。
- **Fast1：** 正确且达到参考速度的任务占比。

## 批判性评估

**我的判断：** 搜索依赖可重复的测量与足够代表性的输入。固定形状下的 kernel 时间不能代表端到端吞吐；复验应锁定代理预算，换 GPU、dtype 和形状，并报告编译成本与稳态时间。

## 参考资料

- [ICLR 2026 Proceedings：STARK: Strategic Team of Agents for Refining Kernels](https://proceedings.iclr.cc/paper_files/paper/2026/hash/229608737599da1f292d4cf5a18c99f0-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/229608737599da1f292d4cf5a18c99f0-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
