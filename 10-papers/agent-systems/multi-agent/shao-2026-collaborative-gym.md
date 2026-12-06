---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Collaborative Gym: A Framework for Enabling and Evaluating Human-Agent Collaboration ｜ 协作健身房：支持并评估人机协作的框架"
authors: ["Yijia Shao","Vinay Samuel","Yucheng Jiang","John Yang","Diyi Yang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=GDYueXtKXT
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Collaborative Gym: A Framework for Enabling and Evaluating Human-Agent Collaboration

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010519) · [OpenReview](https://openreview.net/forum?id=GDYueXtKXT) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/collaborative_gym_a_framework_for_enabling_and_evaluating_human-agent_collaborat/)

**英文标题：** Collaborative Gym: A Framework for Enabling and Evaluating Human-Agent Collaboration  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/a1c8a68e52499c9396854e3f967e37c0-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a1c8a68e52499c9396854e3f967e37c0-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 在同一任务空间允许人和代理不轮流地行动，并一起评估过程与结果。

**学术价值：** 协作不是聊天，而是可观测的共同控制。**工业价值：** 可为协作编辑器设计通知与干预入口。**直觉类比：** 两个人共编一个文档，彼此看得见改动，却各自保有私有资料。

## 知识地图

CoEnv 双控制 → 环境变更与消息通知 → 模拟用户或真人 → 任务质量及协作过程评测。

## 论文精读

### Why — 研究动机

用户偏好可能在过程中才表达，领域知识也未必有机会写进初始提示。把人限制在提需求和收结果两端，会放弃这些协作机会。

### What — 核心方法

Co-Gym 定义任务接口和跨任务通用协作动作，支持真人网页界面和 LLM 模拟用户。

### How — 实现机制

环境动作携带角色，观测区分公共和私有信息；参与者可修改共享内容、发消息，事件协议通知变更。代理据此决定继续做、提问还是等待（PDF 第 4 页图 2）。

### So What — 实验与证据

PDF 第 8 页表 4，真人协作产物对全自主代理产物的胜率：旅行计划 86%、相关工作 66%、表格分析 74%，每类 50 个案例。胜率是产物对照，不是节约时间的比例；错误分析另列沟通与情势感知问题（第 9 页表 5）。

### Now What — 对项目的启发

把用户修改、撤回、消息与代理操作纳入同一事件时间线。选任务时同时计算返工、干预次数与最终质量，不用“少问话”作为独立目标。

## 术语词典

- **双控制：** 人和代理都能直接行动。
- **非轮流交互：** 无需等待另一方结束整个回合。

## 批判性评估

**我的判断：** 结果建立在用户可持续参与的前提上。自主基线不能分离用户劳动、额外信息与交互协议的贡献。可为两版系统匹配人时、任务信息与模型预算，再单独比较通知协议。

## 参考资料

- [ICLR 2026 Proceedings：Collaborative Gym: A Framework for Enabling and Evaluating Human-Agent Collaboration](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a1c8a68e52499c9396854e3f967e37c0-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/a1c8a68e52499c9396854e3f967e37c0-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
