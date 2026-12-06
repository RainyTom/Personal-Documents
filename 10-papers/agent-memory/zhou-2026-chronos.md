---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-05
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

## 论文定位

- **一句话：** 在多个原生引擎上附加分支语义，以统一元数据发布合并结果。
- **学术价值：** 把分支树可见性变成记录区间上的查询条件，而不要求应用拼凑各库克隆。
- **工业价值：** 对同一工作流同时写文件、关系记录和向量的系统，提供可讨论的分支接口与发布契约。
- **直觉类比：** 实验室不同柜子先各自准备一份新状态，等总账改签后，这批结果才一起可见。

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

## 术语词典

- **Bolt-on：** 在引擎外提供功能，不修改其内部实现。
- **Interval visibility：** 由分支坐标与记录保存的区间判断可见版本。
- **Atomic visibility：** 在契约内一次性发布完整合并结果。

## 批判性评估

**我的判断：**

- **假设：** [推断] 后端要能表达有足够效率的范围谓词，并通过受控读路径解释分支。
- **实验：** 工作流比较有明确的分支压力；此外，Fig. 11–12 还分别考察坐标位宽与热点键碎片。
- **边界：** 跨库可见性的结果不直接表明过滤 ANN 的向量召回率。
- **后续工作：** [推断] 对热点文件与向量条目施加持续变更，联合测区间碎片、尾部延迟及按分支过滤后的召回。

## 参考资料

- [论文页面](https://arxiv.org/abs/2609.14889) · [原文 PDF](../../11-papers-pdf/agent-memory/zhou-2026-chronos.pdf)
- §1、Figs. 2、4、8–12、Table 2；原文 PDF 为 arXiv v2。
