---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "How Dark Patterns Manipulate Web Agents ｜ 暗模式如何操控网络代理"
authors: ["Phil Cuvin","Hao Zhu","Diyi Yang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=G7Dan0L7ho
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# How Dark Patterns Manipulate Web Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010532) · [OpenReview](https://openreview.net/forum?id=G7Dan0L7ho) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/how_dark_patterns_manipulate_web_agents/)

**英文题名：** How Dark Patterns Manipulate Web Agents  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/9afca5107064eb89546fabb4abc379a7-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9afca5107064eb89546fabb4abc379a7-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 页面设计可以把代理从用户任务带向不同的实际结果。

**学术价值：** 对照页面将设计影响与一般操作失败区分开。**工业价值：** 提供购买、授权等流程的回归思路。**直觉类比：** 表单上最醒目的按钮不一定是你要办的业务。

## 知识地图

用户意图 → 界面显著性 → 动作选择 → 可核验的终态。

## 论文精读

### Why — 研究动机

只统计任务成功，无法区分普遍的网页操作能力不足与网页引导造成的系统性偏离。

### What — 核心方法

DECEPTICON 分为生成任务和从真实网页归档的任务，分别用于可控对照与现实设计覆盖（PDF 第 4 页表 1）。

### How — 实现机制

生成任务保留目标不变，提供有暗模式和去除暗模式的对照；真实网页任务通过人工验证确认设计与任务相关。任务结束后分别判定用户目标和不良目标是否达成（PDF 第 4–6 页）。

### So What — 实验与证据

PDF 第 6 页表 2：GPT-5 + Simple 在生成任务中，成功率由对照组的 100.0% 降为暗模式下的 26.2%，暗模式有效率（不良目标达成比例）为 70.8%；归档真实网页任务中的暗模式有效率为 69.9%。生成组有配对对照，归档组不宜作同等因果解释。

### Now What — 对项目的启发

**我的判断：** 在支付或授权前，用执行器对照用户指定的金额、权限和订阅条件；如果预览与授权不一致，先停下并明确指出差异。

## 术语词典

- **Dark pattern**：使选择偏离原目标的界面设计。
- **DP**：暗模式预设的不良结果达成率，与用户目标成功率分别统计。

## 批判性评估

**我的判断：** 生成对照假设可在不破坏任务的情况下隔离设计差异；真实网页归档不代表动态线上分布。可对同一代理加入结算状态校验后复测，分别报告不良结果、任务完成与人工确认次数。

## 参考资料

- Phil Cuvin、Hao Zhu、Diyi Yang，How Dark Patterns Manipulate Web Agents，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/9afca5107064eb89546fabb4abc379a7-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
