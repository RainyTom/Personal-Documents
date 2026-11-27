---
type: concept
status: solid
created: 2026-11-19
updated: 2026-11-27
aliases: [filtered ANN, filtered vector search, filtered HNSW, 谓词过滤向量检索]
sources: ["[[kim-2026-racorn]]"]
tags: [concept, filtered-ann, ann]
---

# filtered-vector-search

## 是什么

在向量近邻检索里附加元数据谓词 `F`：返回**满足 F 的向量中**距离最近的 k 个。选择性 `s` = 通过谓词的比例。真实负载里 s 常常很小：Big ANN filtered track 的 tag query 70% 选 <1% 的 YFCC 10M；LAION 里 Creative Commons 许可的图 <1%。

## 三条路线（按谓词何时生效）

| 路线 | 做法 | 成本 | 何时输 |
|---|---|---|---|
| post-filter | 先无过滤检索，再按 F 筛 | 检索宽度需 ~ef/s | s 小到结果集凑不满，或 ef 被放大到不可接受 |
| in-filter | 遍历中评估 F | HNSW：每访问节点都算距离，~ef/s 次展开；ACORN：只展开通过节点，候选队列会枯竭 | 见下 |
| pre-filter | 物化通过集合，在其中精确检索 | `O(Nsd)` + 取得集合的成本 | 集合要扫描（`O(N)`）或没有可用的属性索引时，退化为全扫 |

第二轴：**谓词是否进入索引结构**。
- *predicate-aware*（SeRF / iRangeGraph / DIGRA / Filtered-DiskANN / UNG / VecFlow）：把范围或标签烧进图/倒排。快，但只支持可排序/可枚举的属性，且元数据变了就要重建或删插。
- *predicate-agnostic*：一个不含元数据的图，查询时评估任意谓词。支持 allowlist、子串/正则、否定、运行时派生值，元数据变更零代价——代价是低选择性下的遍历成本。

### range-filtered ANN 的四条路线

| 路线 | 代表 | 谓词 | 关键代价 |
|---|---|---|---|
| 段分解 | SeRF / iRangeGraph / UNIFY / ESG / WoW / Dynamic Segment Graph | 单属性全序范围 | $O(\log n)$ 段/层复制；查询合并 |
| 单张 range-aware 图 | RNSG / DIGRA | 单属性范围 | 单图；构建/更新难 |
| 属性划分 + 局部图 | KHI / RaG-Tree / Grant | 多属性范围 | 划分树 + 每节点图；合取 |
| 图谓词 / 通用 | DLH / EMA / Filtered-DiskANN / ACORN | 图距离/混合/任意 | 低选择性尾部；更新模型不同 |

- 它们都建立在**属性全序**上；目录 scope 是偏序。DFS 线性化能套段图，但会把命名空间层级压成 $O(\log n)$ 段，付层复制成本（见 [[directory-scope-filtering]] 与仓库 doc §4.1）。
- 可迁移的是「任意 scope = 若干 canonical 节点的并」与「单图/子图」（SIG/HSIG、RRNG）；不可迁移的是全序假设与数值段树。
- 动态工作（DIGRA / Dynamic Segment Graph / WoW / EMA）更新的是向量/属性，不是别名边；relink 改的是整棵子树的 reachability，更新界不能直接搬。
- 最近的图谓词基线是 DLH（距离 ≤d），但目录 scope 是无界 reachability；标签要从距离感知改成区间/可达性。

详细矩阵与出处见仓库 `Agent-Vector-Database/doc/directory-scope-dag-ann.md` §8。

## 失效机制（可迁移的判据）

**in-filter 的两极失败**（[[kim-2026-racorn]] §III）：

- ACORN-1：只把通过节点放进候选队列 → expansion 产出 `|expand(u)|` 随 s 下降趋 0 → 队列枯竭、返回 <k 条。s=0.1% 时 100% 查询不足 k 条。
- HNSW：每个访问节点都算距离 → 队列永不枯竭，但要访问 ~`ef/s` 个节点才凑满 `ef` 个通过的。

**所以判据不是 recall，而是「候选供给」**：把 `|expand(u)|`（一次展开返回的通过候选数）当健康度指标，它能比 recall 曲线更早暴露崩溃，且与 ef 无关。

## 修复范式：桥（bridge）

让**不通过谓词**的节点以「只进候选队列 C、永不进结果集 W」的身份参与导航，并按每次展开的预算 `τ=⌊b·n⌋` 限流（n = 未访问一跳邻居数），用 stride sampling 从两跳失败池里均匀取样，避免朝单一方向推进。桥被弹出时正常展开 → 桥可以链式跨过整个失配区域。

代价结构：cycles ↓25–56×、距离计算 ↓20–97×、**谓词评估 ↑3–7×**。所以收益只在「一次谓词评估 ≪ 一次距离计算」时成立（实测阈值 0.86–1.57 次距离计算）；谓词昂贵（正则、子串、跨表字段、跨表 join）时结论可能反转。

## 评测口径（容易踩的坑）

- **等 ef 不等工作**：同样 ef 下 HNSW 的 recall 总是更高（它展开失败节点）。要么等 recall 比延迟，要么等 deadline 比 recall，二者不能混。
- **等 recall 比延迟时注意 baselines 的离散档位**：HNSW 的 ef 是整数档，低 recall 目标的加速比可能来自「对手没有更小档位」而不是真实优势。
- **deadline 的定义权**：用「某方法填满结果队列的时间」当 deadline，天然有利于填得快的那个方法；应给出多档 deadline sweep。
- **相关性**：谓词与查询的相关性（`c_r`：通过集合在查询距离排序中的平均秩统计，0 = 不相关，−1 = 全在最远处）比选择性更能决定 HNSW 的展开数（×1/(1−|c_r|)）。
- **尾部延迟**：in-filter 方法在低选择性下 cycles 放大几十倍，只报中位延迟会掩盖 p99 风险。

## 边界

- s > 3%：ACORN-1 就够，桥机制几乎不触发（5% 时只在 2–5% 的 cycle 上触发）。
- s < 0.1% 且通过集合可免费获得：pre-filter 直接赢（快 6–238×）。
- 谓词可 build-time 固化：predicate-aware 索引赢，不要用本路线。
- 无属性可索引（allowlist、访问控制、运行时派生条件）：只剩 predicate-agnostic 这一条路。

## 特例：allowlist / RBAC

RBAC 的谓词是 `doc ∈ ⋃_{r∈roles} A(r)`：并集语义、不可预先枚举、会随撤销变化。它把上面三条路线的代价同时推到极端：

- post-filter：选择性低 → 过采样，延迟随 `1/s` 涨；
- 专用索引：每角色一份 → 存储 7×（Honeybee 实测单角色）到 15×（Veda 的 Oracle）；
- 动态分区：在两者之间扫一条曲线（Honeybee 13.5×/1.24×；Veda 由存储预算 β 控制）。

所以「allowlist 就交给 ACORN/RACORN」只在**能容忍低选择性延迟**时成立；一旦有存储预算，分区/复制更优。完整讨论见 [[access-controlled-vector-search]] 与项目 [[rbac-vector-search]]。

## 关联

- 概念：[[access-controlled-vector-search]]、[[directory-scope-filtering]]
- 论文：[[kim-2026-racorn]]（allowlist 是其评测场景之一）