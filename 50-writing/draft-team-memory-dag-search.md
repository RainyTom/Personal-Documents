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

### 候选方案：逆拓扑合并目录内的导航图

**我的判断：** 先把研究目标定为：从查询目录自己的入口出发，用一张可跨越多层目录的向量图搜索，但在打分前就排除不可达文件。**可以从 Orion 的一个子目录跳到 Orion 的另一个子目录；不能因为共享的 Runbooks 也属于 Atlas，就继续走到 Atlas 的私有目录。** 限制来自最初的查询锚点，不来自当前向量点的规范父目录。目录边有向且无环；向量边可以双向、单向或成环。把向量边全都朝目录树下方定向，会让已经进入一个分支的搜索无法返回它的兄弟分支。

**输入与查询。** 先做静态、无路径权限差异的快照。把文件视作带唯一向量的一元叶目录；内部目录只持索引，不假设它自带向量。若内部节点也有正文，用其唯一 payload 叶表示。非递归作用域 $L_u$ 是直属文件（含直属文件链接）；递归作用域 $S_u=L_u\cup\bigcup_{c}S_c$，其中 $c$ 包括规范子目录和被链接的子目录。返回唯一文件 ID。对 `Dir1 → Dir2 → Dir3 → F1`，若前两者各自也直链 `F1`，三个 `Local` 都含它；`Inc[Dir1] − Inc[Dir2]` 错删它。两种基线如何保证相同语义，见 [[directory-scope-filtering]]。

![共享手册中相同的两份文件，在 Orion 可用私有追加版中转，在 Atlas 必须保留直达边](../attachments/fig-dag-rng-witness.svg)

**图 7b｜剪边的作用域。** 取一维手算例 `x=0, z=1, y=2`。`z` 能让从 `x` 到 `y` 的下一跳更接近 `y`，但 Atlas 看不到 `z`。若在共享子图里原地删除 `x→y`，Atlas 的两个文件之间就断路。反过来，永远保留每个父目录的全部边虽能避免这次断路，却可能让高度共享的文件积累大量邻居。

![从输入目录 DAG 到带作用域掩码的向量边](../attachments/fig-dag-rng-build.svg)

**图 7c｜建索引。** 共享 Runbooks 只建一次；Orion 新增私有目录 P，得到在其视图中可替代 `x→y` 的 `z`。边表中的一条有向边只存一份，按查询视图激活。此图与图 7d 使用同一个坐标例（`x=0,z=7,y=8`），与图 7b 的最小反例是不同实例。

![同一个 Orion 查询在合并导航图、iRangeGraph 和逐子图上的执行轨迹](../attachments/fig-dag-rng-query.svg)

**图 7d｜从查询入口跨分支导航。** 为演示跨组路径，固定诊断入口 `x`（默认均值入口在此例会选 `z`）。递归查 Orion 时，`x→z→y` 对库外查询 `q=8.1` 的距离依次为 `8.1、1.1、0.1`；取 $\alpha=2$、$B\ge2$，不在小集合分支短路。`z` 是 Orion 私有分支里的桥，`y` 要经挂接才能到达。Atlas 私有文件 `8.05` 虽比 `y` 更近，也不会打分。非递归查 Orion 若无直属文件则直接返回空。图中的 `k=1` 只用于演示，小例不证明耗时更低。

**拟研究的机制：用多见证覆盖压缩父视图的剪枝决策。** 保留共享的物理边表，每条有向边 `e=(x,y)` 只存一次，再配激活掩码 `M(e)`；同一张目录分别有 `local`、`rec` 两个视图 ID。不要用 `含 x 的视图 ∩ 含 y 的视图` 当激活掩码：那只能判断端点合法，不能判定一条边是否已经有可走替代。对同一个候选边，多个已激活的首跳 `x→z_i` 可以共同覆盖待处理视图，每个视图由其中任一首跳见证即可。比如 `A/B/C` 都有 `x、y`，见证 `z₁` 只在 `A/B` 可走，`z₂` 只在 `B/C` 可走，二者并起来就能覆盖三个视图，无需找一个全局见证。**逆拓扑提供候选，跨作用域见证覆盖决定怎么共享物理边。** 仅把已有图取并、按目录打标签或给每目录存独立图都不是本研究的主张。

