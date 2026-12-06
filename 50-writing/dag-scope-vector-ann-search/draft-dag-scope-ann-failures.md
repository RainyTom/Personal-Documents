---
type: writing
status: draft
created: 2026-12-02
updated: 2026-12-02
target: DAGScope 已试路线、失败记录与实验凭据
deadline: "2026-12-02"
project: vector-index-frontier
tags: [writing, ann/filtered, use/agent-memory]
---

# DAGScope 失败记录与版本档案

最终采用的方法、查询契约和性能见 [[draft-report-20261202-dag-scope-ann]]；项目：[[vector-index-frontier]]。下表区分未达目标、仅供诊断和主动停跑。后附原报告的历史正文，保留当时的图、参数、负结果与来源；其中“当前”“下一步”均指当时版本。

## 哪些路线没有进入最终方案

除特别说明，表中距离均为每查询均值，Recall@100 按每条的 100 个合法真值计算。不同预算、数据规模或计时边界的数字不横比。

| 尝试 / 状态 | 观测或排除理由 | 原始记录 |
|---|---|---|
| 由父递归集合减去子集合来还原直属集合 · 语义错误 | 多归属文件直绑父子时会被误删。ARXIV 非递归查询已有反例；正文 §4 保留手算集合与来源。 | [[exp-20261128-dsq-triehi]] |
| 逐祖先生成递归邻接、逐父重放保护 · 被替代 | 临时建图、修复尝试与最终有界图的合法可达性是三种不同指标。旧全量构建和实际召回见历史 §6–§10，不移作新版结果。 | 下方历史原文；[[exp-20261202-dagscope-sift10m-subset]] |
| 查询、基线与计时口径 · 旧结果不能混用 | 曾混用 base 行与真实 query、将 in-filter 当严格 PostFilter、错配范围索引输入与真值顺序，计时也曾包含预热。原审计逐项列明故障、修正和未核验项。 | 历史 §10、§12 |
| 加宽入口、按目录拆搜再合并、额外探查 · 未收录 | 同一组 10 条查询、B=128：基准与 `wide_entry` 均为 52.6%、2,596.6 次；`local_merge` 为 99.4%、52,086.2 次；`probe8` 为 79.4%、10,561.9 次。高召回的局部合并不能作为低计算量修补。 | [scope-repair-probe-v1.csv](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/scope-repair-probe-v1.csv) |
| 用已知轨迹挑换边 · oracle 诊断 | ≥5% 组、预算 2,600：`native_B128` 为 49.9%，`oracle_replace_16` 为 54.2%。用评测轨迹选边不构成可部署的建图规则。 | [repair-flat-v2.csv](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/repair-flat-v2.csv) |
| 代表点入口 / 单层升两层 · 未选用 | ≥5% 组、B=128、预算 2,600：原图 49.9% / 2,358.9 次，代表点列表 46.9% / 2,430.3 次，两层图 50.9% / 2,424.8 次。两层图有局部增益，但这项试验未达到 80%，也不证明多层图普遍无效。 | [repair-tier-v2.csv](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/repair-tier-v2.csv) |
| 目录感知延迟扩展 / 无引导候补 · 否决 | 2%–5% 组同为 94.4% 时，延迟扩展 40.3 QPS、普通宽束 68.1 QPS。候补被重新激活会扩大实际探索范围。 | [算距和命中](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/repair-defer-v2.csv)；[单线程计时](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/repair-defer-qps-v1.csv) |
| 把可达性当成有限束召回 · 已排除 | 合法图遍历能到达真值，不保证窄束会展开沿途前驱。等出度专图是定位拓扑差异的对照；纯 NSW 是单独的诊断，均非生产索引。 | [合法遍历](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-scope-cause-v1.csv)；[等出度换图](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/scope395-topology-v1.csv)；[纯 NSW](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/nsw-pure-probe-v1.csv) |
| 出边两跳提名 / 严格目录配额 / 保持逐目录合法出度 · 消融 | v3 在 ≥5%、B=512 原图与目录版同为 89.0%；v4 的收益集中在几何反向提名；v5 在 1%–2%、B=64 给见证加回“新端点覆盖旧作用域”后，84.1% 降为 58.5%。 | [v3](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v3.csv) · [v4](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v4.csv) · [v5](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv) |
| 最终方案仍未达到的大目录目标 · 保留边界 | ≥5%、B=256 平均 75.0%，未达 80%；同组 B=512 的六轮吞吐范围与原图重叠。 | [v5 逐查询明细](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5-detail.csv) |

## 停跑与缺失结果

- **iRangeGraph**：本次 50 条查询的重启构建按研究范围停止，目录中留有构建日志和零字节索引；不能把它写成 0 QPS 或算法败给 Our Scheme。此前小规模已完成结果仍按原口径保留。[停跑目录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-selectivity-50/irg-restart-Dya6pz/)。
- **PostFilter**：从最终实验范围移除，历史严格 PostFilter 的已完成结果留在原规模下。停用不等于在本次冻结查询上测得劣势。
- **早期 10M、M=64 构建**：日志终止于 `PHASE1_DONE rc=1`；没有这次构建的完整性能结果，日志未给出失败原因。[构建日志](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-build-m64.log)。

## 历史原文与证据

以下保留拆档前从 §1 到 §15 的正文，以便查回失败现场、审计原话和当时用作对照的成功点。最终方案以页首链接的主报告为准。

## 1. HNSW 搜索模式与带谓词过滤的两极失效

![HNSW 分层搜索与带谓词过滤的两种失败](../attachments/fig-report-20261202-hnsw-infilter.svg)

**图 1｜HNSW 先在上层贪心下降，再在第 0 层用 `efSearch` 控制候选搜索。** 对全局图加结果谓词时，两种典型策略的区别在于：失配点能否参与导航。

| 路线 | 做法 | 失效模式 |
|---|---|---|
| 严格过滤 | 不展开失配邻居 | 若入口可达的域内点不足 $k$，失配点另一侧的目标即使合法也无法补足结果 |
| `hnswlib` 结果过滤 | 失配点不进结果堆，但仍可算距离并参与导航 | 能借道失配点，但这部分距离计算不产生可返回候选 |

低选择率会进一步缩短可走路径。例如已有笔记所引 RACORN 表 I：在其选择率为 0.1% 的设置中，ACORN-1 的查询均返回不足 $k$；这是该实验的结果，不是任意严格过滤搜索的固定比例（[[kim-2026-racorn]] §III-B、表 I）。

---

## 2. `hnswlib` 存目录字符串：跨目录绕路 + `MOVE/MERGE` 改动面实例

![hnswlib 存目录字符串属性时的跨目录绕路实例](../attachments/fig-report-20261202-hnswlib-string-dsm.svg)

**图 2｜全局 HNSW 按向量距离连边，不感知目录边界。** 在图示构造中，`/orion` 内获准返回的文件是 `v1`、`v4`；若建图剪掉了 `v1→v4`，就只能经 `/atlas` 的 `v2`、`v3` 到达 `v4`。以完整路径作谓词时，还要检查 `path.startswith(anchor + "/")`；路径检查与越域导航是两种不同的开销。

![实例对比：路径字符串索引与 TrieHI 在 MOVE 和 MERGE 下的树结构变化](../attachments/fig-report-20261202-dsm-move-merge.svg)

**图 3｜同一个子树 `svc{api{f1,f2}, cfg{f3,f4}}` 迁移的改动面对比（TrieHI 论文 §§III–IV 的 DSM 动机）：**

| 索引方式 | `MOVE(/a/b/svc → /a/d/svc)` | `MERGE(→ 已含 api{f5} 的 /a/d/svc)` |
|---|---|---|
| 路径键（`hnswlib` 字符串属性 / PE-ONLINE / PE-OFFLINE） | 整棵子树每个目录键 + 每个文件属性都要重写，开销 $O(N_u \cdot \lvert\text{path}\rvert)$ | 连无冲突的 `cfg` 也要重写键；冲突子目录递归逐键合并 |
| **TrieHI** | `svc` 的父指针从 `b` 改挂 `d`；旧独有祖先 `b` 删去子树集合、新独有祖先 `d` 加入该集合，公共祖先与子树内部不改 | 无冲突的 `cfg` 直接改挂指针；冲突的 `api` 求位图并 $\{f_5\}\cup\{f_1,f_2\}$ |
| 对底层导航的影响 | 元数据更新不会为迁移子树生成新的图边 | 位图合并本身不会补出 `f5` 到 `f1` 或 `f2` 的导航边 |

---

## 3. TrieHI 与树上 DFS 转 `iRangeGraph`：下层 ANN 仍是瓶颈

![TrieHI 目录节点的位图、递归与非递归候选，以及共享 ANN 索引](../attachments/fig-team-memory-triehi-ann.svg)

