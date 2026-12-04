---
type: writing
status: draft
created: 2026-12-02
updated: 2026-12-04
target: DAGScope 最终研究方案：目录约束下的单图向量检索
deadline: "2026-12-02"
project: vector-index-frontier
tags: [writing, ann/filtered, use/agent-memory]
---

# DAGScope：目录可达性约束下的单图近似最近邻搜索

**摘要。** 树形文件系统以唯一路径组织目录；引入目录链接与文件多重绑定后，同一对象可从多个项目入口到达。本文将这类检索建模为目录可达性谓词下的 Top-$k$ 向量搜索。DAGScope 以精确成员位图约束一次全局图导航：离线采用**作用域感知图合并**与**见证约束等出度换边**，在线采用**作用域内多入口束搜索**。换边保留静态目录作用域中底图的原有合法可达性；有限束的召回由实验衡量。在 SIFT1M 的 100,000 向量前缀上，40 条配对查询达到平均 Recall@100 ≥99.8% 时，本方案为 8,206 QPS，iRangeGraph 逐区间适配器为 2,484 QPS（§6.1）。SIFT10M 上尚无完整 iRangeGraph 对照。

项目：[[vector-index-frontier]]。淘汰路线、消融、停跑记录和旧版汇报原文见 [[draft-dag-scope-ann-failures]]。

## 1. 背景、问题定义与研究动机

### 1.1 问题背景与搜索问题的定义

文件系统把存储对象组织在目录命名空间里。传统树形模型中，非根目录有唯一父节点；若每个文件也只绑定一次，根到文件只有一条路径。现实的共享文件系统打破这两条假设，出现两类独立的共享：**目录多重绑定**（目录链接，一个目录可从多个父目录进入，形成 DAG 但不允许环）与**文件多重绑定**（同一文件登记在多个目录下）。本文讨论逻辑目录访问关系，不把带环的文件系统视作 DAG。

形式化地，设目录命名空间为 $H=(U,E_H)$，边由父目录指向可进入的子目录；文件绑定为关系 $\mathcal R\subseteq U\times X$，$X$ 是唯一文件 ID 集。定义直属集合 $L_u=\{x:(u,x)\in\mathcal R\}$，递归集合 $S_u=L_u\cup\bigcup_{(u,v)\in E_H}S_v$。集合按文件 ID 去重。令查询标志 $r=0$ 时取 $S=L_u$，$r=1$ 时取 $S=S_u$；目录约束即谓词 $P_{u,r}(x)=\mathbf 1[x\in S]$。

例如两个研究项目共享一批显微图像，各自还保留独立样本。给定一张待比对的图像，研究者只希望从当前项目及其关联子目录中找相似样本。一个文件可同时属于两个查询范围，但在一次查询中只返回一次。文件与查询使用同一向量表示；本文按平方欧氏距离 $D(q,x)=\sum_j(q_j-x_j)^2$ 排序。

![图 1：同一批文件在向量空间中的位置和目录绑定](../attachments/fig-dagscope-file-scope-primer.svg)

**图 1｜同一查询，两个目录，两组答案。** 两个项目共享 C；`x` 在 B、C 均有直接绑定。位序为 `x,p,y,z,b`，`z` 只在 A 的递归范围内。坐标与邻接仅用于手算。

输入为 $(q,u,\text{是否递归},k)$。令 $S$ 为选定的合法集合（$L_u$ 或 $S_u$）。**精确 Top-$k$** 指把 $S$ 内全部文件按 $(D(q,x),\mathrm{ID}(x))$ 从小到大排列，取前 $\min(k,|S|)$ 项；距离相同取编号较小者，空集返回空。**近似近邻搜索**（ANN）允许漏掉部分精确答案，以减少算距，但不允许返回范围外的文件。

图 1 中 $q=(6,2)$，到 `x,p,y,z,b` 的平方距离分别为 `40,26,4,2,45`。递归查 A 的精确 Top-2 是 **`z,y`**；递归查 B 是 **`y,p`**；只查 B 的直属文件则是 **`x,b`**。改变的是谓词，不是距离。后续小节按"目录集合如何解析、向量搜索如何执行"两条线梳理已有解法。

### 1.2 已有解法一：TrieHI 在树形目录上先解析集合

