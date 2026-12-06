---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "InnovatorBench: Evaluating Agents’ Ability to Conduct Innovative AI Research ｜ InnovatorBench：评估智能体进行创新AI研究的能力"
authors: ["Yunze Wu","Dayuan Fu","Weiye Si","Zhen Huang","Mohan Jiang","Keyu Li","Shijie Xia","Jie Sun","Tianze Xu","Yang Xiao","Pengrui Lu","Xiaojie Cai","Lyumanshan Ye","Wenhong Zhu","Xiangkun Hu","Pengfei Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=w8rZ2Jd6Jo
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# InnovatorBench: Evaluating Agents’ Ability to Conduct Innovative AI Research

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006754) · [OpenReview](https://openreview.net/forum?id=w8rZ2Jd6Jo) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/innovatorbench_evaluating_agents_ability_to_conduct_innovative_ai_research/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/3d13d910b48ac2e672a32cfdf98be1bf-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 用真实 LLM 研究工作拆出的任务和 ResearchGym 环境，测试智能体能否产出可执行且有效的研究工件。**学术价值：** 把研究活动中排期、监控、修订等压力纳入同一评测。**工业价值：** 为研究工程助手的验收提供任务骨架。**直觉类比：** 不是写实验计划书，而是交可重跑的实验。

## 知识地图

研究任务定义 → 可执行产物 → ResearchGym 资源和异步作业 → 同一任务评分与提交轨迹（PDF 第 1 页图 1、第 6 页图 3）。

## 论文精读

### Why — 研究动机

独立测编码或想点子，不能覆盖算法实现、训练观测和资源分配的相互约束。成功的训练代码如果来不及取得可验证结果，也不等同完成研究。

### What — 核心方法

基准含数据构建、筛选、增强、损失、奖励、脚手架构建六类，共 20 个任务（PDF 第 1 页图 1）。评分验收具体工件而不是只按报告文风给分。

### How — 实现机制

1. 任务给出研究背景、约束和提交接口（第 4 页图 2）。
2. 轻量推理—行动智能体规划并使用 ResearchGym；环境支持分布式执行、异步监控与快照（第 5–6 页）。
3. 每次提交由脚本验收，保留峰值成绩与最终成绩，以观察后续修改是否退化（第 7 页表 2）。

### So What — 实验与证据

| 同一 InnovatorBench 的加权平均 | 最后一次提交分 | 最优提交分 |
|---|---:|---:|
| Claude Sonnet 4 | 24.01 | 24.54 |
| GPT-5 | 12.04 | 12.52 |
| GLM-4.5 | 11.85 | 13.35 |

出处：PDF 第 7 页表 2；这是聚合的任务分，不是完成任务百分比。相同表中 GPT-5 的脚手架分数为 60.07，不能用加权名次代替分任务选型。

### Now What — 对项目的启发

**我的判断：** 内部验收应同时留存最后可交付版本和历史最优版本；若二者分离，应先判断是实验决策退化、保存失败还是评分不稳，而不是只换基座模型。

## 术语词典

- **ResearchGym：** 面向可执行长程研究任务的交互环境。
- **Best Score：** 此运行过程提交中取得的最高分，不保证最后仍保留。

## 批判性评估

**我的判断：** 基准假设论文派生任务及其脚本能代表研究能力。表 2 证明这些任务上的表现差异，不回答开放课题如何选方向。后续可扩到未公开任务，并在固定资源下开关快照或安排中途人工节点，区分模型能力和运行环境的影响。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/3d13d910b48ac2e672a32cfdf98be1bf-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
