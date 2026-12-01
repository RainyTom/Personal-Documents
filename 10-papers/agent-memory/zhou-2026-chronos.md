---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
title: "Chronos: Efficient Bolt-on Branching Across Data Stores for Stateful Agentic Applications ｜ Chronos：跨数据存储的高效可附加分支，用于状态化智能应用"
authors: ["Xinjing Zhou","Jason Mohoney","Samuel Madden","Michael Stonebraker","Lei Cao"]
year: 2026
venue: "arXiv"
arxiv: "2609.14889"
doi: ""
url: https://arxiv.org/abs/2609.14889
pdf: 11-papers-pdf/agent-memory/zhou-2026-chronos.pdf
code: ""
rating: 4
key_claim: "分支可见性可以用区间谓词表达，并为文件系统、关系库和向量库统一发布。"
project: vector-index-frontier
tags: [paper, use/agent-memory, ann/dynamic]
---

# Chronos: Efficient Bolt-on Branching Across Data Stores for Stateful Agentic Applications

## claim

分支可见性可以用区间谓词表达，并为文件系统、关系库和向量库统一发布。

## method

§§4–5：分支继承父记录，修改时写入独立版本；跨存储合并用统一可见性切换。ChronosFS 通过 FUSE 提供 POSIX 文件视图，Qdrant 将版本区间存进 payload，并随向量查询下推。

## evidence

[§6](https://arxiv.org/html/2609.14889#S6)评估跨存储 Agent 工作流、推测执行和独立存储操作；并发工作流检查跨库合并是否暴露部分状态。

[原版 PDF](../../11-papers-pdf/agent-memory/zhou-2026-chronos.pdf) · [正式来源](https://arxiv.org/abs/2609.14889)

[中文 PDF](../../11-papers-pdf/agent-memory/zhou-2026-chronos-cn.pdf)（机器译本）

## limits

版本区间表示分支可见性，不表示目录 DFS 坐标。本文没有在同一快照下对共享目录多路径做递归 top-k。

关联：[[vector-index-frontier]]、[[draft-team-memory-dag-search]]。