[Wang 等，§IV](https://arxiv.org/html/2606.16903v1) 把后代文件的聚合位图 `Inc` 物化在目录 trie 节点。递归查询沿唯一路径定位节点，读取聚合集合，再将约束交给底层向量执行器；TrieHI 本身不决定图搜索的入口或跨目录边。

![TrieHI 树形目录解法框架](../attachments/fig-dagscope-triehi-tree.svg)

**图 2｜树形目录上的 TrieHI 框架。** 左侧是单父目录树；每个节点物化其子树内全部文件的位图。递归查询沿路径定位节点，读出 `Inc(u)`，交给向量执行器在候选上算距排序。红色标注是框架的缺口：它给出"哪些文件合法"，不给出跨目录的向量导航图；执行器如何在该集合上做近邻搜索由系统另行决定。

### 1.3 迁移到 DAG：需要哪些结构调整

DAG 引入多父目录后，聚合位图不能照搬单父 trie 的维护方式，需要三处调整。其一，递归并集要按**逆拓扑序**逐层重算，子目录先于父目录，一个目录被多条路径共享时并集只做一次。其二，节点不再有唯一祖先链，单父增量维护失效。其三，也是正确性问题：不能用 `Inc(u) − ⋃ Inc(child)` 恢复直属资格。当文件 `x` 同时直接绑定目录 `u` 和它的某个子目录时，差集会把 `x` 从 `u` 的直属集合中误删，故直属集合 $L_u$ 与递归集合 $S_u$ 必须分开保存、各自维护。

![TrieHI 迁移到 DAG 的结构调整](../attachments/fig-dagscope-triehi-dag.svg)

**图 3｜DAG 上的调整与差集陷阱。** (a) 多父共享使递归集合沿逆拓扑序逐层并集重算；(b) 文件 `x` 同时绑定 B 与其子目录 C 时，`S(B) − L(C)` 会丢掉 `x`，因此直属与递归位图分别保存，不互相推导。本文只评价静态快照。

### 1.4 已有解法二：把树形与 DAG 转成范围搜索

对单父树、每文件单绑定，DFS 离开一个目录子树前会连续输出它的所有文件，因此递归集合是一段连续区间，可写成半开区间 $[l,r)$，再调用 [iRangeGraph](https://arxiv.org/abs/2409.02571) 一类单范围 ANN。这是把目录拓扑转成数值范围的做法：一次排序，永久受益。

两类共享把范围化推向不同的形状。**只有文件多归属**（目录仍是树）时，DFS 序中每个唯一文件只出现一次：递归集合仍是一段连续区间，但直属集合的成员散布在全局序列里，每个绑定点各编成单值区间 $[i,i]$；区间个数随绑定副本数线性增长，而单值区间逐段执行退化为一次逐点算距，不需要为它启动范围搜索。**目录多归属**（目录链接）才产生真正的多区间结构：共享子树整块搬移，递归集合裂成少量大区间，区间数随链接数增长，每段仍是可启动范围 ANN 的连续块。两类共享叠加时，单值区间的**个数**来自文件绑定副本，区间的**碎片化**来自目录链接。

![文件多归属与目录多归属的范围形状](../attachments/fig-dagscope-multi-binding-ranges.svg)

**图 4｜两类共享产生不同形状的范围集合。** (a) 目录仍是树时，文件的多归属只增加单值区间的个数：直属集合的每个绑定点对应一个 $[i,i]$，逐段方案对它做逐点算距即可。(b) 目录链接把共享子树搬离原有位置：一次链接即可把某个目录的递归集合裂成两个区间（其一为单值）。范围化方案的区间集合形状由这两类共享共同决定。
![规范目录树、目录链接与范围碎片](../attachments/fig-dagscope-directory-dag-ranges.svg)

**图 5｜加入目录链接后，规范树的排列不再保持单区间。** 方框表示目录，圆表示文件；实线为规范目录边或直接文件绑定，虚线为额外目录链接。下方为同一 DFS 顺序中 A、B、C 的递归成员位图。左图是树形情形：每个递归范围都是单区间。右图加入目录链接后，D、E、F 各被两个目录引用；C 的范围由 `a` 与 `c,d` 两段组成。图 1 与图 8–9 另用一个小例子解释向量排序与换边。

迁移到 DAG 时，先选一棵规范树产生全局顺序，再将完整合法集合（含目录链接与文件绑定的补集）分成极大不相交区间，逐段查询后合并。逐段精确 Top-$k$ 再按统一距离和 ID 顺序合并是正确的：一项若不在该段前 $k$，同段已有至少 $k$ 项优于它；逐段 ANN 则没有这项准确性保证。

**单区间失效不全是 DFS 排列不好。** 图 5 的右图只看 `a,b,c`，A、B、C 的范围分别投影为 `{a,b}`、`{b,c}`、`{a,c}`。若存在一个单副本顺序令所有完整范围连续，删除其他文件后，这三对仍需连续。但任意三元素线性顺序只能有两对相邻元素。故迁移须接受多区间，或改变单副本布局假设；逐段适配器的检索启动和合并成本由 §6 检验，不外推到所有多范围方法。

### 1.5 PreFilter 与 PostFilter 的执行方式

上述解法都先解析目录集合，再决定向量子集；执行时还要选择资格测试相对向量搜索的位置。

![PreFilter 与 PostFilter 两条执行管线](../attachments/fig-dagscope-filter-pipelines.svg)

**图 6｜两类过滤执行管线。** 上行 PreFilter：谓词先解析成合法集合 $S$，向量搜索只在 $S$ 上进行（精确扫描或子集索引），算距次数 $\propto|S|$。下行 PostFilter：无过滤 ANN 先取 $K'\ge k$ 个候选，再验资格；合法项不足 $k$ 时增大 $K'$ 重试。PreFilter 精确扫描给出真值，但 $|S|$ 大时代价线性；PostFilter 复用无过滤索引，不因非法点阻断导航，但资格稀疏或与向量相关性相反时大量候选作废，即使填足 $k$ 项也不保证找回合法真值。

第三类 **InnerFilter**（in-search filtering）把资格测试放进图扩展：非法点不算距、不入束、不展开。它避免给非法点完整算距，可共享一个导航队列及结果堆，但过滤后的诱导子图可能断路，有限束也可能丢掉中继。本文选择这一类，并专门加快它对合法近邻的定位。

### 1.6 Motivation：加快 InnerFilter 对合法近邻的定位

每目录单建图可以获得专用邻接，但会重复存储共享文件的邻接；逐范围执行可复用区间索引，但需要各自搜索。DAGScope 保留一张有向文件图：`x→y` 表示展开 `x` 时会检查 `y`。Catalog 独立存储资格和入口；`view` 是“目录 × 是否递归”元数据键，不是子图。每文件只有一份向量和一行出边；CSR 将各行连续存放，用偏移定位。

沿用图 1，**假设只从 `x` 进入**。未修补时 `x` 的出边为 `[p,y,b]`。递归查 A 时，`b` 不合法，而连着 `z` 的边只有反方向 `z→x`。`z` 虽是最近的合法文件，从该入口却不可达；加宽搜索也不会制造一条新边。

补上 `x→z` 可以修补这条路线。可如果这一行已满，就必须让出一个位置。假设换下 `x→y`：A 获得一条捷径，B 却用不上新边，因为 `z` 在 B 中不合法。B 只能经 `p` 去找 `y`。这引出第二类漏解：**图上有合法路径，搜索却没保留足够的候选来展开中继**。图 9 将用同一个 `p` 演示。

设计目标是用一次作用域内搜索尽早发现有竞争力的文件。合法入口减少找入口之外的探索；跨目录捷径缩短部分发现路径；资格检查与去重减少无效打分。离线设计解决“哪些边可以腾位”；在线设计解决“哪个合法候选继续导航，已知答案如何保留”。下文只描述已执行的 `witness_only` 方案。

## 2. 索引：作用域感知图合并与见证约束等出度换边

先建立一张有出度上限的底图：目录内部提供近邻，父子关系提出跨目录候选，共享文件的候选最后合成一行（步骤 1–3）。再处理 §1.6 的冲突：让缺失的反向边参与竞争，但只在旧边已有合法替代路径时让出槽位（步骤 4–5）。全程不使用评测查询或真值；图 8 的局部邻接行是手算输入。

![DAGScope 整体框架](../attachments/fig-dagscope-framework.svg)

**图 7｜DAGScope 整体框架。** 上排是离线管线：从目录 DAG 与绑定关系出发，Catalog 解析出直属/递归位图与种子代表；直属作用域内建 HNSW 并剪枝，子目录提名经作用域配额合并为底图 $G_0$；反向与两跳提名在见证检验通过后做等出度换边，得到 $G_1$ 并打包为 CSR 单图。下排是每次查询的在线管线：Catalog 位图给出合法掩码与作用域种子入口，束搜索在同一合法集合上做成员测试、算距与束/结果堆维护，返回合法 Top-$k$。换边的合法性由图 8 的冻结见证保证。
### 步骤 1｜从叶目录向上汇总成员，并准备入口

先登记每个 $L_u$，再按“子目录先于父目录”的顺序做集合并集。C 的 `x,p,y` 分别并入 A 和 B；B 原有的 `x` 不会产生第二份向量。Catalog 同时为直属的规范成员与链接成员分组选代表：各组先取接近采样均值的文件，再从采样中选一个离它远的文件，去重后登记为种子。**此步的输出是资格和起点，不是导航边。** [Catalog 构造与种子](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/catalog.hpp)

### 步骤 2｜先找目录内近邻，再给直接子目录提名出口

对每个非空直属集合，用临时 HNSW（用多层近邻图寻找候选的工具）找出哪些文件相近，抽取底层邻接。规范成员和链接成员并存时，分别建临时索引，再跨组寻找候选。按距源点从近到远选边；若已有邻居足以从相近方向覆盖候选，则可剪去该候选。这里的剪枝是几何筛选，尚不是步骤 5 的路径证明。

随后，让本目录每个直属文件分别在本目录和各非空直接子目录的直属图里找候选。优先提名各子目录的近邻代表，再用其他候选补足。例如 `z` 属 A，A 能进入 C，因而 `z` 可以提名 C 的 `x`。`z→x` 是**文件边**，A→C 才是**目录边**。一个直接子目录没有直属文件时，这一步不会越过它向孙目录提名；递归查询仍可从可达后代取入口。

### 步骤 3｜给不同来源分配槽位，合并为单图

固定一个源文件 `x`，只汇集它各直属绑定所产生的组内行和跳转行。设一行最多容纳 $M$ 个邻居（正式底图 $M=32$）；若有 $h$ 份非空提议，先按作用域从小到大，每份取至多 $\max(1,\lfloor M/h\rfloor)$ 个尚未入选的端点，槽满即停。这样，小目录的出口有机会在全体候选按距离竞争前留下。余位再按距离填：同一端点只算一次，只有**每个**提议它的作用域都有已选邻居满足几何遮挡条件时，才因遮挡丢弃它。输出是每个文件的一行有向邻居，临时 HNSW 层不交给查询。[建直属图、子目录提名与合并实现](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/graph.hpp)

### 步骤 4｜用反向边和两跳邻接提名捷径

读底图的原始行，给 `x` 收集两类候选。其一是**反向提名**：已有 `z→x` 却没有 `x→z`，就尝试让 `x` 能一步走向 `z`；不是把全图改成无向。一次扫描把入边源分到 16 个哈希桶，每桶留一个最小哈希源。其二是**两跳提名**：从 `x` 的偶数槽中最多抽 8 个中继，每个中继的原始行至多再取 2 个端点。丢掉自身、已有端点和重复 ID。此时得到的是备选端点，还没有改图。[反向提名表](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v4.hpp)

### 步骤 5｜先证明旧边有合法绕路，再决定是否换入新边

![图 8：冻结见证路径与等出度槽位替换](../attachments/fig-dagscope-frozen-witness.svg)

左图箭头上方数字为文件间的平方距离；上方实线是冻结见证，水平虚线是旧直达边，底部虚线是新提名。右图画同一源点的三格邻接表；中间格是唯一发生变化的槽位。

**图 8｜用 `x→p→y` 保住原路线，才允许 `z` 竞争 `y` 的槽。** 给定 `x` 的原始邻接行是 `[p,y,b]`。槽号从 0 起算，**所有行的偶数槽永久冻结**，只允许换奇数槽。`x→p` 在 `x` 的槽 0，`p→y` 在 `p` 的槽 0。两段平方距离为 10 和 34，均不大于原边 $D(x,y)=36$。还要逐个检查所有同时包含 `x,y` 的作用域，本例为 C 的直属与递归、A 与 B 的递归；它们也都包含 `p`。这种既能在图上走通、又不离开作用域的中继称为**见证**。若源点属于超过 64 个作用域，实现保留整行，不截断检查。

有见证的旧槽才进入竞争。新端点仍须满足 $2D(x,z)\le3D(x,y)$，本例 $52\le108$。在合格的“旧槽、新端点”组合中，优先选择分数最大的：

$$\mathrm{score}=\frac{D(x,y)-D(x,z)+0.25\min(v,D(x,z))}{1+D(x,y)}.$$

前一项偏好较短的新边；后一项是有上限的补偿。若由两跳中继提名，$v$ 是该提名中继到新端点的平方距离；反向提名没有这个中继，取 $v=\lfloor D(x,z)/2\rfloor$。本例反向提名的分数为 $(36-26+0.25\times13)/37=13.25/37$。若它当选，行变成 `[p,z,b]`，长度仍是 3。分数相同时按新端点 ID、旧槽号决定；一个槽和一个新端点各用一次，正式规则每行至多换 3 次。[最终换边实现 `mode=2`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v5.hpp)

**回到 A 和 B 的冲突。** A 现在能由 `x` 一步发现 `z`；B 会跳过 `z`，但保留 `x→p→y`。绕路的两段都冻结，别的行同时换边也不会使它失效。换边规则保证的是旧合法路径还在（正式命题见 §3.1）。`p` 是否会被展开，交给在线搜索决定；目录绑定变化时须重新核验见证。

**算法 1｜构建 DAGScope。** $F(x)$ 为包含文件 $x$ 的所有直属或递归作用域；所有提名和见证只读底图。`Score` 按上式计算。

```text
BUILD(X, H, R, M):
    C ← exact_direct_and_recursive_catalog(H, R)
    L ← build_and_prune_direct_scope_neighbors(X, C)
    J ← propose_child_scope_edges(L, X, H)
    G0 ← merge_by_scope_quota_and_occlusion(L, J, M)
    G1 ← copy(G0)
    for each file x:
        if |F(x)| > 64: continue
        Z ← reverse_and_two_hop_nominations(G0, x), deduplicated
        Y ← empty set
        for each odd slot i holding x → y in G0:
            if a sampled p has frozen edges x → p and p → y
               and F(x) ∩ F(y) ⊆ F(p)
               and max(D(x,p), D(p,y)) ≤ D(x,y):
                insert (i,y) into Y
        repeat at most 3 times:
            select ((i,y),z) ∈ Y × Z maximizing Score
                subject to 2 D(x,z) ≤ 3 D(x,y); tie-break by (z.ID,i)
            if no pair exists: break
            replace slot i in G1[x] with z; remove (i,y) and z
    return C, pack_CSR(G1)
```

## 3. 查询：作用域内多入口束搜索

沿用上节换好的共享行。先由目录确定谁能参与，再由一个有容量上限的**导航束**决定接下来读哪一行。文件是否够近、值得留在答案里，与是否值得占一个导航位置，分别处理。

### 步骤 6｜选定合法集合，再选起点

读查询目录和递归标志，选 $L_u$ 或 $S_u$ 的位图。位图回答资格，不用读取向量坐标。非递归查询从本目录取种子；在本文的 10M 递归评测内核中，按步长 $\max(1,\lfloor n_{\rm dir}/48\rfloor)$ 抽取可达目录，每个被取到的目录读种子表前两项。对合法种子去重并计算查询距离；所有打分的种子都参加结果排名，但只有最近的至多 $E=16$ 个作为正式起点。没有种子时尝试 Catalog 登记的作用域入口。**入口合法只保证第一步合法**：下一步读的是共享邻接行。

### 步骤 7｜扫描一行：先验资格、再去重、最后算距

假设正在展开 `x`，读取步骤 5 得到的 `[p,z,b]`。递归查 B 时，`p` 合法；`z` 不合法，跳过它，不读它的向量；**继续检查**排在后面的 `b`，它合法。某一项不合格，只能排除这条出边，不能据此结束整行或整个搜索。合法端点若已打过分，也跳过；其余端点才读取坐标、计算一次 $D(q,\cdot)$。因此“扫描了几条边”“计算了多少向量”“展开了几行”是不同的计数。在当前内核中，入口与后续导航共享去重标记，所以同一查询的完整算距次数不会超过合法集合大小，但这不是相对 PreFilter 的墙钟保证。

### 步骤 8｜分别维护导航束和答案，直到没有待展开点

**导航束（beam）**决定谁还能带路：按查询距离和 ID 排序，最多保留 $B$ 个点，已展开但尚未被挤走的点也占槽。每次展开离查询最近的未展开点；束满时，新点只有排在当前最差点之前才能挤进去。**结果堆**则从所有已打分的合法点中独立保留最好的 $k$ 个；一个点没进束或后来被挤出，已有分数仍然有效，但它不能从结果堆返回继续导航。束内没有未展开点就停止，按 `(距离, ID)` 输出结果。$M$ 管一行能放几条边，$B$ 管导航保留多少点，$k$ 管最终要几项；正式搜索即便 $B=16$，也可从前后陆续打过分的文件里返回 100 项。[共用搜索内核：成员测试、算距与束更新](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v3.cpp) · [最终评测驱动](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp)

**算法 2｜作用域内多入口束搜索。** `keep_best` 按 `(距离, ID)` 排序；导航束内已展开项也占槽。正式配置满足 $E\le B$。

```text
SEARCH(q, u, r, k, B):
    S ← Catalog.mask(u,r)
    if S is empty: return []
    Seen, Beam, Top ← empty
    procedure OFFER(y, cap):
        if y ∉ S or y ∈ Seen: return
        Seen.add(y)
        key ← (D(q,y), y.ID)
        Top.keep_best(key, k)
        Beam.keep_best(key with expanded=false, cap)
    for y in sampled_scope_seeds(u,r): OFFER(y, E)
    if Beam is empty and scoped_entry(u,r) exists:
        OFFER(scoped_entry(u,r), E)
    while Beam contains an unexpanded item:
        x ← closest unexpanded item in Beam
        mark x expanded
        for y in G1[x]: OFFER(y, B)
    return Top in ascending key order
```

![图 9：展开顺序、导航束与结果堆](../attachments/fig-dagscope-scoped-beam.svg)

**图 9｜递归查 A 的一次搜索。** 数字为到查询的平方距离；填充槽已经展开，空心槽仍待展开。指定入口 `x`（不模拟真实种子选择），设 $B=k=2$。在局部图 `x:[p,z,b]`、`p:[y]`、`z:[x]`、`y:[p]`、`b:[x]` 上，`b` 未通过资格检查，`z` 的邻居 `x` 已打分，展开 `p` 后才发现 `y`。输出 `z,y`，与 §1.1 的真值一致。

**只减少导航槽，答案名额不变。** 改为 $B=1$、$k=2$。展开 `x` 时 `p` 已打分，但 `z` 更近，占住了唯一的导航槽；展开 `z` 后只遇到旧点 `x`，搜索结束。返回 `z,p`，只找回 `z,y` 中的一个，Recall@2 为 $1/2$。此时 `y` 从未被打分。如果一个真值已经打分，结果堆按与精确答案相同的规则排名，它不会被比它更差的点淘汰。

### 3.1 有效性核准：一个结构定理和一个反例

设 $G_0$ 为底图、$G_1$ 为一次完整换边后的图；$G_i[S]$ 表示只留下合法集合 $S$ 中的点和两端均在 $S$ 中的有向边。对静态 Catalog 定义的**每个直属或递归集合**，若 $a$ 在 $G_0[S]$ 中能经 $h$ 条边到达 $b$，则它在 $G_1[S]$ 中仍能经**至多 $2h$ 条边**到达 $b$。逐边看：留下的边用一步；被换掉的边用步骤 5 认证的两条冻结边。每个中继都属于 $S$，所有替代段都存在于最终图，故可依次拼接。两段的距离条件用于挑选绕路，单就可达性的证明而言，并不需要这两个长度不等式。

这个定理以**原本可达**为前提，不把原本分离的两个分量变为必然连通。它没有说绕路中的下一跳离具体的 $q$ 更近，也没有说有限束一定保留这一步。图 9 的 $B=1$ 反例区分了这两个命题。另有一条计数保证：入口与导航使用同一合法集合和去重标记，故已打分文件的集合 $V_q\subseteq S$，完整算距次数为 $|V_q|\le |S|$。最终结果是 **$V_q$ 内**的精确 Top-$k$，不必是 **$S$ 内**的精确 Top-$k$。

**定位代价。** 设入口阶段完成 $s$ 次完整算距，导航展开 $e$ 行、扫描 $a$ 条边。由出度上限得 $a\le Me$，去重与资格检查给出完整算距数 $d_q\le\min(|S|,s+a)$。与精确 PreFilter 相比，算距收益来自 $d_q\ll|S|$；与逐区间方案相比，共享一套入口路由、距离顺序和停止条件，可避免为每个碎片启动搜索。墙钟还包含成员测试、CSR 访问和队列维护；当前有序数组束一次接纳新点最坏移动 $O(B)$ 个槽。换边若使搜索更早发现近邻，才可能同时提高召回和减少算距；文件间距离只是换边的几何启发，不能证明捷径对任意查询更好，也不给出次线性查询上界。§4 与 §6 分别检验该机制和整套方案。

### 3.2 哪一部分可以作为研究贡献

**最接近的先例是 Filtered-DiskANN，不能把“中继覆盖两端共同标签”单独写成创新。** 令 $F(x)$ 表示文件 $x$ 所属的全部合法作用域。我们的语义检查 $F(x)\cap F(y)\subseteq F(p)$ 与它的标签包含检查同形。下表只比较已核对的构造规则，不借用其他论文报告的速度。

| 已有方法与出处 | 已有机制 | DAGScope 的区别 |
|---|---|---|
| [Filtered-DiskANN，算法 3、5，论文第 4 页](https://harsha-simhadri.org/pubs/Filtered-DiskANN23.pdf#page=4) | `FilteredRobustPrune` 按两端共同标签与几何遮挡筛候选；`StitchedVamana` 按标签建图、拼接并剪枝。算法 3 的删除条件没有要求中继到被删候选的边也已写入且永久保留。 | 对底图上实际存在的旧边，核验并冻结两段真实有向边；腾出的槽给另一端点时，允许它不覆盖原来的所有作用域。 |
| [Uemura 等，2026，§4.1](https://arxiv.org/html/2607.24173#S4.SS1) | 把按属性组合和单属性生成的图合为一张带边标签的图。多个小图合并为单图已有先例。 | 本文的比较单位是同一目录 DAG 上换边前后的诱导子图；证据是旧路的逐边替换。 |
| [RNSG / RRNG，2026，摘要](https://arxiv.org/abs/2603.12913) | 作者对数值区间的理论 RRNG 证明单调可搜索性与结构遗传，再用 RNSG 近似构建。单图支持过滤、诱导子图带结构保证，均不能概括成本文首创。 | 本文允许重叠目录、链接和多归属，只证明相对旧图的可达性保留，不声称单调导航。 |
| [iRangeGraph，摘要](https://arxiv.org/abs/2409.02571) | 为若干数值范围建立基本图，查询时组织所需范围的索引。 | §6 比较其逐区间适配器和本文的一次全局导航，不代表与所有多范围实现的比较。 |

**可保留的贡献表述：** 在一张有向文件图、每行出度不增加的约束下，用跨目录的两跳替代证据决定**哪些槽可安全腾出**，再用局部几何决定**哪个新端点值得占槽**。前者有 §3.1 的证明，后者是启发式。此次检索覆盖标签剪枝、子图合并和数值区间图，不能据此判定整个图稀疏化领域的优先权。性能收益归谁，由 §4 的对照回答。

## 4. 机制检验：换边是否有用，收益又来自哪里？

先固定数据、查询、入口、搜索代码和束宽，只改出边。**未修补底图**回答“换边整体是否有用”；**仅几何换边**回答“再加目录见证是否改善性能”。两项都是内部机制对照；与其他检索方法的对照见 §6。

数据是 SIFT10M、128 维 `uint8`、平方 L2。选择率是去重合法文件数除以全库大小；五组各 10 条递归查询，每条在本次合法集合里穷举核验 100 个真值。**Recall@100** 是找回的真值比例，**QPS** 是查询数除以计时秒数；平均算距包括入口打分，不计位图检查。下表分别取六档中平均召回达到 80% 后 QPS 最高的实测点。达到同一门槛不代表实际召回相等。[分层清单](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-selectivity-50/strata.json) · [逐查询记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5-detail.csv)

| 合法向量占比 | 平均合法文件数 | 底图 B / Recall@100 | 底图 QPS / 距离每 query | 最终方案 B / Recall@100 | 最终方案 QPS / 距离每 query |
|---|---:|---|---:|---|---:|
| 0.25%–0.5% | 31,889.9 | 64 / 90.0% | 16,069 / 802.2 | 64 / 90.0% | 17,759 / 794.4 |
| 0.5%–1% | 70,099.9 | 128 / 91.0% | 8,822 / 1,367.7 | 32 / 80.3% | 24,634 / 503.6 |
| 1%–2% | 162,284.1 | 256 / 88.0% | 3,417 / 3,477.5 | 64 / 84.1% | 12,489 / 1,144.0 |
| 2%–5% | 333,278.7 | 256 / 80.8% | 3,029 / 4,014.5 | 256 / 87.2% | 3,217 / 3,989.3 |
| ≥5% | 1,214,292.4 | 512 / 89.0% | 1,433 / 8,036.3 | 512 / 90.9% | 1,497 / 7,965.3 |

![图 10：五个选择率组内，未修补底图、仅几何换边和 Our Scheme 的同轮 Recall–QPS](../attachments/fig-dagscope-paired-topology-10m.svg)

**图 10｜同一束宽、同一搜索内核，改变的是出边。** 每个面板同时画 `original`（不换边）、`reverse_geometry`（含反向提名，只检查几何绕路，不检查中继的目录资格）和 `witness_only`（Our Scheme）。每臂六个实测点，点间连线仅供辨认；竖线是 80% Recall@100 门槛。三臂共享每组的 10 个查询、真值、入口和紧凑行计时布局，重复 6 轮；不与 §6 的完整 CSR 墙钟拼接。[全部点及轮间范围](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv) · [各臂定义与交错计时顺序](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp)

**对底图有效，不等于增益可归因于目录见证。** 逐格固定选择率组和 $B$ 比较平均召回，Our Scheme 对底图 **27 格较高、2 格相同、1 格较低**；唯一降低在 0.25%–0.5%、$B=16$，由 60.7% 到 60.5%。对仅几何换边则是 **4 格较高、16 格相同、10 格较低**。以 2%–5%、$B=256$ 为例：底图 **80.8%**，仅几何 **87.3%**，加目录见证 **87.2%**。这些是同一批查询上 30 个配置格的描述，不是 30 次独立重复。现有数据支持“换边后多数配置的召回高于底图，且可加上可达性保证”；不支持“目录见证本身提高召回”。验证后一个主张，需在未参与选型的目录上保持提名、评分、槽预算和 $B$ 不变，只切换跨目录覆盖检查，比较逐查询召回和算距；这项留出验证未运行。

如果只部署 `B=128/256/512`，这批查询达到 80% **组平均召回**的最小束宽：前三组取 **128**，2%–5% 取 **256**，≥5% 取 **512**。最大范围组在 `B=256` 为 **75.0%**，`B=512` 为 **90.9%**；后一点的六轮 QPS 范围与底图重叠。这些宽度不保证每条查询达标。

**最终策略取舍。** 主文保留带结构保证且完成实测的 `witness_only`；几何换边与未修补图用来归因。此选择不意味着目录见证在每个性能点占优，也不把尚未实测的目录换槽或额外候补写进算法。相较 Filtered-DiskANN，贡献落在**已存在边上的双冻结见证与等出度替换**，不是标签交集本身；相较 iRangeGraph-MR，差别是对目录合法集合做一次共享导航，不能由此声称胜过所有区间方案。

## 5. 构建成本、计时与复现

- **底图。** `M=32`、`efConstruction=100`、$\alpha=1.2$；16 线程建底图耗时 1,865.7 秒，285,193,503 条有向边，平均出度 28.52、最大 32。偏移与端点载荷为 1,220,774,020 字节，含 24 字节文件头的完整 CSR 为 1,220,774,044 字节；二者均不含向量与 Catalog。[底图构建记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-route-a-full-4PvB5q/our/build.json) · [文件大小与指纹](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/graph-origin.json)
- **修补成本。** §4 的内部消融顺扫全图，用 8.47 秒和 480 MB 临时空间建立反向提名表，各臂只物化共同的 26,726 行。[消融日志](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.log)。§6 的外部对照另行修补了所有 10,000,000 行，计时使用真实全图布局，不复用 §4 的紧凑行 QPS。
- **查询计时。** `seed=20261201`，单线程、batch=1；每格预热后交错计时六轮，QPS 为该格 60 次查询除以总秒数。包含路由、成员检查、算距、去重和结果维护，不含位图物化、离线换边或真值核验。数值是热缓存查询内核吞吐，不能直接外推到全量线上服务。50 条查询也参与了方案选择，尚无独立目录留出集或第二个建图种子的结果。
- **复现入口。** Windows / GCC 13.2.0；[驱动首四行的编译与运行命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp) · [原始结果表，筛选 `arm=witness_only`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv)。实验目录无 Git commit，换边头文件与驱动的 SHA-256 前 12 位分别为 `67d6ac0daaaf`、`ab0b34e92f7a`。

## 6. 端到端对照：同一合法集合，一次图导航还是逐段搜索？

**比较的是同一次目录查询的两种执行方式。** Our Scheme 用目录位图约束一次文件图搜索；`iRangeGraph-MR` 是本项目在 [iRangeGraph 单区间算法](https://arxiv.org/abs/2409.02571) 上的多范围适配器。它把文件按规范目录 DFS 序排列，以文件 ID 去重，将允许集合编码成互不相邻的极大半开区间。长度为 1 的区间直接算一次 L2；其余区间各调用一次原生 `TopDown_nodeentries_search`，返回至多 100 项。适配器将行号映回文件 ID，用一个有界堆按（平方 L2，文件 ID）合并并排序。段内保留原生并列选择规则。这不是论文原生支持一次搜索区间并集，也不是对各目录分别建索引。[实际查询与合并代码](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/src/irg_main.cpp)

这个对照检验 §1.2–1.4 的索引选择。目录链接可使合法文件散落在 DFS 排列的多个位置；逐段方案复用原生区间索引，但须为不同区间分别启动。共享图只用一个导航束，却可能因入口或束宽漏掉近邻。下文先看同口径的实测前沿，再单独核对 10M 上的区间碎片和算距。

### 6.1 已完成的配对测量：SIFT1M 前 100,000 条

40 个冻结查询全部使用：20 个直属、20 个递归。两臂逐查询核对了完整合法文件 ID 集和查询向量，并在该集合里穷举核验 Top-100。Our Scheme 的 100,000 行在计时前全部物化；iRangeGraph 重载匹配同一 DFS 顺序的完整 `M=16, efConstruction=200` 索引。两臂均为单线程、batch=1，每个查询预热一次后重复 6 轮。计时包含路由或逐区间调用、打分及最终合并排序，不含事先生成位图或区间计划的时间。

| 平均 Recall@100 门槛 | Our Scheme：最快达标实测点 | iRangeGraph-MR：最快达标实测点 |
|---|---|---|
| ≥80% | B=32；87.825%；47,716 QPS；314.33 次 L2/query | ef=64；88.900%；2,937 QPS；1,491.93 次 |
| ≥99.8% | B=256；99.850%；8,206 QPS；960.15 次 | ef=128；99.825%；2,484 QPS；1,768.30 次 |
| 100% | 六档均未达到，最高 99.950% | ef=256；100%；1,890 QPS；2,120.08 次 |

在实际召回最接近的 99.8% 门槛，两臂只差 0.025 个百分点，Our Scheme 的实测 QPS 为对方的 **3.30 倍**。该倍数只属于这 40 个查询。Our Scheme 原生使用 `uint8`，iRangeGraph 原生使用无损转换后的 `float32` 及分层边布局，因此这一差异包含数据布局和适配器的开销，不能全部归功于换边。`B` 限制全局导航束，`ef` 作用于每个非单点区间，并非同一种预算。

![图 11：Our Scheme 与 iRangeGraph-MR 的实测帕累托前沿，右侧放大高召回区](../attachments/fig-dagscope-irangegraph-mr-pareto-100k.svg)

**图 11｜外部基线，100k 配对实测。** 两个面板均含 Our Scheme 和 iRangeGraph-MR；右侧放大高召回区。圆与方形为各方法自己的实测非支配点；叉号是被同一方法另一实测点支配的配置。只在同一召回门槛内选点，不在连线上插值。[全部 12 个点、p95 与算距](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-paired-100k/paired.csv) · [逐计划核验与复现命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-paired-100k/report.txt)

### 6.2 SIFT10M：同一合法集合会拆成多少次区间搜索

沿原始 DAG 和绑定表重新展开全部 50 个目录，逐文件 ID 检查其极大连续段；全部与 iRangeGraph 的冻结计划一致。另已核对全部 10M 个 DFS 排序行对应的向量、原查询向量和真值资格。下表每格是每查询平均值，**不是基线的延迟或召回实测**。

| 合法向量占比 | iRangeGraph-MR 区间总数 | 其中直接算距的单点 | 其余原生图搜索次数 | Our Scheme 达到 80% 组平均召回时的实测 L2/query |
|---|---:|---:|---:|---:|
| 0.25%–0.5% | 6,886.3 | 6,880.7 | 5.6 | 794.4 |
| 0.5%–1% | 15,078.8 | 15,053.3 | 25.5 | 503.6 |
| 1%–2% | 34,659.9 | 34,530.0 | 129.9 | 1,144.0 |
| 2%–5% | 70,214.0 | 69,642.7 | 571.3 | 3,989.3 |
| ≥5% | 228,538.3 | 220,618.9 | 7,919.4 | 7,965.3 |

这个适配器必须对每个单点打分，且每个非单点的原生搜索至少为一个入口打分，故**区间总数是该实现的 L2 次数下界**。例如 ≥5% 组，即使不计图扩展，仅启动这些区间也至少需要平均 228,538.3 次 L2。此结论只针对逐段执行；若改为跨区间共享搜索状态，须作为另一种算法另测。距离次数不能换算成 QPS。[50 条逐查询区间计数](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-comparison/plans.csv) · [数据与作用域校验脚本](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-comparison/audit_plans.py)

**10M 的 Our Scheme 已用完整索引重测。** 不读取评测计划或真值，离线修补全部 10,000,000 行，仍为 285,193,503 条边。以独立进程加载落盘 CSR；50 条查询 × 6 档束宽的命中数、算距、路由与扩展计数全部与 §4 相符。对全部 50 条查询取均值，`B=128` 为 **82.24%、6,899 QPS、1,845.00 次 L2/query**；`B=256` 为 **91.18%、3,066 QPS、3,226.12 次**；`B=512` 为 **97.22%、1,466 QPS、5,519.16 次**。这些总体数包含各 10 条的五个组，不代表每组分别达标。[全图布局分层结果](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/strata.csv) · [全局六档](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/overall.csv) · [300 条配对核验](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/compare.json)

![图 12：同一批递归目录上，精确 PreFilter 与 B=512 的 Our Scheme 每查询完整算距](../attachments/fig-dagscope-exact-prefilter-work-10m.svg)

**图 12｜用精确 PreFilter 核对少算了多少向量。** 每行是同一组的 10 条查询，两端分别为精确 PreFilter 与完整 CSR 上固定 $B=512$ 的 Our Scheme，横轴取对数。最大一组由每查询平均 **1,214,292.4 次**降至 **7,965.3 次**，对应召回分别为 **100% 和 90.9%**；最小一组为 **31,889.9 次与 3,415.3 次**，召回 **100% 和 99.6%**。这张图只比较工作量：已有 PreFilter 记录预热 3 条、重复 3 轮，完整 CSR 预热 10 条、重复 6 轮，不把两份日志拼成等召回 QPS 加速比。[五组 PreFilter 原始记录：各组 `pre.json`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-selectivity-50/) · [完整 CSR 的 `B=512` 点](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/strata.csv)

**10M 的 iRangeGraph-MR 实验已暂停，无完整搜索结果。** 最近完整提交的是深度 10，深度 9 仅开始构建；已停止构建器与调度进程，保留检查点，不自动续跑。此轮构建保留全局段树、原生 `process_node` 与剪枝规则；按层落盘，抽样由种子 `20261201` 与节点区间固定。计划参数为 `M=16, efConstruction=200, edgeLimit=16`；完整边索引校验后才可测五组各六档 `ef` 的 Recall 与 QPS。目前可比较的是 §6.1 的 100k 配对结果，以及本节 10M 的区间计数与 Our Scheme 实测；不外推 10M 加速比。[暂停位置](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/measured/constructor.log) · [构建资格校验](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/build_qualification.json) · [运行命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/measured/commands.json)
