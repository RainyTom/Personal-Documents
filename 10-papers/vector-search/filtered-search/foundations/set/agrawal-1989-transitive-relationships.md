---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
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

## 论文定位

- **一句话：** 为图选一棵树覆盖，让连续编号的树内后继可用区间存储，再用额外区间表示非树边带来的可达性。
- **学术价值：** 显式物化传递闭包，却不必逐条保存后继；将区间总数作为可分析的压缩目标（§3）。
- **工业价值：** 为需要反复查祖先或后继的知识库提供一种可测的时空取舍，不等于现有系统已经采用该方案。
- **直觉类比：** 用连续页码描述一章的内容，跨章引用另加区间；若新引用完全被现有区间覆盖，就不用再记一份。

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

## 术语词典

| 术语 | 本文含义 |
|---|---|
| Transitive closure | 由基础关系的多步路径推得的可达关系 |
| Tree cover | 从图中选取用于赋号与区间压缩的树结构 |
| Postorder numbering | 遍历完后代再为节点赋序号 |

## 批判性评估

**我的判断：** 压缩收益取决于树覆盖能否解释多数可达后继。原文讨论增删，但删除树弧可能涉及重标；不应与 append-only 下旧索引不可变的保证混同。后续应用应单列桥接边删除和替代路径丰富的负载，检验区间压缩是否抵消写放大。

## 参考资料

- [本地原文 PDF](../../11-papers-pdf/vector-search/filtered-search/foundations/set/agrawal-1989-transitive-relationships.pdf) · [公开原文](https://sigmodrecord.org/?smd_process_download=1&download_id=10714)
- [正式出版入口](https://doi.org/10.1145/66926.66950)
