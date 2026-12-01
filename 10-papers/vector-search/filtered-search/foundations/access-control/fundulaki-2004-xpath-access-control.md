---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "Specifying Access Control Policies for XML Documents with XPath ｜ 使用XPath 为 XML 文档指定访问控制策略"
authors: ["Irini Fundulaki","Maarten Marx"]
year: 2004
venue: "Proceedings of the 9th ACM Symposium on Access Control Models and Technologies (SACMAT 2004)"
arxiv: ""
doi: "10.1145/990036.990046"
url: "https://doi.org/10.1145/990036.990046"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/access-control/fundulaki-2004-xpath-access-control.pdf"
code: ""
rating: 5
key_claim: "用 XPath 明确表述 XML 访问控制策略语义，使不同策略及实现可以比较。"
project: rbac-vector-search
tags: ["paper","ann/access-control","ann/filtered"]
---

# Specifying Access Control Policies for XML Documents with XPath

**阅读范围：** 作者 PDF 局部阅读：Abstract、§1、§2.1–2.2.3；未读全部 §3 对照。

## claim

> This paper shows how XPath can be used to specify the semantics of an access control policy

引文出处：[原文入口](https://users.ics.forth.gr/~fundul/papers/FM-SACMAT04.pdf)；作者 PDF 局部阅读：Abstract、§1、§2.1–2.2.3；未读全部 §3 对照。

用 XPath 明确表述 XML 访问控制策略语义，使不同策略及实现可以比较。

出处：[原文入口](https://users.ics.forth.gr/~fundul/papers/FM-SACMAT04.pdf)；作者 PDF 局部阅读：Abstract、§1、§2.1–2.2.3；未读全部 §3 对照。

## method

§2 将授权视为对查询答案的 XPath 过滤；区分 positive/negative 与 local/recursive 规则。§2.2 选择 default deny 和 deny-overwrites，递归规则通过 ancestor-or-self 判断是否有允许来源或拒绝来源；同时说明优先级、deny-overwrites、grant-overwrites 是不同冲突策略。

出处：[原文入口](https://users.ics.forth.gr/~fundul/papers/FM-SACMAT04.pdf)；作者 PDF 局部阅读：Abstract、§1、§2.1–2.2.3；未读全部 §3 对照。

## evidence

作者 PDF pp.3–4，§2.2、§2.2.1–2.2.3，给出规则作用域、冲突解析与组合后的可访问条件。本条没有转录抽取残损的数学公式或历史性能数字。

出处：[原文入口](https://users.ics.forth.gr/~fundul/papers/FM-SACMAT04.pdf)；作者 PDF 局部阅读：Abstract、§1、§2.1–2.2.3；未读全部 §3 对照。

## limits

**我的判断：** 这些正文定义针对 XML 树及其所选策略；不自动覆盖任意多父 DAG 的合并规则。它形式化已有方案，不应被写成新的 ANN 索引。DOI、作者、会议和年份由 Crossref 完整题名查询核对；正式页码为 61–69，本文引用的 pp.3–4 是作者 PDF 内部页序。

**我的判断：** 可直接用来规定继承过滤实验的语义基准：本地允许/拒绝、祖先允许/拒绝、空策略与冲突各自单列；先验证允许集合再接 top-k。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]、[[rbac-vector-search]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/990036.990046)；[来源 2](https://users.ics.forth.gr/~fundul/papers/FM-SACMAT04.pdf)。
