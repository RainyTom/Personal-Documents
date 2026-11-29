---
type: project
status: active
created: 2026-11-22
updated: 2026-11-29
goal: "把 RBAC 下的向量检索做成可判定的设计问题：角色授权集合的结构（区间性/重叠度/撤销频率）如何决定索引分层（post-filter / 分区复制 / 谓词无关遍历），并给出可复现的评测口径"
deadline: 2027-03-31
tags:
  - project
  - ann
  - access-control
---

# rbac-vector-search

一句话：**RBAC 把「向量查询」变成了「向量查询 + 一个集合谓词」**，而这个集合由角色并集决定——它通常是**不连续、高重叠、会变**的。现行三条路线（后过滤 / 专用索引 / 动态分区）各自在这个集合结构上押了不同的赌注。

## 问题空间

```mermaid
flowchart LR
  P["策略层<br/>role → 文档集合<br/>并集/继承/deny"] --> Q["查询计划<br/>选索引子集<br/>pure-first"]
  Q --> I["索引层<br/>分区 / 复制 / 共享图"]
  I --> E["执行层<br/>剪枝 + 预算<br/>recall 口径"]
  P --> R["撤销 / 权限演化"]
  R --> I
  E --> L["泄漏面<br/>timing / count / 分数"]
```

三个可独立替换的层，加两个正交关注点（撤销、泄漏）。任何一篇新工作落在这张图的某一条边上。

## 为什么它不等于普通 filtered ANN

| 维度 | range / label 过滤 | RBAC 过滤 |
|---|---|---|
| 谓词形态 | `price < 100`、`tag = "x"` | `doc ∈ ⋃_{r∈roles(user)} A(r)` |
| 可索引性 | 可排序/可枚举 → 建范围树、标签倒排 | 集合是**并集语义**，且 deny 会引入差集 |
| 选择性分布 | 平滑、与查询无关 | 偏斜（少数角色覆盖大量文档）；且与查询**逆相关**时最坏 |
| 变更 | 属性更新（行级） | 撤销/授权变更 → 影响多个角色的可见集合 |
| 正确性 | 返回项满足谓词即可 | 还要求**不泄漏**：不能通过延迟/候选数推断未授权文档 |

## 现有工作（按机制分三家）

