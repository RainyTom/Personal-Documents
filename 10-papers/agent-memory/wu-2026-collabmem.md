---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-05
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

## 论文定位

- **一句话：** 固定协作轨迹、目标角色与回答评审，把多 agent 记忆失败分解到不同操作。
- **学术价值：** 同时量测正确传播、应拒绝访问、来源以及判断当前事实的能力。
- **工业价值：** 可为角色化共享记忆设计回归测试，而不是从一个端到端成功率猜测故障。
- **直觉类比：** 不仅检查接班人记住了什么，还检查谁有权知道、应听谁的，以及哪个版本算数。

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

## 术语词典

- **Matched memory-only harness：** 保留固定轨迹、目标角色、回答者和裁判，只比较记忆管道。
- **Current-value marking：** 在检索上下文中显式标记权威当前值。
- **Compositional probe：** 在单题内串联多种协作记忆能力。

## 批判性评估

**我的判断：**

- **假设：** [推断] 诊断价值取决于事件锚点与角色权限已知且可复核。
- **实验：** Table 5 的官方 SDK 与受控机制复现分别标识；适配器结论不等同于产品全部能力。
- **边界：** 固定轨迹隔离了错误来源，但不会测开放工作流中记忆如何改变后续行为。
- **后续工作：** [推断] 在开放协作中加入相同的事件锚点，检查记忆层改善有多少能转为端到端收益。

## 参考资料

- [论文页面](https://aclanthology.org/2026.emnlp-main.1194/) · [原文 PDF](../../11-papers-pdf/agent-memory/wu-2026-collabmem.pdf)
- §§3–6；Figs. 2–3、Tables 3–5、7；[DOI](https://doi.org/10.18653/2026.emnlp-main.1194)。
