---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data ｜ ACORN：向量嵌入与结构化数据上的高性能、属性无关搜索"
authors: ["Liana Patel","Peter Kraft","Carlos Guestrin","Matei Zaharia"]
year: 2024
venue: "Proceedings of the ACM on Management of Data 2(3), Article 120"
arxiv: "2403.04871"
doi: "10.1145/3654923"
url: "https://doi.org/10.1145/3654923"
pdf: "11-papers-pdf/vector-search/filtered-search/predicate-agnostic/patel-2024-acorn.pdf"
code: "https://github.com/stanford-futuredata/ACORN"
rating: 3
key_claim: "基于 HNSW 的 predicate subgraph traversal 支持 predicate-agnostic 混合向量与结构化谓词查询。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","venue/sigmod"]
---

# ACORN: Performant and Predicate-Agnostic Search Over Vector Embeddings and Structured Data

**阅读范围：** 仅看出版社/作者摘要，未精读算法与实验。

## claim

> ACORN introduces the idea of predicate subgraph traversal

引文出处：[原文入口](https://arxiv.org/pdf/2403.04871v1)；仅看出版社/作者摘要，未精读算法与实验。

基于 HNSW 的 predicate subgraph traversal 支持 predicate-agnostic 混合向量与结构化谓词查询。

出处：[原文入口](https://arxiv.org/pdf/2403.04871v1)；仅看出版社/作者摘要，未精读算法与实验。

## method

摘要明确包含 predicate-agnostic construction 与 predicate subgraph traversal；参数、邻居扩展和正确性细节本轮未读。

出处：[原文入口](https://arxiv.org/pdf/2403.04871v1)；仅看出版社/作者摘要，未精读算法与实验。

## evidence

ACM 正式页面 Abstract 和 publication metadata；arXiv abstract 元数据交叉核对。本条不保留不可比的摘要吞吐倍数。

出处：[原文入口](https://arxiv.org/pdf/2403.04871v1)；仅看出版社/作者摘要，未精读算法与实验。

## limits

**我的判断：** 不把任意谓词接口等同于已解决权限继承、deny 覆盖、撤销时序或侧信道保护；这些不是摘要已建立的保证。

**我的判断：** 作为集合判定完成后如何驱动 ANN 遍历的接口参照；与 bitmap、XML 标签、权限策略层分开讨论。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/3654923)；[来源 2](https://dl.acm.org/doi/10.1145/3654923)；[来源 3](https://arxiv.org/abs/2403.04871)。
