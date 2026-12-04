---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: filtered-search-cross-domain
---

# XML 结构检索论文精读 | 同一包含谓词，两种执行路径

**原题：** On Supporting Containment Queries in Relational Database Management Systems  
**作者：** Chun Zhang、Jeffrey Naughton、David DeWitt、Qiong Luo、Guy Lohman  
**发表：** ACM SIGMOD，2001  
**来源：** [正式入口](https://doi.org/10.1145/375663.375722)  
笔记：[[zhang-2001-containment]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** 对同一 XML 包含谓词，比较按文档位置合并倒排表和在关系库中执行结构连接。
- **学术价值：** 将谓词语义与物理执行路径分开，再用连接算法与缓存行为解释差异（§2–3）。
- **工业价值：** 为已有关系库评估是否值得引入专用结构算子，而不是先假定要另建全文引擎。
- **直觉类比：** 先按书册和起止页找某词落在哪章；把目录和词表排好后双路走，或每到一章便去词索引定位一次。

## 知识地图

XML 树 → 位置区间和深度 → 结构谓词 → 有序倒排合并／关系连接 → 比较访问路径及缓存。

## 论文精读

### Why — 研究动机

关键词命中无法区分同一文档内不同元素的作用域；按文档作普通等值连接也不能表达谁嵌在谁里面。研究问题是专用倒排操作与通用 DBMS 在这类位置约束下如何执行同一个查询（§1–2）。

### What — 核心方法

元素位置用文档号、起止位置与深度表示；同一文档且区间嵌套才是包含，直接包含还需要相应的层级约束。关系方案把元素和词出现放入 ELEMENTS 与 TEXTS，再将这些条件翻译为连接谓词（§2，Fig. 1–2）。

### How — 实现机制

倒排方案沿按文档和位置排序的 E-index／T-index 列表推进游标；MPMGJN 用位置条件避开部分不可能匹配的组合。关系方案的索引嵌套循环可把结构条件下推到内表索引，但要反复定位和扫描。输出语义相同，候选比较和访存模式不同（Fig. 5、7、9，§3.5）。

### So What — 实验与证据

Table 1–3 给出 Shakespeare、DBLP 和合成 XML 的数据与查询特征及执行时间；§3.5–3.6 分析连接和缓存，显示关系方案在部分查询占优，不能把专用合并作为通用赢家。**可检验的结构索引主张：** 固定查询、数据及输出口径，两个执行器返回同一组包含匹配；交叉控制内部索引扫描长度和候选量，再对照比较次数及缓存缺失（Table 4，Fig. 11–14）。

### Now What — 对项目的启发

**我的判断：** [推断] Filtered ANN 可将结构匹配单独编译成候选 ID；先用树遍历验证集合等价，再固定这些候选比较预过滤精确扫描与图搜索。结构层省下的比较不等于向量层少访问节点，更不保证 Recall@k。

## 术语词典

| 术语 | 本文含义 |
|---|---|
| Containment | 同一文档中的嵌套出现关系 |
| Direct containment | 带直接结构层级约束的包含 |
| MPMGJN | 利用两个有序位置列表执行包含连接的算法 |

## 批判性评估

**我的判断：** 假设是可用嵌套区间描述的 XML 结构；实验验证的是当时平台上的 SQL 和倒排执行。普通包含不代表属性继承、多父 DAG 或冲突处理。后续实验应分别改变同一文档内的匹配密度与跨文档分布，观察计划选择是否稳健。

## 参考资料

- [本地原文 PDF](../../11-papers-pdf/vector-search/filtered-search/foundations/set/zhang-2001-containment.pdf) · [公开原文](https://research.cs.wisc.edu/niagara/papers/ZND+01.pdf)
- [正式出版入口](https://doi.org/10.1145/375663.375722) · [[zhang-2001-containment|原始论文笔记]]