| 工作 | 机制 | 存储放大 | 关键数字 | 出处 |
|---|---|---|---|---|
| **RLS / post-filter**（基线） | 单张全局图，检索后丢不授权项 | 1× | top-k=100 时被 Honeybee 快 13.5× | Honeybee §7.1 |
| **Role partition**（上界） | 每角色一张图 | 7×（单角色） | 相比它 Honeybee 少 90.4% 额外内存 | Honeybee 摘要 |
| **SIEVE**（PVLDB'25） | 从历史负载挖高利润过滤，建一簇索引，其余回退全局/暴力 | <2.15× | 最高 8.06× 加速、构建时间 1% | [PVLDB 18 p4723](https://www.vldb.org/pvldb/vol18/p4723-li.pdf) |
| **Honeybee**（SIGMOD'26） | 角色为最细粒度；重叠分区 + 策略性复制；解析式延迟/召回模型 → MINLP → 贪心 | top-k=100 1.24× | 13.5× vs RLS；top-k=10 为 6×/1.4×；SIFT10M 上贪心 <1 min | [arXiv 2505.01538](https://arxiv.org/abs/2505.01538)、[code](https://github.com/rjzhb/VectorSearch-RBAC) |
| **Veda / EffVeda**（2026） | 角色组合的**互斥块** + 访问格；copy（花预算）/ merge（免费但引入 impure）；大节点建 HNSW、小节点线性扫；pure-first + 距离界剪枝 | 由预算 β 控制（默认 SA=1.1） | EffVeda 分区 77.4–1338.7 s → 1.98–3.79 s；比 SIEVE 快 2.24–5.60×；Oracle SA 5.3–15.1 | [arXiv 2605.01342](https://arxiv.org/abs/2605.01342) |
| **ACORN-1 / ACORN-γ**（in-search 过滤） | 在单图内做 filter-first 遍历 | 1× | 被 Veda 当基线；SIFT-1M 上 γ=12、无界时 γ 达 23,810 | Veda §7.1；[[kim-2026-racorn]] |
| **Policy-aware Vector Search**（vision） | 形式化 FGAC 策略模型与 enforcement 问题，比较策略，给开放问题 | — | 无系统实现 | [arXiv 2606.19803](https://arxiv.org/abs/2606.19803) |
| **OrgAccess**（EMNLP'26） | 组织规模 RBAC 的 LLM 评测基准（不是索引基准） | — | 提供 Easy/Medium/Hard 策略 | [arXiv 2505.19165](https://arxiv.org/abs/2505.19165) |

三家机制的实质差异只有一个问题：**「哪些向量值得被复制一份」**。
- 专用索引：全部复制（每角色一份）→ 内存 7×。
- SIEVE：复制**历史热门**的过滤组合 → 对未见过角色退化。
- Honeybee：复制**角色级**重叠部分，用模型算「复制到哪个分区收益最大」→ 需要 per-index 性能模型。
- Veda：复制**角色组合块**，用访问格判断 copy/merge 的收益 → 需要 cost function 校准，且假设 D、R 静态。
- ACORN/RACORN：**不复制**，用遍历预算换延迟 → 低选择性下靠桥维持连接性。

## 已解决 vs 未解决

**已解决（有可核验数字）**
1. 存储–延迟折中可以在一个连续旋钮上扫（Honeybee 从 post-filter 到 per-role 的整条曲线；Veda 由 β 控制）。
2. 「先查纯节点再剪枝」能显著降 QA（Veda），且 pure-first 的距离界是正确性安全的。
3. 角色级（而非用户级）分区是对的：用户/角色组合分区带来 >50× 内存换 <2× 延迟（Honeybee §1）。

**未解决（可作为选题）**
1. **策略语言被压扁**：角色继承、职责分离（SoD）、deny 覆盖、会话/委托、ABAC 混合——都被当成「role → 一个固定集合」。deny 会让谓词变成差集，现有三种分区法的收益模型全部失效。
2. **撤销不是第一类负载**：Veda 明说 D、R 静态；Honeybee 有更新章节但没有可比的撤销指标。谁也不报「一条撤销的 P99」。
3. **泄漏没人测**：所有工作只保证「返回结果都在授权集合内」，不保证「未授权文档的存在性/内容不可被推断」。impure 索引的剪枝边界依赖非授权向量，天然是侧信道。
4. **recall 口径不可比**：Honeybee 对 RLS 比，Veda 用「全库暴力 top-k 的召回」，两家数字不能直接拼。
5. **多租户 × 角色**：tenant 与 role 交叉会让访问格爆炸；现有工作全是单租户。
6. **成本模型不可迁移**：换索引（HNSW → RaBitQ / GPU / 磁盘）后，Honeybee 的解析模型与 Veda 的 cost function 都要重标定。

## 可证伪的研究问题

| # | 假设（含数据集 + 指标 + 阈值） | 若成立意味着 | 若被推翻意味着 |
|---|---|---|---|
| R1 | OrgAccess Medium/Hard 上，按组织树 DFS 序把角色可访问集合编码为区间，**区间数中位数 ≤ 8 的角色占比 ≥ 60%** | RBAC 可退化成 range-filtered ANN（复用 RNSG/MSTG），存储回到 1× | 集合本质离散，只能靠分区/复制，Honeybee/Veda 的路线是对的 |
| R2 | SIFT-1M + Medium 策略下，单条撤销在 Honeybee/Veda 上的代价 **> 100× 单条删除**；改用 COW 块 + 惰性 GC 可压到 **< 2×** | 「撤销」应成为与召回并列的一等指标 | 说明现有分区已足够增量，选题价值下降 |
| R3 | recall@100=0.9 时，Veda 的距离界剪枝与 RACORN 式桥预算在 SA=1.1 下延迟差 **<1.2×**；SA=1.0（无复制）时桥优 **>2×** | 复制与遍历预算是可互换的资源，应统一成一个旋钮 | 两条机制正交，需要联合设计 |
| R4 | impure 索引在 0.1% 选择性下，用查询延迟区分「存在/不存在授权文档」的 **AUC > 0.6**；pure-only 索引 ≈ 0.5 | 泄漏必须作为一等指标进评测 | 侧信道风险可忽略，评测可只报正确性 |

## 待读（按优先级）

1. [SIEVE](https://www.vldb.org/pvldb/vol18/p4723-li.pdf) — 读它的「哪些过滤组合值得建索引」判据，与 Veda 的 copy/merge 收益计算对照。
2. [Honeybee](https://arxiv.org/abs/2505.01538) — 读 §4 解析模型（延迟与 recall 如何随分区大小/选择性变化）与 §5 贪心，判断模型能否迁移到 RaBitQ/GPU。
3. [Veda](https://arxiv.org/abs/2605.01342) — 读 §3.2 访问格与 §6 查询计划，重点看 impure 剪枝的正确性论证。
4. [Policy-aware Vector Search](https://arxiv.org/abs/2606.19803) — 只有 vision，用来抄它的 FGAC 形式化与开放问题清单。
5. [OrgAccess](https://arxiv.org/abs/2505.19165) — 只要它的策略生成器（Easy/Medium/Hard 与偏斜参数）。
6. 加密侧（正交）：[HNSecW](https://www.vldb.org/pvldb/vol20/p284-dong.pdf)（MPC，对数时间）、[十亿级 FHE](https://arxiv.org/html/2608.21131)、[加密向量检索的可验证性](https://eprint.iacr.org/2026/923)。

## 词表（本线专用）

- `ann/access-control`：授权/策略与索引的交叉
- `ann/filtered`：谓词过滤（含 allowlist）
- 复用全局词表其余项，见 [[vector-index-frontier]]

## 关联

- 概念：[[access-controlled-vector-search]]、[[filtered-vector-search]]、[[directory-scope-filtering]]
- 调研：仓库 `Agent-Vector-Database/doc/rbac-attribute-and-neighbor-selection.md`（两个 DAG + 区间化率 + 邻居选择/scope heredity）
- 相邻问题：目录语义（[[wang-2026-directory-aware]]）是 RBAC 的一个特例——**当且仅当**角色可见集合恰好是目录子树
- 多归属 scope 的连续性代价：[[idea-dag-scope-contiguity]]（多父继承 = 1 条目标签 + m 段；显式多归属才需要复制/位图）
- 项目：[[vector-index-frontier]]

## 权限语义与跨领域来源

检索入口：[[filtered-search-cross-domain]]；语义对照：[[predicate-semantics-and-inheritance]]。

- 角色与安全等级：[[sandhu-1996-rbac96]]、[[denning-1976-lattice]]。
- 关系授权、执行与一致性：[[pang-2019-zanzibar]]、[[cutler-2024-cedar]]。
- XML 细粒度授权及规则传播：[[damiani-2002-xml-access-control]]、[[fundulaki-2004-xpath-access-control]]。

上述来源用于约束角色继承、资源继承和授权冲突的定义；原作不是 ANN 性能基线，不与当前实验结果拼接。