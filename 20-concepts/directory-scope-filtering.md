---
type: concept
status: solid
created: 2026-11-19
updated: 2026-11-29
aliases: [directory filtering, hierarchical scope filtering, DSQ, DSM, path filtering, polyhierarchy, multi-membership, symlink, hardlink, path-aliasing]
sources: ["[[wang-2026-directory-aware]]", "[[kim-2026-racorn]]"]
tags: [concept, vector-db, filtered-retrieval]
---

# directory-scope-filtering

## 是什么

按**层级命名空间**划定检索范围：`/src/` 递归包含 `/src/core/`、`/src/api/` 下的一切；`/src/` 非递归只含直接绑定在 `/src/` 的项。谓词是拓扑的（祖先/后代/兄弟/排除），不是 flat 的 `category = "finance"`。

典型负载：代码库、企业 wiki、个人文件系统、agent 的 memory / resources / skills 命名空间。

## 四种表示（成本画像）

| 表示 | 递归 scope | 非递归 scope | MOVE（子树 m_u 个目录） | 存储 |
|---|---|---|---|---|
| 只存直接父路径（PE-ONLINE） | 枚举 m_q 个目录键 + 取 posting + 并集 | 一次查表 | 重映射 m_u 个路径键 | 1 份/条 |
| 物化全部祖先（PE-OFFLINE） | 一次查表 | `SetTotal \ ⋃SetChildren`（c 次） | 重映射 m_u + 改 t 个祖先 posting | t 份/条 |
| Trie 节点聚合（TrieHI） | 路径遍历 O(t) + 读 `Inc` | `Inc(p) \ ⋃Inc(children)` | 重挂子树 + 改 t 个祖先聚合 | 拓扑 + 每节点 bitmap |
| **DFS 编号 / 嵌套集**（论文未测） | 一次区间过滤 `tin(p) ≤ tin ≤ tout(p)`，O(1) | `tin == tin(p)` | 重编号整棵子树（O(子树条目）），或换 order-maintenance 分数标签得 O(1) 摊还 | 每条 1 个整数 + 每节点 1 个整数 |
| **路径前缀范围查询**（论文未测） | 一次范围扫 `path ∈ [p, p+0xFF]` | 等值 | 改名要重写子树内全部字符串 | 1 份/条 + 前缀索引 |

关键不变量（TrieHI）：

$$\mathrm{Inc}(v)=\mathrm{Local}(v)\cup\!\!\bigcup_{w\in\mathrm{Child}(v)}\!\!\mathrm{Inc}(w)$$

有了它，子树聚合就是**可复用对象**：递归查询读一次、MOVE 只改受影响祖先、非递归用差集算出。等价地，PE-OFFLINE 的祖先 posting 也满足同一个恒等式，只是把 `Inc` 摊成了 m_q 个键。

MOVE 的正确祖先更新协议：设 `A⁻`/`A⁺` 为去掉公共祖先后「旧独有 / 新独有」的祖先集合，则对子树聚合集 `S`：`A⁻` 删 `S`、`A⁺` 加 `S`，公共祖先不动。

## 三方权衡：DFS 编号不是免费的

递归 scope 的本质是**树包含谓词**，而树包含在数据库里早就被归约成一维区间：先序遍历（preorder）给每个节点 `tin`/`tout`，则 `u` 是 `v` 的祖先 ⟺ `tin(u) ≤ tin(v) ≤ tout(u)`（Celko 的 nested set；XML 侧的经典做法是 Zhang et al., SIGMOD 2001 的 containment query 与 Grust et al., SIGMOD 2002 的 staircase join）。于是「子树检索」= 「`tin` 上的范围过滤」，元数据从「每条 × 深度 个祖先 ID」降到「每条 1 个整数 + 每节点 1 个整数」。

但它不是免费的，因为三个性质只能拿两个：

| 想要 | 代价 |
|---|---|
| 每条一个**稳定**标签（不需因结构调整改 payload） | 只能物化祖先（PE-OFFLINE / TrieHI），元数据 O(entries × depth) |
| 递归 scope **O(1)** | 要么物化（同上），要么用 DFS 区间（标签随 MOVE 变） |
| 子树 MOVE **O(1)**（相对子树规模） | 只能靠稳定节点身份 + 祖先聚合（TrieHI），或 order-maintenance 分数标签（DFS 变体） |

- DFS 编号：查询 O(1)、存储 O(entries + nodes)，但 MOVE 要么重编号子树（O(子树条目)），要么换分数/大整数标签（Bender 等的 order-maintenance，O(1) 摊还但标签变长、需重平衡），且**标签在向量 payload 里时要写回条目**。
- TrieHI：目录身份稳定、MOVE 只改祖先聚合，但存储最大（该文实测 WIKI +5.1%），且解析比 PE-OFFLINE 慢 14%。
- 所以「前缀树 + DFS 编号 = 显然更优」只在 workload 以**读**为主时成立；写密集场景里 TrieHI 的祖先聚合仍有存在理由。

### PE-OFFLINE 与 TRIEHI：集合相同，键与维护不同

两者的聚合集合内容相同（都含后代条目），递归都是一次查表；差别在**用什么当键**、以及结构变更时改什么：

| 维度 | PE-OFFLINE | TRIEHI |
|---|---|---|
| 键 | 完整路径字符串 | 节点身份（segment / children / parent） |
| 存储 | 每 entry 物化 t 份祖先 posting + t 个完整路径串 | 每节点一个 `Inc` 位图；路径段只存一次（前缀共享） |
| 递归 | 一次路径键查表 | O(t) 定位 + 一次 `Inc` 读 |
| 非递归 | `SetTotal − ⋃SetChildren`（c 次子键查 + 差集） | `Inc(p) − ⋃Inc(children)`（子指针直达 + 差集） |
| MOVE | O(m_u) 路径键重写 + O(t) 祖先集合更新 | O(t) 祖先集合更新 + 重挂，**与后代目录数无关** |
| MERGE | O(m_u + t)，路径键冲突时合并字符串键 | O(t + r)，节点级递归合并；非冲突子树整棵重挂 |

- 两者都**复制条目 id** t 次；TRIEHI 省的是路径字符串与键重写，不是位图大小。
- 三设计（含 PE-ONLINE）的 Entry-ID 集合在论文实现里**都是 Roaring 位图**（§V-A：“Entry-ID sets are represented by Roaring bitmaps”）；所谓 posting list 就是位图，差别在键与聚合位置，不在集合数据结构。
- 我们的 DSQ 实验只实现了 TRIEHI 结构（节点 `Inc` + Local）；真正的扁平 PE-OFFLINE 查询代价相同，差别会出现在构建、内存与 MOVE/MERGE，这三项本轮未测。

## 抽象：两个轴 + 一个绑定假设

形式化：目录图 $G=(D,E)$（树或 DAG）、条目集 $V$、绑定关系 $B\subseteq V\times D$（多归属时一个条目可绑定多个目录）、查询 $(x,p,\text{rec})$ 解析出候选集 $S\subseteq V$，再交给同一个 ANN 执行器。

三种设计只是两个独立轴的取值：

| 轴 | 取值 | 影响 |
|---|---|---|
| 聚合范围 | `Local(v)` / `Inc(v)=Local(v)∪后代` / `Inc+Local` | 递归是 $m_q$ 次 posting 并还是 1 次聚合读；写放大 |
| 键 | 路径字符串 / 节点身份 | DSM 是否要重写子树内的键 |

- **PE-ONLINE** = `Local` + 字符串键；**PE-OFFLINE** = `Inc` + 字符串键；**TRIEHI** = `Inc` + 节点键（+ 拓扑）。
- 查询：递归 ONLINE 为 $O(m_q)$ 次查表 + 并；OFFLINE/TRIEHI 为 1 次聚合读（外加路径定位 $O(t)$）。非递归 ONLINE 1 次查表；OFFLINE/TRIEHI 为 `Inc(v) − ⋃Inc(child)`（$O(c)$，TRIEHI 省掉子键查找）。
- 所以 **OFFLINE 与 TRIEHI 的查询代价相同**，真正的分叉在键：MOVE 是 $O(m_u)$ 路径键重写 + $O(t)$ 祖先集合，还是 $O(t)$ 祖先集合 + 一次重挂。

**差集的成立条件**：`Inc(v) − ⋃Inc(child) = Local(v)` 只在**单绑定**下成立。多归属时条目可同时绑定在 $v$ 与 $v$ 的后代，差集会把它减掉；此时必须额外存 `Local`（存储 +$N$ 条，$N\ll N\cdot t$），非递归变成一次直读。论文的 OFFLINE/TRIEHI 都假设单绑定，因此都没存 Local。

**位图不是分叉点**：三者的候选掩码集合相同（多归属时也由位图自动去重），ANN 代价只由 $|S|$、选择率、索引类型决定；位图只是集合的表示。


## 多归属：DAG 继承与显式多归属是两件事

「一个文件属于多个目录 / 多个 agent」有两种结构，代价完全不同：

| 关系 | 结构 | 条目侧标签 | 每查询段数 | 复制 |
|---|---|---|---|---|
| 单父树 | tree | 1 个后序号 | 1 | 0 |
| 多父继承（文件是 DAG 节点，边 = 包含） | DAG | 1 个后序号 | m | 0 |
| agent scope = 目录集合的并 | DAG + 查询并集 | 1 | Σm | 0 |
| 文件被显式授予多个 agent（无继承） | 二部图 / 任意集合 | 无区间表示 | — | m 份或位图 |

**多父继承不让条目复制**：DAG 的代价落在查询侧的段数 m，不在条目侧。机制是 tree cover（Agrawal et al., SIGMOD 1989；综述 Zhang/Bonifati/Özsu, [arXiv:2311.03542](https://arxiv.org/abs/2311.03542)）：取一棵生成树、按后序编号；目录节点 u 的标签是若干区间的集合，沿非树边继承、剪掉被包含的区间；条目是叶子，标签恰好 1 个后序号。于是

- scope 解析 = m 次二分 + 扫过 |S| 个条目；剪枝后区间互不相交，**没有重复扫描，也不需要去重**；
- 条目按该后序物理排列时，每个区间是一段连续块 → m 段顺序读，而不是随机 gather。

所以「要连续就得复制」只在**要求每 scope 恰好 1 段**时成立；放松到 m 段，复制因子归零。反面代价是**目录节点标签的规模**：经典 tree cover 的最坏索引规模是 O(|V|²)，即单节点可到 O(|V|) 段；稠密偏序（二维格这类）会接近这个量级。

### 两处容易搞反的代价

1. **子树 MOVE 在 DFS 序里是块搬移**，不是「重排整个数组」：子树本来就是一段连续块，删除 + 插入 = 两次 memmove，代价 O(子树条目)。真正贵的是**成员变更**（单条 grant/revoke），那要在 m 段里插入/删除。TrieHI/位图正好相反：成员变更 O(1) bit，拓扑变更 O(子树 × 祖先)。所以不是「静态 vs 动态」，而是**拓扑变更 vs 成员变更**的配比。
2. **「排序 → 顺序流读」只在精确扫描或块级索引上成立**。图 ANN（HNSW）仍要跳边，物理连续只省 gather 的 cache miss；要吃到红利得用 IVF/块级执行器（[[wang-2026-directory-aware]] §V-E 的 PG 连通性退化就是反证）。

### 复制粒度：向量 / 码 / ID

向量级复制不可行：1024-d fp32 = 4 KB/条，1.94M 条 ≈ 7.9 GB（与论文表 V 的 7,925 MB 一致），复制一份就翻倍。可行的是**码级复制**（PQ 约 96 B/条 ⇒ 186 MB）或 **ID 级复制**（4 B/条，但向量访问重新变成 gather）。「复制 vs 位图」不是二选一，而是三层。

## 链接：物理树与路径 DAG 是两个东西

TrieHI 的定义默认两件事：一条路径唯一确定一个对象；因此 scope 是一个子树。真实文件系统只保证前者的 **inode 版本**，后者不成立。

- POSIX 允许实现拒绝目录硬链接，Linux/macOS/Windows 实际都拒绝（`link(2)` 对目录 `EPERM`）。所以**目录的 inode 图仍是树**：每个目录只有一个真实父。
- 打破「一路径一对象」的是**别名**：符号链接、Windows junction / reparse point、bind mount（`..` 在挂载点处按挂载命名空间解析，不是纯 inode 函数）、文件硬链接、快照、大小写不敏感与 Unicode 归一。它们让**路径图**变成 DAG，而不是让 inode 图变成 DAG。
- 所以「一个目录挂在多个父下」在 inode 层是假命题；在路径层它是别名边。两者查询侧代价相同（scope 并上目标），写协议完全不同：别名是「加/删一条边」，不是「改一个父指针」。

| 边 | 方向 | 闭合性 | 查询侧 | 写侧 |
|---|---|---|---|---|
| 包含 `dir → child` | 祖先看到全部后代 | 上闭 | 子树 / 区间 | 重挂 + 改祖先聚合 |
| 别名 `entry → target` | 只有源路径的祖先看到目标；目标的真实祖先不变 | **不闭合** | scope 并上目标 scope | O(1) 加/删边；**不要**物化闭包 |
| 授权 `principal → object` | 任意 | 无 | 位图 / 复制 | 成员变更 O(1) |

形式化（follow 语义）：

$$\mathrm{Reach}(v)=\mathrm{Local}(v)\cup\!\!\bigcup_{e=(v,w)\in E_c\cup E_a}\!\!\mathrm{Reach}(w),\qquad \mathrm{Scope}(p)=\bigcup_{v\in\rho(p)}\mathrm{Reach}(v)$$

$\rho(p)$ 是路径 $p$ 解析出的节点集合（别名使它多值）。$|E_a|=0$ 时退化为 TrieHI 的 `Inc` 不变量；$|E_a|>0$ 时它是 DAG 上的可达性不动点。**式子不变，闭包与去重变了。**

四个必须写死的语义开关：

| 开关 | 取值 | 影响 |
|---|---|---|
| follow | nofollow / follow | nofollow 下路径图是树，TrieHI 精确；follow 下是可达性 |
| 返回粒度 | 条目（路径）/ 对象（inode/内容） | 决定标签重数与去重口径 |
| 递归 | 子树 / 仅直接子项 | 非递归只在「直接子项」层生效 |
| 快照 | live / point-in-time | 链接在 crawl 与 query 之间变化时结果不同 |

两个直接后果：

1. **路径字符串不再是稳定的 scope 键。** 加/删一条别名边会改变所有「解析时经过它」的路径的 scope，而路径字符串不变。按路径缓存 scope 的命中率随 link churn 下降；「scope 是可复用对象」只在键 = 解析后的节点集合时成立。
2. **折叠别名边会变成递减可达性。** 树里 MOVE 能按 $A^-/A^+$ 直接增删，因为目标只有唯一父；别名图里目标可能经另一条路径仍可达（菱形），删边不能从祖先聚合里减掉，需要引用计数或重算。这正是 deck 里「DAG 的 MERGE 先做可达性检查」的一般形式。

### 方案：树层不动，别名做覆盖层

不要为了链接把整个索引改成 DAG。树层保留 TrieHI / 区间标签（负责 nofollow 与规范位置），别名作为**边表 + 查询时展开**：

$$\mathrm{Scope}(p)=\mathrm{Inc}_{tree}(p)\;\cup\bigcup_{e\in E_a(\mathrm{subtree}(p))}\mathrm{Scope}(e.\mathrm{target})$$

- 源码子树里的别名边集合，本身又是一次「子树聚合」——同一套结构复用两层。
- 插入/删除一条边 = 只改**源路径祖先**上的边集合，O(|Anc(source)|)；**不需要**碰目标的祖先，也不需要可达性引用计数。
- 删边永远安全：目标若还有另一条路径可达，查询时的并集自然保留它；若没有，它自然消失。
- 代价落在查询：$O(|E_a(\mathrm{scope})|+\sum|L(\mathrm{target})|)$。根查询会枚举全部别名，但根查询本来就不需要 scope 剪枝。

这是对「$A^-/A^+$ 在 DAG 上不成立」的直接回答：**不物化闭包，就不需要递减可达性。**

三种物化程度，按 link churn 选：

| 策略 | 每对象标签 | 插入边 | 删除边 | 查询 | 适用 |
|---|---|---|---|---|---|
| **懒展开（推荐）** | 1 | O(\|Anc(source)\|) | O(\|Anc(source)\|) | 别名子树的并 | 真实 FS（链接稀疏且会变）[推断] |
| **闭包折叠** | 1 | O(\|Anc(source)\|·\|L(target)\|) | 引用计数 / 重算 | O(1) | 只读快照、热 scope |
| **路径多重集** | k | O(1) | O(1) | k 次查找 + O(\|R\|) 去重 | 文件级硬链接多、目录别名少 |

注意 **k 不是硬链接数**：目录别名会让目标子树里每个对象的路径重数相乘，k 可以爆炸。所以目录别名只能走「折叠/展开」，不能走路径多重集；文件别名（k = nlink）才适合多重集。

### 连续性：目录别名连续，文件别名不连续

- **目录别名**（symlink/junction 到子树）：目标 scope 本身就是规范序里的区间 → m 段连续扫描，不复制、不 gather。
- **文件别名**（硬链接/文件 symlink）：目标是单个叶子，落在别的子树 → 每次查询 k 次单点 gather；k 小可忽略。
- **一个对象不可能在两个位置都连续**：要两份 scope 都连续就得复制向量（或 PQ 码）；不复制就只能「主位置连续 + k 次间接访问」。这是「scope 即索引顺序」在链接场景的硬边界。
- 查询 `/` 或同时包含源与目标时，同一对象会从两条路径被扫到；去重 O(|R|)，与结果集同阶，不能省。

### 管线新增的处理

| 阶段 | 新增 | 代价 |
|---|---|---|
| crawl | follow 策略、按 `(dev, ino)` 的 visited set、环检测、挂载边界 | O(V+E) |
| 枚举 | follow 语义下枚举**节点**，不是**路径**（r 个菱形有 2^r 条路径） | O(V_reach+E_reach) |
| 去重 | 嵌入前按 inode / content hash 去重 | 省 k× 嵌入 |
| 规范化 | 每对象选 canonical path，维护别名表 | O(1)/对象 |
| 索引 | 1 向量 + k 绑定 | k×4B（不是 k×4KB） |
| 查询 | 解析链 BFS + scope 展开 + 去重 | \|E_a\| + \|R\| |
| 展示 | 结果路径显示查询 scope 下的路径，不是 canonical path | 存 k 绑定或回算 |
| 更新 | 内容按 inode 失效一次；链接 1 条边；删除区分 unlink 与 rm（nlink） | O(1) / O(\|Anc\|) |
| 缓存 | scope 键带解析依赖，relink 失效 | 依赖追踪 |

**「文件链接」若是内容引用**（wiki link / import / 快捷方式），它是关联边不是别名边：不改变 scope 成员，只影响召回扩展。把它和 scope 混在一个算子里，会得到一个既不确定又不可剪枝的图遍历——两种边要分开建模。

### 评测口径（链接版）

- **去重口径写死**：recall 的分母是对象还是条目？重复结果算不算命中？否则同一实现能报出两个数。
- **报 k 与 λ 的分布**，不只均值：每对象别名数、每目录链接数、被别名子树的规模；分 workload（普通仓库、pnpm `node_modules`、Nix store、Windows junction、照片库硬链接）。
- **报 follow 语义下可达节点数与路径数之比**：这是「枚举节点」和「枚举路径」的成本差，也是 DAG 路径爆炸的直接证据。
- **外部效度**：WIKI-Dir 是把分类 DAG 压成树，没有真实链接；用它评测 follow 语义等于没测。
- **基线要加 DAG 可达性索引**：tree cover / path-tree / k 棵生成树（GRAIL/FERRARI 系）是现成的可达性标签，比较对象应是「它们 + ANN」，而不是只和 PE-ONLINE/PE-OFFLINE 比。

## 索引层真正的优化：让 scope 成为索引顺序

前述所有设计都只优化**元数据**，ANN 执行器仍然拿到一个候选掩码再搜（因此图连通性随 scope 变窄而退化，见评测口径一节）。真正能动到 99% 成本的做法是：**按 DFS 序物理组织向量**（或按 scope 切 IVF list / 有序分块），让目录 scope 变成一个**连续的物理块**，从而块级剪枝、顺序扫描、预取都成立。代价是 MOVE 触发重排（或按「新增块 + 后台合并」的 LSM 式处理）。这是索引层与元数据层的联合设计，目前没有论文给同口径数字。

**range graph 的层复制**：iRangeGraph §2.2——每个对象在每层出现一次、每层最大出度 $d$，空间 $O(nd\log n)$；纯树也要付这份。DAG 按路径展开再乘路径重数 $k$（$r$ 个菱形有 $2^r$ 条路径，可指数）。对 laminar 族，目录层级本身是高扇出、低深度的多分支树：子树 = 1 个节点，不是 $O(\log n)$ 个 canonical 段；共享子树是一个节点被多次引用，不是整棵复制。所以「DFS 序 + range graph」是基线，「层级骨架 + 选择性物化」才是目标；拷贝因子从 $k$ 变成 $t_{\text{hot}}$。推导与算术见仓库 `Agent-Vector-Database/doc/directory-scope-dag-ann.md` §4.1。

## 评测口径（这类系统最容易自欺的地方）

- **区分三层延迟**：目录解析（µs）→ ANN 在候选集内排序（ms）→ 端到端。目录设计的收益只在第一层；把三层混在一起报会放大或掩盖结论。
- **非递归与递归的赢家相反**：任何物化聚合的设计在非递归上都要付 `O(c)` 差集，而「只存直接父路径」在这条路上最快。别用单一 workload 选型。
- **尾部优先**：展开式设计的均值可能只差 3 倍，但 P99.9 差 600 倍（2.65 s vs 4 ms，[[wang-2026-directory-aware]] 表 IV）。
- **scope 变窄会反噬 ANN**：PG 图在候选掩码下连通性变差，深度越深、scope 越窄，端到端可能反而更慢（该文 §V-E 的实测现象）。IVF 的探测开销则更平稳。
- **质量曲线重合往往不是发现**：若三种实现的 scope 解析都精确，nDCG/Recall 的差异只反映 ANN 噪声，不构成设计比较。

## 边界

- 目录不是 flat 属性：任何 `path IN [...]` 的写法都把拓扑压平成枚举，递归查询成本随子树目录数线性增长。
- 目录语义**不该**在应用层做：外部目录存储 + 大析取谓词会让读路径无法与 ANN 协同剪枝，写路径要跨两个系统保持一致。
- 目录结构会变（MOVE/MERGE、归档、改名）：把路径字符串当主键的实现，每次结构变更都要重写子树内的键；把节点身份当主键（trie / 父指针）才只需要拓扑操作。
- **路径不是身份**：同一对象可有多条路径（软链接、硬链接、bind mount），scope 必须按对象去重；按路径计数会虚高，按对象计数会把解析成本藏起来。
- 与 [[filtered-vector-search]] 的关系：那是「谓词与向量无关且任意」的极端；目录是「谓词有结构、可物化聚合」的特例，因此能做得更便宜——但只在谓词确实是目录时成立。
- **组织/权限继承与命名空间继承是两条边**：共享文件通常是 ACL 事件，不是拓扑事件。把例外塞进层级，会让每次授权变更都变成拓扑变更。

## 待验证

- **DFS 编号 / nested set** 作为第四种表示的同口径实测：该文 WIKI-Dir 有 1.94M 条目、平均深度 11.95，物化祖先需要约 2.3×10⁷ 个 ID 槽；区间标签只需 1 个整数/条 + 1 个整数/节点（10¹ 量级 MB），解析从 µs 降到一次范围判断。没有任何论文给出这组对比。
- **写多读少时的 MOVE 代价**：DFS 区间 + order-maintenance 分数标签（摊还 O(1)、标签变长、需重平衡）与 TrieHI 的重挂 + 祖先聚合，在真实 MOVE/MERGE 分布下的延迟/P99 对比。
- **按 scope 排序的 ANN**（块级剪枝）：已有单归属三臂结果，见 [[exp-20261128-dsq-triehi]] 的 exp2 节；递归负载以全库 scope 为主，尚不能回答窄 scope 的等 recall 性能、多父 DAG 或物理分块扫描收益。
- MOVE/MERGE 的成本分布（含冲突率）——现有多数论文只给曲线或只给渐近式。
- **别名密度与 k 分布**：真实 workload 的 λ（每目录链接数）、k（每对象路径重数）、被别名子树的规模；pnpm/Nix 与普通仓库的差异决定懒展开 vs 折叠。
- **懒展开 vs 闭包折叠的交叉点**：给定 λ、churn、查询分布，比较「每次查询并别名子树」与「建时折叠 + 引用计数」的总成本与 P99。
- **relink 的尾部**：一条 `ln -s` 能让 scope 从空变整棵子树；follow 语义下 P99.9 可能比树 MOVE 更差，且与结果集大小相关，不只是元数据。
- **层级物化 vs range graph 的拷贝成本**：同 recall 下比较 ①DAG 展开 + range graph（$k\cdot O(\log n)$）、②规范序 + range graph（$O(\log n)$）、③命名空间层级（$t_{\text{hot}}$）；按 item 的路径重数分层报内存与 P99，不只报均值。