---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "On Supporting Containment Queries in Relational Database Management Systems ｜ 关系型数据库管理系统中支持包含查询"
authors: ["Chun Zhang","Jeffrey Naughton","David DeWitt","Qiong Luo","Guy Lohman"]
year: 2001
venue: "Proceedings of the ACM SIGMOD International Conference on Management of Data (SIGMOD 2001)"
arxiv: ""
doi: "10.1145/375663.375722"
url: "https://doi.org/10.1145/375663.375722"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/zhang-2001-containment.pdf"
code: ""
rating: 5
key_claim: "摘要比较专用倒排引擎与RDBMS原生执行containment queries，并把join算法和hardware cache utilization列为性能差异的原因；其结论不是一方在所有查询中更好。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","venue/sigmod"]
---

# On Supporting Containment Queries in Relational Database Management Systems

**阅读范围：** 摘要、§2.1–2.3（PDF pp.2–4）、§3.1–3.3（PDF pp.4–6）；只提取已读内容，不表示通读全文。。

## claim

> The inverted list technology that underlies much of Information Retrieval is well-suited to these queries

引文出处：[原文入口](https://research.cs.wisc.edu/niagara/papers/ZND+01.pdf)；摘要、§2.1–2.3（PDF pp.2–4）、§3.1–3.3（PDF pp.4–6）；只提取已读内容，不表示通读全文。。

摘要比较专用倒排引擎与RDBMS原生执行containment queries，并把join算法和hardware cache utilization列为性能差异的原因；其结论不是一方在所有查询中更好。

出处：[原文入口](https://research.cs.wisc.edu/niagara/papers/ZND+01.pdf)；摘要、§2.1–2.3（PDF pp.2–4）、§3.1–3.3（PDF pp.4–6）；只提取已读内容，不表示通读全文。。

## method

元素位置编码为(docno, begin:end, level)，位置可由深度优先遍历生成；同文档且位置嵌套决定containment，另加层级差决定direct containment。E-index/T-index的有序倒排列表可合并；关系表示为ELEMENTS和TEXTS，containment翻译成join predicates。

出处：[原文入口](https://research.cs.wisc.edu/niagara/papers/ZND+01.pdf)；摘要、§2.1–2.3（PDF pp.2–4）、§3.1–3.3（PDF pp.4–6）；只提取已读内容，不表示通读全文。。

## evidence

原件给出Shakespeare、DBLP及合成XML数据的设置，并用简单containment查询比较倒排引擎和DB2。可核查数据集于Table 1、查询特性于Table 2、执行时间于Table 3；本次不转抄这些历史性能数字。

出处：[原文入口](https://research.cs.wisc.edu/niagara/papers/ZND+01.pdf)；摘要、§2.1–2.3（PDF pp.2–4）、§3.1–3.3（PDF pp.4–6）；只提取已读内容，不表示通读全文。。

## limits

**我的判断：** 所读编码与等价性依赖严格嵌套的XML结构及文档内位置。实验对象是当时的XML引擎/RDBMS和containment查询，不是过滤ANN；所读内容不提供effective inherited attribute或deny冲突解析规则。最后一句是对本次证据范围的限定，不是对未读全文的缺失断言。

**我的判断：** 



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/375663.375722)。
