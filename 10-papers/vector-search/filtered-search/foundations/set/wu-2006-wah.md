---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "Optimizing bitmap indices with efficient compression ｜ 通过高效压缩优化位图索引"
authors: ["Kesheng Wu","Ekow J. Otoo","Arie Shoshani"]
year: 2006
venue: "ACM Transactions on Database Systems 31(1)"
arxiv: ""
doi: "10.1145/1132863.1132864"
url: "https://doi.org/10.1145/1132863.1132864"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/wu-2006-wah.pdf"
code: ""
rating: 4
key_claim: "提出 WAH 字对齐压缩位图，并分析压缩态集合运算与一维范围查询的代价。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered"]
---

# Optimizing bitmap indices with efficient compression

**阅读范围：** 作者预印本局部阅读（§1–3）；正式出版信息已核对。

## claim

> the operations on them must be fast as well.

引文出处：[原文入口](https://sdm.lbl.gov/~kewu/ps/LBNL-49626-tods.pdf)；作者预印本局部阅读（§1–3）；正式出版信息已核对。

提出 WAH 字对齐压缩位图，并分析压缩态集合运算与一维范围查询的代价。

出处：[原文入口](https://sdm.lbl.gov/~kewu/ps/LBNL-49626-tods.pdf)；作者预印本局部阅读（§1–3）；正式出版信息已核对。

## method

以 literal/fill words 表示位图，在压缩表示上进行 AND/OR；多属性条件分别生成候选位图后合并。

出处：[原文入口](https://sdm.lbl.gov/~kewu/ps/LBNL-49626-tods.pdf)；作者预印本局部阅读（§1–3）；正式出版信息已核对。

## evidence

作者预印本 §1.1–1.3、§3；摘要给出一维范围查询输出相关代价的主张。本轮未复核完整复杂度证明或性能表。

出处：[原文入口](https://sdm.lbl.gov/~kewu/ps/LBNL-49626-tods.pdf)；作者预印本局部阅读（§1–3）；正式出版信息已核对。

## limits

**我的判断：** 本地 PDF 是带 2005 preliminary-release 声明的作者预印本；bibliography year=2006 来自正式 TODS DOI。原文 §1.3 明确本文聚焦只读索引，不能据此推断频繁更新代价。

**我的判断：** 可将目录候选解析与 bitmap 合并成本分开测量，不能只报位图压缩后字节数；这是元数据执行机制，不替代 ANN 排序。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/1132863.1132864)；[来源 2](https://sdm.lbl.gov/~kewu/ps/LBNL-49626-tods.pdf)；[来源 3](https://dl.acm.org/doi/10.1145/1132863.1132864)。
