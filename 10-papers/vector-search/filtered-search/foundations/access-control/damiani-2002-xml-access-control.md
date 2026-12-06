---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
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

## 论文定位

- **一句话：** Damiani 等用 XML 结构和内容表达文档内授权，按请求者生成只含可见信息的文档视图（摘要、§1）。
- **学术价值：** 将 DTD 级规则与实例级例外、局部规则与递归传播放入同一个授权模型。
- **工业价值：** [推断] 组织可保留统一文档结构，再按读者裁剪共享内容，不必为每类读者复制一套原始文件。
- **直觉类比：** 总部规定一类表格哪些栏位可共享，某份表格还有局部例外；交付的是裁剪后的表格，而不是整份原件。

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

## 术语词典

| 术语 | 含义 |
|---|---|
| DTD | 定义一类 XML 文档结构的文档类型定义 |
| Instance authorization | 绑定某一具体文档的授权 |
| Authorization sheet | 表示一组授权的 XML 文档 |
| Document view | 对请求者实际可交付的文档表示 |

## 批判性评估

**我的判断：** 证据建立在 XML 树、受控请求者身份及服务端视图处理之上；医院例子用于阐述，不代表生产数据。裁剪语义不能直接外推为多父关系、ANN 召回或索引隐私。后续应对文本视图与衍生向量分别建立 oracle，并显式规定输出的结构约束。

## 参考资料

- [作者团队托管的原文 PDF](https://spdp.di.unimi.it/papers/xml-tissec.pdf)；[可读的同刊正文](https://www.academia.edu/2983173/A_fine_grained_access_control_system_for_XML_documents)：§1–5；期刊 pp. 169–202。