**图 4｜TrieHI 用目录位图维护作用域。** 递归查询直接取 $\mathrm{Inc}(u)$；`MOVE` 重挂子树并只更新受影响祖先的位图。位图回答“哪些文件允许返回”，并不为底层 ANN 提供目录内导航边。现有复现笔记记录的 OpenViking 快照用 `BruteForceIndex` 打分（[[exp-20261128-dsq-triehi]]）。

![属性树、DFS 先序和 Orion 的闭区间 4 到 6](../attachments/fig-team-memory-dfs-range.svg)

**图 5｜静态单根树上的 DFS 先序编号。** 图中递归查 `[4, 6]`、非递归查 `[4, 4]`，可转成 `iRangeGraph` 一类范围索引的输入；但区间本身不说明算法如何导航。直接物化 DFS 编号时，动态 `MOVE` 可能要求重排编号并更新索引属性。

---

## 4. ARXIV 多归属 + 目录 DAG：三种路线在同一实例下的结构形态

![ARXIV-Dir 每篇论文直接绑定的不同学科路径数量分布](../attachments/fig-team-memory-arxiv-memberships.svg)

**图 6｜`ARXIV-Dir` 学科路径是文件多归属的证据。** 对每篇论文的直接学科路径去重后，2,763,543 篇中有 1,721,822 篇（62.30%）直绑多个学科，873,903 篇（31.62%）同时直绑一对严格祖先与后代路径。这不意味着学科目录本身也有多父（计算口径见 [[draft-team-memory-dag-search]] 图 4）。

![共享目录、目录链接与多归属文件的同一 DAG 实例](../attachments/fig-report-20261202-dag-three-ways.svg)

**图 7｜同一个小 DAG。** `/atlas`、`/orion` 共享 `C`；`C` 可沿目录链接到达 `L1→L2`。`f1` 直绑 `/orion`、`C`，`f3` 直绑 `/orion`、另一分支 `D`。

- **逐路径展开成树：** 两条进入 `C` 的路径各复制一份 `C→L1→L2`。若连文件记录一并复制且未按文件 ID 去重，`f1` 的不同副本可能挤占 top-$k$；去重也不能消除索引中的路径副本。
- **用子目录差集还原直属范围：** $\mathrm{Inc}[\text{/orion}]-\mathrm{Inc}[C]=\{f_1,f_2,f_3,f_4\}-\{f_1,f_2,f_4\}=\{f_3\}$，误删了也直绑 `/orion` 的 `f1`。因此单独存 $\mathrm{Local}[\text{/orion}]=\{f_1,f_3\}$；删目录边时，也不能直接从祖先的 `Inc` 扣掉被删分支，因为其他路径可能仍可到达同一文件。
  已有 ARXIV 非递归复现实验记录了 76 条查询因该差集漏掉候选（[[exp-20261128-dsq-triehi]]，证据节）。
- **规范树 DFS + 区间并：** 只在规范树上为每个文件编号一次。查询在目录 DAG 上收集规范子树的区间及文件链接目标的单点区间，再合并重叠或相邻区间。一个链接文件只有一个编号；碎片来自作用域内**不同文件**的规范位置分散，不是同一个 `f3` 有多个物理编号。单区间接口需要分别搜索剩余区间并全局合并，支持区间并的接口则不必逐区间启动。
  图 7 的示例位置为 `f1=25, f2=26, f4=80, f3=95`；未画出空隙内的其他文件。以半开区间传给执行器时，递归范围是 `[25,27) ∪ [80,81) ∪ [95,96)`，非递归范围是 `[25,26) ∪ [95,96)`。交给单区间 `iRangeGraph` 时，每段返回至多 $k$ 个候选，再统一排序；相同文件只占一个向量行。

---

## 5. 旧版方案总览：离线建图流水线与在线查询路径

![方案总体架构：离线建图流水线与在线查询路径](../attachments/fig-report-20261202-arch-build.svg)

**图 8｜早期实现的构建与查询路径。** 构建时有多个临时视图，查询时只有一张导航图。目录保留一条规范父边，其余父关系作为目录链接；文件以唯一 ID 存一份向量，其余绑定不复制向量行。

`Catalog` 持有精确作用域：$L_u=\mathrm{Local}(u)$ 包含规范直属文件及直属文件链接；$S_u=\mathrm{Inc}(u)=L_u\cup\bigcup_{c\in \mathrm{children}(u)}S_c$，其中 `children` 包含规范子目录和目录链接目标。按先子后父求并，重复路径只产生一个文件 ID。两个视图分别从各自非空位图按成员秩分段抽样，默认至多 128 个样本，从中选离样本均值最近的真实成员作入口（`catalog.hpp:34,46–91,232–275`）。

这两类数据解决的是不同问题：位图精确规定**哪些文件可返回**；入口和有界邻接决定**实际能访问哪些文件**。即使位图完整，剪枝后的作用域诱导子图也不一定从入口有向连通，ANN 更不保证访问其中所有点。

### 旧版构建流程

```python
def build(dag, bindings, vectors, M, efConstruction, alpha, seed):
    catalog = build_catalog(dag, bindings, vectors, seed)
    local_rows, recursive_rows = {}, {}

    for u in catalog.dirs:  # 非空直属视图可并行
        local_rows[u] = build_local_rows(catalog.local(u), vectors,
                                         M, efConstruction, alpha, seed)
    for u in catalog.children_first:
        recursive_rows[u] = build_recursive_rows(
            u, catalog, local_rows, recursive_rows, M, efConstruction, alpha)

    csr = publish(catalog, local_rows, recursive_rows, vectors, M, alpha)
    return catalog, csr  # 临时邻接不进入在线索引
```

这一版发布只做窄域出口优先和逐作用域几何见证；逐父 `protect/repair` 与 `two-hop` 属于更早的 staged 原型，见 §7。

---

## 6. 阶段①②详解：直属局部图与逆拓扑多父合成

![阶段①②：直属局部图构建与逆拓扑多父合成（菱形实例逐步图解）](../attachments/fig-report-20261202-build-stage-1-2.svg)

**图 9｜共享子图只建一次。** 设 $L_A=\{a\}$、$L_B=\{z\}$、$L_C=\{x,y\}$，`A`、`B` 共享子目录 `C`，`B` 另外有子目录 `D`，$S_D=\{d\}$。两父都消费同一份 `C` 的临时行。$S_B=\{x,y,z,d\}$，所以 `x→a` 只可能由 `A` 等包含 `a` 的视图提议，不能由 `B` 提议。

- **① 直属局部图。** 为每个非空 $L_u$ 暂建独立 HNSW，提取第 0 层的邻接，按 $(D(x,y),y)$ 顺序做 $\alpha$-RNG 式剪枝，保留至多 $M$ 条边。这里 $D$ 是平方 L2；遮挡条件为 $D(w,y)<D(x,y)$ 且 $\alpha^2D(w,y)\le D(x,y)$。局部 HNSW 本体不发布。
- **② 逆拓扑合成。** 叶子的递归行来自其直属行。对 `B` 中的 `x`，候选分别来自 $L_B$、$S_C$、$S_D$；`y` 可从 `C` 的旧行直接继承，`z`、`d` 可作为各自的入口进入候选池。最终保留哪些边仍取决于剪枝与预算。
- 默认各组独立使用 `efConstruction` 搜索，避免单一混合队列让较远的组在展开前被挤掉。旧行邻居直接进候选池，同时送进搜索队列；这项保护仅适用于 `x` 已属于该组的情形。独立搜索也不保证每组最终有边。

### 递归视图的候选生成（`graph.hpp:228–295,334–392`）

```python
def build_recursive_rows(u, catalog, local_rows, rec_rows, M, efConstruction, alpha):
    if not catalog.children(u):
        return local_rows[u]  # 叶子的递归行与直属行相同
    views = [catalog.local_view(u), *[catalog.rec_view(c) for c in catalog.children(u)]]
    groups = nonempty_groups(views, catalog, local_rows, rec_rows)
    rows = {}
    for x in catalog.recursive(u):
        pool = set()
        for g in groups:  # 默认各组独立搜索
            inherited = g.row(x) if x in g.scope else []
            seeds = [g.entry, *inherited]
            pool.update(inherited)
            pool.update(bounded_search(g.rows, query=x, seeds=seeds,
                                       width=efConstruction, exclude=x))
        rows[x] = rng_prune(x, pool, M, alpha)
    return rows
```

`nonempty_groups` 为每个非空视图配上其作用域、入口和临时邻接。`bounded_search` 用最近优先的待展开堆和容量为 `width` 的最优候选堆，只顺着当前组已建好且在组内的边扩展；候选堆已满且待展开首项劣于堆内最差项时停止。

---

## 7. 发布：窄作用域出口与多作用域见证

![源点 x 的两个邻接槽：共享出口 y 保留，z 占最后一槽，a 因度预算落选](../attachments/fig-report-20261202-build-stage-3-4.svg)

