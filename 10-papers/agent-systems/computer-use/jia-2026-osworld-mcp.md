---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "OSWorld-MCP: Benchmarking MCP Tool Invocation In Computer-Use Agents ｜ OSWorld-MCP：计算机使用代理中MCP工具调用的基准测试"
authors: ["Hongrui Jia","Jitong Liao","Xi Zhang","Haiyang Xu","Tianbao Xie","Chaoya Jiang","Ming Yan","Si Liu","Wei Ye","Fei Huang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=rceD6wwt4B
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# OSWorld-MCP: Benchmarking MCP Tool Invocation In Computer-Use Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007133) · [OpenReview](https://openreview.net/forum?id=rceD6wwt4B) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/osworld-mcp_benchmarking_mcp_tool_invocation_in_computer-use_agents/)

**证据范围：** 全文

## 论文定位

**一句话：** 在 OSWorld 任务中并列评估纯 GUI 与 GUI 加 MCP。**学术价值：** 区分工具可用、实际调用与最终任务达成。**工业价值：** 可据任务类型决定哪些软件操作值得暴露成工具。**类比：** 考试提供计算器之后，既看答案，也看考生是否在合适的题目使用它。

## 知识地图

桌面任务 → 经人工核验的工具集 → 工具是否有帮助的任务分组 → 成功率、调用率、步数。

## 论文精读

### Why — 研究动机

将拥有结构化工具的代理与只能点击的代理直接排名，无法判断差异来自模型还是交互权限。

### What — 核心方法

OSWorld-MCP 为相同桌面任务加入 MCP 工具；工具有益和非工具有益的任务分组避免了把所有调用都视作值得。

### How — 实现机制

从应用任务生成和收集候选工具，经清理和人工测试后保留覆盖 7 个应用的 158 个工具；同一模型在固定动作预算下测 GUI 与 GUI+MCP，另记调用率和平均动作步数（PDF pp. 5–8，图 3–4、表 1）。

### So What — 实验与证据

同预算对比：OpenAI o3 在 15 步整体任务准确率由 8.3% 到 17.6%；Claude 4 Sonnet 在 50 步由 38.9% 到 45.0%（PDF p. 8，表 1）。两组是不同模型和预算，不能以差值作跨模型排名。

### Now What — 对项目的启发

**我的判断：** 给内部代理增加工具后，应按任务是否真的需要工具分开测，并记录调用后 GUI 是否达到预期状态。

## 术语词典

- **MCP：** 模型与外部工具交互的协议。
- **TIR：** 衡量实际发生工具调用的任务比例。

## 批判性评估

**我的判断：** 工具目录与任务存在共设计，可能使测得的收益偏向熟悉任务。可固定工具目录，再加入未参与工具设计的流程，区分选错工具、参数错误和回退失败。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/67d57c32e20fd0a7a302cb81d36e40d5-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
