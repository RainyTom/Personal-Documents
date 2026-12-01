---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "CUBIT: Concurrent Updatable Bitmap Indexing ｜ CUBIT：并发可更新位图索引"
authors: ["Junchang Wang","Manos Athanassoulis"]
year: 2024
venue: "Proceedings of the VLDB Endowment 18(2)"
arxiv: "2410.16929"
doi: "10.14778/3705829.3705854"
url: "https://doi.org/10.14778/3705829.3705854"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/wang-2024-cubit.pdf"
code: "https://github.com/junchangwang/CUBIT"
rating: 5
key_claim: "提出 Concurrent Updatable Bitmap indexing，以 horizontal bitwise updates、轻量快照与 latch-free consolidation 支持可并发的实时更新。摘要明确称查询有 wait-free progress guarantee。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","ann/dynamic","venue/vldb"]
---

# CUBIT: Concurrent Updatable Bitmap Indexing

**阅读范围：** PVLDB 原文 Abstract、§1–§5、§6 实验设计和 §6.1 开头；重点 §2 与 §4.1–§4.7。不逐项复核性能图。。

## claim

> we employ a horizontal bitwise representation of updated bits

引文出处：[原文](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)，p.399, Abstract。

提出 Concurrent Updatable Bitmap indexing，以 horizontal bitwise updates、轻量快照与 latch-free consolidation 支持可并发的实时更新。摘要明确称查询有 wait-free progress guarantee。

出处：[原文](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)，p.399, Abstract。

## method

§2 中基础 range query 对取值范围对应的 bitvectors 做 OR，多列过滤可组合 AND/OR。§4 用按 row 记录位翻转的 Horizontal Update Deltas、按提交时间排序的 Delta Log、多版本 value bitvectors、分段压缩和延迟 merge；§4.5–§4.6 按 start-ts 选版本并应用匹配 delta 得到快照。API 可返回 bitvector 或 row-ID list；§4.7 区分带 latch 的基础版本和带 helping 的 latch-free 版本。

出处：[原文](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)，pp.401–405, §2、§4 API、§4.1–§4.7。

## evidence

§6 将并行化的 In-place、UCB、UpBit 作为 bitmap 对照；实验使用合成整数数据、Berkeley Earth、TPC-H 与 CH-benCHmark，并说明在 DBx1000 与 DuckDB 的集成。此为作者报告的实验设置，不是本课题已复现的结果；不转录摘要中的倍率。

出处：[原文](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)，p.400 Contributions；p.405, §6 Experimental Evaluation，Methodology、Implementation、Workloads。

## limits

**我的判断：** 原文假定索引 fully in-memory（§6）。§2 基础范围谓词经 equality bitvectors 的 OR 得到，不是本篇设计了类似1998工作的所有 range-encoding 变体。§5 明确快照增加内存开销并需回收旧版本。索引原子快照与任意外部 ANN 图的跨结构原子一致性不是同一个保证。（依据：[原文](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)，p.401, §2；p.405, §5 Memory Reclamation 和 §6 Methodology）

**我的判断：** 可把 bitmap 候选表示、delta 维护与查询快照拆成独立于 ANN 图的过滤层；同时保留 bitvector / row-ID list 两种出口，研究选择率、候选物化及更新成本。 每属性 snapshot 不自动保证多属性、多索引及向量条目的同一可见性时刻；需要端到端版本契约。不能把关系 workload 的 throughput/latency 倍率迁移为 ANN QPS 提升，也不能据此声称 ANN recall 不变。

迁移依据：[原文](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)，pp.402–405, §4 API、§4.1–§4.7、§5。


关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.14778/3705829.3705854)；[来源 2](https://www.vldb.org/pvldb/vol18/p399-athanassoulis.pdf)。
