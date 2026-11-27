---
type: idea
status: raw
created: 2026-11-23
updated: 2026-11-23
hypothesis: "在 Wikipedia 分类 DAG（≥300k 节点，SCC 凝缩后）上，tree-cover 标签的段数 m 满足 p99 ≤ 8、均值 ≤ 2；用 m 段连续扫描替代 Roaring 位图，在 0.1% 选择性下 scope 解析延迟降 ≥3×，且条目侧仍只需 1 个整数标签"
next_action: "只做静态测量：从 categorylinks dump 建 DAG、凝缩 SCC，按单一生成树算 m 的分布（均值/p50/p99/max）与节点标签总区间数；不建 ANN。若 m_p99 > 8，改测 m 段扫描与位图解码的交叉点并记录该阈值。"
evidence: []
project: rbac-vector-search
tags: [idea, ann/filtered, vector-db]
---

# idea-dag-scope-contiguity

一句话：多父继承不会让条目复制；代价从「空间」挪到「每查询 m 段」。要测的是真实分类体系上 m 的分布，以及 m 段扫描与位图/复制的交叉点。

## 结构区分（先拆清楚，否则结论会反）

| 关系 | 结构 | 条目侧标签 | 每查询段数 | 复制 |
|---|---|---|---|---|
| 单父树 | tree | 1 个后序号 | 1 | 0 |
| 多父继承 | DAG | 1 个后序号 | m | 0 |
| agent scope = 目录并集 | DAG + 查询并集 | 1 | Σm | 0 |
| 文件被显式授予多个 agent | 任意集合 | 无区间表示 | — | m 份或位图 |

只有第四行是 RBAC 式的任意集合；前三行都能用 tree cover 保持「一条目一标签」。把四行混成一句「多归属」，就会误以为多父必然要复制。

## 实例化：公司部门 + 共享文件

全公司一个库是对的：分部门建库 = 按部门复制（m 份向量/索引），只该在合规或租户边界做物理隔离，不该按部门做。但这个场景有**两类边**，混在一起就会误判：

1. `dept → dept`（一个部门隶属多个上级）：继承边，scope = 后代集，1 标签/条目 + m 段。
2. `file → dept`（共享文件）：**显式多归属**，不是继承。多数企业共享是临时/例外/只读；塞进层级会让每次共享变成拓扑变更，并让祖先标签膨胀。

推荐两层：

| 层 | 负责 | 数据结构 | 变更代价 |
|---|---|---|---|
| 命名空间 / 组织 DAG | scope 剪枝 | 后序 1 标签；节点 m 个区间 | 拓扑变更（reorg）= 块搬移 |
| ACL / 共享例外 | 精确授权 | 位图或 posting | 成员变更 = O(1) bit |

查询 = `scope(org) ∩ ACL`。把「共享给 B」编码成 DAG 边只有在**向上闭合**时才对：B 的所有父部门也能看到。若只对 B 可见（need-to-know），可见集不是理想，任何区间编码都失效，只能位图。

方向别搞反：目录语义的 scope 是**后代集**（祖先查询子孙）；角色继承常是「子角色继承父角色授权」，用户可见集是**祖先集**。两者都能用 tree cover（反一下边），但标签不同，不能混在一条边上。

公司场景的规模：部门 10³–10⁴、深度 4–8、交叉边稀疏 ⇒ m 通常是个位数 [推断]，元数据几乎免费。真正的成本在 ANN：10M 文件 / 1000 部门 ≈ 每条目 0.1% 选择性，正是图索引退化、块级布局能吃到红利的中段。所以公司场景的研究重点不是 DAG 标签，而是 **scope 选择率分布 + 块布局**。

外推风险：公司组织图无公开数据，用 Wikipedia 分类 DAG 测 m 是上界代理；结论要说明这一点，不能直接说"企业场景已验证"。

## 机制（[已知]）

tree cover（Agrawal et al., SIGMOD 1989；综述 Zhang/Bonifati/Özsu, arXiv:2311.03542）：一棵生成树 + 后序编号；目录标签 = 若干区间，沿非树边从子节点继承、剪掉被包含的区间；条目是叶子，恰好 1 个整数。scope 解析 = m 次二分 + |S| 次连续读，剪枝后区间互不相交，**无重复扫描、无去重**。

交叉点（算术，未实测）：$T_{seg}\approx m(\log N+1)+|S|$，$T_{bitmap}\approx N/64+|S|$。N=1.94M 时 $m^*\approx N/(64\log N)\approx1.4\times10^3$。即 m 在百级以内时，m 段扫描按答案规模计费，位图按全库宽度计费。

## 为什么可能成立

- 论文的 WIKI-Dir 是把 Wikipedia 分类 DAG「每个条目选一条路径、丢弃其余链接」压成 canonical tree（§V-A）。多父从未被评测，平均深度 11.95 也是压平后的产物。
- TrieHI 的 Inc 是 Roaring bitmap，读路径仍要逐位 test；m 段是连续块，可交给 IVF/块级执行器做块级剪枝。
- 条目侧不复制 ⇒ 向量只存一份（1024-d fp32 = 4 KB/条，1.94M ≈ 7.9 GB，与表 V 的 7,925 MB 一致）。要复制也只能复制 PQ 码（约 96 B）或 ID（4 B）。

## 最接近的工作与差异

- tree cover / path-tree / DAGGER：可达性点查，静态或插入删除；没有与 ANN 执行器耦合，也没测真实分类体系的 m 分布。
- GRAIL / FERRARI：k 棵生成树做近似，条目侧 k 个标签；方向相反（复制条目换查询 1 段）。
- Honeybee / Veda / SIEVE：RBAC 复制/分区，针对上表第四行（任意集合），没有继承结构可用。
- [[wang-2026-directory-aware]]：只做树，且数据集把 DAG 压成树。

[已检索 arXiv 2026-11-23；未见「tree cover + filtered ANN」的直接工作]

## 决定性实验

单变量：只测静态。数据 = Wikipedia categorylinks dump 凝缩 SCC 后的 DAG（≥300k 节点）。指标 = m 的均值/p50/p99/max、节点标签总区间数、随机 scope 的解析延迟（m 段二分 vs Roaring 解码）。阈值写死：p99 ≤ 8 且解析快 ≥3× → 推进；p99 > 64 → 放弃，回退位图/复制。

## 风险

- 顶层分类的 m 可能极大，必须按查询深度分层报，不能只报全局均值。
- Wikipedia 分类图有环，必须先凝缩；凝缩后的结构未必代表企业 ACL / agent scope。
- 若执行器是 HNSW，连续块只剩 cache miss 收益；这条线默认 IVF/块级索引。

## 关联

- 概念：[[directory-scope-filtering]]、[[filtered-vector-search]]、[[access-controlled-vector-search]]
- 项目：[[rbac-vector-search]]、[[vector-index-frontier]]
