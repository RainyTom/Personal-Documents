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

# DAGScope：在指定目录里找最相似的文件

两个研究项目 A、B 共用一批显微图像，又各自有独立样本。给定一张新图，研究者想在项目 A 及其子目录下找最相似的两张。换查 B 时，共享图像仍可入选，但离查询最近的 A 独有图像不再合格。**DAGScope 研究的是：不同目录共享文件时，能否只维护一张向量导航图，在有限的出边和搜索预算内找到足够多的合法近邻？**

项目：[[vector-index-frontier]]。淘汰路线、消融、停跑记录和旧版汇报原文见 [[draft-dag-scope-ann-failures]]。

## 1. 从项目目录到检索难题：答案明确，路径未必存在

### 1.1 同一张查询图，换一个目录就换一组答案

这里把文件看成一次观测。每个文件有唯一编号（ID）和一串数值特征，称为**向量**。查询也用同样的特征表示，记为 $q$。本文用**平方欧氏距离**衡量差异：逐维做差、平方、再求和，$D(q,x)=\sum_j(q_j-x_j)^2$。数越小越相似；省去平方根不改变排序。二维便于画图，正式实验用 128 维。方法从已有向量开始，不负责从原始图像提取特征。

目录间的箭头表示“从这个目录能进入哪个子目录”。一个子目录可以被两个上级引用；沿箭头不能回到出发点。这种关系称为**有向无环图**（DAG）。目录与文件之间另有**绑定**：一个文件可以被多个目录直接引用，但始终只有一个 ID。对目录 $u$，直属查询的合法集合是所有直接绑定的文件 $L_u$；递归查询还包括所有可达子目录的文件，即 $S_u=L_u\cup\bigcup_{c\in\mathrm{children}(u)}S_c$。并集按 ID 去重。下文“合法”专指属于本次查询的集合。

![图1：同一批文件在向量空间中的位置和在目录中的绑定关系](../attachments/fig-dagscope-file-scope-primer.svg)

**图 1｜距离与资格是两件事。** 把五个文件按 ID 排成 `x,p,y,z,b`。A 直接绑定 `z`；B 直接绑定 `b,x`；两者都能进入 C，C 直接绑定 `x,p,y`。所以递归查 B 时，`x` 虽有两条来源，只算一次。位图按上述顺序为 `11101`：第 4 个位置是 0，表示 `z` 不合格。图中是构造的二维算例，目录、坐标和后面的邻接行都已给定，不是实测样本。

### 1.2 穷举能得到正确答案，代价随合法文件数增长

输入为 $(q,u,\text{是否递归},k)$。令 $S$ 为选定的合法集合（$L_u$ 或 $S_u$）。**精确 Top-$k$** 指把 $S$ 内全部文件按 $(D(q,x),\mathrm{ID}(x))$ 从小到大排列，取前 $\min(k,|S|)$ 项；距离相同取编号较小者，空集返回空。**近似近邻搜索**（ANN）允许漏掉部分精确答案，以减少算距，但不允许返回范围外的文件。

图 1 中 $q=(6,2)$，例如 $D(q,p)=(6-1)^2+(2-3)^2=26$。同一支查询的五个距离依次为 `x:40，p:26，y:4，z:2，b:45`。递归查 A 的精确 Top-2 是 **`z,y`**；递归查 B 则是 **`y,p`**，即使 `z` 离 $q$ 最近也不能返回；改为只查 B 的直属文件，答案又变成 **`x,b`**。这三种答案无须重新计算向量，变的是合法集合。

精确 **PreFilter** 先确定合法集合，再算遍其中的 $|S|$ 个向量。它给出真值，也给出无需导航时的算距基准。要少算，可以预先给每个文件存少数可走向的邻居。查询从若干入口出发，遇到合法的新文件才读取向量并算距。但能否发现答案，开始取决于入口之后有哪些路可走。

### 1.3 共享一张图之后，有两种不同的漏解

给每个目录另存一张文件图，会让共享文件的邻接重复存储；把合法集转成多个连续区间逐段查询，则要为每段单独启动搜索（§6）。DAGScope 选择一张共享的**有向文件图**：`x→y` 只表示展开 `x` 时会检查 `y`。目录资格由 **Catalog** 单独保存；`view` 只是“目录 × 是否递归”的元数据键。`x` 不论绑定多少目录，都只有一份向量和一行出边。CSR 把各行邻居连续存放，用偏移量定位。