**数据结构与确定性。** 输入为目录包含边、目录挂接边、文件绑定与 `(file_id, vector)`；先验证目录 DAG、统一稳定 ID、去重边和文件绑定。对每个视图存候选集合（原型用 Roaring）、入口 `entry` 与选中的文件级邻接。最终发布 `(source_id, target_id, mask_ref)`，相同位图可驻留共用；查询按 `source_id` 定位邻接，并检查掩码后再读向量。向量只存一份。初版固定快照、度预算、入口和随机种子；不同视图的出边预算分别计数，物理邻接长度可能显著大于单视图度数。空集合不建入口；小集合直接打分，仍可作为构建父图的候选来源。

#### 建索引伪代码

```text
BUILD(dirs, dir_edges, direct_file_bindings, vectors, α, B, C, small, seed):
    topo ← topological_order_or_reject_cycle(dirs, dir_edges)
    for u in reverse(topo):
        L[u] ← unique(direct_file_bindings[u])
        S[u] ← L[u] ∪ union(S[c] for c in children(u))
        groups ← distinct nonempty views [local(u), rec(c) for c in children(u)]
        for mode, scope in [(local, L[u]), (rec, S[u])]:
            a ← (u, mode)
            entry[a] ← nearest data point to mean(scope), or NONE
            for x in scope when |scope| > small:
                if mode == local:
                    Cand[a,x] ← bounded ANN construction pool in L[u]
                else:
                    Cand[a,x] ← union of active child neighbors of x
                    for g in groups:
                        Cand[a,x] ∪= top-C CROSS_SEARCH(g, vectors[x], exclude=x)
                Cand[a,x] ← unique(Cand[a,x]) ∩ (scope − {x})
                TEMP_ADJ[a,x] ← per-view PRUNE(x, Cand[a,x], α, B)

    # 第二遍：保留首遍的候选；重算相同决策并共享边与见证检查。
    for each source x:
        count[a] ← 0 for candidate-bearing views a
        for y in union_a Cand[a,x], ordered by (d(x,y), file_id(y)):
            T ← {a : y ∈ Cand[a,x]}
            Cover ← empty mask
            for previously active (x,z) with d(z,y) < d(x,y)
                    and α·d(z,y) ≤ d(x,y):
                Cover ← Cover ∪ M(x,z)
            Need ← T − Cover
            M(x,y) ← {a ∈ Need : count[a] < B}
            log uncertified drops in Need − M(x,y)
            increment count[a] for a ∈ M(x,y)
            store (x,y,M(x,y)) only if M(x,y) is nonempty
    return vectors, view scopes, entries, masked edge table
```

`PRUNE` 按同样的 `(距离, ID)` 次序、严格距离条件和度预算运行。`CROSS_SEARCH` 在已构建的单个视图中做 beam，若它是小视图就精确扫；候选池 size `C` 和局部图构建预算都要落进配置。第一遍先用简单的 per-view 邻接构建父候选，第二遍只压缩输出，不改变选择，便于建立等价性对照；临时邻接和候选池都计入构建峰值，发布后不保留。高扇出和重叠严重时，首遍跨组搜索可能成为主耗时；本设计不声称相对每作用域独立建图有普适构建加速。

#### 查询伪代码

```text
SEARCH(index, q, u, recursive, k, beam):
    a ← (resolve(u), rec if recursive else local)
    scope ← scope[a]
    m ← min(k, |scope|)
    if m == 0: return []
    if |scope| ≤ small: return EXACT_TOP_M(q, scope, m)
    seen ← empty set
    best ← bounded max-heap of capacity max(beam, m), ordered by (d(q,x), id(x))
    todo ← min-heap of unexpanded accepted candidates with the same ordering
    OFFER(entry[a])
    while todo is not empty:
        x ← pop_min(todo)
        if x is no longer in best: continue
        for (x,y,mask) in adjacency[x]:
            if a ∈ mask: OFFER(y)
    return best's first m in sorted order

    OFFER(y):
        if y not in scope or y in seen: return
        add y to seen
        key ← (d(q,y), file_id(y))
        if best has room or key < worst(best):
            insert y into best (evict worst if full)
            push y into todo
```

