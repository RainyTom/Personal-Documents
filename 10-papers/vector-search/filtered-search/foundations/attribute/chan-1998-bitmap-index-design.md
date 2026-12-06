---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
title: "Bitmap Index Design and Evaluation ｜ 位图索引设计与评估"
authors: ["Chee-Yong Chan","Yannis E. Ioannidis"]
year: 1998
venue: "Proceedings of the 1998 ACM SIGMOD International Conference on Management of Data"
arxiv: ""
doi: "10.1145/276304.276336"
url: "https://doi.org/10.1145/276304.276336"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/attribute/chan-1998-bitmap-index-design.pdf"
code: ""
rating: 4
key_claim: "提出研究 selection-query bitmap 索引设计空间的统一框架，考察不同选择的磁盘空间与时间特征；摘要将设计空间描述为两个正交维度。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","venue/sigmod"]
---

# Bitmap Index Design and Evaluation

**阅读范围：** 已读公开全文中的 PDF pp.1–4：Abstract、§1、§2、§3；未核对后续实验表格。。

## 论文定位

- **一句话：** 作者把 Bitmap 索引的设计拆成属性值分解与分量编码，研究不同组合的时间—空间取舍（摘要、§2）。
- **学术价值：** 给高基数属性的 Bitmap 索引提供可比较的设计空间，而非只比较有无位图。
- **工业价值：** [推断] 可按数据分布与谓词组合选择精确候选基线，不为罕见查询类型盲目增加常驻位图。
- **直觉类比：** 将编号拆成几个数位；每一位可以按“恰好等于”建名单，也可以按“不超过阈值”建名单。

## claim

> we present a general framework to study the design space of bitmap indexes for selection queries

引文出处：[原文](https://vldb.org/dblp/db/conf/sigmod/ChanI98.html)，Abstract，第3句（摘取子句）。

提出研究 selection-query bitmap 索引设计空间的统一框架，考察不同选择的磁盘空间与时间特征；摘要将设计空间描述为两个正交维度。

出处：[原文](https://cs.brown.edu/courses/csci2270/archives/2008/Papers/Indexing/ioannidis98.pdf)，PDF p.1, Abstract。

## method

§2 的两轴是 attribute value decomposition（按不同进制拆成多个分量）和 bitmap encoding scheme（equality / range）。Range encoding 的位向量标识分量值不超过阈值的记录。§3 的 RangeEval-Opt 避免先单独构造 equality 中间结果，只构造所需结果位图。

出处：[原文](https://cs.brown.edu/courses/csci2270/archives/2008/Papers/Indexing/ioannidis98.pdf)，PDF pp.2–4, §2 Design Space of Bitmap Indexes for Selection Queries；§3 An Improved Evaluation Algorithm for Range-Encoded Bitmap Indexes；Figs.5–7。

## evidence

摘要列出以分析或实验识别 space-optimal、time-optimal、space-time knee 及给定空间约束下 time-optimal 的索引；§1 明确说明 selection-query 范围，并列出压缩和 buffering 的研究。未摘录任何性能数值；没有重新运行实验。

出处：[原文](https://cs.brown.edu/courses/csci2270/archives/2008/Papers/Indexing/ioannidis98.pdf)，PDF pp.1–2, Abstract、§1、Fig.2。

## limits

**我的判断：** 原文针对 read-mostly DSS 与 selection predicates，不研究向量距离或 ANN。§1 说明完整推导和正确性证明因篇幅限制另见技术报告。此处 PDF 数学符号抽取有丢失，因此不凭抽取文本重建公式或操作次数。（依据：[原文](https://cs.brown.edu/courses/csci2270/archives/2008/Papers/Indexing/ioannidis98.pdf)，PDF pp.1–2, §1 研究范围及结尾；pp.3–4 公式抽取）

**我的判断：** 把目录/属性筛选统一为稳定 row-ID 空间上的结果 bitmap；区分等值、单阈值、闭区间与多属性 AND/OR，比较 range-encoded 与 equality-encoded 候选集合表示，而不是只比较最终 ANN。 动态插删、并发快照和 ANN 图上的连通性不能由本篇解决；复杂目录谓词若不能编码成相同 row-ID 空间的集合，需要额外映射。本文分析代价不是向量检索 accuracy/QPS。

迁移依据：[原文](https://cs.brown.edu/courses/csci2270/archives/2008/Papers/Indexing/ioannidis98.pdf)，PDF pp.1–4, §1–§3。


关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/276304.276336)。

## 术语词典

| 术语 | 含义 |
|---|---|
| Bitmap | 行位置到匹配状态的位向量 |
| Value decomposition | 把高基数值拆成混合基数分量 |
| Equality encoding | 位图表示分量等于指定值 |
| Range encoding | 位图表示分量不超过指定阈值 |

## 批判性评估

**我的判断：** 论文以读为主的决策支持负载为背景，索引成本和硬件条件不能直接迁移到现代 ANN；均匀负载也不能代表长尾属性。后续应测实际属性相关性、压缩、脏行写入与快照维护，并对比直接枚举小候选集合。

## 参考资料

- [会议论文 PDF](https://cs.brown.edu/courses/csci2270/archives/2008/Papers/Indexing/ioannidis98.pdf)：§1–3、图 8–9。
