---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "SciNav: A General Agent Framework for Scientific Coding Tasks ｜ SciNav：用于科学编码任务的通用智能体框架"
authors: ["TIANSHU ZHANG","Huan Sun"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=8iEsrg51Fs
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# SciNav: A General Agent Framework for Scientific Coding Tasks

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011180) · [OpenReview](https://openreview.net/forum?id=8iEsrg51Fs) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scinav_a_general_agent_framework_for_scientific_coding_tasks/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/577cd5863ec73be4e6871340be0936ae-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 用候选程序间的成对判断指引 Top-K 树搜索，在不提前看到真实评测答案的条件下做改进。**学术价值：** 区分搜索中的相对判断与事后的可执行评测。**工业价值：** 可帮助科学编程助手把有限预算花在更有潜力的解法上。**直觉类比：** 不按空白评分表给每份草稿打分，而是先挑两份相较，决定该继续改谁。

## 知识地图

初始候选 → 调试与针对性修订 → 前沿成对比较 → 保留 Top-K → 重复扩展（PDF 第 2 页图 1、第 4 页 §3.2）。

## 论文精读

### Why — 研究动机

科学编码任务往往有明确产物，但真实使用中，生成期间未必能调用隐藏答案或精确评分函数。仅顺着一条解法自我调试，又难以回到被初稿忽略的路径。

### What — 核心方法

SciNav 用树保留不同实现路径，同时通过相对判断比较候选，而不是对每份程序进行孤立打分。搜索目标是产出可执行且符合任务需求的程序，不是做开放式科学理论发现。

### How — 实现机制

1. 生成初始实现并执行调试。
2. 给有潜力的候选选择具体改进点，生成后继程序。
3. 用成对偏好更新排序，只扩展排名靠前的一组，并继续比较和裁剪（第 4–5 页算法 1）。

### So What — 实验与证据

| ScienceAgentBench，GPT-4o（2024-11-20）前沿选择 | SR | VER |
|---|---:|---:|
| 随机 | 15.2% | 64.7% |
| LLM 绝对评分 | 16.2% | 69.1% |
| 成对相对判断 | 18.6% | 69.9% |

出处：PDF 第 8 页表 3；SR 看任务是否通过，VER 只看程序是否无错误执行（第 7 页表 2）。论文另在 DA-Code 按题型与难度比较（第 7 页图 2）。

### Now What — 对项目的启发

**我的判断：** 可以先让不同候选共享同一个编译和数据校验入口，再把余下预算用于比较科学假设和输出是否匹配；不能用「能跑」替代「解对」。

## 术语词典

- **Frontier comparator：** 搜索前沿的候选选择器。
- **Top-K：** 只保留排序前列的 K 条可继续探索的解法。

## 批判性评估

**我的判断：** 关键假设是判断模型能从任务和候选中识别真正的质量差异，而不是奖励冗长或熟悉的代码风格。论文的带真值 rubric 比较效果更好，却并非可部署对照（第 8 页表 3）。可将候选匿名并交换展示顺序，在相同调用预算下量化偏好一致性和隐藏测试通过率。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/577cd5863ec73be4e6871340be0936ae-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
