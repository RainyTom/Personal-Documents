---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "OrchestrationBench: LLM-Driven Agentic Planning and Tool Use in Multi-Domain Scenarios ｜ OrchestrationBench：多领域场景中的LLM驱动式智能规划与工具使用"
authors: ["Aelim Ahn","Sooyeon Lee","Hyosun Wang","Chiwan Park","Daeryong Kim","Jihyeon Roh","Kichang Yang","Wonjun Jang","Hwang Woosung","Min Seok Kim","Jihoon kang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Oljnxmf4pc
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# OrchestrationBench: LLM-Driven Agentic Planning and Tool Use in Multi-Domain Scenarios

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009754) · [OpenReview](https://openreview.net/forum?id=Oljnxmf4pc) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/orchestrationbench_llm-driven_agentic_planning_and_tool_use_in_multi-domain_scen/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/bbf38332580c1bed99fa99bc9ee53229-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：这个英韩双语基准把服务工作流规划和受约束调用分开测。学术价值是允许对同一模型做规划—执行能力剖面；工业价值是为多服务接入提供分层验收思路。直觉上就像旅行社既审路线表，也检查每一笔预约能否提交。

## 知识地图

多轮需求 → 工作流图（结构与步骤分配） → 单独的调用/拒绝判定 → 已进入调用环节的工具、参数键和值校验（图 1，§4.1）。

## 论文精读

### Why — 研究动机

选对 API 不代表能把跨域步骤排好，反过来，有一份像样的计划也不能保证模型知道什么时候该拒绝。混成一分，难以确定要改计划器还是调用层。

### What — 核心方法

用虚拟工具保留业务限制；按英文与韩文当地语境人工编写会话和参考工作流，而不是只翻译同一份清单（§3）。

### How — 实现机制

1. 根据会话标注工作流结构、执行状态与步骤分配，允许串并行组合。
2. 用归一化图编辑距离的补量 1−GED 衡量计划，另看结构与步骤组件。
3. 调用评测先判断该叫还是该拒绝；在进入调用的案例上报工具选择、键和值的 F1，值校验依次考察精确匹配、类型/模式和语义（§4.1）。

### So What — 实验与证据

英文有 219 个会话、317 个规划案例和 706 个调用实例，韩文分别为 222、324、730（PDF 第 8 页 §3.4；附录 D 表 7）。§4.2（PDF 第 9–10 页，图 2–3）报告，样本中工作流生成的模型间差异比函数调用更突出，计划与调用决策的关联也较弱。后者不能解读为端到端任务成功率。

### Now What — 对项目的启发

**我的判断：** 为跨日历、消息和文档的实验分别存计划图、拒绝理由和调用参数；回归结果按语言分层，而不是只看一个双语平均。

## 术语词典

- **GED**：把一张图编辑成另一张图的结构差异量。
- **调用/拒绝判定**：在提交工具调用前决定是否有充分输入并满足限制。

## 批判性评估

**我的判断：** 参考图和设定权重能表达业务偏好，但不保证别的合法路径得到等价分；条件式调用评分也会遮蔽错误拒绝。可允许多条参考图，再用沙箱终态评分核对规划分与实际完成的一致性。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/bbf38332580c1bed99fa99bc9ee53229-Paper-Conference.pdf)：§3–4，图 1–3，附录 D。

项目：[[iclr-2026-agent-reading]]。
