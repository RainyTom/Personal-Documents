---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
title: "Better bitmap performance with Roaring bitmaps ｜ 使用Roaring位图提升位图性能"
authors: ["Samy Chambi","Daniel Lemire","Owen Kaser","Robert Godin"]
year: 2016
venue: "Software: Practice and Experience 46(5)"
arxiv: "1402.6407"
doi: "10.1002/spe.2325"
url: "https://doi.org/10.1002/spe.2325"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/chambi-2016-roaring.pdf"
code: ""
rating: 4
key_claim: "用两级分块和稀疏/稠密容器表示整数集合，支持压缩集合的成员访问与逻辑运算。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered"]
---

# Better bitmap performance with Roaring bitmaps

**阅读范围：** arXiv v10 局部阅读（§1–4）；作者页与正式期刊信息已核对。

## 论文定位

- **一句话：** Roaring 把整数 ID 按高位分块，每个块根据局部基数用排序数组或稠密位图表示。
- **学术价值：** 不依赖全局游程，把压缩表示、成员访问和集合操作纳入同一设计（§2–4）。
- **工业价值：** 同一个元数据索引可容纳稀疏和密集 ID 区域，而无需全局选一种编码。
- **直觉类比：** 按邮区建名册：住户少的邮区记门牌清单，住户密集的邮区用打勾表。

## claim

> Dense chunks are stored using bitmaps; sparse chunks use packed arrays

引文出处：[原文入口](https://arxiv.org/pdf/1402.6407v10)；arXiv v10 局部阅读（§1–4）；作者页与正式期刊信息已核对。

用两级分块和稀疏/稠密容器表示整数集合，支持压缩集合的成员访问与逻辑运算。

出处：[原文入口](https://arxiv.org/pdf/1402.6407v10)；arXiv v10 局部阅读（§1–4）；作者页与正式期刊信息已核对。

## method

先按高位定位容器；稀疏块采用有序数组，稠密块采用 bitmap。交并先匹配顶层键，再按容器类型选择运算。

出处：[原文入口](https://arxiv.org/pdf/1402.6407v10)；arXiv v10 局部阅读（§1–4）；作者页与正式期刊信息已核对。

## evidence

arXiv v10 §2–4 直接说明容器组织、成员访问和集合运算；正式出版年份来自作者页与 journal reference。没有迁移其论文倍数到当前 C++ 实现。

出处：[原文入口](https://arxiv.org/pdf/1402.6407v10)；arXiv v10 局部阅读（§1–4）；作者页与正式期刊信息已核对。

## limits

**我的判断：** 早期论文描述的容器集合与现代 CRoaring 实现不可直接画等号；容器类型、局部密度和实现版本都会改变代价。本文不研究权限语义或撤销一致性。

**我的判断：** 当前实验使用 Roaring 时应记录容器/压缩结构，避免把每次 OR 一概视为全库稠密 bitmap 扫描；精确代价仍需在当前版本测量。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1002/spe.2325)；[来源 2](https://arxiv.org/html/1402.6407v10)；[来源 3](https://lemire.me/en/publication/arxiv14026407/)。

## 术语词典

| 术语 | 本文含义 |
|---|---|
| Array container | 按序保存块内置位位置 |
| Bitmap container | 用块内索引直接定位 bit |
| Cardinality | 集合或容器中置位元素数 |

## 批判性评估

**我的判断：** 论文测的是特定 Java 实现和内存数据，不能代表现代 CRoaring 的容器类型、SIMD 路径或分配行为。原文的精确容器运算也不规定跨结构可见性。后续对照应固定库版本、ID 顺序、输出模式，同时报告逻辑载荷和实占内存。

## 参考资料

- [本地原文 PDF](../../11-papers-pdf/vector-search/filtered-search/foundations/set/chambi-2016-roaring.pdf) · [公开原文](https://arxiv.org/html/1402.6407v10)
- [正式出版入口](https://doi.org/10.1002/spe.2325)