入口始终取自查询视图，`OFFER` 在碰向量前查成员，且每个点只打分一次。`beam` 有限时，图搜索即使返回满 `m` 条也不代表精确；连通性由小图验证，随机重启和精确补扫另报开销。首版不在搜索过程中切换作用域或沿目录边逐层下钻。

#### 理论：把“相同导航”与“更少工作”拆开证明

**掩码等价命题。** 固定每个视图的候选池、候选排序、$\alpha$ 和独立的度预算 $B$。对给定源点，从近到远处理候选作归纳：处理 `y` 前，`M(x,z)` 在视图 `a` 上为真，当且仅当独立 `PRUNE(a,x)` 已保留 `x→z`。因此 `Cover` 投影到 `a` 后恰等于该次独立剪枝存在见证；`Need` 和该视图剩余度预算给出同一 keep/drop 决策。结论：**压缩图和独立存储逐视图图拥有完全相同的激活邻接**。在相同入口、距离、tie-break 和 beam 下，搜索轨迹与结果也相同；如果实现邻接枚举顺序不同，需要统一成上述排序。此结论不要求候选池完备，也不把未见证截断当成理论安全。

**理想导航。** 若候选为作用域内所有不同点且无度截断，每个被删的 `x→y` 都有激活的 `x→z` 使 $d(z,y)<d(x,y)$。固定任何库内目标 `y`，每一步都能从保持合法的点严格下降，有限次内到达 `y`。当 $\alpha>1$ 且不同向量距离为正，选择对 `y` 最接近的邻居时，非直达每步至多剩前一步距离的 $1/\alpha$；从初始距离 $D$ 降到小于最小正间隔 $\Delta_y$ 后，只可能已到达 `y`，因此跳数至多 $\lfloor\log_\alpha(D/\Delta_y)\rfloor+1$。这个界针对**已知库内目标**且使用完整候选；它不给任意库外查询的有限 beam 保召回。重复向量仍按唯一 ID 排名；几何跳数界不覆盖零距离同点。

**库外查询的可证边界。** 若同一理想图满足 $\alpha>1$，使用真实欧氏距离而不是 squared L2，贪心走到相对查询 $q$ 没有更近出邻居的点 $p$。设 $y$ 是真最近邻；若没有直边，就有 $d(z,y)\le d(p,y)/\alpha$ 的见证。由停止条件和三角不等式，$d(p,q)\le d(z,q)\le (d(p,q)+d(q,y))/\alpha+d(q,y)$，故 $d(p,q)\le(\alpha+1)/(\alpha-1)\cdot d(q,y)$；有直边时停止条件已给出最优距离。这是理想图对 **1‑NN 距离**的近似界，不是工程版 top-k 的概率界。若固定图、查询和 beam，范围内 $n$ 个入口中有 $b$ 个能单独找全 top-k，则独立均匀有放回重启 $r$ 次后仍漏至少一个的概率至多 $(1-b/n)^r$；$b$ 可能为零，不能拿重复入口、共享 beam 或估计值冒充保证。确定性无漏需要另对剩余合法文件精确补扫，最坏扫描全范围。

**处理成本。** 对固定 `x`，同一个满足候选次序的 `(z,y)` 距离测试在共享遍中只做一次，再通过位图并集更新覆盖。独立遍可能在多个视图中重复做同一测试，也可能较早短路；因此只比较实际测试数，不宣称共享遍一定更快。由于首版已有逐视图临时遍，不能把第二遍的共享距离计算记成端到端构建加速。

**可证的资源差异与工程代价。**

