---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "KRAMABENCH: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes ｜ KRAMABENCH：数据湖上数据到洞察流程的AI系统基准测试"
authors: ["Eugenie Lai","Gerardo Vitagliano","Ziyu Zhang","Om Chabra","SIVAPRASAD SUDHIR","Anna Zeng","Anton A. Zabreyko","Chenning Li","Ferdi Kossmann","Jialin Ding","Jun Chen","Markos Markakis","Matthew Russo","Weiyang Wang","Ziniu Wu","Mike Cafarella","Lei Cao","Samuel Madden","Tim Kraska"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=fZfUdeCC5X
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# KRAMABENCH: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008225) · [OpenReview](https://openreview.net/forum?id=fZfUdeCC5X) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/kramabench_a_benchmark_for_ai_systems_on_data-to-insight_pipelines_over_data_lak/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：从杂乱数据湖到最终答案，检验模型能否组织完整的数据流程。学术价值是端到端与分环节并行评分；实际适合做数据分析代理上线前的故障归因。类比：知道档案在哪，不代表读完档案就会写出正确审计意见。

## 知识地图

全数据湖 / 参考文件子集 → 数据探索与编排 → 可执行步骤 → 按答案类型计分（PDF pp. 4–6，图 3–4）。

## 论文精读

### Why — 研究动机

预先给一张干净表，会把文件发现、格式解析、联结和清洗这些关键工作都从测试中移除。

### What — 核心方法

104 个由人工整理并作答的挑战覆盖 6 个领域、24 个来源和 1700 个文件（PDF p. 1）。DS-Guru 是轻量参考代理，基准另外覆盖不同代理式检索与执行架构。

### How — 实现机制

1. 为任务提供问题、数据湖和经人工验证的目标输出；2. Full 暴露整个输入湖，Oracle 仅提供黄金文件；3. 分别测端到端、流程设计和步骤实现；4. 对不同答案形态使用精确匹配、列表 F1 或相应模糊匹配，再聚合任务得分（PDF pp. 4–6，表 3）。

### So What — 实验与证据

PDF p. 7 表 5：同一 smolagents DR + Claude-3.7 配置，Full 得分 55.83 ± 3.41，Oracle 为 60.67 ± 1.23（归一化任务答案得分的总体百分制展示，三次运行均值 ± 标准差）。Oracle 移除文件发现障碍后仍不接近满分，不能把剩余失败都归给检索。

### Now What — 对项目的启发

**我的判断：** 调试时先固定黄金文件跑一次，再隔离给出参考步骤；这样可分别判断是否要改检索、流程生成或步骤执行。

## 术语词典

- **Oracle input**：来自人工参考解的相关文件集合，不是代理运行时可用的真值。
- **端到端分**：对最终答案按预设规则打分，不等同于每个中间步骤正确。

## 批判性评估

**我的判断：** 参考文件与参考答案被当作评估锚，可能漏掉有效的替代分析路径。下一步按领域设置多份等价参考流程；用人工审阅抽样核查同分但执行轨迹不同的答案。

## 参考资料

- [KRAMABENCH: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
