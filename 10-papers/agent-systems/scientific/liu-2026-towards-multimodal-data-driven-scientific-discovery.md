---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Towards Multimodal Data-Driven Scientific Discovery Powered by LLM Agents ｜ 基于LLM代理的多模态数据驱动科学发现"
authors: ["Fan Liu","Xiaozhao Zeng","Hao Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=kZHSvETWdi
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Towards Multimodal Data-Driven Scientific Discovery Powered by LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007776) · [OpenReview](https://openreview.net/forum?id=kZHSvETWdi) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/towards_multimodal_data-driven_scientific_discovery_powered_by_llm_agents/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/c5bf5ddafabe070d214d3f9a6c7e2067-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：用文献衍生任务考核多源数据上的可验证分析，而不仅是程序能否运行。学术价值是将对齐错误作为独立科研失败；实际可借鉴为数据工程与分析分界的验收。类比：先校准多台仪器的时钟和位置，再判断记录是否描述同一现象。

## 知识地图

同行评审研究 → 数据抽取 → 多模态处理 → 问题与参考输出 → 人工及可执行脚本复核（PDF pp. 3–5，构建流程图）。

## 论文精读

### Why — 研究动机

不同数据源的索引、时间或空间单位可能各自合理、彼此不一致；这种失配不会必然触发程序异常，却会改变结论。

### What — 核心方法

MoSciBench 将任务表述为跨模态的假设检验流程。PDF p. 5 表 2 共列 88 个子任务、六个领域和七种模态；以气候任务为例，需理解时序、矩阵与表格证据。

### How — 实现机制

1. 从公开科研资源提取数据；2. 梳理跨源关系而不替代理完成全部预处理；3. 写成可检验问题并指定输出类型；4. 人工复核并以脚本验证参考工作流（PDF pp. 3–5）；评估时分开测答案准确、代码执行和建模合理性（pp. 6–7）。

### So What — 实验与证据

PDF p. 7 表 3 中，o4-mini 的 ReAct 平均答案准确率为 0.484，代码执行成功率为 1.000；同基座 RAG-ReAct 分别为 0.440 和 1.000。表中是 across-domain average；不能把运行成功当作答案正确。图 5（p. 7）另比较同一 ReAct 框架加领域提示或工作流脚手架。

### Now What — 对项目的启发

**我的判断：** 在科学分析代理里，把对齐交付成单独可检查的产物：记录主键、时间窗与缺失覆盖率，再允许下游拟合；优先用气候等非敏感任务验证这一机制。

## 术语词典

- **跨模态对齐**：将异构来源映射到同一观察单位。
- **工作流脚手架**：约束分析步骤顺序，而不直接提供结论。

## 批判性评估

**我的判断：** 假设是已发表于文献的受约束问题可代表现实分析中的核心断点；高质量答案不等于能提出新问题。可冻结分析模型，只置换对齐是否给定并注入预定义时间错位，以分离对齐和统计决策的影响。

## 参考资料

- [Towards Multimodal Data-Driven Scientific Discovery Powered by LLM Agents：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c5bf5ddafabe070d214d3f9a6c7e2067-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