**图 10｜有合法出口不等于能走到整个作用域。** `C` 先给源点 `x` 留下 `y`，`y` 也属于两个父视图；`B` 的较近候选 `z` 占据最后一格，`A` 的 `a` 因预算耗尽落选。`A` 有合法出口 `y`，但能否经 `y` 到达 `a` 还取决于其他行。当前实现按源文件 `x` 汇集各临时视图的候选行；`demands(x,y)` 是提议 `x→y` 的视图集合，不等同于所有包含 `x`、`y` 的作用域。

1. **先给窄作用域留出口。** 非空提议行的第一条边按 $(|\mathrm{scope}|,\mathrm{view\ ID})$ 顺序处理。已有任意所选端点属于该作用域就不额外占位；否则有槽则加入，无槽则记 `exit_budget_misses`。这保的是预算内的单步出口，并非从入口可达。
2. **剩余边按距离顺序竞争。** 同一目标去重，保留所有提议它的视图。如果每个提议视图中都有已选邻居 $w$ 满足遮挡条件，就跳过候选 $x\to y$；各作用域可以用不同见证。图 9 中 `a` 不属于 $S_B$，所以即使满足距离条件也不能为 `B` 作证。预算用尽时停止，不把预算截断解释成几何剪枝。
3. **写入唯一 CSR。** 当前发布按行追加所选端点及偏移，物理出度不超过 $M$，不附边掩码，不执行逐父断连修复（`code/dagscope/include/dagscope/graph.hpp:395–526`）。

```python
def publish(catalog, local_rows, recursive_rows, vectors, M, alpha):
    csr = CSRBuilder()
    for x in vectors.ids:
        proposals, exits = collect_view_rows(x, local_rows, recursive_rows)
        selected = []
        for view, target in sorted(exits, key=lambda e: (len(e[0].scope), e[0].id)):
            if any(w in view.scope for w in selected):
                continue
            if len(selected) == M:
                record_exit_budget_miss()
            else:
                selected.append(target)
        for y, demands in group_by_target_sorted_by_distance(x, proposals):
            if len(selected) == M:
                break
            if y in selected:
                continue
            witnesses = [w for w in selected if occludes(x, w, y, alpha)]
            if not all(any(w in v.scope for w in witnesses) for v in demands):
                selected.append(y)
        csr.append(selected)
    return csr.finish()
```

### 旧 `code/sift_dag_recall` staged 原型：逐父保护与修复

旧原型先写入直属行、标记受保护的视图并记录入口可达范围，再按先子后父逐个重放递归视图。满行时，换掉旧边 $x\to y$ 前要为每个包含 $y$ 的已保护视图找见证：候选 $w$ 必须比 $y$ 更接近 `x`、满足几何遮挡，且落在该视图内；即使没有视图提出保护，也至少要有一个全局见证。`geometric` 到此为止；`two-hop` 额外检查当时确有 $w\to y$，以证明当次替换存在两跳有向绕行，不等于保证最终全域可达（`code/sift_dag_recall/cpp/src/staged_merge.hpp:140–162`）。

每个父视图重放后，原型从入口沿域内有向边遍历；对未达部分尝试从已达区补桥，并保护本轮遍历生成树的边。`repair_attempts / repair_failures`、`parent_reachable / parent_total` 和 `old_retained / old_reachable` 分别记录修复、父视图覆盖与旧快照保留，三者不是同一指标。

```python
def certified(x, y, candidates, protected, graph, alpha, two_hop):
    needs = [v for v in protected[x] if y in v.scope]
    witnesses = [w for w in candidates
                 if distance(x, w) < distance(x, y)
                 and occludes(x, w, y, alpha)
                 and (not two_hop or y in graph[w])]
    return bool(witnesses) and all(any(w in v.scope for w in witnesses) for v in needs)

def publish_staged(local_views, parent_views):
    merge = seed_and_protect(local_views)
    merge.snapshot(local_views)
    for view in parent_views:  # 先子后父
        merge.replay(view, can_replace=certified)
        merge.protect(view)
        merge.repair_from_entry(view)
        merge.snapshot_if_needed(view)
    merge.measure_retention()
    return merge.to_csr()
```

旧原型的两份配对记录均保住快照中 122,567 个已可达的“视图–文件”对；`mean_recall_at_k` 分别为 `1.0` 和 `0.9999`（`code/sift_dag_recall/runs/paired-12k-100q-{geometric,two-hop}.json`）。这说明该配对运行的保留和召回情况，不构成当前发布器的结果，也不是对任意 DAG 的可达性保证。

---

## 8. 索引结构与在线查询执行

![索引结构与在线查询执行路径](../attachments/fig-report-20261202-index-structure.svg)

**图 11｜同一文件 ID 连接向量表、Catalog 和唯一 CSR。** 向量表每文件一行，Catalog 按目录和递归模式取精确位图与入口，CSR 每个源文件只有一行且无边掩码。比如同一行是 `[y, a, z]`，查 $S_B$ 时接受 `y,z`、跳过 `a`；检查发生在算距离之前，外域边仍有扫描和成员测试成本。

这一版 `Searcher` 先在同一张 CSR 上做无堆贪心下降，再用 `efSearch` 控制双堆搜索。贪心阶段算过距离的域内点作为第二阶段的种子，以文件 ID 去重。路线 A 改成从多个合法种子直接启动同一个固定宽度 best-first 束，见 §13。

```python
def search(csr, catalog, q, u, recursive, k, efSearch, greedy=True):
    allowed, entry = catalog.lookup(u, recursive)
    if not k or not allowed:
        return []

    scored = {entry: distance(q, entry)}
    if greedy:
        x = entry
        while True:
            unseen = [y for y in csr[x] if y in allowed and y not in scored]
            for y in unseen:
                scored[y] = distance(q, y)
            next_x = min(unseen, key=scored.get, default=x)
            if scored[next_x] >= scored[x]:
                break
            x = next_x

    best, todo = MaxHeap(), MinHeap()
    width = max(k, efSearch)

    def push_ranked(y, d):
        key = (d, y)
        if len(best) < width or key < best.top():
            best.push(key)
            todo.push(key)
            if len(best) > width:
                best.pop()

    for y, d in scored.items():
        push_ranked(y, d)
    while todo and todo.top() <= best.top():
        _, x = todo.pop()
        for y in csr[x]:
            if y in allowed and y not in scored:
                scored[y] = distance(q, y)
                push_ranked(y, scored[y])
    return [y for _, y in sorted(best.items())[:k]]
```

---

## 9. 实验诊断：越域扫描与真值漏解分开数

### 9.1 低 QPS：哪些工作没有产生新候选

旧 staged C++ 原型的 [geometric](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/runs/paired-12k-100q-geometric.json) / [two-hop](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/runs/paired-12k-100q-two-hop.json) 使用 SIFT10M 前 12,000 个向量、100 条相同递归查询、`seed=20261201`、`k=100`、`efSearch=128`。逐条核对了目录、入口、作用域大小和有序精确真值。下表用 `rows[].dag_profile.scanned_edges - rows[].dag_profile.active_edges` 复算，分层比例是计数之和的比值。

| 作用域大小 | 查询数 | 每组扫描边数 | geometric 越域边 | two-hop 越域边 |
|---|---:|---:|---:|---:|
| ≤100 | 51 | 203,520 | 146,900（72.18%） | 146,726（72.09%） |
| 101–500 | 38 | 305,984 | 180,641（59.04%） | 178,689（58.40%） |
| 501–1,000 | 6 | 49,216 | 25,531（51.88%） | 25,260（51.32%） |
| >1,000 | 5 | 41,472 | 19,009（45.84%） | 18,956（45.71%） |
| 全部 | 100 | 600,192 | 372,081（61.99%） | 369,631（61.59%） |

**越域边被读出并做了成员检查，没有越域扩展或距离计算。** 这能量化部分无效工作，不能把 61.99% 当作耗时占比。geometric 录得 3,504 QPS、p50/p95 0.253/0.529 ms；[独立 ScopeHnsw 历史记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/runs/sift-dag-cpp-single-12k.json) 的 `hnswlib` 子结果是另一批 12 条查询，16,925 QPS、p50/p95 0.046/0.130 ms，且 $M=16$；这两次运行不能相除或用来归因。

**先改边枚举，再评估是否要改图。** 将 CSR 端点按规范 DFS 行号排序；查询端用归并后的区间并与邻接行做交集。区间少时用上下界查找跳过整段越域边；区间碎时回到逐边位图测试。一律枚举同一批合法端点，保持确定性 tie-break；先逐查询核对结果，再量延迟。单纯重排行内端点、但仍读全行，不会减少扫描条数。另跑同图的 `greedy_descent` 开关：若省下的堆操作抵不过贪心阶段的行扫描，就保留无贪心版本。降 $M$ 则改了图，需另报可达上界及 `exit_budget_misses`。

