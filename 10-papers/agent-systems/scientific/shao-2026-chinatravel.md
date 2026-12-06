---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ChinaTravel: An Open-Ended Travel Planning Benchmark with Compositional Constraint Validation for Language Agents ｜ ChinaTravel：一种用于语言代理的开放式旅行规划基准，包含组合约束验证"
authors: ["Jie-Jing Shao","Bo-Wen Zhang","Xiao-Wen Yang","Baizhi Chen","Siyu Han","Pang Jinghao","Wen-Da Wei","Guohao Cai","Zhenhua Dong","Lan-Zhe Guo","Yu-Feng Li"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=0YRVlxY9BH
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ChinaTravel: An Open-Ended Travel Planning Benchmark with Compositional Constraint Validation for Language Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011926) · [OpenReview](https://openreview.net/forum?id=0YRVlxY9BH) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/chinatravel_an_open-ended_travel_planning_benchmark_with_compositional_constrain/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/9b01c4a7d3fc49875dad3c13848bcd9e-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** ChinaTravel 用可执行的组合约束验收开放式、多日旅行方案。 **学术价值：** 把意图翻译错误与行程搜索错误分开。 **工业价值：** 可用作旅行规划功能的离线回归框架。 **直觉类比：** 一句「某景点若关门则换备选」不是一个要填的格子，而是一条要执行的规则。

## 知识地图

开放式需求 → 自然语言到领域语言（DSL）→ 查询沙盒中的兴趣点和交通 → 生成行程 → 验证可行性、约束与偏好（§3–4）。

## 论文精读

### Why — 研究动机

预定义槽位能问预算和日期，却难以表示开放需求中的条件、组合或隐含意图。没有唯一正确行程也不意味着不能严格评分：可以逐条验收约束。

### What — 核心方法

论文提供多日、多兴趣点的旅行沙盒、可组合 DSL、来自真人的需求以及神经符号规划基线。领域语言表达逻辑约束，并支持比较偏好而非强制匹配某个参考行程（PDF 第 1、3 页）。

### How — 实现机制

1. LLM 将请求解析成 DSL，并对候选兴趣点排序。
2. 符号程序组织工具调用，利用约束指导回溯搜索并验证候选行程。
3. 另设 oracle translation 变体，用参考约束取代模型翻译，以区分翻译与搜索瓶颈（PDF 第 8 页）。

### So What — 实验与证据

全通过率（FPR）按整份行程计，要求整套验收通过，不是单条约束的平均得分。DeepSeek 后端的表 3 结果（PDF 第 8 页）：

| 数据划分 | NeSy FPR | 参考 DSL 下的 NeSy FPR |
|---|---:|---:|
| Human-Val（154 条） | 37.0% | 45.4% |
| Human-Test（1,000 条） | 23.3% | 31.6% |

同表中 Human-Val 的 one-shot ReAct 最好行是 2.59%。参考约束提高了通过率，但并未让规划问题消失。

### Now What — 对项目的启发

**我的判断：** 产品界面应允许用户先核对系统理解的约束，再生成行程；回归集应把漏约束、工具数据不足、规划超时分开归因。

## 术语词典

- **DSL：** 为旅行任务定制、可组合且可执行的约束表达语言。
- **Oracle translation：** 评测中直接提供参考 DSL，绕过模型对原需求的翻译。

## 批判性评估

**我的判断：** 严格验收假设参考 DSL 覆盖了用户真正重视的要求；离线通过不代表临时停运后仍可行。可做两组同预算对照：邀请用户独立核对歧义需求的 DSL，再在改动营业时间的数据副本上测试重规划，分别量化语义与环境变化的影响。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/9b01c4a7d3fc49875dad3c13848bcd9e-Paper-Conference.pdf)：表 1、表 3。

项目：[[iclr-2026-agent-reading]]。
