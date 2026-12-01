---
type: paper
status: read
created: 2026-11-28
updated: 2026-12-01
title: "iRangeGraph: Improvising Range-dedicated Graphs for Range-filtering Nearest Neighbor Search ｜ iRangeGraph：为范围过滤最近邻搜索改进专用范围图"
authors: [Xu, Gao, Long, Jensen]
year: 2024
venue: SIGMOD 2025
arxiv: "2409.02571"
doi: ""
url: https://arxiv.org/abs/2409.02571
pdf: 11-papers-pdf/vector-search/filtered-search/range/xu-2024-irangegraph.pdf
code: https://github.com/YuexuanXu7/iRangeGraph
rating: 4
key_claim: "只物化段树 O(log n) 层上的元素图，查询时按 RNG 规则即兴组装任意范围的专用图；空间 O(n·d·log n)，性能比理想专用索引慢 <2×"
project: vector-index-frontier
tags: [paper, ann/filtered]
---

# xu-2024-irangegraph

## claim（作者主张）

> RFANN 查询不再为所有 O(n²) 可能范围建压缩专用图（有损），而是只对中等数量的段（段树 O(log n) 层）物化**元素图**，查询时动态即兴构建任意查询范围的专用图，边在需要访问邻居时才创建；该构建开销远低于专用图内搜索。

拆成四条：段树分层 O(log n) 层元素图（每对象每层被一个段覆盖）；查询时按 RNG 修剪规则即兴组装专用图；空间 O(n·d·log n)；扩展多属性联合范围。

## method

- 属性轴：单一数值属性，**全序**，每条目一个值；段树第 i 层切成 2^i 个不重叠段，每段建近似 RNG 元素图（自底向上复用子段 RNG 结果）。
- 查询：范围与 O(log n) 段相交 → 收集这些段的元素图 → 按查询范围裁剪边 → 在即兴图上束搜索。
- 每条目每层出现一次 → 每条目 O(log n) 个元素图；向量只存一份。
- 静态；多属性扩展见 §4。

## evidence（出处：中文译本 `11-papers-pdf/vector-search/filtered-search/range/xu-2024-irangegraph-cn.md`）

- 比理想专用索引（每范围一图，O(n²)）慢 **<2×** @0.9 recall（摘要）。
- 总体优于现有方法（SeRF 家族压缩图、UNIFY 等）2–4×。
- 内存开销：摘要称"moderate"，WIT 上约 1.5GB（RNSG 论文转述）。

## limits（我看到的）

- 空间 O(n·d·log n) 层复制——大语料上是 GB 级（1.94M×1024 时边存储 GB 级）。
- **静态**：不支持增量；属性值（tin）变了索引失配，只能重建。
- 查询时即兴建图有 CPU 开销（论文称低于专用图搜索）。
- 单属性全序假设；多绑定条目一个条目多个值，需复制到多个位置或多次区间查询合并。

## 我的判断

把目录树 DFS 序当属性轴时，iRangeGraph 是"任意 scope 一次查询"的最灵活选项，尤其适配**别名/软链接**（m 段区间的并 = m 次区间查询合并）；但层复制与静态性使它不适合动态目录。详见 [[directory-scope-filtering]] 与实验仓库 `doc/range-search-analysis.md`。

## 关联

- 项目：[[vector-index-frontier]]
- 概念：[[filtered-vector-search]]、[[directory-scope-filtering]]
- 论文：[[zou-2026-rnsg]]（单图替代方案）、[[wang-2026-directory-aware]]（被复现对象）
