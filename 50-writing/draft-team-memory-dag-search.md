---
type: writing
status: draft
created: 2026-11-30
updated: 2026-12-01
target: 团队记忆文件系统的研究背景与问题定义
deadline: ""
project: vector-index-frontier
tags: [writing, use/agent-memory, ann/filtered]
---

# 从树形目录搜索到团队记忆的共享目录

## 1. 目录树上的两种搜索

给定查询向量 `q`、锚点 `/orion` 和 `k=2`，要找“部署和回滚的步骤”。树中每个子目录只有一个父目录；先设每个文件只有一个直接归属。TrieHI 论文把这类检索称为 **DSQ** [8, §II]。

![同一个查询只改递归标记，候选和返回结果随之变化](../attachments/fig-team-memory-dsq-modes.svg)

**图 1｜两种 DSQ。** 非递归只查 `/orion` 直接绑定的文件，所以仅返回 `handoff.md`；递归也查 `runbooks/` 和 `notes/`，示例中排在前两位的是部署和回滚手册。图中排序是手算示例。

## 2. TrieHI 位图与范围过滤

![TrieHI 目录节点的位图、递归与非递归候选，以及共享 ANN 索引](../attachments/fig-team-memory-triehi-ann.svg)

**图 2｜TrieHI 的两层索引。** 写入时，目录节点的 `Inc` 位图记录自身及全部后代的文件 ID。查询先按路径定位锚点；递归直接读 `Inc[u]`，非递归在当前单绑定假设下读 `Inc[u] − ⋃ Inc[child]`。候选掩码和 `q` 再交给同一个 ANN 执行器（论文使用 PG 或 IVF），无需给每个目录建一张向量索引 [8, §§IV–V]。图里的位串是教学表示，论文实现使用 Roaring bitmap。

![属性树、DFS 先序和 Orion 的闭区间 4 到 6](../attachments/fig-team-memory-dfs-range.svg)

**图 3｜另一条路线：DFS 编号 + 单属性范围过滤。** 从左到右先序遍历目录，进入 `/orion` 时编号为 4，离开时子树内最后一个编号是 6。每个文件携带其直接目录的编号 `parent_pre`：递归用 `4 ≤ parent_pre ≤ 6`，非递归用 `parent_pre = 4`。静态树的递归 DSQ 可因此直接调用一次单窗口 ANN [12]。

## 3. ARXIV-Dir 打破的是文件单归属

![ARXIV-Dir 每篇论文直接绑定的不同学科路径数量分布](../attachments/fig-team-memory-arxiv-memberships.svg)

