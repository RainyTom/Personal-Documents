---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
title: "Attribute Filtering in Approximate Nearest Neighbor Search: An In-depth Experimental Study ｜ 近似最近邻搜索中的属性筛选：深入实验研究"
authors: ["Mocheng Li","Xiao Yan","Baotong Lu","Yue Zhang","James Cheng","Chenhao Ma"]
year: 2025
venue: "Proceedings of the ACM on Management of Data 3(6), Article 298"
arxiv: "2508.16263"
doi: "10.1145/3769763"
url: "https://doi.org/10.1145/3769763"
pdf: "11-papers-pdf/vector-search/filtered-search/attribute/li-2025-attribute-filtering-study.pdf"
code: "https://github.com/lmccccc/FANNBench"
rating: 3
key_claim: "以统一接口和分类框架研究 Filtering ANN 的索引、剪枝、入口点和边过滤代价。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","venue/sigmod"]
---

# Attribute Filtering in Approximate Nearest Neighbor Search: An In-depth Experimental Study

**阅读范围：** 正式论文封面/摘要与作者机构元数据；未精读实验表。

## 论文定位

- **一句话：** 这是一项对照实验，不是一个新索引；它解释属性类型、选择率和图操作成本如何改变算法排序。
- **学术价值：** 用属性类型和执行策略对齐方法，再用查询难度、入口和剪枝行为解释结果。
- **工业价值：** 上线选型应在实际工作负载上分别测吞吐、建索和内存，不应只跑无过滤 ANN。
- **直觉类比：** 找附近且营业的店，可以先拿营业名单再算距离，也可以一路找最近门店再问是否营业；名单大小与其在地图上的分布会改变最短办法。

## claim

> index structures, pruning strategies, and entry point selection

引文出处：[原文入口](https://chenhao-ma.github.io/papers/SIGMOD26filterANNbench.pdf)；正式论文封面/摘要与作者机构元数据；未精读实验表。

以统一接口和分类框架研究 Filtering ANN 的索引、剪枝、入口点和边过滤代价。

出处：[原文入口](https://chenhao-ma.github.io/papers/SIGMOD26filterANNbench.pdf)；正式论文封面/摘要与作者机构元数据；未精读实验表。

## method

按属性类型与过滤策略组织方法，分别考察 index structures、pruning、entry point selection；具体实验配置需要精读后再用于对齐。

出处：[原文入口](https://chenhao-ma.github.io/papers/SIGMOD26filterANNbench.pdf)；正式论文封面/摘要与作者机构元数据；未精读实验表。

## evidence

正式论文 ACM Reference Format 给出 2025/Vol.3/No.6/Article298；机构页 Publication status 为 Dec 2025。SIGMOD2026 是会议口径，不把它替换为期刊出版年。

出处：[原文入口](https://chenhao-ma.github.io/papers/SIGMOD26filterANNbench.pdf)；正式论文封面/摘要与作者机构元数据；未精读实验表。

## limits

**我的判断：** 本文比较的是 Filtering ANN，不能把其算法排名迁移到 XML、RBAC 判定或 exact range reporting；本轮尚未核验各图表设置。

**我的判断：** 用于拆开当前实验里的谓词解析、过滤、入口点和近邻搜索，不直接照搬论文数字。



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://doi.org/10.1145/3769763)；[来源 2](https://chenhao-ma.github.io/papers/SIGMOD26filterANNbench.pdf)；[来源 3](https://research.cuhk.edu.hk/en/publications/attribute-filtering-in-approximate-nearest-neighbor-search-an-in-/)。

## 术语词典

|术语|本文用途|
|---|---|
|选择率|通过谓词的对象占比|
|Dis_Ratio|图 8 使用的距离比率，用来刻画过滤造成的查询难度|
|分段边|边附带可用的过滤范围，查询按范围判断是否使用|

## 批判性评估

**假设：** 由给定元数据和谓词生成查询。**实验：** 固定 recall 便于对照吞吐，但需与不可达的配置及表 5 联读。**边界：** 排名反映论文实现与 workload，不能直接概括在线混合更新或任意企业数据。**后续工作：** 单独改变谓词判断成本和向量近邻中的合格分布，观察执行计划切换点。

## 参考资料

- [本地原文](../../11-papers-pdf/vector-search/filtered-search/attribute/li-2025-attribute-filtering-study.pdf)：表 3–5、图 8–11、§5.2、§5.4、§5.8。
- [FANNBench](https://github.com/lmccccc/FANNBench)
