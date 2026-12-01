---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-01
title: "Efficient Management of Transitive Relationships in Large Data and Knowledge Bases ｜ 大规模数据和知识库中传递关系的高效管理"
authors: ["Rakesh Agrawal","Alexander Borgida","H. V. Jagadish"]
year: 1989
venue: "ACM SIGMOD Record 18(2), SIGMOD 1989 proceedings"
arxiv: ""
doi: "10.1145/66926.66950"
url: "https://sigmodrecord.org/1989/06/15/efficient-management-of-transitive-relationships-in-large-data-and-knowledge-bases/"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/agrawal-1989-transitive-relationships.pdf"
code: ""
rating: 3
key_claim: "摘要主张将传递闭包以压缩且局部的方式显式存储，并使base relation更新能够增量传播。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","venue/sigmod"]
---

# Efficient Management of Transitive Relationships in Large Data and Knowledge Bases

**阅读范围：** 仅看摘要；作者机构公开摘要与原刊元数据；扫描PDF正文未读取成功。。

## claim

> We present a transitive closure compression technique, based on labeling spanning trees with numeric intervals

引文出处：[原文入口](https://sigmodrecord.org/?smd_process_download=1&download_id=10714)；仅看摘要；作者机构公开摘要与原刊元数据；扫描PDF正文未读取成功。。

摘要主张将传递闭包以压缩且局部的方式显式存储，并使base relation更新能够增量传播。

出处：[原文入口](https://sigmodrecord.org/?smd_process_download=1&download_id=10714)；仅看摘要；作者机构公开摘要与原刊元数据；扫描PDF正文未读取成功。。

## method

摘要仅说明以数值区间标记spanning trees来压缩transitive closure。tree cover具体构造、非树边处理、更新算法与空间界均未从正文核对，不补写。

出处：[原文入口](https://sigmodrecord.org/?smd_process_download=1&download_id=10714)；仅看摘要；作者机构公开摘要与原刊元数据；扫描PDF正文未读取成功。。

## evidence

摘要声称提供analytical and empirical evidence及a proof of optimality；本次没有读到证明适用对象、定理或实验表，因此不把optimality扩展为任意图、任意更新或所有代价指标上的全局最优。

出处：[原文入口](https://sigmodrecord.org/?smd_process_download=1&download_id=10714)；仅看摘要；作者机构公开摘要与原刊元数据；扫描PDF正文未读取成功。。

## limits

**我的判断：** 证据为摘要级。原刊扫描PDF正文不可提取，未核验更新限制、循环处理、多父处理细节、属性传播或覆盖语义；未知项不是论文不支持的断言。

**我的判断：** 



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://sigmodrecord.org/1989/06/15/efficient-management-of-transitive-relationships-in-large-data-and-knowledge-bases/)。