沿用图 1，**假设只从 `x` 进入**。未修补时 `x` 的出边为 `[p,y,b]`。递归查 A 时，`b` 不合法；`p` 和 `y` 可以相互到达，但连着 `z` 的边只有反方向 `z→x`。因此，`z` 虽是最近的合法文件，却**无法从入口到达**。此时加宽搜索也不会制造一条新边。

补上 `x→z` 可以修补这条路线。可如果这一行已满，就必须让出一个位置。假设换下 `x→y`：A 获得一条捷径，B 却用不上新边，因为 `z` 在 B 中不合法。B 只能经 `p` 去找 `y`。这引出第二类漏解：**图上有合法路径，搜索却没保留足够的候选来展开中继**。图 3 将用同一个 `p` 演示。

所以，离线先回答“哪些旧边可以腾位，又不使其他目录失去原有路线”；在线再回答“谁值得继续展开，已经找到的好答案怎样保住”。下两节分别解决这两个问题。

## 2. 离线方案：先给目录留出口，再用可核验的绕路换入捷径

先建立一张有出度上限的底图：目录内部提供近邻，父子关系提出跨目录候选，共享文件的候选最后合成一行（步骤 1–3）。再处理 §1.3 的冲突：让缺失的反向边参与竞争，但只在旧边已有合法替代路径时让出槽位（步骤 4–5）。全程不使用评测查询或真值；图 2 的局部邻接行是手算输入。

### 步骤 1｜从叶目录向上汇总成员，并准备入口

先登记每个 $L_u$，再按“子目录先于父目录”的顺序做集合并集。C 的 `x,p,y` 分别并入 A 和 B；B 原有的 `x` 不会产生第二份向量。Catalog 同时为直属的规范成员与链接成员分组选代表：各组先取接近采样均值的文件，再从采样中选一个离它远的文件，去重后登记为种子。**此步的输出是资格和起点，不是导航边。** [Catalog 构造与种子](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/catalog.hpp)

### 步骤 2｜先找目录内近邻，再给直接子目录提名出口

对每个非空直属集合，用临时 HNSW（用多层近邻图寻找候选的工具）找出哪些文件相近，抽取底层邻接。规范成员和链接成员并存时，分别建临时索引，再跨组寻找候选。按距源点从近到远选边；若已有邻居足以从相近方向覆盖候选，则可剪去该候选。这里的剪枝是几何筛选，尚不是步骤 5 的路径证明。

随后，让本目录每个直属文件分别在本目录和各非空直接子目录的直属图里找候选。优先提名各子目录的近邻代表，再用其他候选补足。例如 `z` 属 A，A 能进入 C，因而 `z` 可以提名 C 的 `x`。`z→x` 是**文件边**，A→C 才是**目录边**。一个直接子目录没有直属文件时，这一步不会越过它向孙目录提名；递归查询仍可从可达后代取入口。

### 步骤 3｜给不同来源分配槽位，合并为单图

固定一个源文件 `x`，只汇集它各直属绑定所产生的组内行和跳转行。设一行最多容纳 $M$ 个邻居（正式底图 $M=32$）；若有 $h$ 份非空提议，先按作用域从小到大，每份取至多 $\max(1,\lfloor M/h\rfloor)$ 个尚未入选的端点，槽满即停。这样，小目录的出口有机会在全体候选按距离竞争前留下。余位再按距离填：同一端点只算一次，只有**每个**提议它的作用域都有已选邻居满足几何遮挡条件时，才因遮挡丢弃它。输出是每个文件的一行有向邻居，临时 HNSW 层不交给查询。[建直属图、子目录提名与合并实现](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/include/dagscope/graph.hpp)

### 步骤 4｜找出值得尝试的新方向

