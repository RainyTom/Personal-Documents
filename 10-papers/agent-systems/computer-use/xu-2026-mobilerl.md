---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MobileRL: Online Agentic Reinforcement Learning for Mobile GUI Agents ｜ MobileRL：移动GUI代理在线智能强化学习"
authors: ["Yifan Xu","Xiao Liu","Xinghan Liu","Jiaqi Fu","Jiayu Huang","Hanchen Zhang","Bohao Jing","Shudan Zhang","Yuting Wang","Zhao wenyi","Yuxiao Dong"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=C3F0G9nXhl
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MobileRL: Online Agentic Reinforcement Learning for Mobile GUI Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010890) · [OpenReview](https://openreview.net/forum?id=C3F0G9nXhl) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mobilerl_online_agentic_reinforcement_learning_for_mobile_gui_agents/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/3b6aaffec941f98930753fa6d6de7263-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：温启动后在手机环境中练习，并避免把交互预算都花在没有有效反馈的任务上。学术价值是让在线 GRPO 处理任务难度与轨迹长度的差异；工业价值是把采样效率与最终成功率放在同一训练流程。像按练习进度调题，而不是让所有人永远做同一组难题。

## 知识地图

监督暖启动 → 并行环境采样 → 正例回放及失败课程过滤 → 长度相关奖励调整 → 更新策略。

## 论文精读

### Why — 研究动机

GUI 任务的难度分布长尾，难任务可能一直拿不到成功轨迹；在必须实际执行多步的移动环境中，重复采样代价也较高。

### What — 核心方法

MobileRL 在有无推理文本的监督暖启动后，用 AdaGRPO 开展在线训练，针对低价值采样和任务长度差异提供控制（PDF 第 4 页图 3）。

### How — 实现机制

先建立操作能力，再补推理监督；真实交互收集轨迹；按任务难度执行正例回放和失败课程过滤，并根据相对路径长度调整奖励，再做组相对优化（第 4 页图 3及方法节）。

### So What — 实验与证据

第 7 页表 1：MobileRL 的 GLM-4.1V-9B-Base 骨干配置在 AndroidWorld 和 AndroidLab 的交互任务成功率分别是 80.2%、53.6%；第 8 页图 4 报告同一配置在 AdaGRPO 前后分别为 66.2%→80.2% 和 45.0%→53.6%。这不是对静态截图点击准确率的比较。

### Now What — 对项目的启发

**我的判断：** 训练看板应按难度分桶记录可用奖励与每次成功消耗的环境步数，否则高成功率可能来自预算集中在容易任务。

## 术语词典

正例回放：复用已采到的成功经验。失败课程过滤：依据训练进度减少低信息的失败样本。

## 批判性评估

**我的判断：** 方法依赖任务可验证，且短路径能合理描述效率目标；冗长但更可靠的路径可能被惩罚。可按步骤成本与外部依赖分组，用等环境交互预算检验最短路径调整的得失。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/3b6aaffec941f98930753fa6d6de7263-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3b6aaffec941f98930753fa6d6de7263-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
