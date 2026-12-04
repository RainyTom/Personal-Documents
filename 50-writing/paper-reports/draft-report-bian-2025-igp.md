---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: vector-index-frontier
---

# 多向量检索论文精读 | IGP：按需推进质心图，压缩重排候选

**原题：** IGP: Efficient Multi-Vector Retrieval via Proximity Graph Index  
**作者：** Zheng Bian、Man Lung Yiu、Bo Tang  
**发表：** ACM SIGIR 2025  
**来源：** [ACM DOI](https://doi.org/10.1145/3726302.3730004)  
笔记：[[bian-2025-igp]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

**一句话：** IGP 给每个查询 token 一个可继续请求下一近邻的游标，在质心近邻图上按需扩张，并按命中结果组织文档候选。**学术价值：** 将逐 token 检索建模为可暂停、可重用状态的增量原语。**工业价值：** 优先优化昂贵的候选生成和重排，而不必替换现有文档表示。**直觉类比：** 每个关键词有一叠按相似度排列的索引卡，轮流翻卡，不先把所有卡摊开。

## 知识地图

ColBERTv2 多向量 → constituent vector 量化与倒排 → 质心 proximity graph → 每个查询 token 增量取近邻 → 文档累积粗分 → refine → top-k。

## 论文精读

### Why — 研究动机

PLAID 的 profiling 表明粗筛和 refinement 均消耗显著（Fig. 2），而扩大候选池到高召回并不免费（Fig. 4）。作者观察到高相关文档往往可从至少一部分查询向量的高分质心中找到，因而优先追踪这些候选。

### What — 核心方法

Definition 3 从一组文档多向量中找 MaxSim 得分最高的 $k$ 个：每个查询向量独立挑文档中内积最大的向量，再求和。Theorem 1 说明，若按**真实全局内积顺序**取向量，某文档首次出现即可得到该查询向量对它的最大贡献；它不是对近似图遍历结果的保证。

### How — 实现机制

Alg. 1 交替推进各查询 token 的 next-similar fetch，并以文档 ID 去重汇总候选。§4.2–4.3 用量化质心替代完整向量，借助倒排找到成员，并在多轮图遍历之间保留访问状态；分开调节探测深度和 refinement 候选上限。候选不足时加大 refinement 上限不能找回没有被生成的文档。

### So What — 实验与证据

Table 3 使用 Quora、LoTTE pooled、HotpotQA、MS MARCO，最后一个有 8.8M 文档和 596M constituent vectors。Fig. 7–8 分别展示 QPS–MRR 和 QPS–Recall，属于基准相关性评测。Table 5(a) 在 LoTTE pooled 的 $k=10$ 报告 IGP（探测 8、重排 400）为 31.9 ms、MRR@10 53.8、NDCG@10 45.1，PLAID 为 64.4 ms、54.0、45.1：NDCG 相同，MRR 略低，不把二者说成严格同质量。另有 DESSERT、EMVB、MUVERA 和 BM25 对照。

### Now What — 对项目的启发

**我的判断：** [推断] 在同一质心索引上对比独立反复搜索和保留状态的增量搜索；单独记录重复访问次数、文档候选覆盖和重排成本，判断收益是否来自真正少做了工作。

## 术语词典

- **Next-similar fetch：** 对固定查询向量连续获取更靠后的近邻的状态化原语。
- **倒排表：** 质心到量化成员及其所属文档的映射。
- **Refinement：** 对已经入池的文档用更高保真的分数排序。

## 批判性评估

- **假设：** 查询与文档可在同一向量空间做内积，最终按 MaxSim 排序，不适用于动态多字段加权或硬过滤语义。
- **实验：** 单点 MRR/NDCG 的接近不等于精确 MaxSim top-k 重合；复验应并列报告两类真值。
- **边界：** 共享质心可能让一次 probe 展开大量文档；图遍历与量化可能改变首次命中顺序。索引不是加密层。
- **后续工作：** 对长查询、罕见 token 与 posting list 偏斜分桶，报告每轮新候选及尾延迟。

## 参考资料

- [归档 PDF](../../11-papers-pdf/multivector/bian-2025-igp.pdf)，§4–5；[作者实现](https://github.com/DBGroup-SUSTech/multi-vector-retrieval)。