| 对照 | 在什么条件下有结构性收益 | 不作何种承诺 |
|---|---|---|
| 每视图各存一张图 | 激活图完全相同。若边 `e` 在 $m_e$ 个视图可用，独立存储写 $m_e$ 份边记录；共享边表只写一份边记录再付掩码开销。只有全部掩码加索引的字节小于去掉的重复边字节才省内存。 | 共享表按源点扫描可能读到更多未激活边；必须分别计邻接扫描和向量打分。 |
| iRangeGraph 多范围，或主范围 + 外部精确打分 | 后一种按定义要打分全部 $|E|$ 个离散候选；若共享 beam 在等召回下只打分 $d_E<|E|$ 个外部文件，则外部分支少做 $|E|-d_E$ 次距离计算。逐范围基线需要为每个非空段执行搜索或扫描；合并图查询固定一个 frontier。 | 图的总距离计算还包括主范围内访问；少做外部打分不推出端到端更快。单连续范围可能仍由 iRangeGraph 占优。 |
| 子视图各自查，再合并 | 若成功路径有父级补出的跨分支边，就能用同一个 frontier 扩展多个子视图，且共享文件只打分一次；逐视图结果也可全局缓存距离，因此主要比较多队列成本与按组必查成本。 | 不保证所有查询都用得上捷径；没有跨组边时，合并的不连通组件可能必须独立启动。 |
| 目录展开后复制节点 | 只作理论对照：路径数会决定复制对象的数量。例：连续 $h$ 个菱形，每层分两路后汇合，只有 $O(h)$ 个目录，末端却有 $2^h$ 条根路径。用 DAG 引用可以避免此类按路径复制。 | **不实现、不运行节点拷贝实验**；也不将其开销当作实测数据。独立视图的边数仍可能很大。 |

**新颖性边界。** [Filtered-DiskANN §3–4](https://harsha-simhadri.org/pubs/Filtered-DiskANN23.pdf) 已做过逐标签图拼接，以及按标签集合约束的 `FilteredRobustPrune`；不能把“标签参与剪枝”当创新。[UNG](https://doi.org/10.1145/3698822) 的标签导航也是近邻路线。这里要检验的是：**重叠且可继承的目录作用域上，通过多个首跳掩码覆盖保留必要边，并与独立父视图的导航严格等价**。比单一全局见证更灵活；是否省空间并改善等召回的查询成本有待实验。StitchedVamana 要用同一套 `local/rec` 作用域 ID 作文件标签纳入近邻对照；不拿缺乏过滤语义的全局图作唯一基线。现阶段不声称首创。


#### 与现有工作的分界

| 已核对的工作 | 能借用什么 | DAG 仍需解决什么 |
|---|---|---|
| [iRangeGraph §3.2.2](https://arxiv.org/html/2409.02571#S3.SS2.SSS2) | 对含源点的子段复用邻居，向另一子段搜索候选，再做 RNG 剪枝。 | 两个子段互斥，而 DAG 子作用域可重叠并有多个父视图；不可把父剪枝写回共享子图。 |
| [RNSG §3，定理 3.4、3.6；§4](https://arxiv.org/html/2603.12913v2#S3) | 理想 RRNG 要求剪边见证在属性序上位于两端之间，从而在连续区间内仍合法；工程版 RNSG 只检查有限候选。 | DAG 没有保证见证可见的单一属性序；图 7b 是反例。应检查作用域中的见证，而非借用原文的区间遗传性定理。 |
| [FGIM，方法概述](https://arxiv.org/html/2603.21710v2) | 以跨图查询补充邻居候选，再把合并后的近邻结构转为可搜索图。 | 应作“普通图合并”对照；合成一张图本身没有解决多个锚点需同时保留不同路由的问题。 |
| [Navigable Graphs for High-Dimensional Nearest Neighbor Search，§1.2–1.3](https://arxiv.org/html/2405.18680#S1.SS2) | 区分任意库内目标的贪心可导航性与库外查询的近似检索；给出高维实例上的稀疏性限制。 | 不从短路径、固定度数或随机入口直接推出外部查询的高召回。 |

**决定性实验（未运行）。** 先在共享 Runbooks 的受控 DAG 上复现单见证失效与多见证覆盖；以穷举的独立图核对掩码投影、库内目标的下降路径和越界打分。再固定向量与目录作用域，增加共享扇入和分支重叠，比较逐视图独立同构图、StitchedVamana（作用域 ID 作标签）、子图边直接取并、iRangeGraph 主范围 + 外部精确打分及 `Local/Inc` + 过滤 ANN。用库外查询和合法集合内精确 top-k 作真值。预先设定判据：共享图相对逐视图独立同构图至少少 20% 发布图字节，且同参数轨迹相同；相对 iRangeGraph 只在匹配 recall@10 和内存后检验 p95，若未降低至少 10%，不宣称端到端优势。两个百分比是实验决策阈值，不是结果。单列位图字节、物理邻接扫描数、跨组探测和构建峰值。ARXIV-Dir 单独验证真实文件多归属；内部目录共享用受控 DAG。**不做节点拷贝实验。**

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
