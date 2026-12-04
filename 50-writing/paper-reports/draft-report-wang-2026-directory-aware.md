---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: vector-index-frontier
---

# 目录过滤论文精读 | TrieHI 加速的是候选范围解析，不是向量排序

**原题：** Directory-Aware Query and Maintenance in Vector Databases  
**作者：** Mengzhao Wang、Zheng Gong、Jingpei Hu、Jiajie Fu、Maojia Sheng、Junwen Chen、Yifan Zhu  
**发表：** arXiv 预印本，2026 · [arXiv](https://arxiv.org/abs/2606.16903)  
笔记：[[wang-2026-directory-aware]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** 将目录拓扑和后代条目的聚合 ID 集合存进 Trie，使递归检索和子树维护不再重复枚举目录键。
- **学术价值：** 把目录查询和目录维护定义为可独立评测的数据库操作，区分层级解析与向量召回。
- **工业价值：** 代码库和知识库的目录移动、递归搜索可以共享同一目录表示，无需把移动当成批量重写路径。
- **直觉类比：** 移动文件柜时把整层抽屉挂到新位置，再更新受影响的目录清单；不用给抽屉内每份文件改编号。

## 知识地图

目录谓词 → DSQ 解析候选 ID → 向量索引检索；目录变更 → DSM 修改拓扑与祖先聚合。PE-ONLINE、PE-OFFLINE 和 TrieHI 的差别发生在目录层。

## 论文精读

### Why — 研究动机

扁平路径等值过滤只能直接表示某个目录。递归子树可以在读时展开，也可以在写入时物化祖先关系；前者会遍历大量目录键，后者增加存储和结构变更成本。

### What — 核心方法

DSQ 定义层级范围查询，DSM 定义结构更新。作者对照三种实现：PE-ONLINE 查询时展开路径，PE-OFFLINE 写入时记录祖先成员关系，TrieHI 显式保留树形拓扑与节点包含后代的 ID 聚合集合。

### How — 实现机制

递归查询沿路径定位 Trie 节点，读其聚合集合交给向量检索；直接子目录/条目的范围需要按非递归语义处理。MOVE 重挂子树并更新受影响的祖先位图，避免逐个重写后代目录键，但移动的条目位图并非零成本。MERGE 的代价还取决于需要合并的重叠分支（图 9）。

### So What — 实验与证据

- 表 IV 的 WIKI-Dir 递归查询只计候选 ID 集合生成：PE-ONLINE 均值 365,000.80 µs，PE-OFFLINE 为 235.23 µs，TrieHI 为 273.10 µs。TrieHI 消除在线展开的大头，但不是该组均值最快的方案；同组 P99.9 分别是 2,654,322.00、4,233.83、4,004.53 µs。
- 图 7–8 另给端到端质量与延迟，图 9 给维护操作耗时，表 V 给建索和存储。不能把目录解析的加速倍数直接套用到向量查询。
- 表 VI、VII 是应用评测。**我的判断：** 它们不能独立归因 Trie 与路径展开的差异，因为应先固定检索语义、候选范围和其余任务链路。

### Now What — 对项目的启发

**我的判断：** 在 `vector-index-frontier` 中把目录集生成、向量近邻搜索与应用答案分开计时计质；用同一个向量引擎和候选语义对照在线展开、写时物化与 Trie，再按目录深度、子树大小、更新频率分析选择依据。

## 术语词典

|术语|本文用途|
|---|---|
|DSQ|Directory-Semantic Query，解析目录层级约束并执行检索|
|DSM|Directory-Semantic Maintenance，处理目录结构变更|
|Inclusive ID set|节点直接条目和后代条目构成的聚合 ID 集合|

## 批判性评估

**假设：** 目录可组织成树并稳定引用条目；原文对 DAG 数据使用规范树。**实验：** 表 IV 的分段计时有助于定位瓶颈，但是否选 Trie 应结合表 V 的额外存储与图 9 的更新收益。**边界：** 树语义不直接覆盖多父目录、跨树引用或并发权限更新。**后续工作：** 测查询与目录移动并发时的一致性、聚合位图写放大和端到端尾延迟。

## 参考资料

- [本地原文](../../11-papers-pdf/vector-search/filtered-search/set/wang-2026-directory-aware.pdf)：表 I、IV–VII、图 7–9。
- [数据项目入口](https://github.com/KurtPatrickHere/dir-vector-dataset)
