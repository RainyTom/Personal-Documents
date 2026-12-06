---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-05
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

## 论文定位

- **一句话：** 把可复用的任务规格、数据 schema、工具配置和输出约束保存成共享工作区。
- **学术价值：** 用有、无记忆和全历史三种条件隔离规格遗漏与上下文成本。
- **工业价值：** 反复生成相同规格的报表或产物时，可将稳定约束与需要刷新数据的部分分别维护。
- **直觉类比：** 接班需要的是交付模板和输入合同，不是旁听上一位同事的整场讨论。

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

## 术语词典

- **Selective persistence：** 只保存可复用的约束、配置和数据合同。
- **Workspace transfer：** 跨用户移交受权限约束的工作区。
- **Zero-token refresh：** 契约兼容时刷新数据而不生成新产物逻辑。

## 批判性评估

**我的判断：**

- **假设：** [推断] 成效取决于稳定规格占后续任务的重要程度。
- **实验：** 公开实验刻意隔离规格是否随记忆传递；它并不比较所有可能的压缩方法。
- **边界：** 版本回退和跨用户转移有实现描述，但 Table 4 明确未单独评价。
- **后续工作：** [推断] 以 schema 漂移和多用户交接扩展实验，分别检验格式完成、权限正确和刷新兼容。

## 参考资料

- [论文页面](https://aclanthology.org/2026.realm-1.1/) · [原文 PDF](../../11-papers-pdf/agent-memory/pedada-2026-selective-persistent-memory.pdf)
- §§4–6；Tables 1、2、4；[DOI](https://doi.org/10.18653/2026.realm-1.1)。
