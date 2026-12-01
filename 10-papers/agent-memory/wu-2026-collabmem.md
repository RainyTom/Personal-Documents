---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
title: "COLLABMEM: A Diagnostic Benchmark for Collaborative Memory Operations in Multi-Agent LLM Systems ｜ COLLABMEM：多智能体LLM系统中协作记忆操作的诊断基准"
authors: ["Shun Wu","Di Wu","XueYou Zhang","Kang Liu"]
year: 2026
venue: "EMNLP"
arxiv: ""
doi: "10.18653/2026.emnlp-main.1194"
url: https://aclanthology.org/2026.emnlp-main.1194/
pdf: 11-papers-pdf/agent-memory/wu-2026-collabmem.pdf
code: ""
rating: 4
key_claim: "用固定协作轨迹和回答条件，分开诊断共享、访问、路由、来源、冲突解决与保留。"
project: vector-index-frontier
tags: [paper, use/agent-memory, ann/eval]
---

# COLLABMEM: A Diagnostic Benchmark for Collaborative Memory Operations in Multi-Agent LLM Systems

## claim

用固定协作轨迹和回答条件，分开诊断共享、访问、路由、来源、冲突解决与保留。

## method

matched memory-only harness 固定轨迹、目标角色、回答模型、判分器和金标准事件。TMS-GRAPH++ 使用角色过滤视图、写入者来源关系及时间状态标记。

## evidence

[出版页摘要](https://aclanthology.org/2026.emnlp-main.1194/)报告手工集 58 个场景、1,118 个核心探针；用官方 SDK 对照 Mem0、Letta 和 A-Mem。

[原版 PDF](../../11-papers-pdf/agent-memory/wu-2026-collabmem.pdf) · [正式来源](https://aclanthology.org/2026.emnlp-main.1194/)

[中文 PDF](../../11-papers-pdf/agent-memory/wu-2026-collabmem-cn.pdf)（机器译本）

## limits

本笔记据出版页摘要。它支持团队记忆的诊断评测，不能据此推断支持软链接或快照下的目录递归召回。

关联：[[vector-index-frontier]]、[[draft-team-memory-dag-search]]。
