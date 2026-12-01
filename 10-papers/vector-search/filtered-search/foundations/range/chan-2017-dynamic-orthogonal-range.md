---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "Dynamic Orthogonal Range Searching on the RAM, Revisited ｜ RAM 上的动态正交范围搜索，再研究"
authors: ["Timothy M. Chan","Konstantinos Tsakalidis"]
year: 2017
venue: "33rd International Symposium on Computational Geometry (SoCG 2017), LIPIcs 77"
arxiv: ""
doi: "10.4230/LIPIcs.SoCG.2017.28"
url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2017.28"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/range/chan-2017-dynamic-orthogonal-range.pdf"
code: ""
rating: 4
key_claim: "研究二维动态正交范围 reporting，支持点的插入和删除；摘要报告 word-RAM 模型下查询与 amortized update 的理论界，而不是数据库或 ANN 基准结果。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered"]
---

# Dynamic Orthogonal Range Searching on the RAM, Revisited

**阅读范围：** Abstract、§1、§2 Preliminaries、§3 Micro-Structures、§4.1 Range tree transformation I；未逐项重推后续 bootstrapping 证明。。

## claim

> We study a longstanding problem in computational geometry: 2-d dynamic orthogonal range reporting.

引文出处：[原文](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2017.28)，Abstract，第1句。

研究二维动态正交范围 reporting，支持点的插入和删除；摘要报告 word-RAM 模型下查询与 amortized update 的理论界，而不是数据库或 ANN 基准结果。

出处：[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.28/LIPIcs.SoCG.2017.28.pdf)，pp.28:1–28:2, Abstract、§1 New results。

## method

§1 将设计分为 micro-structures 与 macro-structures：小规模点集经 rank-space reduction 后在 word 内打包，并借外存 buffer-tree 思路批处理更新；动态坐标使用 list labeling。宏观层使用较高度数 range trees 和 narrow-grid 子结构。§4.1 的4-sided查询分为两个3-sided边界查询与中间narrow-grid查询。

出处：[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.28/LIPIcs.SoCG.2017.28.pdf)，p.28:3, Overview of techniques；pp.28:4–28:8, §2、§3、§4.1 Lemma7及其证明。

## evidence

Table1 对齐 prior/new dynamic planar range-reporting 理论界；§3 Lemmas5–6 和 §4.1 Lemma7 给出 micro-structures 及 range-tree transformation 的证明。这里的证据是理论分析；本次没有摘录复杂度数值或实测性能，没有进行实现复现。

出处：[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.28/LIPIcs.SoCG.2017.28.pdf)，p.28:3 Table1；pp.28:5–28:8 Lemmas5–7。

## limits

**我的判断：** §1 明确包括 query 在内的界是 amortized，基于 word-RAM；§2 假设操作获得坐标 predecessor/successor 指针，最后再加 predecessor search 成本，并允许可用查表模拟的 exotic word operations。原文明确不研究 counting 版本，主要先给 emptiness 算法再扩展 reporting。（依据：[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.28/LIPIcs.SoCG.2017.28.pdf)，p.28:1 §1；p.28:2 New results；p.28:4 §2 Preliminaries）

**我的判断：** 可用来建立动态精确二维属性过滤的独立成本账本：坐标映射、候选发现、报告输出、点更新分别计费；micro/macro 与 buffered update 也可作为批处理结构设计启发，而非直接照抄理论数据结构。 不能直接承诺工程最坏尾延迟、并发事务语义或高维ANN的 recall/QPS；动态目录重排也不等同于单点插删。若选高维元数据，不能直接搬二维理论界。

迁移依据：[原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.28/LIPIcs.SoCG.2017.28.pdf)，pp.28:3–28:8, §1 Overview、§2–§4.1。


关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2017.28)。