下一轮记录每阶段的 `scanned_edges`、`outside_scope`、`inside_already_seen`、`new_scored`、候选堆拒绝与实际展开；初始入口单独计数。逐节点跟踪与 BFS 只在诊断运行打开，不计入正式 QPS。对比分别报告“已备好 scope”的搜索时间和从锚点开始的端到端时间；前者对所有方法都预备好位图或区间并，后者对所有方法都计入相应处理。

### 9.2 低 recall：沿入口、邻接、候选堆追到漏掉的文件

**实际漏例：查询 `4106`，目录 `16`，入口 `8910`。** 两组都能沿合法有向边到达全部 1,946 个文件（含 100 个真值）；两组都展开 129 点、扫 8,256 条边。geometric 给 1,477 点算分并找全；two-hop 给 1,473 点算分，漏第 32 名 `7314`、补入 `5292`。可以排除作用域内断路，现有 JSON 没有逐点轨迹，不能指认某条边或某次堆淘汰。来源为 §9.1 两份 JSON 中 `rows[].query_id=4106`。

另一份 [旧 10M 聚类原型诊断](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/runs/sift10m-dag-diagnosis-20261201/summary.json) 按作用域大小取 12 条查询。`1845` 在固定入口下命中 11/100，剩余 89 个真值都在未访问的聚类单元；扩大搜索宽度后命中 100/100，距离计算从 2,758 增到 6,749 次。查询相关的多入口也命中 100/100，搜索阶段算了 2,113 次距离，但入口路由另有计分。这是旧聚类图上的入口／宽度消融，不是当前 DAGScope CSR 的性能。

下一轮每条漏解按三个互斥阶段排查：

| 检查 | 判定与后续动作 |
|---|---|
| 真值不在 $R_S(e)$，即从固定入口沿允许集诱导的有向图做无界遍历也到不了 | 结构漏解；对照局部/父临时行与发布后的行，检查桥是否从未提出、剪掉或因预算落选。对照定向补桥或换入口；调 `efSearch` 无法修复。 |
| 真值在 $R_S(e)$，但没被算分 | 有限导航漏解；从入口找一条合法离线路径，回放首个未展开的前驱，查看它未入堆、未弹出还是被停止阈值挡住。固定图，仅改入口或 `efSearch`。 |
| 真值已算分但未返回 | 若精确真值与搜索采用相同排序键且 `max(k, efSearch) ≥ k`，正确的 top-$k$ 堆不会漏掉已评分的真值；优先查 query 向量、距离、等距规则、去重和合并。 |

两跳证据只证明换边后还有路，不能证明沿查询距离单调下降。手算例：$q=(0,0)$、$x=(-2,0)$、$y=(1,0)$、$w=(0,2.1)$。平方 L2 下，$D(x,w)=8.41<9=D(x,y)$ 且 $1.2^2D(w,y)=7.7904<9$，几何条件成立；但 $D(q,w)=4.41>D(q,x)=4$，宽度为 1 的搜索可在 `x` 拒掉中间点 `w`。

## 10. C++ 审计：这些问题会改变实验结论

下表保留修复前的 `code/dagscope` 审计发现及旧行号。§12 已修正外部查询、严格 PostFilter、iRangeGraph 文件与行对齐、搜索计时；旧的 `data/SIFT1M/index-100k/sweep.json` 不并入新曲线。索引加载仍需持久化的数据身份校验，本次用独立运行目录与哈希锁定快照。

| 优先级 | 已核对的问题 | 必须补的验收 |
|---|---|---|
| P0 · query/GT | `src/main.cpp:289–318` 把 `data.base` 和 `query_id` 交给精确扫描及 DAGScope；`baselines.hpp:24–28,75–81`、`search.hpp:100–103` 再把该 ID 当 base 行。`prepare-irg` 却导出真实 `data.queries`（`main.cpp:424–435`）。 | 搜索 API 接受显式 query 向量；用“同编号 base/query 内容不同且最近邻不同”的夹具，分别核对三臂与独立精确真值。 |
| P0 · PostFilter | `baselines.hpp:47–61` 局部 `unique_ptr` 到块末析构，HNSW 保留的距离参数会悬空；`64–81` 的 `BaseFilterFunctor` 是 **in-filter**，且把 `efSearch` 乘以选择率倒数，不能标为严格 PostFilter。 | 统一 space 及 index 生命周期；严格 PostFilter 先在全局图取 $L$ 个候选再筛，记录 $L$ 和 `efSearch`；callback 另作一臂，不能混名。 |
| P0 · iRangeGraph | `src/irg_main.cpp:97–100` 把边文件同时当向量文件；`136–175` 用原始 `query_id` 索引按 plan 排列的 query/GT；`185–197` 不写 QPS，范围数表达式恒为零。Windows 查询器还对 `_aligned_malloc` 返回值调用普通 `free`（上游适配的 `memory.hpp:9–14,26–32`；`iRG_search.h:97–100`）。 | 传 `base_sorted.bin` 和边文件，按 plan ordinal 对齐 query/GT，核对区间并与位图逐 ID 相等；修 allocator 配对，再跑完整小夹具。 |
| P0 · 计时与身份 | `src/main.cpp:223–250` 的 QPS 把预热和 recall 计算算入墙钟；逐查询延迟包含真值复制。`276–283,306–318` 复用 plan 与 CSR 文件时不核对文件/目录快照身份。 | 各臂仅计同一批正式 query；GT、预热和诊断退出计时。记录数据、目录快照、查询计划、索引和距离配置的标识，加载时失配就拒绝。 |
| P1 · 生成器与构建 | `gen_dag.hpp:87–101` 只查规范树后代；两个兄弟互挂均能通过该判断，却会使整个 DAG 成环。`graph.hpp:353–389` 为父视图分配每组全库大小的 rank 表和每线程全库大小的 `seen`；逐组还重复搜索。SIFT1M 100k 留存的 `build.json` 中阶段② 63.19 s、全构建 69.34 s。 | 用当前全图查达或固定拓扑方向保证无环；按组大小选稠密/稀疏 rank 表，跨父处理复用 scratch；分别计候选生成、剪枝和 CSR 发布。 |

首轮配对测试见 §12。扩到更大工作负载之前，继续验证跨快照加载拒绝、空作用域等边界；比较 QPS 时以相同召回目标挑选实测点。PreFilter 是精确单点；`iRangeGraph` 各区间复用单范围 API，区间检索与合并计时。

## 11. 论文立意：重叠作用域竞争同一份邻接预算

论文可以从一个可构造的冲突开场：若有 $M+1$ 个作用域 $S_i=\{x,y_i\}$，均从 `x` 开始且禁止越域导航，那么每个 $S_i$ 都要有 `x→yᵢ`。一行受全局出度 $M$ 限制，不可能同时满足。这给出了共享单图的适用边界。当前的窄域优先保的是单步出口，多作用域几何见证是删边启发式；两者都不能推出任意重叠作用域的全域可达。

**建议主张：** 将文件系统的精确 DAG 作用域与有界 ANN 路由分开，在保留一份物理邻接的约束下，为重叠作用域分配可复用的导航边。论文讲“同一条边能为多少作用域服务、何时必须为窄域保留独有边、在线如何跳过对当前作用域无用的边”。DFS、目录入口、逆拓扑合并、RNG 与两跳证据有先例或可直接借用，不单列为新算法。把 `MOVE/MERGE` 留作动机场景；当前尚无动态 DAGScope 更新结果。

### 从引文链确认最近的边界

