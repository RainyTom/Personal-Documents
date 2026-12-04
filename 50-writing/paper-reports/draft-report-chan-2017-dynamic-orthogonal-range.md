---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: filtered-search-cross-domain
---

# 动态范围搜索论文精读 | 把候选报告与动态更新分开计费

**原题：** Dynamic Orthogonal Range Searching on the RAM, Revisited  
**作者：** Timothy M. Chan、Konstantinos Tsakalidis  
**出处：** SoCG，2017 · [原文入口](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2017.28)  
笔记：[[chan-2017-dynamic-orthogonal-range]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** Chan 与 Tsakalidis 针对二维动态正交范围报告，在 word-RAM 上同时处理矩形命中和点的插删（摘要、§1）。
- **学术价值：** 用小规模打包结构和宏观分解缩小更新成本，同时保持输出敏感的查询界。
- **工业价值：** [推断] 可为经常更新的双属性过滤提供成本拆解，不必把坐标管理和结果枚举都记到搜索引擎上。
- **直觉类比：** 要找横纵坐标都在范围内的点，把纸面拆成两条边缘带和一片中间带，分别用适合的工具处理。

## 知识地图

二维点集 → 动态秩空间 → micro-structures 打包和缓冲 → 高度数 range tree / narrow grid → 查空与输出报告。

## 论文精读

### Why — 研究动机

范围报告不只需要定位符合两个有序条件的点，还要把它们逐一交付；频繁插删时又不能把索引视作一张静态图。论文研究如何同时束缚查询与更新（§1）。

### What — 核心方法

微观层把小规模点集映射至秩空间，使用字内打包、列表标记与缓冲；宏观层以高度数范围树和窄网格组织较大的点集。作者先发展 emptiness 结构，再扩展到 reporting（§1–4）。

### How — 实现机制

四边矩形可拆成两个三边边界查询与中间 narrow-grid 查询。近邻坐标指针的获取与内层结构分开处理；缓冲批量吸收局部更新，复杂度按操作序列摊还（§2–4.1、Lemma 7）。

### So What — 实验与证据

§1、表 1 给出四边报告的摊还查询界 $O(log n/loglog n+k)$、摊还更新界 $O(log^{2/3+o(1)} n)$，其中 $n$ 是点数、$k$ 是报告结果数。§3–4 给出结构和变换的证明。这是 word-RAM 理论比较，不是线上延迟或该实现的运行记录。

### Now What — 对项目的启发

**我的判断：** 独立统计坐标查找、定位非空区间、输出 ID 和维护点集。把过滤报告里的 $k$ 与向量 top-k 分开：前者可能是整个候选集合大小，后者是最终请求上限。在同一增删序列下与精确扫描对照。

## 术语词典

| 术语 | 含义 |
|---|---|
| Orthogonal range | 边与坐标轴平行的查询区域 |
| Rank space | 用坐标的相对次序代替实际数值 |
| Word-RAM | 以机器字为基本运算单元的理论模型 |
| Amortized bound | 对操作序列总成本均摊后的保证 |

## 批判性评估

**我的判断：** 假设字长与支持的字操作满足 §2，且要另计坐标前驱查找；摊还界不约束单次更新尾延迟。本文不研究 counting 版本，二维范围也不等同于高维近邻。后续可用偏斜时间戳和突发更新测试批处理的实测边界。

## 参考资料

- [LIPIcs 正式论文 PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol077-socg2017/LIPIcs.SoCG.2017.28/LIPIcs.SoCG.2017.28.pdf)：§1、表 1、§2–4。
