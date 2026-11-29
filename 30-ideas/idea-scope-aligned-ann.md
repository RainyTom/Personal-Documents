---
type: idea
status: raw
created: 2026-11-23
updated: 2026-11-29
hypothesis: "在 SIFT1M（N=1M，128-d）上，部门规模 |S|=1 万（1%）时，按 DFS 区间做 PQ 码局部扫描，在 recall@10 ≥ 0.95 的前提下 P99 比全局 HNSW + 位图低 ≥2×；|S|=10 万（10%）时优势 <1.2×"
next_action: "只实现两个基线：全局 HNSW + 位图（ACORN 式 in-search 过滤）与区间内 PQ 码 SIMD 扫描；部门分配用 Zipf 合成（10^3 部门），|S| ∈ {10^3, 10^4, 10^5}，3 个种子。不建新索引。"
evidence: ["[[exp-20261128-dsq-triehi]]"]
project: vector-index-frontier
tags: [idea, ann/filtered, vector-db]
---

# idea-scope-aligned-ann

一句话：静态层级检索不该在全局图上加过滤器；应该让索引的分区等于 scope 的分区，查询直接进子树。

## 变量换掉：不是选择率，是 |S| 与内聚度

全局图 + 位图的成本随 |S|/N 下降而恶化（合法邻居稀疏、桥接补丁、P99 尾部）；scope 局部搜索的成本只看 |S|，与 N 无关。公司从 10^6 涨到 10^9，部门仍是 10^4 条：局部扫描不变，全局图越来越差。

## 三级执行器

| 级别 | 条件 | 机制 | 查询成本 | 失效 |
|---|---|---|---|---|
| 0 | \|S\| ≤ 10^4–10^5 | 区间内 PQ/RaBitQ 码 SIMD 扫描 | O(\|S\|·d_code) | \|S\| 大 |
| 1 | 10^5 < \|S\| ≤ 10^7 | 组织层级 = 索引层级；只下钻 [l,r] | O(log\|S\| + probes) | 部门内不内聚 |
| 2 | 热点 / 极大 | 阈值以上节点物化局部索引 | 1 次索引查询 | 存储 ×锚点祖先 |

DAG：scope = m 段（m 个不交区间）→ m 个子树查询后合并，无需去重。

## 与 ACORN 的差别

ACORN/RACORN 在全局图上找「少数合法邻居」，桥与 γ 扩张是补丁；对齐后子树内所有邻居都合法，过滤问题从定义上消失。这不是把 filter 做得更好，是不需要 filter。

## 研究空间

1. 组织树当路由树：节点质心/多质心、节点内学习分区（k-means/IVF）修正语义漂移。
2. scope 内聚度指标（within-scope kNN 距离 / 全局），用来预测剪枝收益；选择率单独不够。
3. 计划器：|S| + 内聚度 + 深度 + 热度 → 级别 0/1/2 的代价模型（静态离线标定）。
4. m 段合并的阈值：m 大到多少退化成位图。
5. 与 L0/L1/L2 分层条目同构：先搜摘要层再下钻。

## 风险

- 最大反对意见「部门不是向量簇」：若内聚度低，级别 1 的剪枝失效；节点内学习分区只能救一半（顶层被组织树固定）。
- 级别 2 的存储是 ×锚点祖先数；静态可接受，但不能声称省空间。
- 数据集已可用于实验，见 [[exp-20261128-dsq-triehi]] 的 exp2 节；该次为 WIKI-Dir 单归属 range graph 对比，递归 scope 中位数为全库，未测本假设的小 scope PQ 扫描，状态仍为 raw。

## 关联

- 概念：[[filtered-vector-search]]、[[directory-scope-filtering]]
- 想法：[[idea-dag-scope-contiguity]]
- 项目：[[vector-index-frontier]]、[[rbac-vector-search]]