箭头表示前一篇实际引用后一篇。沿 [RNSG §4.3](https://arxiv.org/html/2603.12913v2#S4.SS3) → [iRangeGraph §6](https://arxiv.org/html/2409.02571v1#S6) → [ACORN §1](https://arxiv.org/html/2403.04871#S1) → [Filtered-DiskANN](https://doi.org/10.1145/3543507.3583552) 追范围路由和属性剪枝；沿 [DYLAN §§1、4.1](https://arxiv.org/html/2611.12539v1#S4.SS1) → UNG、ACORN、Filtered-DiskANN 追重叠过滤；[PathFinder §5.1](https://arxiv.org/html/2511.00995v1#S5.SS1) 引用 iRangeGraph 和 ACORN。以下是各链中会直接影响贡献表述的机制：

| 已有机制 | DAGScope 应回答的区别 |
|---|---|
| [DYLAN §3.2，Alg. 2–4](https://arxiv.org/html/2611.12539v1#S3.SS2)：独立全局向量表、按谓词选择分区图和入口、跨区桥接与共享搜索队列。 | 精确作用域来自目录与链接的可达闭包；要检验的是**固定单份物理邻接**能否保留原有导航质量，而非重复论证共享队列。 |
| [UNG 作者实现 L213–247](https://github.com/YZ-Cai/Unified-Navigating-Graph/blob/master/codes/src/uni_nav_graph.cpp#L213-L247)：label-set containment DAG、组级入口和跨组图。 | UNG 的 DAG 顶点是标签集合；这里目录 DAG 与文件 ANN 图是两张不同的图。泛称“DAG 索引”没有区分度。 |
| [RNSG §3.1 / §4.2](https://arxiv.org/html/2603.12913v2#S3.SS1) 和 [Filtered-DiskANN 作者剪枝代码](https://github.com/microsoft/DiskANN/blob/cpp_main/src/index.cpp#L1124-L1143)：区间内见证及标签约束 occlusion。 | 作用域可交叉重叠，没有“属性夹在两端之间便一定合法”的推论。可研究一组不同见证覆盖多个目录作用域；需要给清楚的保证和预算上限。 |
| [iRangeGraph §3.3](https://arxiv.org/html/2409.02571v1#S3.SS3) 按区间即时选边；[PathFinder §§3.3–3.5](https://arxiv.org/html/2511.00995v1#S3.SS3) 对析取做图计划去重与合并；[FGIM §§3.3、5.4](https://arxiv.org/html/2603.21710v2#S5.SS4) 测过重叠输入图合并。 | 按查询选边、拆合查询和重叠图合并都有先例。比较应落在目录作用域语义、原作用域连通性和物理预算上，避免把组件组合直接写成首创。 |

### 两个可以单独证伪的机制

1. **构建主线：按重叠作用域覆盖分配出边。** 对源点 `x`，一个候选端点 `y` 可以给所有包含 `x,y` 的视图提供出口。固定候选流、入口、$M$ 和发布顺序，只将“按作用域大小抢槽”换为优先覆盖尚无出口的作用域，再用几何距离破平局。[待验证] 在控制作用域大小的高重叠分层，期望 `exit_budget_misses` 相对减少至少 10%，且从入口可达的真值比例不降；这些阈值是实验前的判据。若只改善出口计数却不改善可达性或召回，就把出口覆盖降为工程启发式，不立为论文主贡献。
2. **查询消融：区间并驱动的邻接跳读。** 固定图、入口和候选排序，比较 §9.1 的区间交集与位图全行扫描，按有效区间数分层。[待验证] 在区间数低于行度数的分层，要求逐查询 top-$k$ 一致、越域端点读取减少，并以端到端 p95 下降至少 10% 为保留阈值；若碎片多时反而变慢，将它限定为自适应执行策略，不改索引主张。

## 12. 第一轮同口径 QPS–Recall：SIFT10M 前 12k

![PreFilter、PostFilter、iRangeGraph 与 DAGScope 的 QPS–Recall 实测折线](../attachments/fig-dagscope-sift10m-subset-12k-frontier.svg)

在相同的 115 条递归查询和精确真值上，最小召回目标设为 99% 时，DAGScope 的最快实测点是 **4,010 QPS / 99.36% recall@100**；它快于严格 PostFilter，慢于逐区间 iRangeGraph 和精确 PreFilter。DAGScope 的固定入口可达全部 11,500 个真值，提高 `efSearch` 能在本次测量中找全，但速度继续下降。该子集的作用域仅 622–3,712 个文件，不能外推到全量 SIFT10M。完整口径、扫参点和复现命令见 [[exp-20261202-dagscope-sift10m-subset]]。

---

## 历史记录：旧版 dagscope 的首轮四臂对照与全量诊断

方案定名 **dagscope**（目录作用域有界图），代码在 `ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope`：
头文件实现（`include/dagscope/*.hpp` 全部定义+实现），`src/main.cpp` 只做子命令分发。

### 10.1 实现期的三个关键修正（都直接影响结论）

| 现象 | 根因 | 修正 |
|---|---|---|
| 每次展开只有 1 条同作用域边，recall@100 = 0.18 | 每个作用域只给 1 条「保底出口」，其余槽位被更宽作用域的更近邻居占满 | 改为**作用域配额出口**：每个作用域先按 `M / 所属作用域数` 取自己的最近若干条，再按距离竞争；M=32 时 recall 0.18 → 0.80 |
| 入口落在「被链接文件」上，搜索两步即停 | 作用域均值最近点可能是从别处链接进来的文件，它的近邻在自己原来的簇里 | 入口只从**规范成员**采样 |
| 多线程建图随机堆损坏；stage2 慢一倍 | `rng_prune`/`merge_candidates` 共用成员暂存；邻接定位用 roaring `rank()` | 每线程 scratch + 稠密 rank 表 |

这三条同时说明：**「一份邻接服务所有作用域」的代价是出度预算竞争，而预算必须按作用域分配，不能只留一条出口**。

### 10.2 四臂结果（SIFT1M 前 100k 向量，64 目录 / 17 条目录链接 / 30,024 个多归属文件）

固定 40 条查询（递归/非递归各半，作用域 1,987–100,000），k=100，真值为作用域内精确 top-100，单线程计时。

| 臂 | efSearch | recall@100 | QPS | p95 | 每查询距离计算 |
|---|---:|---:|---:|---:|---:|
| dagscope (M=64) | 100 | 0.9817 | 2,366 | 0.56 ms | 621 |
| dagscope (M=64) | 128 | 0.9892 | 1,911 | 0.64 ms | 704 |
| dagscope (M=64) | 256 | 0.9987 | 1,057 | 1.15 ms | 984 |
| iRangeGraph (M=16) | 64 | 0.8890 | 3,697 | 0.65 ms | 1,492 |
| iRangeGraph (M=16) | 128 | 0.9982 | 2,784 | 1.08 ms | 1,768 |
| iRangeGraph (M=16) | 256 | 1.0000 | 2,182 | 1.92 ms | 2,120 |
| PreFilter（精确扫描） | — | 1.0000 | 1,467 | 2.43 ms | 6,994 |
| PostFilter (hnswlib, M=16) | 4096 | 0.7615 | 233 | 5.22 ms | — |
| PostFilter (hnswlib, M=16) | 256 | 0.1147 | 1,975 | 0.69 ms | — |

**结论（100k 规模）：**
1. PostFilter 在本负载下基本不可用：选择率约 2–10%，`ef` 放大到 4096 才到 0.76 recall，QPS 掉到 233。这正是「全局图 + 谓词掩码」的老问题。
2. dagscope 的**距离计算次数最少**（704 vs iRangeGraph 1,768），但 QPS 反而更低（1,911 vs 2,784）：每次展开要过 32–64 次位图判定，常数项把优势吃掉。
3. iRangeGraph 的**区间碎片化被量化**：100k 子集上平均 **862 段/查询**（p50 480，最大 6,578），每段一次单区间检索再合并；它仍然快，是因为这些区间都很小、段内导航代价极低。
4. 因此 100k 规模上 dagscope 尚未胜出；它的结构性优势要在更大规模（作用域远大于 `efSearch`、区间数随多归属增长）才可能显现——这正是 SIFT10M 全量实验要回答的问题。

### 10.3 当前状态

- SIFT10M 全量：`dag` 已生成（400 目录、119 条目录链接、3,001,283 个多归属文件、递归作用域成员合计 101,388,178），M=32 建图中。
- 同一套命令对任意数据集通用（`data/<name>/dataset.json` + `dag/{edges,bindings}.tsv`），换数据集不改代码。

### 10.4 SIFT10M 全量：dagscope 的第一轮结果（M=32，400 目录，119 条目录链接）

| 项目 | 值 |
|---|---:|
| 建图总耗时 | 29,118 s（8.1 h；stage1 313 s / stage2 28,249 s / stage3 555 s） |
| 物理出度 / 唯一邻接 | 32 / 319,999,954 条 |
| 索引字节 | 1.36 GB（10M 向量只存一份） |
| 递归作用域成员合计 | 101,388,178 行 |
| 候选提议 / 见证拒绝 | 3,451,290,734 / 7,656,736 |
| 出口预算耗尽 | 372,595 |

查询计划 40 条（递归/非递归各半），作用域 p10 = 31,825、p50 = 31,920、p90 = 222,285、最大 2,393,340。

| 臂 | efSearch | recall@100 | QPS | p95 |
|---|---:|---:|---:|---:|
| dagscope | 100 | 0.4280 | 2,745 | 0.61 ms |
| dagscope | 128 | 0.4780 | 2,216 | 0.70 ms |
| dagscope | 256 | 0.5988 | 1,161 | 1.24 ms |
| dagscope | 512 | 0.6845 | 600 | 2.35 ms |
| dagscope | 1024 | 0.7565 | 295 | 4.62 ms |
| dagscope | 2048 | 0.8080 | 150 | 8.65 ms |
| dagscope | 4096 | 0.8370 | 78 | 16.8 ms |
| PreFilter（精确扫描） | — | 1.0000 | 79 | 40.5 ms |

旧版在这批查询上把 `efSearch` 提至 4096 后，平均 Recall@100 为 0.8370。当时据此提出过“窄域有效出度不足”的假设；仅凭这条曲线不能判定不连通，也不能把跨规模差异归因于出度。当前图的有向可达性和等出度换图结果见 §13.3、§14。

![SIFT1M 100k 上四臂的 recall@100–QPS 前沿](../attachments/fig-dagscope-frontier-100k.svg)

**图 12｜100k 四臂前沿。** dagscope 在 M=64 时与 iRangeGraph 相交：相同 recall 下 dagscope 距离计算更少，但每次展开的位图判定把 QPS 拉低；PostFilter 曲线整体贴在左下角（低选择率下失效）。数据：`runs/` 下 `sweep-all.json`、`irg_rows.json`、`sweep-pf-big.json`。

![100k 与 10M 两种规模下，单条 DAG 查询被拆成的区间数分布](../attachments/fig-dagscope-range-fragmentation.svg)

**图 13｜区间碎片化的两条量级。** 同一套「规范树 DFS + 链接表」改写，在 100k/64 目录上是平均 862 段/查询，在 10M/400 目录上是 **平均 30,905 段/查询（p99 418,217）**。区间数随文件多归属数线性增长，而 dagscope 始终只有一次图搜索。

**同时得到的最强正面证据**是范围过滤臂的碎片化：同一 10M 负载下，把多归属改写成「规范树 DFS + 链接表」后，
每次查询的区间数达到 **平均 30,905 段（p50 6,919，p99 418,217）**。这正是 §5 预测的「文件多父 →
大量零散单目标值范围查询」的实测量级。

**据此的下一步（按优先级）：**
1. 出度预算随作用域数缩放：`M ≥ Σ_scope 每作用域目标度`，或在同一源点上按作用域切分并允许行内重复（近似 per-scope 子图）。
2. 大作用域改用「作用域内子图 + 小作用域用位图」的混合，避免用一个 M 同时服务 10M 的根作用域和 32k 的叶子作用域。
3. 行内按作用域聚类，降低每次展开的位图判定常数项。

## 13. Our Scheme：局部图、向下跳边与共享束搜索

**查询契约。** 输入查询向量 $q$、目录锚点 $u$、是否递归以及 $k$。以文件 ID 为结果单位，在允许集合中按 $(\lVert q-x\rVert_2^2,\mathrm{ID}(x))$ 排序，近似返回前 $k$ 项；空集返回空结果。精确扫描只负责产生评测真值。目录边表示成员关系，文件间的有向边负责导航，二者并非同一张图。线上每个文件只存一份向量和一行 CSR 邻接。路线 A 借鉴 [UNG 的组内图与跨组边](https://github.com/YZ-Cai/Unified-Navigating-Graph/blob/master/codes/src/uni_nav_graph.cpp#L264-L367)，将候选来源限制在直属绑定和直接子目录；最终一行可同时服务多个作用域。

### 13.1 离线：不再为每个祖先重建递归闭包图

1. **解析目录。** 每个文件有唯一 ID、一个规范归属和零或多个额外绑定。`Local[u]` 收录直接绑定；`S[u] = Local[u] ∪ ⋃ S[c]` 收录沿规范子边及目录链接可达的文件。逆拓扑求并，菱形 DAG 的共享后代和多归属文件都按 ID 去重。
2. **生成直属候选。** 对每个非空 `Local[u]` 建临时 HNSW，提取底层邻接，按平方 L2 排序并做 α-RNG 剪枝。有规范成员和链接成员时，分别建临时子索引，以每个点为 query 查另一组，把最近的跨簇候选补回直属行。补回只发生在临时行，最终是否发布由物理度预算决定。
3. **生成向下跳边。** 对每个非叶目录 `u`，只遍历 `Local[u]` 的源文件。对每个源文件，从 `u` 自身和各非空直接子目录 `Local[c]` 的种子、已有邻接分别运行 `efConstruction` 宽度的离线搜索。各子目录的最近候选优先写入临时跳转行，余位由剪枝后的候选填充。不在完整 `S[u]` 上建邻接，也不强制添加反向边。若直接子目录没有直属文件，就不会经由该目录生成文件级跳边，但在线递归入口仍可来自其后代。
4. **发布唯一邻接。** 对源文件 $x$，只汇集它各直属绑定产生的组内行和向下跳转行。设 $h_x$ 为非空提议行数。当前配置先按提议行对应作用域的大小从小到大处理；每行按原顺序取至多 $\max(1,\lfloor M/h_x\rfloor)$ 个尚未选中的目标，共享同一份 $M$ 槽。跳转行已经把子目录代表排在前面，故首轮并非全按几何距离排序。剩余候选按目标 ID 去重、再按 $(D(x,y),y)$ 竞争空槽，其中 $D$ 为平方 L2。仅当**每个提议 $x\to y$ 的作用域**中都有已选点 $w$ 满足 $D(w,y)<D(x,y)$ 且 $\alpha^2D(w,y)\le D(x,y)$，才以几何见证为由拒绝；不同域可用不同 $w$。满行截断单独看待。见证不要求存在物理边 $w\to y$，因此不能据此推出可达性。

**构建产物和开销。** 全量 SIFT10M 使用 128 维 `uint8`、$M=32$、`efConstruction=100`、$\alpha=1.2$；16 线程构建耗时 1,865.7 秒。最终有 285,193,503 条去重有向边，平均物理出度 28.52、最大 32。序列化 CSR 为 1,220,774,020 字节；这个数不含向量和 Catalog。每行只存目标 ID，没有“局部／跳转”标记。HNSW 高层、直属临时图和候选行都不参与在线搜索。可核对[构建记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-route-a-full-4PvB5q/our/build.json)与[建图实现：`build_local_impl`、`build_scope`、`publish`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/graph.hpp)。

### 13.2 在线：多个合法入口共用一个束

**目录种子和实际入口分两步选。** Catalog 对每个目录先处理规范直属成员，再处理链接成员。每组至多保留两点：分层抽样后离样本均值最近的真实文件，以及步长抽样中离该文件最远的一点，重复 ID 只留一次。非递归查询使用本目录种子；递归查询对可达目录序列按步长 $\max(1,\lfloor n_{\rm dir}/\max(3E,48)\rfloor)$ 取样，从每个被取到的目录**只读种子表前两项**。因此，已有两个规范种子时，递归路由不会读到排在其后的链接种子。合法种子去重、打分，最近的至多 $E=16$ 个进入初始束；其余已打分种子也被标为已见。种子为空时尝试使用作用域入口。

**扩展和停止。** 非递归查询取 `Local[u]`，递归查询取 `S[u]`。实现将所用的精确作用域位图按需缓存为平坦 bitset；代码中的 `view` 只是“目录 × 递归模式”的键，不是第二张向量图。束按 `(平方 L2, 文件 ID)` 有序，槽中记录是否已展开。每次展开最近的未展开点，逐个扫描同一 CSR 行中的邻居：域外端点直接跳过，**继续检查该行其余邻居**；域内且首次遇到的端点才算距离。比束尾更好的点才在满束时入队。剩余槽位全已展开时结束，返回束的前 $k$ 项，若不足则按实际数返回。已打分点不会重复算距；已被淘汰的点不因有第二条入边而恢复展开。当前发布版用同一束保存结果和导航候选，有效宽度为 $\max(B,k)$。没有全域可达、召回下界或固定每查询算距次数的保证。

**为什么不能去掉成员检查？** 反例见图 14：查询 A 时源点 `x` 合法，但 `x` 同时绑定 X，唯一邻接行混有来源于 X 的 `x→z`，而 `z` 不属于 A。沿父→子采候选，只约束候选的构建来源，不能给最终共享行中的所有边授予通行资格。[种子与 Catalog](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/catalog.hpp) · [查询实现：`run_beam`、`finish_beam`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/search.hpp)。

![共享后代和多归属文件下，路线 A 的建图与搜索全过程](../attachments/fig-dagscope-route-a-worked-example.svg)

**图 14｜一个包含目录链接、共享后代和多归属文件的手算实例。** A 与 B 共享 C，B→C 是目录链接；C 还有子目录 D。`x` 规范归属 A，同时绑定 X；`l` 规范归属 B，同时绑定 C。A 的递归集合含 `{a,x,c,l,d,t}`，不含 `b,z`。C 的组内候选可连接规范成员 `c` 与链接成员 `l`；A→C 与 C→D 分别提出 `x→c` 和 `c→d`。图 (c) 只画出发布后与跟踪有关的三行：尽管 `x` 有两处绑定，仍只有一行，其中 `x→z` 来自 X。

图 (d) 从给定的路由快照演示束内循环：取 `k=B=2`，已评分种子中 `x(2)` 与 `c(3)` 入束、`t(8)` 已见。它解释邻接过滤和淘汰顺序，不按图中极小目录重算默认 `E=16` 的种子池。展开 `x` 时跳过 `z`，继续看其余邻居；`a` 与 `l` 的距离均大于 3。展开 `c` 时发现 `d(1)`，`d` 挤掉 `c`；再展开 `d`，其邻居 `t` 无需重复算距。返回 `[d,x]`。非递归查 A 时，`c` 和 `z` 均不能从 `x` 进入搜索。图中分数为手算示例。

### 13.3 正式实验：SIFT10M 全量 Recall@100

**固定 50 条递归查询，按作用域选择率分五层，每层 10 条。** 选择率为 $|S_u|/10{,}000{,}000$，按去重后的合法文件数归层。固定 `seed=20261201`，抽取 50 个不同的 query ID；每层抽 10 个不同的目录。全部使用递归查询，避免把递归模式与选择率混作一个变量；排除覆盖全库的根查询。各层等权抽样，不代表线上查询比例。

| 选择率区间 | 合格向量数区间 | 实际抽中目录的合格向量数 | 平均合法向量数 / 精确 PreFilter 算距次数 |
|---|---:|---:|---:|
| [0.25%, 0.50%) | 25,000–49,999 | 31,821–31,976 | 31,889.9 |
| [0.50%, 1.00%) | 50,000–99,999 | 63,594–95,492 | 70,099.9 |
| [1.00%, 2.00%) | 100,000–199,999 | 127,336–190,890 | 162,284.1 |
| [2.00%, 5.00%) | 200,000–499,999 | 254,053–443,955 | 333,278.7 |
| [5.00%, 100%) | 500,000–9,999,999 | 663,616–2,393,340 | 1,214,292.4 |

**主指标按每条 query 报平均值。** 真值是在各自合法集合内精确扫描得到的 Top-100。下表的百分比是每条命中数除以 100 后在组内平均；“算距”含入口路由。每个选择率组使用不同的目录与查询，因此不能将组间差异全部归因于选择率。[分层清单](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-selectivity-50/strata.json) · [同图逐查询对照与合法路径遍历](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-scope-cause-v1.csv)。

| 合法向量占比 | B=128 Recall@100 | B=256 | B=512 | B=128 平均算距 | B=512 平均算距 |
|---|---:|---:|---:|---:|---:|
| 0.25%–0.5% | 97.6% | 99.2% | 99.6% | 1,305.4 | 3,435.3 |
| 0.5%–1% | 91.0% | 93.0% | 98.5% | 1,367.7 | 3,872.5 |
| 1%–2% | 72.6% | 88.0% | 98.8% | 1,914.8 | 5,742.8 |
| 2%–5% | 57.2% | 80.8% | 94.9% | 2,205.7 | 6,889.2 |
| ≥5% | 52.6% | 73.3% | 89.0% | 2,596.6 | 8,036.3 |

从相同入口沿合法出边做无界遍历，这五组都能到达每条查询的全部 100 个真值。最高选择率组在普通 `B=128` 下平均只返回其中 52.6 个；这两项测量分别回答“图上有没有路”和“窄束实际走到了哪里”。在这个发布版里，`k=100` 时 `B=16/32/64` 都等效于 100，不把它们画成不同的性能点。

## 14. 等出度换图：问题出在搜索宽度还是边上？

**对照只换邻接，不加候补队列。** 固定 SIFT10M 的目录 395，收集全部 755,460 个合法文件。从 §13.3 最高选择率组取相同的 10 个查询向量，全部改查目录 395，并在这个新范围内逐条重算精确 Top-100。故下表不能与 §13.3 的跨目录组直接相减。两臂共享入口排名、普通 `B=128` 搜索器、文件 ID 排序和每查询 2,600 次算距上限。

| 邻接如何得到 | 平均 Recall@100 | 平均距离计算/query | 导航内核 QPS |
|---|---:|---:|---:|
| 从已发布的共享 CSR 提取目录 395 内的合法边 | 51.6% | 2,308.7 | 7,349 |
| 只用该目录内向量直接建图，再逐点匹配有效出度 | 92.7% | 1,969.1 | 8,671 |

直接图用 `hnswlib` 生成候选，只取第 0 层，按距离保留到原图该点的有效出度；不足时先用两跳邻居补足，最后仍缺的 366 个槽以确定性文件顺序补齐。两臂每个顶点的出度均相同，平均 21.3852。直接图在 10 条查询中的 9 条命中更多。**QPS 是单线程预热后对同一批查询计时的导航内核值**：合法子图和入口分数都已备好；距离计数计入种子，但计时不含这部分预计算。它不能换算成全索引端到端 QPS。[逐查询结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/scope395-topology-v1.csv) · [构建日志](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/scope395-topology-v1.log) · [源码与复现命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/scope395-topology-v1.cpp)。

**沿直接图首次找到真值的路径，逐跳对照合并图。** 每条查询平均有 43.2 个真邻居只被直接图找到。其中 39.0 个的参考路径在合并图第一次走不通时，起点已经展开，但该邻接行里没有所需的下一跳；另有 4.2 个先遇到了未展开的前驱。此处计数单位是漏掉的真邻居，不是互异的缺边数。另一条合法路径可能仍然存在。

这给建图阶段一个具体问题：对这些参考边 $x\to y$，在直接子目录搜索结束、临时行剪枝后、共享行发布前后分别记录它是否存在。若始终没有提名 $y$，应改候选生成；若曾获提名，则区分局部几何剪枝、发布见证和满行截断。这项逐阶段溯源还未测出。目录 395 的直接图是诊断对照，不作为给每个祖先另建一图的部署方案。

**已排除的搜索替代方案。** 在 2%–5% 组达到同样的 94.4% Recall@100 时，目录感知延迟扩展每条查 6,000 个距离、40.3 QPS，普通宽束查 6,716.2 个距离、68.1 QPS。该单线程原型有同机负载，不与上表内核 QPS 混比。延迟扩展不作为当前搜索策略或研究贡献。[同驱动计时](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/repair-defer-qps-v1.csv)。

## 15. 研究原型：保留合法绕路，换取一跳捷径

**假设。** 当旧边 $x\to y$ 已有一条不会被其他换边操作破坏的合法两跳路径时，可以尝试用同一物理槽连接新的端点 $z$。收益应表现为普通窄束较早抵达原先需要多次展开才能访问的区域。实验优先看 ≥5% 组：在平均 Recall@100 ≥80% 的实测点中，比较最高 QPS 和每查询完整距离次数；若不优于原图，则不能用可达性证明代替性能证据。

### 15.1 一条可核查的换边规则

令 $\mathcal V(x)$ 为文件 $x$ 所属的全部直属集合和递归集合，包括经文件多绑定、目录多父关系产生的成员资格。记 $\sigma_x(t)=\mathcal V(x)\cap\mathcal V(t)$。构建时只用图、向量和 Catalog；不读取评测 query、真值或访问频率。

1. 将每行从 0 开始编号，**偶数槽冻结，奇数槽可换**。欲删除 $x\to y$，必须找到原图中的 $x\to p\to y$，且两段都是冻结槽。两段的平方 L2 均不超过旧边 $D(x,y)$。目录约束版还要求 $\sigma_x(y)\subseteq\sigma_x(p)$：旧边在哪些作用域合法，中继 $p$ 就必须在哪些作用域合法。
2. 从源行最多取 8 个冻结邻居，每个邻居的出边按槽位分段抽样至多 4 个新端点，排除自身、已有邻居和重复提名。候选 $z$ 要满足 $\sigma_x(y)\subseteq\sigma_x(z)$，且 $2D(x,z)\leq3D(x,y)$。前者保护每个旧作用域的合法出度，后者限制新边的长度；两者作用不同。
3. 在通过检查的交换中，优先考虑相对较短、可以省去中继的捷径。目录版额外奖励新覆盖且当前出口较少的作用域，并禁止移走某规范目录在本行的最后一个代表。每行至多交换 3 次；找不到合格交换就原样发布。实现以 64 位临时掩码编码源点的作用域，超过 64 个的行不修改，不截断其目录语义。具体打分、并列规则和参数见[换边实现](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v3.hpp)。

**不变量。** 对任一目录作用域 $S$ 和旧边 $x\to y$，若 $x,y\in S$，删除它时必有 $p\in S$，且最终图仍含 $x\to p\to y$。把旧路径上的每条被替换边分别展开为这两跳，得到同一作用域内的有向游走。因此对静态 Catalog，旧图中从固定入口可达的合法点在新图上仍可达；物理出度不变，合法出度不减。这个结论**不保证**两跳路径相对于查询向量单调下降，也不保证它能在宽度 16 或 128 的束中存活。目录或文件绑定改变后须重新判定证书。

与已有工作的界线：[RNSG](https://www.vldb.org/pvldb/vol19/p2839-zou.pdf) 讨论数值范围诱导图及其几何见证；这里检验重叠 DAG 作用域中的实际有向两跳，并冻结见证边，使不同源行上的交换可以同时成立。[GAS](https://www.vldb.org/pvldb/vol19/p3133-tong.pdf) 用历史过滤查询轨迹学习捷径；本原型的提名不看查询日志，也不增加边数。这些差异界定了待验证的方法，不构成首次性声明。

### 15.2 让小束宽有实际含义

发布版取 $\max(k,B)$，无法回答 `B=16` 与 `B=32` 谁更快。实验驱动将两种职责拆开：**导航束最多容纳 $B$ 个点，结果堆最多容纳已打分的 100 个合法点**。结果堆从不提供下一次展开的入口；一个点离开导航束后不能从结果堆回到搜索。这样 `k=100` 一直不变，`B=16/32/64/128/256/512` 控制的都是同一种导航资源；若实际找到不足 100 个，Recall 的分母仍为 100。全量发布版与此驱动的 QPS 分开报告。

### 15.3 从单向边提名反向捷径

第一轮只沿出边提名两跳候选；在 ≥5% 组，`B=512` 的原图和目录约束版都为 89.0%，目录约束版每条还多算约 7 个距离。[三臂结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v3.csv) · [第一轮前沿](../attachments/fig-dagscope-v3-pareto.svg)。

第二轮改候选来源。若 $z\to x$ 已经存在而 $x\to z$ 缺失，$z$ 可以向 $x$ 提名自己。离线顺扫原 CSR，各目的点设置 16 个哈希桶，每桶保留哈希最小的入边源点，允许空桶。每行拿最多 16 个原来的两跳候选和 16 个入边候选去重，同槽比较，不将全图对称化。两跳候选用中继到候选的距离评估捷径价值；反向提名没有已知中继，该项取可取区间的中点。查询不读入边表，也不增加一次探索、一个槽或一层图。[提名与评分](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v4.hpp)。

第二轮的收益集中在仅用几何规则选择捷径的 `reverse_geometry`。例如在 1%–2% 组，`B=64` 已达 84.1%；保留所有目录配额及评分的 `reverse_scope` 未能在同一束宽达到 80%。因此第三轮保持候选、评分、束搜索不变，单独拆检两种目录要求。**反向邻居并非新发明**：[NN-Descent §2.1–2.5](https://www.cs.princeton.edu/cass/papers/www11.pdf) 已使用并采样反向邻居。这里检验的是：在已有单张有向图上做固定出度交换时，究竟哪部分目录约束是保留旧路径所必需的。[第二轮五臂同驱动结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v4.csv) · [第二轮前沿](../attachments/fig-dagscope-v4-pareto.svg)。

### 15.4 推荐修补：只证明旧路还在

`witness_only` 对 §15.1 作一处关键拆分：**必须证明通往旧端点的绕路在原作用域内永久存在；不要求新端点也服务于全部旧作用域。** 仍检查 $\sigma_x(y)\subseteq\sigma_x(p)$，仍冻结两段见证边。交换时采用 `reverse_geometry` 的几何评分，不用目录配额、加分或末代表否决。物理度不变，每个作用域原有的可达点对不丢，但某个点在某个作用域的直接出口数可以少一个。运行时必须逐邻居检查作用域；跳过非法邻居不会阻断对同一行后续邻居的探索。

![一次换边在两个重叠作用域中的不同后果](../attachments/fig-dagscope-v5-witness.svg)

例：$x,p,y$ 同属 A、B，$z$ 只属 A。A 可以得到 $x\to z$，B 仍可沿冻结的 $x\to p\to y$ 到达旧端点。在 B 的出度必须不降这一额外要求下，此交换会被禁止。`witness_exits` 正是这个消融：在 `witness_only` 上只加回 $\sigma_x(y)\subseteq\sigma_x(z)$。1%–2% 组 `B=64` 的平均召回由 **84.1% 降到 58.5%**；同次实验共同物化的 26,726 个源行中，实际换入的反向提名由 12,699 减到 7,787。该对照分离了“保留旧路”与“保住每一个一跳出口”的代价，不能据此推断每一条被拒绝的边都是捷径。[第三轮实现](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v5.hpp) · [换入计数](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.log)。

### 15.5 最终前沿：按选择率报每查询平均值

SIFT10M 原始 128 维 `uint8`，每个目录内穷举核验 Top-100；五组各 10 条。最终五臂在同次运行中共用入口、普通束搜索器、预物化的范围位图和相同的紧凑行号布局。单线程、batch=1、`seed=20261201`；每格先预热，再交错计时 6 轮。QPS = 60 / 同一格 60 次查询的总秒数，包含入口枚举与算距、成员检查、去重和结果维护；不含建图与位图物化。“距离/query”是从入口到结束的完整平方 L2 次数，入口已包含，不重复相加。下表在每个变体各自的六个**实测点**中取平均召回达到 80% 的最高 QPS，不插值。

| 合法向量占比 | 原图 B / Recall@100 | 原图 QPS | 原图距离/query | `witness_only` B / Recall@100 | 修补后 QPS | 修补后距离/query |
|---|---|---:|---:|---|---:|---:|
| 0.25%–0.5% | 64 / 90.0% | 16,069 | 802.2 | 64 / 90.0% | 17,759 | 794.4 |
| 0.5%–1% | 128 / 91.0% | 8,822 | 1,367.7 | 32 / 80.3% | 24,634 | 503.6 |
| 1%–2% | 256 / 88.0% | 3,417 | 3,477.5 | 64 / 84.1% | 12,489 | 1,144.0 |
| 2%–5% | 256 / 80.8% | 3,029 | 4,014.5 | 256 / 87.2% | 3,217 | 3,989.3 |
| ≥5% | 512 / 89.0% | 1,433 | 8,036.3 | 512 / 90.9% | 1,497 | 7,965.3 |

门槛相同不代表实际召回相同。取更严格的点：0.5%–1% 组，修补版 `B=64` 为 **93.1%、16,396 QPS、818.9 次距离**，三项均优于原图 `B=128`；1%–2% 组，修补版 `B=128` 为 **90.7%、6,809 QPS、1,883.9 次距离**，同样优于原图 `B=256`。逐条看后一组在固定 `B=64` 的配对结果，10 条中 7 条多命中、2 条不变、1 条少命中；平均多命中 26.2 个，不能外推为每条查询都获益。0.5%–1% 组 `B=32` 虽然均值达标，最差查询仅命中 41 个。

![SIFT10M 五个选择率组的证书消融与 Recall–QPS 前沿](../attachments/fig-dagscope-v5-pareto.svg)

图中每个点为一个变体、一个固定束宽和十条查询的均值。横轴向右召回更高，纵轴向上更快；外圈标出同一面板五个变体的实测非支配点（不能在另一点同时获得不低的召回和 QPS，且至少一项更好）。没有把不同选择率的点合成一条前沿。五个变体在五组内的平均召回均随六档 $B$ 严格上升；这是本次数据的观察，不是束搜索的单调性定理。

**最大的目录仍受窄束限制。** 在 ≥5% 组，`witness_only` 从 `B=16/32/64/128/256/512` 依次得到 **13.3 / 28.4 / 45.4 / 58.5 / 75.0 / 90.9%**；对应 **26,448 / 15,541 / 8,673 / 5,414 / 2,940 / 1,497 QPS**。`B=64` 比原图多命中 19.2 个，也把算距从 1,372.9 增至 1,597.8；这段召回增益有成本。`B=512` 的六轮 QPS 范围为 1,328–1,635，与原图的 1,270–1,518 重叠，不宣称该区间稳定提速。若运行配置只允许 `128/256/512`，在本样本上平均召回达标的最小宽度，前三组为 **128**，2%–5% 为 **256**，≥5% 为 **512**。

**成本与外推边界。** 第三轮顺扫 285,193,503 条原始出边生成离线入边提名，耗时 8.47 秒，临时占用 480 MB（十进制）。这只是一道构建工序：各臂仅物化实际需要的邻接行，再复制到共同的 26,726 行布局；9,000 次计时查询中没有补建行。按需行内容仅依赖全图和 Catalog，但此布局比线上完整 CSR 更紧凑，表中绝对 QPS 不能作为全量落盘索引的服务吞吐，也不能与 §13 的发布版 QPS 混用。三轮共用这 50 条查询做方法选择，尚没有独立留出集、第二个建图种子或与纯 ANN 同口径的最终对照。下一项验证应冻结 `witness_only`，在未参与选择的目录和查询上用完整 CSR 复测，优先检验 ≥5% 组能否在 `B≤256` 达到 80%；本轮未达到。

[150 个最终点](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv) · [1,500 条逐查询记录及六轮耗时](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5-detail.csv) · [逐点非支配标记](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-frontier-v5.csv) · [编译和运行命令（源码首四行）](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp)。实验目录无 Git commit；GCC 13.2.0，最终换边头文件与驱动的 SHA-256 前 12 位分别为 `67d6ac0daaaf`、`ab0b34e92f7a`。

