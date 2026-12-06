---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "WebFactory: Automated Compression of Foundational Language Intelligence into Grounded Web Agents ｜ WebFactory：将基础语言智能自动压缩为扎根网络智能体"
authors: ["Sicheng Fan","Qingyun Shi","Shengze Xu","Shengbo Cai","Tieyong Zeng","LI LING","Yanyi Shang","Dehan Kong"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=HaIEP2PD4S
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# WebFactory: Automated Compression of Foundational Language Intelligence into Grounded Web Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010380) · [OpenReview](https://openreview.net/forum?id=HaIEP2PD4S) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/webfactory_automated_compression_of_foundational_language_intelligence_into_grou/)

**证据范围：** 全文

## 论文定位

**一句话：** 用可控网页搭起自动生成任务、轨迹和奖励的训练闭环。**学术价值：** 分开比较任务生成时和轨迹采集时是否给模型网站知识。**工业价值：** 可先在复刻环境里训练和回放，不必拿生产网站试错。**类比：** 先在模拟航线上练习，再换真机核查迁移。

## 知识地图

网页环境合成 → 显式站点知识 → 任务与轨迹 → 分解式奖励 → 迁移评估。

## 论文精读

### Why — 研究动机

会回答网站如何操作，不代表能在页面状态变化中执行。在线采集难回放，人工构造任务又容易限制覆盖。

### What — 核心方法

WebFactory 把环境变成可观察、可复现的训练资产；从环境提取机器可读知识，让任务和演示都能对准页面真实功能。

### How — 实现机制

先离线构建站点，再提取结构和内容来生成可执行任务；让教师模型采集轨迹，用可核实的动作与任务信号进行强化学习；最后分开测操作和信息检索（PDF pp. 3–7）。

### So What — 实验与证据

轨迹采集时，不提供与提供站点知识的成功率分别为 42.6% 和 84.3%（PDF p. 7，表 2）。WebFactory-3B 内部离线操作任务完成率为 71.8%，在线迁移协议中三站平均为 53.4%（PDF pp. 7–8，表 3–4）；两者任务分布不同，不能把差值视作纯域迁移损失。

### Now What — 对项目的启发

**我的判断：** 合成数据验收应先看任务是否真的可执行，再看教师轨迹成功率；这能定位是环境建模错了，还是模型不会操作。

## 术语词典

- **TCR：** 操作任务完成率。
- **离线到在线迁移：** 在可控站点训练后，用实际网站评估。

## 批判性评估

**我的判断：** 方案假设环境复制保留了足够的业务结构；迁移结果并不能区分记住页面和学会站点无关策略。可按站点家族整体留出，同时用同任务不同布局和同布局不同规则的成对环境测试。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/d560f94c582033e6d8eb0c97cdd4f721-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
