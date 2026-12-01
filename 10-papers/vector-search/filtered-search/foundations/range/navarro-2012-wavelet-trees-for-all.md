---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "Wavelet Trees for All ｜ 适用于所有的小波树"
authors: ["Gonzalo Navarro"]
year: 2012
venue: "Combinatorial Pattern Matching (CPM 2012), Lecture Notes in Computer Science 7354"
arxiv: ""
doi: "10.1007/978-3-642-31265-6_2"
url: "https://link.springer.com/chapter/10.1007/978-3-642-31265-6_2"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/range/navarro-2012-wavelet-trees-for-all.pdf"
code: ""
rating: 4
key_claim: "wavelet tree 可被视为序列、重排或点网格的表示；其空间可适应所编码数据的不同熵度量。摘要定位为 survey，不是声称发明 wavelet tree 的原始论文。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered"]
---

# Wavelet Trees for All

**阅读范围：** 作者公开稿：Abstract、§2 Data Structure、§4 Sequences, Reorderings, or Point Grids?；重点为 PDF pp.10–11 的二维范围 counting/reporting。。

## claim

> It can be regarded as a device that represents a sequence, a reordering, or a grid of points.

引文出处：[原文](https://link.springer.com/chapter/10.1007/978-3-642-31265-6_2)，Abstract，第2句。

wavelet tree 可被视为序列、重排或点网格的表示；其空间可适应所编码数据的不同熵度量。摘要定位为 survey，不是声称发明 wavelet tree 的原始论文。

出处：[原文](https://link.springer.com/chapter/10.1007/978-3-642-31265-6_2)，Abstract。

## method

§2 递归按 alphabet 的有序值域分割，用节点 bitmap 的 rank 将位置向下映射，以 select 向上恢复原位置。§4 将点按 x 排序，以 y 序列构造结构；矩形查询把 x 区间同时投影到子节点，遇空区间或与 y 范围不交的节点停止，完全落入 y 范围的节点可以计数，再通过位置追踪报告点。

出处：[原文](https://users.dcc.uchile.cl/~gnavarro/ps/cpm12.pdf)，作者稿 PDF pp.2–4, §2；pp.10–11, §4，As a grid of points。

## evidence

§4 明确展示坐标压缩为离散网格、按 x 排列 y 值及 range counting/reporting 的完整操作路径。此处证据是算法阐释，不是一次 ANN 性能实验；不报告未核对表格的性能数字。

出处：[原文](https://users.dcc.uchile.cl/~gnavarro/ps/cpm12.pdf)，作者稿 PDF pp.10–11, §4，最后两段。

## limits

**我的判断：** §4 的一般点集映射要求另存实坐标并处理并列坐标；基本视图从排列网格出发。§2 与 §4 已读部分未给出供本课题直接使用的并发动态更新方案。原稿中的 entropy/rank/select 理论不等于任何硬件平台上的 ANN 速度保证。（依据：[原文](https://users.dcc.uchile.cl/~gnavarro/ps/cpm12.pdf)，作者稿 PDF pp.2–4, §2；pp.10–11, §4）

**我的判断：** 若一维可来自目录 DFS 顺序区间，另一维为 timestamp/price 等有序属性，可研究以 wavelet-tree 区间状态表达精确候选，再按需报告 ID；counting 可在物化之前确定候选基数。目录到区间的构造是课题侧假设，不是本篇已经实现的系统。 多父目录、任意布尔路径谓词、频繁改变排序的更新不自动成为一个矩形；需要额外分解或维护。报告全部结果与求 ANN top-k 不是相同问题，不能把 reporting 复杂度当 ANN accuracy/QPS。

迁移依据：[原文](https://users.dcc.uchile.cl/~gnavarro/ps/cpm12.pdf)，作者稿 PDF pp.10–11, §4。


关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://link.springer.com/chapter/10.1007/978-3-642-31265-6_2)。
