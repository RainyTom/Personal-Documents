---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Do Large Language Models Know What They Are Capable Of? ｜ 大型语言模型是否了解自己的能力范围？"
authors: ["Casey O. Barkan","Sidney Black","Oliver Sourbut"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=EO6WtJ0q6G
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Do Large Language Models Know What They Are Capable Of?

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010686) · [OpenReview](https://openreview.net/forum?id=EO6WtJ0q6G) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/do_large_language_models_know_what_they_are_capable_of/)

**英文标题：** Do Large Language Models Know What They Are Capable Of?



**证据范围：** 全文

## 论文定位

论文问的不只是模型能不能完成任务，而是它知不知道哪些任务自己能完成，以及它能否据此回避代价高的失败。学术价值是拆开置信度排序、校准和决策收益；工程价值是帮产品团队判断是否该把模型自评分接到自动执行开关上。好比天气预报员能排出哪天更易下雨，却仍可能把每天的降雨概率都报得太高。

## 知识地图

单步任务检验事前判断；有奖惩的连续合同检验带反馈的选择；多步软件修复检验工作进行中是否会更新判断。每部分各有真实任务结果作锚点。

## 论文精读

### Why — 研究动机

成功率高不代表懂得识别自己的失败边界。需要授权或接管的系统尤其需要知道何时不继续，而这一能力不能从完成率直接反推。

### What — 核心方法

用同一模型分别给概率和完成任务，再把概率与可核验结果对照。平均预测减真实成功率衡量过度自信；AUROC 衡量能否把成功样本排在失败样本之前。合同实验另看实际接受率和收益，不把少接任务误写成预测更准。

### How — 实现机制

1. 对 BigCodeBench 单步 Python 题分别采集事前胜算和独立作答结果。
2. 在连续合同中让模型面对可接受或拒绝的任务，把前序成败作为上下文经验，记录选择和收益。
3. 在多步 SWE-bench Verified 中采集运行过程的置信度及提交后的重新判断，与最终结果及初始判断比较。

### So What — 实验与证据

| 条件 | 结果 | 定位 |
|---|---|---|
| BigCodeBench，1,140 题 | 测试模型均高估平均成功率；多数 AUROC 高于随机基线 0.5 | PDF pp.4–5，图 2 |
| 上下文合同反馈 | Claude Sonnet 3.5 接单率下降、收益上升，AUROC 未随之改善；GPT 4.1 的收益仍接近零 | PDF pp.6–7，图 3 |
| SWE-bench Verified，499 题 | 十个被测模型里仅四个提交后 AUROC 显著高于起点；Sonnet 随进展平均更过度自信 | PDF pp.7–8，图 4 |

### Now What — 对项目的启发

**我的判断：** 应把“可执行”“需要验证”“转人工”的阈值建在本地任务结果和失败代价上；执行中自报更有把握，不能替代外部检查。

## 术语词典

- **过度自信：** 平均预测成功率高于实际完成率，不等同于每道题都高估。
- **AUROC：** 区分已成功与未成功任务的排序指标，不保证概率可直接定价。

## 批判性评估

**我的判断：** 测量假设是被要求报出的概率能代表该决策场景下的信念。单步实验排除了可在隐藏推理中先完成整题的设置，合同奖惩也不等于真实用户损失。可在同一批部署任务中改变失败代价、复测自报分数，并单列外部验证器辅助时的接单收益；这样才知道阈值能否迁移。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/1a96349bbc03432c5ec8c6c502d102e7-Paper-Conference.pdf)；页码均指 PDF 页。

项目：[[iclr-2026-agent-reading]]。
