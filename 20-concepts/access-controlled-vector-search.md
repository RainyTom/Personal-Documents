---
type: concept
status: solid
created: 2026-11-22
updated: 2026-11-29
aliases: [access-controlled vector search, RBAC for vector databases, authorized ANN, 授权感知检索]
sources: ["[[vector-index-frontier]]", "[[sandhu-1996-rbac96]]", "[[pang-2019-zanzibar]]", "[[cutler-2024-cedar]]", "[[fundulaki-2004-xpath-access-control]]"]
tags: [concept, ann/access-control, ann/filtered]
---

# access-controlled-vector-search

## 是什么

在 ANN 检索上叠一层**授权约束**：给定调用者 u（一组角色 `R(u)`），返回的 top-k 必须满足 `doc ∈ ⋃_{r∈R(u)} A(r)`，其中 `A(r)` 是角色 r 可访问的文档集合。与普通过滤的区别：谓词是**授权的并集**，而不是一个能预先枚举的属性值。

## 角色层级与资源层级：两个 DAG

RBAC 的角色继承本身就是有向无环图（多父）：RBAC96 的角色层级是偏序，NIST RBAC 在标准里把它固定下来；用户激活多个角色，权限是并集。公司里的「部门有多个上级」就是这棵 DAG。

真实的文档侧还有第二棵 DAG：多归属文件系统 / 共享知识库让同一文档有多个父路径。用户可见集是两棵图的复合：

$$\mathrm{Vis}(u)=\bigcup_{r\in U(u)}\bigcup_{r'\succeq r}g(r')$$

其中 $g(r)$ 是角色 r 的 grant 集合。两种极端决定索引路线：

| grant 形态                               | 可见集  | 索引                                      |
| -------------------------------------- | ---- | --------------------------------------- |
| 子树 grant（$g(r)=\mathrm{subtree}(d_r)$） | 若干子树 | tree cover 的 $m$ 段；目录 scope + range ANN |
| 显式 ACL（$g(r)$ 任意）                      | 任意并集 | 分区/复制（Honeybee/Veda）或 in-search（ACORN）  |

现有 RBAC 向量工作（Honeybee/Veda/SIEVE）把 $A(r)$ 压成一个固定集合，没有利用资源层级；反过来，目录 scope 的 range 索引不处理 ACL/撤销。两者的交集是「子树 grant + 少数例外」，例外应走 ACL 覆盖层，不塞进拓扑。

**我的判断：** 论文的判据不是「RBAC 还是目录」，而是**区间化率**——一个角色/用户的可见集需要多少段区间表示。小则走 scope 索引；大则走分区/复制。完整调研见仓库 `Agent-Vector-Database/doc/rbac-attribute-and-neighbor-selection.md`。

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

1. **授权集合求值**：`A(r)` 一般不保证连续。[[sandhu-1996-rbac96]] 以角色—权限关联和继承定义授权；[[pang-2019-zanzibar]] 支持 userset 组合与关系继承。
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

## 集合表示与继承语义

**我的判断：** 授权并集可以用 bitmap、关系连接或权限图等方式计算，不要求预先物化所有角色组合；应评估实际集合求值、物化及更新成本。显式枚举全部组合只是其中一种设计。

继承中的 local/recursive、allow/deny、冲突解析与版本边界见 [[predicate-semantics-and-inheritance]]；跨领域文献入口见 [[filtered-search-cross-domain]]。