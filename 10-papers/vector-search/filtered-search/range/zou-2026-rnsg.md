---
type: paper
status: read
created: 2026-11-28
updated: 2026-12-05
title: "RNSG: A Range-Aware Graph Index for Efficient Range-Filtered Approximate Nearest Neighbor Search ｜ RNSG：一种用于高效范围过滤近似最近邻搜索的范围感知图索引"
authors: [Zou, Yin, Li, Qin, Dai, Wang]
year: 2026
venue: PVLDB 2026
arxiv: "2603.12913"
doi: "10.14778/3828612.3828636"
url: https://arxiv.org/abs/2603.12913
pdf: 11-papers-pdf/vector-search/filtered-search/range/zou-2026-rnsg.pdf
code: https://github.com/fallleaves01/R-NSG
rating: 4
key_claim: "RRNG 单图同时满足单调可搜索性与结构遗传性——任意范围诱导子图仍是合法 RRNG，可直接在 scope 子图上束搜索；SIFT1M 0.95 recall 5645 QPS，存储比 iRangeGraph/UNIFY 少 3.9–23.4×"
project: vector-index-frontier
tags: [paper, ann/filtered]
---

# zou-2026-rnsg

## 论文定位

- **一句话：** 把属性的区间顺序写入图剪枝规则，使范围过滤无需依赖多张专图。
- **学术价值：** RRNG 的结构遗传性解释为什么理想图可由全局图直接诱导，而不是把实验现象误当成保证。
- **工业价值：** 为单数值轴的高频范围检索提供节省图存储、简化查询路径的选项。
- **直觉类比：** 只有当一条绕路的中转站本来就在两端所在的区段之间，才能放心撤掉直达线。

## claim（作者主张）

> 现有 RFANN 方法要么为每个可能范围建专用图（O(n²)，成本极高），要么段树分层（空间大）。RRNG 把剪枝见证条件改成"向量空间与属性序同时邻近"，单图即可：范围诱导子图仍是合法 RRNG，无需重建。

拆成三条：RRNG 理论（单调可搜索性 + 结构遗传性；与 MRNG 相比搜索/空间仅对数级开销）；RNSG 实用算法（范围感知裁剪，构建 O(|C|·M_rnsg)，|C| 为小常数）；实验（查询显著优于 iRangeGraph/UNIFY，索引更紧凑，构建更快）。

## method

- RRNG：`rlune(x,y) = {z | δ(x,z)<δ(x,y), δ(y,z)<δ(x,y) 且 z.a 在 x.a 与 y.a 的属性序上}`；递归剪枝同 MRNG。见证必须**同时**在向量与属性上夹住 x、y → 范围诱导子图里见证仍在 → 子图仍是 RRNG（结构遗传）。
- RNSG 构建：先取候选邻居，再按属性间隙有序扫描应用 rrune 剪枝；超参 m 限出度。
- 查询：给定范围，直接在图上束搜索；出边按属性间隙排序可快速跳过范围外邻居（节点生成技术）。
- 静态；单属性全序假设（论文未给多属性）。

## evidence（出处：中文译本 `11-papers-pdf/vector-search/filtered-search/range/zou-2026-rnsg-cn.md`）

- SIFT1M 0.95 recall：**5645 QPS**，vs iRangeGraph 2805（2×）、UNIFY 1401（4×）。
- 索引大小（WIT）：**0.38GB** vs iRangeGraph 1.5GB、UNIFY 8.9GB（3.9–23.4× 更省）。
- 索引构建时间也更快（摘要）。

## limits（我看到的）

- RRNG 定义要求**每条目一个属性值**（全序）；多绑定条目（多 category/多路径）打破"见证按属性间隙排序"的结构——论文未处理，这是把我们场景映射过去时必须解决的理论缺口。
- 静态：无增量更新；MOVE/relabel 未处理。
- 与 iRangeGraph 一样，属性轴在我们场景里是**派生的**（DFS 序），不是应用自带的。

## 我的判断

RNSG 是 range-filtered ANN 里"单图 + 结构遗传"的当前最强代表，**结构遗传性正是我们场景想要的性质**（scope 过滤后的子图仍可导航，不需要重建）；但 RRNG 的单属性全序假设与多归属直接冲突。若把"条目 → Inc 集合语义"引入 RRNG（多绑定条目的属性轴是一个集合而非单点），即可得到多归属版 range-aware graph——这是一个可写的理论 delta。详见实验仓库 `doc/range-search-analysis.md`。

## 关联

- 项目：[[vector-index-frontier]]
- 概念：[[filtered-vector-search]]、[[directory-scope-filtering]]
- 论文：[[xu-2024-irangegraph]]（段树分层替代方案）、[[wang-2026-directory-aware]]（被复现对象）

## 术语词典

|术语|本文用途|
|---|---|
|RRNG|带属性顺序约束的理论相对邻域图|
|范围诱导子图|只保留区间内节点及两端都在区间内的边|
|结构遗传性|理想图的范围诱导子图仍满足同种 RRNG 构造|

## 批判性评估

**假设：** 单属性全序，查询为连续区间。**实验：** 图 5 的选择率与图 6 的构建成本应联读；相同 recall 点是公平比较的必要条件。**边界：** 理论性质属于 RRNG，不自动转移到有限候选、限出度的 RNSG；任意集合不一定保留剪枝见证。**后续工作：** 直接测近似图的范围可达性与召回失败，并考察插入、删除是否能低成本维护见证。

## 参考资料

- [本地原文](../../11-papers-pdf/vector-search/filtered-search/range/zou-2026-rnsg.pdf)：引言、§3–5、图 5–8。
- [RNSG 实现](https://github.com/fallleaves01/R-NSG)
