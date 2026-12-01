---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "A fine-grained access control system for XML documents ｜ XML文档细粒度访问控制系统"
authors: ["Ernesto Damiani","Sabrina De Capitani di Vimercati","Stefano Paraboschi","Pierangela Samarati"]
year: 2002
venue: "ACM Transactions on Information and System Security 5(2)"
arxiv: ""
doi: "10.1145/505586.505590"
url: "https://doi.org/10.1145/505586.505590"
pdf: ""
code: ""
rating: 3
key_claim: "利用 XML 文档的结构与内容定义和执行细粒度访问限制，而非只在文件系统粒度控制访问。"
project: rbac-vector-search
tags: ["paper","ann/access-control","ann/filtered"]
---

# A fine-grained access control system for XML documents

**阅读范围：** 仅看出版社摘要；官方 PDF 下载返回 HTTP 403。

## claim

> allows the definition and enforcement of access restrictions directly on the structure and content of the documents

引文出处：[原文入口](https://dl.acm.org/doi/pdf/10.1145/505586.505590)；仅看出版社摘要；官方 PDF 下载返回 HTTP 403。

利用 XML 文档的结构与内容定义和执行细粒度访问限制，而非只在文件系统粒度控制访问。

出处：[原文入口](https://dl.acm.org/doi/pdf/10.1145/505586.505590)；仅看出版社摘要；官方 PDF 下载返回 HTTP 403。

## method

摘要明确提出访问限制语言与基于已有技术的执行架构；本轮没有读到传播、局部覆盖或冲突解析算法，不从检索片段补写。

出处：[原文入口](https://dl.acm.org/doi/pdf/10.1145/505586.505590)；仅看出版社摘要；官方 PDF 下载返回 HTTP 403。

## evidence

ACM 正式页面 Abstract、作者列表、2002 年、TISSEC 5(2)、DOI 与页码；全文入口仍只返回摘要，下载 PDF 返回 403。

出处：[原文入口](https://dl.acm.org/doi/pdf/10.1145/505586.505590)；仅看出版社摘要；官方 PDF 下载返回 HTTP 403。

## limits

**我的判断：** 本条用于定位后续精读原件。摘要足以支持结构/内容粒度的访问控制主张，不足以核验 most-specific、deny 或 inheritance 的具体语义。

**我的判断：** 与 Fundulaki–Marx 的形式语义对照，确认实验里的继承、覆盖和拒绝规则到底选了哪一种。不得把本条摘要当作已读算法。


**获取状态：** 论文正式页面可读，官方 PDF 返回 HTTP 403；本地 `pdf` 字段留空，未以其他论文代替。

关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]、[[rbac-vector-search]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/505586.505590)；[来源 2](https://dl.acm.org/doi/10.1145/505586.505590)。