**图 4｜论文可以直接归属不止一个学科。** 对发布的 `arxiv_corpus_metadata.json` 全部 **2,763,543** 篇论文，对每篇的 `categories` 去首尾斜杠后去重。**1,721,822 篇（62.30%）** 有多个直接学科归属；**873,903 篇（31.62%）** 至少有一对路径满足严格祖先–后代关系（`child.startswith(parent + "/")`）。这是**文件对象多父**，不能据此说学科目录节点也多父。数据来源：[发布仓库](https://github.com/KurtPatrickHere/dir-vector-dataset)，本地文件 SHA-256 `93a4e0db140c82a2e154274d7b80bf4e95ade0152d79a63424e02ff3b3874a0f`。

![同一篇论文直绑父目录和后代，非递归差集丢失该论文，Local 保留](../attachments/fig-team-memory-local-bitmap.svg)

**图 5｜TrieHI 要保留 `Local`。** 实际条目 `id=270` 同时直绑 `/Physics/nlin/` 与 `/Physics/nlin/nlin.SI/`。对前者做非递归查询，差集会把论文误删；每个目录额外存 `Local` bitmap 后，**递归读 `Inc`，非递归读 `Local`**。递归集合仍按 ID 取并，向量仍可只存一份。

**范围过滤要从单值改成多值或绑定表。** 同一条目的所有 `parent_pre` 都要保留。递归判定是“**存在**一个归属编号落入区间”，非递归是“**存在**一个归属编号等于锚点”。可按编号索引 `(parent_pre, doc_id)`，取到绑定后按 `doc_id` 去重，再搜索一次；若直接复用单值范围 ANN，则需索引绑定视图，且在截断至 `k` 个结果前处理重复文件。只选一个规范编号会漏掉另一处归属，用 `min/max` 把多个编号填成一整段则可能误纳中间目录。实测背景见 [[exp-20261128-dsq-triehi]]。

## 4. 研究对象：目录多父，文件版本单归属

**主问题选目录 DAG。** 新项目 Orion 在 `/orion/runbooks` 挂接 Atlas 的历史 Runbooks；两条路径指向同一个 `dir_id=C`。`deploy.md@v1` 和 `rollback.md@v1` 各只直接绑定一次，都在 `C`。它们在两个项目里都可被递归搜到，是**继承了两条可达路径**，不是文件多父。文件夹在本文中是承载作用域的目录节点，不是要向量化的文件属性。

| 结构 | 同一对象哪里多父 | 哪个操作能区分 |
| --- | --- | --- |
| ARXIV-Dir：目录树 + 文件多归属 | 同一论文直接绑定多个学科目录，学科目录各有一个父目录 | 给论文新增一个归属，只改一条文件绑定 |
| 本研究：目录 DAG + 文件版本单归属 | Runbooks 的目录节点 `C` 同时有 Atlas 和 Orion 两个父入口 | 给 Orion 挂接 `C`，一条边让整个已有子树进入递归范围；以后发布到该目录的条目也进入当前视图 |

物理存储可以仍是一棵规范目录树；查询只跟随系统认可、加入后仍无环的目录挂接边 [1, 2]。给定快照和路径，非递归查询只取锚点的直接绑定；递归查询还取所有可达目录的绑定。权限、`derived_from`、版本替代各有独立关系，不参加目录遍历。若同一 `memory_id` 有多个允许且未被替代的版本，定义对象分数为这些版本中的最高相似度，返回其对应版本；按唯一对象截取 top-k。

![历史手册可复制到两个目录，也可让 Atlas 和 Orion 共同引用一个目录](../attachments/fig-team-memory-project-paths.svg)

**图 6｜同一目录，两条项目路径。** 场景在三个需求同时存在时成立：Orion 只指定自己的项目路径查询；它要复用整套手册而无需逐文件重绑；共享手册的新发布应同时出现在两条路径的当前视图，历史快照仍可回查。只有固定材料包时，绑定不可变快照就够；只复用少量文件时，文件多归属就够；允许查询显式指定多个来源时，树加 scope 并集也能返回同一候选集。

**现有证据到哪一层。** Memorix 图 6 展示同一 Derivation 被不同 Environment 挂载；Letta 支持多个 Agent 绑定同一共享仓库；TencentDB 支持同一资产给多个 Agent。[6, 11, 15] 这些材料支持“整组经验跨项目复用”的需求，没验证本文定义的同快照多父目录及其递归 top-k；更新频率与规模需要工作负载证据。

![Orion 在私有目录追加部署版本，Atlas 原件保持不变](../attachments/fig-team-memory-project-append.svg)

**图 7｜挂接只读共享目录，更新另写。** Orion 把 `deploy.md@v2` 写到自己的 `notes/`，不改 Atlas 的 `v1`。`derived_from` 只记来源；图 9 中 `v2` 替换 `v1` 还要求 Orion 视图中有一条显式替代记录。没有替代记录时，若两个版本都可达且允许读取，两者均可进入候选；写入私有层不等于向团队发布 [3, 4]。

**最小判别用例。** Atlas 与 Orion 同属一个根。初始时 Atlas 已包含 `C`；随后 Orion 挂接 `C`，再由 Atlas 在 `C` 新发布 `healthcheck.md`，最后 Orion 解除挂接。四步中都不重绑任何已有文件。判别只看 `C` 中的共享内容，暂不加入私有替代：

| 查询或更新 | 应观察到的结果 |
| --- | --- |
| 递归查 `/orion`，对比非递归 | 挂接后，递归命中 `C` 的文件；非递归不命中，因为文件并不直接绑在 Orion。 |
| 递归查根目录 | 同一文件经 Atlas、Orion 两条路径可达，按 `memory_id` 只返回一次，不能让重复项挤占 top-k。 |
| 发布新文件、随后解除 Orion 挂接 | 发布后两边都能查到新文件；解除挂接后 Orion 查不到，Atlas 和根目录仍能查到。用子树位图直接相减会把根目录可达的文件误删。 |
| 按挂接前后的快照查 `/orion` | 可见范围随当时的边变化。只按文件时间过滤，无法恢复同一文件当时是否经 Orion 可达；有路径也不能替代读取授权。 |

先用无权限差异、单版本数据核对以上候选 ID，再单独加私有替代和授权。

## 5. 统一方案：只给规范树编号，把链接转成多范围查询

![两个实际查询：Orion 递归查询展开目录区间和嵌套文件单点；ARXIV-Dir 的祖先与后代绑定归并为一条论文结果](../attachments/fig-team-memory-link-multi-range.svg)

**图 7a｜只给规范树编号，查询时沿虚线找范围。** 实线是规范树，虚线箭头是链接，方括号是示例 DFS 编号。上半图从 Orion 出发，Runbooks 内的嵌套文件链接也会被跟随；`misc.md` 在范围外。下半图的 `id=270` 取自 ARXIV-Dir：将 `nlin.SI` 选为规范位置后，直接查 `nlin` 仍可经文件链接返回它；递归查则只返回一份。

**索引实现。** 向量只按规范文件位置存一份；链接表按源目录编号查找。递归时将新到达的目录区间入队，文件单点不再展开，最后合并相交或相邻的区间。非递归只取锚点直属文件和直属文件链接。链接解析使用同一快照；悬空链接不贡献候选 [2, 12, 13]。

**不要混用结构范围和可见范围。** 区间并集表达可达文件。若授权或版本替代依赖访问路径，要保留相应的路径上下文，不能只凭 `dir_id` 提前剪掉第二条路径。候选须在相同快照下通过 §4 的授权与版本规则；按唯一 `memory_id` 排名，链接不能多占 top-k 名额。

### 后续实验：区间碎片与更新成本

| 阶段 | 对照与判定 |
| --- | --- |
| 候选正确性 | 目录侧用 Atlas–Orion 构造嵌套挂接、菱形路径、移除挂接和历史快照；文件侧用 ARXIV-Dir 原始直接归属，覆盖祖先与后代同时绑定。用显式图遍历 / 原始绑定扫描分别生成候选 ID；任何集合差异都先修语义，不进 ANN 比较。 |
| 检索执行 | 同候选集合上做精确 top-k 作为真值。对比逐区间单窗口 ANN、主范围 iRangeGraph + 外部精确打分和 `Local/Inc` 位图过滤。固定查询、向量、距离、快照和 `k`，在相同 recall@k 下比较延迟。路径展开仅阐述，不列实验臂。 |
| 成本归因 | 在候选选择率相近时分别改变目录链接深度、共享扇入与文件归属离散度。记录合并前后区间数、范围生成与检索各自的 p95、结果不足率、额外元数据空间和挂接/解除代价。固定规范树的链接更新与改变规范树的 MOVE 分开测。 |

**待检验判断：** 少数目录链接指向大子树时，归一化后可能只剩少量区间；大量离散的文件归属可能使逐段 ANN 的调用开销超过位图过滤。若在匹配选择率与 recall 后，区间段数的变化不能解释差异，就不能把性能归因于区间碎片。当前只归档方案与实验口径，未跑实验，也不把这一归约写成已有的新颖性结论。

### 当前方案：逆拓扑合并，发布唯一邻接

**查询契约。** 目录 DAG 只参与构建和作用域解析。递归查询使用 $S_u=L_u\cup\bigcup_{c\in children(u)}S_c$，非递归查询使用 $L_u$；$L_u$ 包含直属文件链接，$c$ 包含规范子目录和目录链接。文件向量按唯一 ID 存一次。若 `Dir1 → Dir2 → Dir3` 且三者都直接绑定 `F1`，三个 `Local` 都必须含 `F1`；对 `Inc` 做父减子会误删它。当前原型固定快照，不加入路径 ACL 与版本替代。

![共享手册的直边能在 Orion 经私有文件替代，在 Atlas 不能](../attachments/fig-dag-rng-witness.svg)

**图 7b｜见证必须在当前作用域里。** `x=0, z=1, y=2` 时，`z` 能让 Orion 从 `x` 更接近 `y`，但 Atlas 看不到 `z`。在构建子图时直接按 Orion 的判定删除共享直边，会让 Atlas 的两份文件断路。

![Atlas、Orion 的临时文件图合并成唯一邻接 x:&#91;y,z\]，发布表没有掩码](../attachments/fig-dag-rng-build.svg)

**图 7c｜以 Atlas 和 Orion 为例分配全局出边。** 小作用域 `{x,y}` 先得到 `x→y`；Orion 的候选 `x→z` 若无合法几何见证且还有预算，也保留。右侧是同一份邻接。临时子图只服务候选生成，发布后不保留；索引中没有目录 ID、分视图邻接或边掩码。向量边可成环，不必顺目录下行。

![同一个 Orion 查询从 x 展开唯一邻接，打分 y 和 z；对照展示范围搜索和逐子图搜索](../attachments/fig-dag-rng-query.svg)

**图 7d｜Orion 查询从 `x` 一跳触达共享手册。** 手算例固定入口 `x`，查询 `q=8.1、k=1`；读 `Adj[x]=[y,z]`，两个端点都在 Orion 的允许集，打分后 `y` 排在 `z` 前。Atlas 递归查同一行时允许 `y`、拒绝 `z`。若遇到指向 Atlas 私有文件 `8.05` 的边，Orion 在打分前拒绝该端点。图中距离为欧氏距离，原型用 squared L2 排名；轨迹不是延迟实测。

#### 建索引伪代码

```text
BUILD(directory_DAG, direct_bindings, vectors, M, efConstruction, α, seed):
    L, S ← 直属位图和逆拓扑可达并集
    entry[A] ← 用固定种子分层抽样，选离样本均值最近的样本；空集无入口
    按目录并行：
        temp[L[u]] ← hnswlib 的第 0 层邻居，再按距离与 ID 做 α-RNG 剪枝，最多 M 条
    for u in reverse_topological_order:
        if u 无子目录: 复用 temp[L[u]] 作为 temp[S[u]]; continue
        groups ← 非空 L[u] 及非空 S[c]
        for x in S[u]:
            inherited ← x 所在各组的临时邻接并集
            near ← 以各组入口和 inherited 为种子，在组内邻接上运行一条共享 beam
                   查询向量为 x，排除 x，beam 宽度为 efConstruction
            temp[S[u],x] ← α-RNG_PRUNE(inherited ∪ near, M)

    for x in file_ids:
        picked ← []
        demands[y] ← 临时邻接中提供 x→y 的全部作用域
        for A in 非空临时行的作用域，按 (作用域大小, 作用域 ID) 升序:
            if 任一 picked 端点属于 A: continue
            if |picked| == M: 记录 exit_budget_misses; continue
            picked.append(temp[A,x] 的第一条边的目标)
        for y in 未选目标，按 (D(x,y), y) 升序:
            if |picked| == M: 累加 |demands[y]| 到 budget_unchecked_pairs; continue
            W ← {z ∈ picked : D(z,y) < D(x,y) 且 α²·D(z,y) ≤ D(x,y)}
            if 有 A ∈ demands[y] 使 W ∩ A 为空: picked.append(y)
        append picked to global_CSR[x]
    发布 vectors + global_CSR；丢弃临时文件图
```

`D` 是 squared L2。不同来源作用域可以由不同的已选端点见证；`picked` 中的边不必由被覆盖的作用域提出，只要目标端点属于该作用域，运行时就能走。临时剪枝和发布剪枝分别受限；`efConstruction` 控制父级共享队列宽度，不包括额外并入的继承候选。查询侧目录元数据由外部保管，可缓存 `(allowed bitmap, entry)`，不进入图结构。

#### 查询伪代码

```text
SEARCH(graph, q, allowed, entry, k, beam):
    if k == 0 or allowed 为空: return []
    require entry ∈ allowed
    seen ← {}
    best ← 容量 max(k, beam) 的大顶堆，按 (D(q,id), id) 排序
    frontier ← 同序的小顶堆
    OFFER(entry)
    while frontier 非空且 min(frontier) ≤ max(best):
        x ← pop_min(frontier)
        for y in global_CSR[x]:
            if y ∈ allowed: OFFER(y)
    return best 中最靠前的至多 k 个唯一 ID

OFFER(y):
    if y ∈ seen: return
    seen.add(y)
    key ← (D(q,y), y)
    if best 未满 or key < max(best):
        push key into frontier and best；best 超容量时弹出最差项
```

递归与非递归只差 `allowed` 和 `entry`。原型在查询中不展开目录、不建边、不切换作用域，也没有小集合精确扫或不足 `k` 时的补扫。精确打分只用于实验真值。

#### 能保证什么

- **出度和过滤。** 物理出度不超过 `M`；只有允许集内的向量会打分或展开。同一向量在任何作用域都读同一行。父视图与独立图不再有逐边等价性。
- **条件导航。** 若在某作用域内，每对 `x≠y` 都有直边或至少一个合法首跳使到库内目标 `y` 的距离严格下降，则有限步可达 `y`。这一前提要求覆盖全部点对；工程版只检查临时邻接提出的边，且预算耗尽后的候选不会检查，不由此推出 top-k 召回或概率保证。
- **预算下界。** 若有 `M+1` 个合法作用域分别只包含 `{x,yᵢ}`，固定从 `x` 开始又禁止越界导航，要在每个作用域都能到达 `yᵢ`，就必须为 `x` 保留 `M+1` 条不同出边。一条合法出口也不保证较大作用域连通。核心取舍是有限全局出度怎样分配给不同作用域的后续路由。

#### 对照与实测

| 对照 | 当前方案的结构差异与待测项 |
| --- | --- |
| 独立作用域图或带掩码边表 | 发布邻接不随作用域分表，每个源点最多读取 `M` 条边；代价是预算竞争可能破坏某个作用域的路由。需同时看召回、发布字节与合法边占比。 |
| 主范围 iRangeGraph + 外部精确打分 | 若导航成功，可在同一队列中跨主范围和零散候选，不必先打分所有外部 ID；需在相同召回下检验实际打分数和延迟。 |
| 逐子图查询后合并 | 查询仅启动一次，由离线补出的跨组边连接分支；若这些边在发布时被裁掉，单入口会漏分支。 |
| 目录路径展开 | 只作理论对照（见图 8），不实现、不做节点拷贝实验。 |

**文献定位。** [iRangeGraph §3.2.2](https://arxiv.org/html/2409.02571#S3.SS2.SSS2) 提供子段邻居复用与跨段补候选的参照；[RNSG §3–4](https://arxiv.org/html/2603.12913v2#S3) 的区间见证条件不能直接迁移到重叠 DAG 作用域；[Filtered-DiskANN §3–4](https://harsha-simhadri.org/pubs/Filtered-DiskANN23.pdf) 已做逐标签拼图和带标签的剪枝，适合作近邻对照。这里待检验的机制是：逆拓扑生成候选，在**同一物理度预算**内，先分配窄作用域出口，再用合法见证决定剩余边。当前不主张新颖性已经成立。

**当前证据。** [C++ 构建与发布](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/cpp/src/index.cpp) · [查询实现](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/cpp/src/search.cpp) · [12k 原始结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/runs/sift-dag-cpp-single-12k.json) · [SIFT10M 全量日志](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/sift_dag_recall/runs/sift-dag-cpp-single-sift10m.log)。

冒烟实验使用 SIFT10M 前 12,000 个向量、400 个目录、119 条目录链接、12 条递归查询，`seed=20261201`、`M=64`、`efConstruction=200`、`beam=128`、`k=100`。平均 recall@100 为 **28.69%**，12 条查询均有漏解；单线程 **7,805 QPS** 是这 12 条查询的观测值，不能当作全量吞吐或等召回对照。`exit_budget_misses=0`，但 **4,290,645** 个「边–来源作用域」候选因度预算耗尽未做见证检查；该计数不是漏解数，也不单独证明归因。全量运行已载入 1,000 万条向量和 100 条查询；本次更新时未取得全量指标。

**下一项判别。** 在同一入口检查允许集诱导子图中真值点是否可达，再对可达但没返回的真值检查实际 beam 路径。这样可以区分全局裁边导致的结构性漏解与有限队列导致的漏解，再决定是否改变出边分配。

### 仅作理论对照：先展开路径，再复用单区间查询

![一个共享目录 C 展开成两条路径上的节点副本，DFS 分别编号为 3 和 5](../attachments/fig-team-memory-dag-unfolding.svg)

**图 8｜复制路径节点，再编号。** 从根沿每条路径展开，共享目录 `C` 变成 `C@Atlas` 和 `C@Orion`，编号分别是 **3** 和 **5**，仍引用同一批文件 ID。Orion 子树因此又成为 `[4,6]`，可以复用图 3 的范围过滤，也可以直接在展开树上用 TrieHI。若锚点是一条路径，查对应的单个副本；若按 `dir_id` 查询其全部路径视图，则需覆盖所有匹配副本，并应用各自的可见性规则。向量按稳定文件版本存储，不必随路径复制；需要复制的是路径节点和绑定引用。

![Orion 的部署与回滚查询在链接前、链接后和追加后的结果](../attachments/fig-team-memory-project-search.svg)

**图 9｜同一查询在不同快照下的结果。** 链接前范围为空；链接后返回 Atlas 的部署与回滚文件；Orion 写入私有 `v2` 并在自己的视图明确替代 `v1` 后，只将部署项换成 Orion 版。检索遵守 §4 的可达性、授权和对象排名定义。这个手算例未在 `/orion` 根下放 `handoff.md`。

展开树的代价随**可达路径数**增长，共享子树嵌套时可能远多于原节点数。另一条基线是在原图上只遍历一次每个可达目录、按 ID 合并 `Local`，或物化 `Inc`；还可给原图做多区间过滤 [13, 14]。这些方案应使用同一允许集和排序规则对比。删边时若仍有另一条路径到 `C`，祖先的 `Inc` 不能直接减去 `Inc[C]`。若权限或覆盖随路径变化，缓存最终可见版本时也不能只用裸 `dir_id`。

Claude、Letta 和 Memorix 提供共享材料或固定视图的参照 [5, 6, 11]；OpenViking、Redis 和 AWS 提供树状路径或 namespace 搜索的参照 [7–10]。这些接口不等于已经实现了上述多路径与历史版本联合检索。见 [[filesystem-agent-memory]] 与 [[directory-scope-filtering]]。

## 6. 工业对照：TencentDB 的团队级记忆中心

![Atlas 团队在 Memory Hub 集中管理同一批资产，并为开发和评审 Agent 配置不同的记忆](../attachments/fig-team-memory-tencentdb-assets.svg)

**图 10｜团队共用记忆中心，Agent 按角色取用。** TencentDB 将 Chat Memory、Skill、LLM-Wiki、CodeGraph 注册为团队记忆资产，由 Memory Hub 集中管理所有者、版本、可见性和绑定。以 Atlas 为例，部署 Wiki 可供开发与评审共用，发布 Skill 可只绑定给开发 Agent；中心先按身份和授权确定候选范围，再按当前查询检索 [15]。

| 可见性 | 在 Atlas 发布场景中的含义 |
| --- | --- |
| `private` | 私人排障笔记只对 owner 开放。其他人即使是团队 admin，也在进入 ACL 检查之前被拒绝。按所查实现，共享应先调整可见性；仅新增 ACL 不会放行。`canBindAsset` 只允许同团队、同 owner 的 Agent 绑定。 |
| `team` | 部署 Wiki 默认团队成员可读、owner / admin 可写；普通成员如需写入，可走显式 ACL。同团队 Agent 符合绑定资格，不意味着系统已把 Wiki 自动绑定给每个 Agent。 |
| `restricted` | 事故复盘仅向指定对象开放：对非 owner、非 admin 的团队成员，跳过角色默认权限，必须有匹配该操作的 `allow` ACL。ACL 主体可以是 `user`、`team_role` 或 `agent`；后者须提供匹配的 Agent ID。owner 和 admin 的默认权限仍生效。 |
| `agent` | 发布 Skill 可以定向装备给开发 Agent。`canBindAsset` 校验同团队，具体装备给谁由绑定记录确定；资产标签本身不会强制只能绑定一个 Agent，也不等于其他团队成员不能通过用户权限接口读取。 |

表中区分 `checkPermission`（谁能读、写、分配或分享）与 `canBindAsset`（资产能否绑定给该 Agent）。它聚焦团队记忆共享；同一源码还处理 `task` 范围 [15, 16]。

**对目录检索的启发：把授权与路径范围分开。** 从 `/orion` 递归查 Atlas Runbooks 时，目录边决定文件是否可达，授权规则决定当前调用主体能否使用它。在草稿的查询模型里，只有两项都满足的版本才能进入候选。TencentDB 提供了团队级资产治理的实例；已核对的材料未说明其支持多父目录递归检索或按路径、快照选择版本。

检索链路、后端索引选择及相关论文的证据边界见 [[tencentdb-agent-memory]]。

## 参考文献与产品文档

1. Bohrium SciencePedia. [无环图目录系统](https://www.bohrium.com/sciencepedia/feynman/introduction_to_operating_systems_undergraduate-acyclic-graph_directory_systems)。教学背景。
2. Linux man-pages. [`link(2)`](https://man7.org/linux/man-pages/man2/link.2.html)；[`symlink(7)`](https://man7.org/linux/man-pages/man7/symlink.7.html)。引用平台行为以手册为准。
3. Zhong et al. [*Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems*](https://doi.org/10.1145/3830418.3843858). SOSP 2026，§§3–5、8。[[zhong-2026-yolofs]]。
4. Margalit et al. [*Governed Shared Memory for Multi-Agent LLM Systems*](https://arxiv.org/abs/2606.24535v1). arXiv, 2026，§§3–7。[[margalit-2026-governed-shared-memory]]。
5. Anthropic. [Using agent memory](https://platform.claude.com/docs/en/managed-agents/memory)；[自托管 sandbox 的冲突规则](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-memory#conflicts)。产品文档。
6. Letta. [MemFS](https://docs.letta.com/concepts/memfs)；[Shared memory](https://docs.letta.com/concepts/shared-memory)。产品文档。
7. OpenViking. [Memory API](https://docs.openviking.ai/en/api/16-memory)；[Memory Schema YAML](https://docs.openviking.ai/en/guides/10-prompt-guide#memory-schema-yaml)；[Context Layers](https://docs.openviking.ai/en/concepts/03-context-layers)。当前产品文档，不等同于论文运行版本。
8. Wang et al. [*Directory-Aware Query and Maintenance in Vector Databases*](https://arxiv.org/html/2606.16903). arXiv, 2026，§§III–V。[[wang-2026-directory-aware]]。
9. Redis. [Agent Memory Namespaces](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/namespaces)。产品文档。
10. AWS. [AgentCore Memory organization](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-organization.html)；[RetrieveMemoryRecords](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_RetrieveMemoryRecords.html)。产品文档。
11. Zhang et al. [*Memorix: Managing Memory Selections for AI Agents*](https://arxiv.org/html/2611.00060v1#S4). arXiv, 2026，§4。[[zhang-2026-memorix]]。
12. Engels et al. [*Approximate Nearest Neighbor Search with Window Filters*](https://proceedings.mlr.press/v235/engels24a.html). ICML 2024；窗口定义与树框架见正式摘要。
13. Agrawal, Borgida, and Jagadish. [*Efficient Management of Transitive Relationships in Large Data and Knowledge Bases*](https://doi.org/10.1145/66926.66950). SIGMOD 1989；区间编码用途据公开摘要。[[agrawal-1989-transitive-relationships]]。
14. Ye, Yan, and Lo. [*Compass: General Filtered Search across Vector and Structured Data*](https://arxiv.org/html/2510.27141v4). arXiv, 2025，§§2.1、5.4。
15. Tencent Cloud. [Team Memory 发布说明](https://www.tencentcloud.com/dynamic/news-details/101465)；[TencentDB Agent Memory 技术架构](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/README.md#technical-implementation)；同提交的[资产权限与绑定](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/metadata/service/permission-checker.ts)和[对话记忆关系](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryPanel/src/panel/domain/chat-memory-governance.ts)。
16. 锤同学。[彻底弄懂 TencentDB Agent Memory 5：团队治理与 ACL](https://zhuanlan.zhihu.com/p/2071294495006762536)，2026。二手解读；绑定与权限语义以官方仓库为准。

关联项目：[[vector-index-frontier]]。
