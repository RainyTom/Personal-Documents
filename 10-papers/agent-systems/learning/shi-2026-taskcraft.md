---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "TaskCraft: Automated Generation of Agentic Tasks ｜ TaskCraft：自动生成自主任务"
authors: ["Dingfeng Shi","Jingyi Cao","Qianben Chen","Weichen Sun","Weizhen Li","Hongxuan Lu","Fangchen Dong","Tianrui Qin","King Zhu","Minghao Liu","Yuchen Eleanor Jiang","Jian Yang","Ge Zhang","Jiaheng Liu","Changwang Zhang","Jun Wang","Wangchunshu Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=UJFCyrYM1V
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# TaskCraft: Automated Generation of Agentic Tasks

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009241) · [OpenReview](https://openreview.net/forum?id=UJFCyrYM1V) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/taskcraft_automated_generation_of_agentic_tasks/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/48644509339cb3076f7b0407c7588af6-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10009241)  

**证据范围：** 全文

## 论文定位

- **一句话：** 先构造能验收的原子任务，再用深度与宽度扩展生成工具密集型训练题。
- **学术价值：** 让多跳任务的依赖结构、工具必要性和答案验证成为可控变量。
- **工业价值：** **我的判断：** 适合从可追溯资料生成内部工具训练题，但不能替代真实工单验收。
- **直觉类比：** 先写一张有标准答案的查资料练习，再把其中一个线索藏到另一道题里，或加上几个须并行解决的小问。

## 知识地图

原子任务 → 工具必要性验证 → 深度／宽度扩展 → 增量验证 → 任务与解题轨迹 → SFT／RL。

## 论文精读

### Why — 研究动机

人工编写工具任务不仅费时，还得检查答案是否唯一、题目是否真需要用工具；直接让模型出难题则容易生成看似复杂却不可验证的问题。

### What — 核心方法

TaskCraft 把造题当作逐步组合：深度是让前一个子问题的结果成为后一步输入，宽度是把多条可独立检查的子任务合起来。难度从任务的依赖结构而来，不是单纯把题面写长。

### How — 实现机制

1. 从资料生成原子题和答案，保留能被带工具代理解决、却未被无工具模型解决的候选题。
2. 增加前置依赖或并列子问题，采用语言分析检查扩展造成的局部变化，减少对整道复合题的完整重跑。
3. 采样工具交互过程，将成功解法整理成含推理、工具调用和观察的轨迹供 SFT；另用可验证任务做 RL（PDF §2–4）。

### So What — 实验与证据

PDF 第 2 页报告约 4.1 万候选任务、1.26 万条工具交互轨迹、5000 条多跳分解。第 5 页表 1 的人工检查中，原子任务的流畅度和准确性分别为 91.7% 和 95.0%。第 7 页表 3 在 GAIA、WebWalker、BrowseComp、HLE 上比较训练配方；最后两行在 GAIA 报告 60.2 与 60.8，但监督数据与 RL 配置有变化，不能把差值全归给 RL 本身。

### Now What — 对项目的启发

**我的判断：** 为每道复合题保留依赖图、原始证据和核验记录。题目一旦失效，可以定位到底是哪一跳的资料被改了，而不是笼统地标记模型答错。

## 术语词典

- **原子任务：** 用于组合与校验的最小问题单元。
- **拒绝采样：** 先生成候选，再丢弃不满足验收条件的题。
- **TIR：** 把工具调用及返回结果纳入生成过程的推理形式。

## 批判性评估

**我的判断：** 筛选假设“带工具成功、无工具失败”可代理工具必要性；它可能只反映筛选模型的知识盲点。局部语言检查也不能证明全部复合题在更新后的网页上仍有唯一答案。后续可换一组筛选模型，并用静态资料快照与实时网页分别复验同一批题，统计答案漂移。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/48644509339cb3076f7b0407c7588af6-Paper-Conference.pdf)：第 2 页看数据规模；第 5、7 页表 1–3 看人工验证和下游评测。

项目：[[iclr-2026-agent-reading]]。
