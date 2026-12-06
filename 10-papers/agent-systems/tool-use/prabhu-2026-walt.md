---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "WALT: Web Agents that Learn Tools ｜ WALT：能学习工具的网页代理"
authors: ["Viraj Prabhu","Yutong Dai","Matthew Fernandez","Krithika Ramakrishnan","Jing Gu","Yanqi Luo","silvio savarese","Caiming Xiong","Junnan Li","Zeyuan Chen","Ran Xu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=cgIDqcJcoI
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# WALT: Web Agents that Learn Tools

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008481) · [OpenReview](https://openreview.net/forum?id=cgIDqcJcoI) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/walt_web_agents_that_learn_tools/)

**证据范围：** 全文

## 论文定位

**一句话：** WALT 在执行具体任务之前探索网站，把搜索、排序等已有功能封装成可复用工具。**学术价值：** 从临时规划点击顺序，转向学习并验证参数化的站点操作。**工业价值：** 给重复网页任务提供可测试的操作接口。**直觉类比：** 学会用订书机后，不必每次都重新推理如何按压（PDF §3）。

## 知识地图

站点探索 → 候选能力 → 可执行操作与输入 schema → 测试修订 → 运行期调用 → 失败时使用基础界面动作。

## 论文精读

### Why — 研究动机

逐步解释页面、点击和输入会反复消耗模型决策；布局变化会让长动作链更脆弱。网站本身已经把有意义的操作组织成搜索或筛选等功能，没必要在每条任务轨迹中从零拼接（PDF 第 1–2 页）。

### What — 核心方法

把工具定义为有参数接口、有目标、能执行且经过验证的操作，不是只保存成功轨迹的文字提示。受控网页任务执行时，代理仍可用普通界面动作，不必所有步骤都通过学到的工具（PDF §3）。

### How — 实现机制

1. 探索页面及互动控件，把候选站点功能整理为操作目标。
2. 生成带类型约束的输入 schema 和动作脚本；用测试输入运行检查，反馈给生成环节改进实现或测试。
3. 仅将通过验证的操作加入运行时可用工具；发生预期之外的失败时可回到原始浏览动作（PDF 第 4–6 页）。

### So What — 实验与证据

| 设置 | 成功率与步数 | 原文 |
|---|---|---|
| VisualWebArena-Classifieds；GPT-5-mini、文本解析、自核验，比较无工具与发现工具 | 57.5% → 61.5%；平均 8.9 → 6.5 步 | PDF 第 8 页，表 2 |
| Online-Mind2Web；受控无工具基线 vs WALT，成功由 WebJudge 判定 | 42.9% → 51.2%；平均 10.8 → 8.2 步；作者发现并验证 252 个工具 | PDF 第 8 页，表 3 |

### Now What — 对项目的启发

**我的判断：** 优先在有授权的测试站点选择高频、低副作用的操作，记录工具使用次数；把探索、验证开销和单次任务节省分账，才能判断工具何时值得维护。

## 术语词典

- **Tool schema：** 参数名称、类型和可选值等组成的调用契约。
- **WebJudge：** 论文在 Online-Mind2Web 上用于给网页任务判定成败的评估器。

## 批判性评估

**我的判断：** 方法假设探索与实际执行之间，站点功能和权限仍可对应。均值和工具首次验证不能说明界面改版后的寿命。可在受控副本中改变页面结构和权限，分别记录旧工具成功率、降级成功率及重新验证成本。

## 参考资料

- [ICLR 2026 Proceedings：WALT: Web Agents that Learn Tools](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5b175f9e93873e3a10a6ce43dbb82e05-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/5b175f9e93873e3a10a6ce43dbb82e05-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
