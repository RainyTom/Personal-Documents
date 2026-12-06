---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "FaSTA*: Fast-Slow Toolpath Agent with Subroutine Mining for Efficient Multi-turn Image Editing ｜ FaSTA*：用于高效多轮图像编辑的带子程序挖掘的快慢工具路径智能体"
authors: ["Advait Gupta","Rishie Raj","Dang Nguyen","Tianyi Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=yhhbL9T1QB
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# FaSTA*: Fast-Slow Toolpath Agent with Subroutine Mining for Efficient Multi-turn Image Editing

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006536) · [OpenReview](https://openreview.net/forum?id=yhhbL9T1QB) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/fasta_fast-slow_toolpath_agent_with_subroutine_mining_for_efficient_multi-turn_i/)

**英文题名：** FaSTA*: Fast-Slow Toolpath Agent with Subroutine Mining for Efficient Multi-turn Image Editing  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/d01db5cd2555ba11f75da0454d57b903-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：常见编辑先运行已有工具子程序，遇到新情况再为当前子任务搜索。学术价值是把过去的测试时搜索转成可重用符号程序。**我的判断：** 对频繁重复编辑的产品，可像图像软件的操作录制一样，把每次重新编排变成有适用条件的模板。

## 知识地图

多轮编辑指令 → LLM 拆解子任务 → 根据激活规则选择工具子程序 → VLM 检查 → 必要时局部 A* → 将有效工具路径反馈给规则库（第 5–7 页 §4）。

## 论文精读

### Why — 研究动机

逐个子任务做低层工具图搜索能提高组合灵活性，却对重复的「定位、分割、局部修改」路径一遍遍付同样的搜索成本。

### What — 核心方法

FaSTA* 从成功路径提炼工具调用子序列和它的适用条件，借此让相似任务走快路径；保留 CoSTA* 的局部工具图搜索覆盖新任务和失效场景。

### How — 实现机制

1. 从已有成功工具路径归纳高频子序列，结合历史评估得出的成本和质量，以及输入图像上下文形成激活规则。
2. 由 LLM 给每个编辑子任务选适用子程序；若有多个匹配，按成本与质量权衡打分。
3. 应用子程序时用视觉语言模型逐步检查；没有匹配或检查没过，仅对当前子任务构建低层子图并触发 A*。成功路径可用来更新规则库（第 5–7 页图 2、§4.2–4.3）。

### So What — 实验与证据

|Complex-Edit 子集（第 8 页表 4）|CoSTA*|FaSTA*|
|---|---:|---:|
|总体平均执行时间（含重试）|78.27 秒|55.12 秒|
|总体平均编辑准确评分|0.89|0.87|

同页表 3 的另一组任务报告人评总体质量 0.94 对 0.91；不要与 Complex-Edit 行混算。第 6 页表 2 报告实验子任务中 91% 由高层子程序完成、9% 回退，表明收益与可复用任务的覆盖有关。

### Now What — 对项目的启发

**我的判断：** 维护规则库时记录输入条件、质量验证失败原因以及真实耗时。质量差的快速路径应该触发重规划，而不是因为历史频次高就直接放行。

## 术语词典

- **Toolpath**：完成编辑子任务的有序 AI 工具调用序列。
- **激活规则**：规定该子程序适合的任务与图像条件。
- **局部 A***：只对当前子任务的工具依赖子图搜索。

## 批判性评估

**我的判断：** 假设成功的编辑路径会在相似图像与子任务中重现，且 VLM 能发现失败。表 4 衡量在线执行时间，不能直接回答建库与维护成本何时摊销。可按编辑分布漂移程度切分留出集，增加冷启动、固定库和在线更新三个条件，同时评估人工复核的错误放行率及端到端累计成本。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/d01db5cd2555ba11f75da0454d57b903-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/d01db5cd2555ba11f75da0454d57b903-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