读底图的原始行，给 `x` 收集两类候选。其一是**反向提名**：已有 `z→x` 却没有 `x→z`，就尝试让 `x` 能一步走向 `z`；不是把全图改成无向。一次扫描把入边源分到 16 个哈希桶，每桶留一个最小哈希源。其二是**两跳提名**：从 `x` 的偶数槽中最多抽 8 个中继，每个中继的原始行至多再取 2 个端点。丢掉自身、已有端点和重复 ID。此时得到的是备选端点，还没有改图。[反向提名表](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v4.hpp)

### 步骤 5｜先证明旧边有合法绕路，再决定是否换入新边

![图2：用不会被替换的两条边，给一次具体的槽位交换提供证据](../attachments/fig-dagscope-slot-exchange.svg)

**图 2｜用 `x→p→y` 保住原路线，才允许 `z` 竞争 `y` 的槽。** 给定 `x` 的原始邻接行是 `[p,y,b]`。槽号从 0 起算，**所有行的偶数槽永久冻结**，只允许换奇数槽。`x→p` 在 `x` 的槽 0，`p→y` 在 `p` 的槽 0。两段平方距离为 10 和 34，均不大于原边 $D(x,y)=36$。还要逐个检查所有同时包含 `x,y` 的作用域，本例为 C 的直属与递归、A 与 B 的递归；它们也都包含 `p`。这种既能在图上走通、又不离开作用域的中继称为**见证**。若源点属于超过 64 个作用域，实现保留整行，不截断检查。

有见证的旧槽才进入竞争。新端点仍须满足 $2D(x,z)\le3D(x,y)$，本例 $52\le108$。在合格的“旧槽、新端点”组合中，优先选择分数最大的：

$$\mathrm{score}=\frac{D(x,y)-D(x,z)+0.25\min(v,D(x,z))}{1+D(x,y)}.$$

前一项偏好较短的新边；后一项是有上限的补偿。若由两跳中继提名，$v$ 是该提名中继到新端点的平方距离；反向提名没有这个中继，取 $v=\lfloor D(x,z)/2\rfloor$。本例反向提名的分数为 $(36-26+0.25\times13)/37=13.25/37$。若它当选，行变成 `[p,z,b]`，长度仍是 3。分数相同时按新端点 ID、旧槽号决定；一个槽和一个新端点各用一次，正式规则每行至多换 3 次。[最终换边实现 `mode=2`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-patch-v5.hpp)

**回到 A 和 B 的冲突。** A 现在能由 `x` 一步发现 `z`；B 会跳过 `z`，但保留 `x→p→y`。绕路的两段都冻结，别的行同时换边也不会使它失效。换边规则保证的是旧合法路径还在（正式命题见 §3.1）。`p` 是否会被展开，交给在线搜索决定；目录绑定变化时须重新核验见证。

## 3. 在线方案：合法点先评分，导航与答案分别保留

沿用上节换好的共享行。先由目录确定谁能参与，再由一个有容量上限的**导航束**决定接下来读哪一行。文件是否够近、值得留在答案里，与是否值得占一个导航位置，分别处理。

### 步骤 6｜选定合法集合，再选起点

读查询目录和递归标志，选 $L_u$ 或 $S_u$ 的位图。位图回答资格，不用读取向量坐标。非递归查询从本目录取种子；在本文的 10M 递归评测内核中，按步长 $\max(1,\lfloor n_{\rm dir}/48\rfloor)$ 抽取可达目录，每个被取到的目录读种子表前两项。对合法种子去重并计算查询距离；所有打分的种子都参加结果排名，但只有最近的至多 $E=16$ 个作为正式起点。没有种子时尝试 Catalog 登记的作用域入口。**入口合法只保证第一步合法**：下一步读的是共享邻接行。

### 步骤 7｜扫描一行：先验资格、再去重、最后算距

假设正在展开 `x`，读取步骤 5 得到的 `[p,z,b]`。递归查 B 时，`p` 合法；`z` 不合法，跳过它，不读它的向量；**继续检查**排在后面的 `b`，它合法。某一项不合格，只能排除这条出边，不能据此结束整行或整个搜索。合法端点若已打过分，也跳过；其余端点才读取坐标、计算一次 $D(q,\cdot)$。因此“扫描了几条边”“计算了多少向量”“展开了几行”是不同的计数。在当前内核中，入口与后续导航共享去重标记，所以同一查询的完整算距次数不会超过合法集合大小，但这不是相对 PreFilter 的墙钟保证。

