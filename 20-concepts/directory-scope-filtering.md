---
type: concept
status: solid
created: 2026-11-19
updated: 2026-11-19
aliases: [directory filtering, hierarchical scope filtering, DSQ, DSM, path filtering]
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

## 索引层真正的优化：让 scope 成为索引顺序

前述所有设计都只优化**元数据**，ANN 执行器仍然拿到一个候选掩码再搜（因此图连通性随 scope 变窄而退化，见评测口径一节）。真正能动到 99% 成本的做法是：**按 DFS 序物理组织向量**（或按 scope 切 IVF list / 有序分块），让目录 scope 变成一个**连续的物理块**，从而块级剪枝、顺序扫描、预取都成立。代价是 MOVE 触发重排（或按「新增块 + 后台合并」的 LSM 式处理）。这是索引层与元数据层的联合设计，目前没有论文给同口径数字。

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
- 与 [[filtered-vector-search]] 的关系：那是「谓词与向量无关且任意」的极端；目录是「谓词有结构、可物化聚合」的特例，因此能做得更便宜——但只在谓词确实是目录时成立。

## 待验证

- **DFS 编号 / nested set** 作为第四种表示的同口径实测：该文 WIKI-Dir 有 1.94M 条目、平均深度 11.95，物化祖先需要约 2.3×10⁷ 个 ID 槽；区间标签只需 1 个整数/条 + 1 个整数/节点（10¹ 量级 MB），解析从 µs 降到一次范围判断。没有任何论文给出这组对比。
- **写多读少时的 MOVE 代价**：DFS 区间 + order-maintenance 分数标签（摊还 O(1)、标签变长、需重平衡）与 TrieHI 的重挂 + 祖先聚合，在真实 MOVE/MERGE 分布下的延迟/P99 对比。
- **按 scope 排序的 ANN**（块级剪枝）对 QPS–recall 的影响，与「候选掩码 + 图/IVF」相比是否真的能吃掉那 99%。
- MOVE/MERGE 的成本分布（含冲突率）——现有多数论文只给曲线或只给渐近式。