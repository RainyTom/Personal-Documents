---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
title: "Shared Selective Persistent Memory for Agentic LLM Systems ｜ 用于智能LLM系统的共享选择性持久内存"
authors: ["Sanjana Pedada","Aditya Dhavala","Neelraj J. Patil"]
year: 2026
venue: "REALM Workshop"
arxiv: ""
doi: "10.18653/2026.realm-1.1"
url: https://aclanthology.org/2026.realm-1.1/
pdf: 11-papers-pdf/agent-memory/pedada-2026-selective-persistent-memory.pdf
code: ""
rating: 4
key_claim: "将任务规格、schema、工具配置和输出约束存成可转移的共享工作区，避免会话历史整段重放。"
project: vector-index-frontier
tags: [paper, use/agent-memory]
---

# Shared Selective Persistent Memory for Agentic LLM Systems

## claim

将任务规格、schema、工具配置和输出约束存成可转移的共享工作区，避免会话历史整段重放。

## method

保留四类结构化配置，舍弃会话特定推理轨迹；工作区可跨用户转移并受 RBAC 管理。实现生成 Git 版本化工件。

## evidence

[出版页摘要](https://aclanthology.org/2026.realm-1.1/)比较无记忆、选择性记忆和完整历史：在固定格式规范的受控复用任务中分别完成 0/12、12/12 和 8/12。

[原版 PDF](../../11-papers-pdf/agent-memory/pedada-2026-selective-persistent-memory.pdf) · [正式来源](https://aclanthology.org/2026.realm-1.1/)

[中文 PDF](../../11-papers-pdf/agent-memory/pedada-2026-selective-persistent-memory-cn.pdf)（机器译本）

## limits

本笔记据出版页摘要。该控制实验规模小；工作区共享与 Git 历史不构成目录多父或范围 ANN 的证据。

关联：[[vector-index-frontier]]、[[draft-team-memory-dag-search]]。