### 步骤 8｜分别维护导航束和答案，直到没有待展开点

**导航束（beam）**决定谁还能带路：按查询距离和 ID 排序，最多保留 $B$ 个点，已展开但尚未被挤走的点也占槽。每次展开离查询最近的未展开点；束满时，新点只有排在当前最差点之前才能挤进去。**结果堆**则从所有已打分的合法点中独立保留最好的 $k$ 个；一个点没进束或后来被挤出，已有分数仍然有效，但它不能从结果堆返回继续导航。束内没有未展开点就停止，按 `(距离, ID)` 输出结果。$M$ 管一行能放几条边，$B$ 管导航保留多少点，$k$ 管最终要几项；正式搜索即便 $B=16$，也可从前后陆续打过分的文件里返回 100 项。[共用搜索内核：成员测试、算距与束更新](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v3.cpp) · [最终评测驱动](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp)

![图3：从同一入口出发，逐步查看导航束与结果的不同用途](../attachments/fig-dagscope-beam-walkthrough.svg)

**图 3｜手算递归查 A，取两项。** 为了单独看清导航，给定初始入口只有 `x`，取 $B=k=2$；这不是对真实种子选择的预测。局部出边为 `x:[p,z,b]`、`p:[y]`、`z:[x]`、`y:[p]`、`b:[x]`。扫描 `x` 时，`b` 的成员位为 0，完全不算它的距离。先展开 `z`，只能遇到已经打分的 `x`；真正带出第二个答案 `y` 的是尚未展开的 `p`。最终得到 `z,y`，与 §1.2 的精确答案一致。

**只减少导航槽，答案名额不变。** 改为 $B=1$、$k=2$。展开 `x` 时 `p` 已打分，但 `z` 更近，占住了唯一的导航槽；展开 `z` 后只遇到旧点 `x`，搜索结束。返回 `z,p`，只找回 `z,y` 中的一个，Recall@2 为 $1/2$。此时 `y` 从未被打分。如果一个真值已经打分，结果堆按与精确答案相同的规则排名，它不会被比它更差的点淘汰。

### 3.1 有效性核准：一个结构定理和一个反例

设 $G_0$ 为底图、$G_1$ 为一次完整换边后的图；$G_i[S]$ 表示只留下合法集合 $S$ 中的点和两端均在 $S$ 中的有向边。对静态 Catalog 定义的**每个直属或递归集合**，若 $a$ 在 $G_0[S]$ 中能经 $h$ 条边到达 $b$，则它在 $G_1[S]$ 中仍能经**至多 $2h$ 条边**到达 $b$。逐边看：留下的边用一步；被换掉的边用步骤 5 认证的两条冻结边。每个中继都属于 $S$，所有替代段都存在于最终图，故可依次拼接。两段的距离条件用于挑选绕路，单就可达性的证明而言，并不需要这两个长度不等式。

这个定理以**原本可达**为前提，不把原本分离的两个分量变为必然连通。它没有说绕路中的下一跳离具体的 $q$ 更近，也没有说有限束一定保留这一步。图 3 的 $B=1$ 反例区分了这两个命题。另有一条计数保证：入口与导航使用同一合法集合和去重标记，故已打分文件的集合 $V_q\subseteq S$，完整算距次数为 $|V_q|\le |S|$。最终结果是 **$V_q$ 内**的精确 Top-$k$，不必是 **$S$ 内**的精确 Top-$k$。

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

![图4：五个选择率组内，未修补底图、仅几何换边和 Our Scheme 的同轮 Recall–QPS](../attachments/fig-dagscope-paired-topology-10m.svg)

**图 4｜同一束宽、同一搜索内核，改变的是出边。** 每个面板同时画 `original`（不换边）、`reverse_geometry`（含反向提名，只检查几何绕路，不检查中继的目录资格）和 `witness_only`（Our Scheme）。每臂六个实测点，点间连线仅供辨认；竖线是 80% Recall@100 门槛。三臂共享每组的 10 个查询、真值、入口和紧凑行计时布局，重复 6 轮；不与 §6 的完整 CSR 墙钟拼接。[全部点及轮间范围](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv) · [各臂定义与交错计时顺序](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp)

