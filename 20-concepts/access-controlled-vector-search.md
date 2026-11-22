---
type: concept
status: solid
created: 2026-11-22
updated: 2026-11-22
aliases: [access-controlled vector search, RBAC for vector databases, authorized ANN, 授权感知检索]
sources: ["[[vector-index-frontier]]"]
tags: [concept, ann/access-control, ann/filtered]
---

# access-controlled-vector-search

## 是什么

在 ANN 检索上叠一层**授权约束**：给定调用者 u（一组角色 `R(u)`），返回的 top-k 必须满足 `doc ∈ ⋃_{r∈R(u)} A(r)`，其中 `A(r)` 是角色 r 可访问的文档集合。与普通过滤的区别：谓词是**授权的并集**，而不是一个能预先枚举的属性值。

## 三条路线

| 路线 | 做法 | 存储放大（SA） | 失效条件 |
|---|---|---|---|
| post-filter（RLS） | 全局图，先检索后丢 | 1× | 选择性低：需过采样，延迟随 1/s 涨 |
| 专用索引 | 每角色一张图 | 7×（单角色，Honeybee 实测） | 角色多、共享多 → 内存爆炸 |
| 动态分区 / 复制 | 角色或角色组合成块，按预算复制/合并 | 1.1–1.4× | 需要 per-index 性能模型；撤销需重分区 |
| in-search 过滤 | 单图 filter-first 遍历（ACORN/RACORN） | 1× | 低选择性下候选枯竭（需 bridge） |

## 术语与口径

- **SA（storage amplification）**：索引中向量总数 / 数据集大小。Oracle（每角色组合一张纯净图）在 SIFT-1M 上是 5.3–15.1（Veda 表 1），所以「无复制」不是可行选项。
- **QA（query cost）**：查询代价，按 Oracle 归一化，用来剥离硬件常数。
- **pure / impure**：某索引对角色 r 是 pure 的，当且仅当其中没有 r 不可见的向量；impure 索引仍可用，但必须剪枝，否则结果违规。
- **selectivity s**：`|A(r)| / |D|`；RBAC 的 s 分布高度偏斜，且与查询可能**逆相关**（授权文档恰好远离查询）——这是最坏情形。

## 为什么比 filtered ANN 难

1. **并集语义**：`A(r)` 不是范围也不是标签值，不能直接建范围树/倒排；只能靠「角色组合块」枚举，组合数是 2^|R| 的。
2. **偏斜 + 逆相关**：少数角色覆盖大部分文档；最坏情形下授权集合全在距离排序的远端。
3. **撤销是写负载**：一条撤销会改变多个角色的可见集合，而分区/复制结构对此没有增量维护机制（Veda 假设静态；Honeybee 有更新章节但无标准指标）。
4. **泄漏面**：只保证「返回项授权」不等于「未授权项不可推断」。impure 索引的剪枝边界依赖非授权向量，延迟与候选数都可能成为侧信道。
5. **recall 口径不可比**：对 post-filter 比延迟、对全库暴力比召回，两种结论不能拼。

## 评测口径（做实验时照抄）

- 指标：`SA`、`QA`（对 Oracle 归一化）、`QPS`、`recall@k`（相对**授权集合内**的暴力 top-k，而非全库）。
- 策略来源：OrgAccess 的 Easy/Medium/Hard（角色数、块大小 Zipf 偏斜）；自己造策略时必须同时报偏斜参数。
- 基线必须成对：post-filter（下界成本、上界存储）与 per-role partition（上界成本、下界存储）。
- 撤销必须单列：单条撤销的 P50/P99、重分区次数、是否需要停机。

## 与相邻问题的边界

- **filtered ANN**（[[filtered-vector-search]]）：把 RBAC 当「任意谓词」的一种极端；ACORN/RACORN 能跑，但不知道谓词的结构。
- **目录语义**（[[directory-scope-filtering]]）：`A(r)` 恰好是子树时是可索引的（区间/前缀）；**RBAC 的一般情形不保证这一点**——这正是 R1 要测的「区间化率」。
- **加密检索**（MPC/FHE）：保护的是**服务器不可见**，与「服务器可见但不得返回」是两回事；两者可叠加但代价独立。

## 关联

- 项目：[[rbac-vector-search]]
- 论文：[Honeybee](https://arxiv.org/abs/2505.01538)（SIGMOD'26）、[Veda/EffVeda](https://arxiv.org/abs/2605.01342)、[SIEVE](https://www.vldb.org/pvldb/vol18/p4723-li.pdf)、[Policy-aware vision](https://arxiv.org/abs/2606.19803)
- 概念：[[filtered-vector-search]]、[[directory-scope-filtering]]