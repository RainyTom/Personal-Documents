---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: filtered-search-cross-domain
---

# 增量 DAG 论文精读 | 用锚点把可达索引的重复信息延后读取

**原题：** Incremental Reachability Index  
**作者：** Laurent Bulteau、Pierre-Yves David、Florian Horn、Euxane Tran-Girard  
**发表：** LIPIcs，SEA 2025  
**来源：** [正式入口](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SEA.2025.9)  
笔记：[[bulteau-2025-incremental-reachability]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** 对按拓扑序追加的 DAG，新节点建自己的可达索引，不回写既有节点；锚点版本进一步减少重复存储。
- **学术价值：** 连接在线链分解与局部索引，并用锚点控制读时补全（§2–3）。
- **工业价值：** 为不可变历史的依赖图或版本谱系提供可评估的精确祖先判断机制。
- **直觉类比：** 新版本记录完整祖先目录，或只记相对某个旧版本新增的目录项，查询需要时再翻旧目录。

## 知识地图

新 sink 及父节点 → 在线链分解 → 每链最靠后的可达祖先 → 锚点加受限摘要 → 精确点对可达性。

## 论文精读

### Why — 研究动机

每次查询遍历父边要重复计算；完整物化祖先集合需要大量存储。静态分解还可能在数据追加时重建，违背旧节点索引不可变的目标（§1）。

### What — 核心方法

节点按拓扑顺序以 sink 身份追加。链上的祖先构成前缀，索引只需记住每条链中可达的最靠后节点；新节点以父节点的链摘要合并出自己的摘要（§2）。

### How — 实现机制

锚点是一个已有祖先，锚点覆盖的祖先不必在新节点的 restricted top set 中重复存储。查询先查本地限制摘要，必要时沿锚点补查；锚点选法改变查找步数与重复存储之间的权衡（§3.1–3.2，Fig. 2–3）。

### So What — 实验与证据

§4 控制合成图的规模、宽度和度数，并使用 CARDS 依赖图；§5 Fig. 4–5 和 Table 1 并列报告查询、存储和建索引指标。简单链版的查询优势不等于空间占优；作者按存储整数数计空间，非实际 RSS。**可检验的图索引主张：** 每轮追加后与 DFS 做正负可达查询对照，同时校验旧局部摘要未被改写；分图宽与父边数记录索引整数数、追加延迟和锚点查询步数。

### Now What — 对项目的启发

**我的判断：** [推断] 点对可达测试可作为候选资格判断的一部分，但若选择“找出节点的全部后代”再送去 ANN，则须另测集合枚举，不可把点查询复杂度套上去。多父有效属性如何覆盖或合并不是可达性蕴含的规则；应以显式谓词和精确合格 top-k 分别验证候选与排序。

## 术语词典

| 术语 | 本文含义 |
|---|---|
| DAG width | 可达偏序上最大反链的基数 |
| Top set | 各链中最靠后的可达祖先摘要 |
| Anchor | 可共享其祖先信息的既有祖先 |

## 批判性评估

**我的判断：** 只允许拓扑追加节点，不能以此覆盖旧节点之间加边、删边或目录重挂接。§3.3 的双向插入和分布式创建属于扩展讨论，非实测。后续应在窄而深、宽而多父两类工作负载上分开量化布尔判断、后代枚举与维护成本；[作者复现材料](https://doi.org/10.5281/zenodo.14792894)可作为对照。

## 参考资料

- [本地原文 PDF](../../11-papers-pdf/vector-search/filtered-search/foundations/set/bulteau-2025-incremental-reachability.pdf) · [公开原文](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/LIPIcs.SEA.2025.9/LIPIcs.SEA.2025.9.pdf)
- [正式出版入口](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SEA.2025.9) · [[bulteau-2025-incremental-reachability|原始论文笔记]]