**对底图有效，不等于增益可归因于目录见证。** 逐格固定选择率组和 $B$ 比较平均召回，Our Scheme 对底图 **27 格较高、2 格相同、1 格较低**；唯一降低在 0.25%–0.5%、$B=16$，由 60.7% 到 60.5%。对仅几何换边则是 **4 格较高、16 格相同、10 格较低**。以 2%–5%、$B=256$ 为例：底图 **80.8%**，仅几何 **87.3%**，加目录见证 **87.2%**。这些是同一批查询上 30 个配置格的描述，不是 30 次独立重复。现有数据支持“换边后多数配置的召回高于底图，且可加上可达性保证”；不支持“目录见证本身提高召回”。验证后一个主张，需在未参与选型的目录上保持提名、评分、槽预算和 $B$ 不变，只切换跨目录覆盖检查，比较逐查询召回和算距；这项留出验证未运行。

如果只部署 `B=128/256/512`，这批查询达到 80% **组平均召回**的最小束宽：前三组取 **128**，2%–5% 取 **256**，≥5% 取 **512**。最大范围组在 `B=256` 为 **75.0%**，`B=512` 为 **90.9%**；后一点的六轮 QPS 范围与底图重叠。这些宽度不保证每条查询达标。

## 5. 构建成本、计时与复现

- **底图。** `M=32`、`efConstruction=100`、$\alpha=1.2$；16 线程建底图耗时 1,865.7 秒，285,193,503 条有向边，平均出度 28.52、最大 32。偏移与端点载荷为 1,220,774,020 字节，含 24 字节文件头的完整 CSR 为 1,220,774,044 字节；二者均不含向量与 Catalog。[底图构建记录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-route-a-full-4PvB5q/our/build.json) · [文件大小与指纹](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/graph-origin.json)
- **修补成本。** §4 的内部消融顺扫全图，用 8.47 秒和 480 MB 临时空间建立反向提名表，各臂只物化共同的 26,726 行。[消融日志](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.log)。§6 的外部对照另行修补了所有 10,000,000 行，计时使用真实全图布局，不复用 §4 的紧凑行 QPS。
- **查询计时。** `seed=20261201`，单线程、batch=1；每格预热后交错计时六轮，QPS 为该格 60 次查询除以总秒数。包含路由、成员检查、算距、去重和结果维护，不含位图物化、离线换边或真值核验。数值是热缓存查询内核吞吐，不能直接外推到全量线上服务。50 条查询也参与了方案选择，尚无独立目录留出集或第二个建图种子的结果。
- **复现入口。** Windows / GCC 13.2.0；[驱动首四行的编译与运行命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.cpp) · [原始结果表，筛选 `arm=witness_only`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/beam-topology-sweep-v5.csv)。实验目录无 Git commit，换边头文件与驱动的 SHA-256 前 12 位分别为 `67d6ac0daaaf`、`ab0b34e92f7a`。

## 6. 端到端对照：同一合法集合，一次图导航还是逐段搜索？

**比较的是同一次目录查询的两种执行方式。** Our Scheme 用目录位图约束一次文件图搜索；`iRangeGraph-MR` 是本项目在 [iRangeGraph 单区间算法](https://arxiv.org/abs/2409.02571) 上的多范围适配器。它把文件按规范目录 DFS 序排列，以文件 ID 去重，将允许集合编码成互不相邻的极大半开区间。长度为 1 的区间直接算一次 L2；其余区间各调用一次原生 `TopDown_nodeentries_search`，返回至多 100 项。适配器将行号映回文件 ID，用一个有界堆按（平方 L2，文件 ID）合并并排序。段内保留原生并列选择规则。这不是论文原生支持一次搜索区间并集，也不是对各目录分别建索引。[实际查询与合并代码](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/src/irg_main.cpp)

这个对照检验 §1.3 的索引选择。目录链接可使合法文件散落在 DFS 排列的多个位置；逐段方案能借用原生区间索引，但会为不同区间分别启动。共享图只用一个导航束，却可能因入口或束宽漏掉近邻。下文先看同口径的实测前沿，再单独核对 10M 上的区间碎片和算距。

### 6.1 已完成的配对测量：SIFT1M 前 100,000 条

40 个冻结查询全部使用：20 个直属、20 个递归。两臂逐查询核对了完整合法文件 ID 集和查询向量，并在该集合里穷举核验 Top-100。Our Scheme 的 100,000 行在计时前全部物化；iRangeGraph 重载匹配同一 DFS 顺序的完整 `M=16, efConstruction=200` 索引。两臂均为单线程、batch=1，每个查询预热一次后重复 6 轮。计时包含路由或逐区间调用、打分及最终合并排序，不含事先生成位图或区间计划的时间。

| 平均 Recall@100 门槛 | Our Scheme：最快达标实测点 | iRangeGraph-MR：最快达标实测点 |
|---|---|---|
| ≥80% | B=32；87.825%；47,716 QPS；314.33 次 L2/query | ef=64；88.900%；2,937 QPS；1,491.93 次 |
| ≥99.8% | B=256；99.850%；8,206 QPS；960.15 次 | ef=128；99.825%；2,484 QPS；1,768.30 次 |
| 100% | 六档均未达到，最高 99.950% | ef=256；100%；1,890 QPS；2,120.08 次 |

在实际召回最接近的 99.8% 门槛，两臂只差 0.025 个百分点，Our Scheme 的实测 QPS 为对方的 **3.30 倍**。该倍数只属于这 40 个查询。Our Scheme 原生使用 `uint8`，iRangeGraph 原生使用无损转换后的 `float32` 及分层边布局，因此这一差异包含数据布局和适配器的开销，不能全部归功于换边。`B` 限制全局导航束，`ef` 作用于每个非单点区间，并非同一种预算。

![图5：Our Scheme 与 iRangeGraph-MR 的实测帕累托前沿，右侧放大高召回区](../attachments/fig-dagscope-irangegraph-mr-pareto-100k.svg)

**图 5｜外部基线，100k 配对实测。** 两个面板均含 Our Scheme 和 iRangeGraph-MR；右侧放大高召回区。圆与方形为各方法自己的实测非支配点；叉号是被同一方法另一实测点支配的配置。只在同一召回门槛内选点，不在连线上插值。[全部 12 个点、p95 与算距](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-paired-100k/paired.csv) · [逐计划核验与复现命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-paired-100k/report.txt)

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

![图6：同一批递归目录上，精确 PreFilter 与 B=512 的 Our Scheme 每查询完整算距](../attachments/fig-dagscope-exact-prefilter-work-10m.svg)

**图 6｜用精确 PreFilter 核对少算了多少向量。** 每行是同一组的 10 条查询，两端分别为精确 PreFilter 与完整 CSR 上固定 $B=512$ 的 Our Scheme，横轴取对数。最大一组由每查询平均 **1,214,292.4 次**降至 **7,965.3 次**，对应召回分别为 **100% 和 90.9%**；最小一组为 **31,889.9 次与 3,415.3 次**，召回 **100% 和 99.6%**。这张图只比较工作量：已有 PreFilter 记录预热 3 条、重复 3 轮，完整 CSR 预热 10 条、重复 6 轮，不把两份日志拼成等召回 QPS 加速比。[五组 PreFilter 原始记录：各组 `pre.json`](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/sift10m-selectivity-50/) · [完整 CSR 的 `B=512` 点](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-10m-our/measured/strata.csv)

**10M 的 iRangeGraph-MR 实验已暂停，无完整搜索结果。** 最近完整提交的是深度 10，深度 9 仅开始构建；已停止构建器与调度进程，保留检查点，不自动续跑。此轮构建保留全局段树、原生 `process_node` 与剪枝规则；按层落盘，抽样由种子 `20261201` 与节点区间固定。计划参数为 `M=16, efConstruction=200, edgeLimit=16`；完整边索引校验后才可测五组各六档 `ef` 的 Recall 与 QPS。目前可比较的是 §6.1 的 100k 配对结果，以及本节 10M 的区间计数与 Our Scheme 实测；不外推 10M 加速比。[暂停位置](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/measured/constructor.log) · [构建资格校验](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/build_qualification.json) · [运行命令](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/runs/irg-v5-global-native/measured/commands.json)
