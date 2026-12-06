---
type: paper
status: skimmed
created: 2026-11-29
updated: 2026-12-05
title: "Incremental Reachability Index ｜ 增量可达性指数"
authors: ["Laurent Bulteau","Pierre-Yves David","Florian Horn","Euxane Tran-Girard"]
year: 2025
venue: "23rd International Symposium on Experimental Algorithms (SEA 2025), LIPIcs 338"
arxiv: ""
doi: "10.4230/LIPIcs.SEA.2025.9"
url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SEA.2025.9"
pdf: "11-papers-pdf/vector-search/filtered-search/foundations/set/bulteau-2025-incremental-reachability.pdf"
code: "https://doi.org/10.5281/zenodo.14792894"
rating: 4
key_claim: "摘要研究append-only DAG，将Jagadish静态索引与Felsner在线chain decomposition结合，使已存在节点的局部索引不因新增节点而改变；另提出更轻的anchor-based版本以调整时间/空间权衡。"
project: filtered-search-cross-domain
tags: ["paper","ann/filtered","ann/dynamic"]
---

# Incremental Reachability Index

**阅读范围：** 摘要、§1–2、§3.1及§3.2开头、§3.3–4.3；未精读§5结果表和附录，不报告性能增益数字。。

## 论文定位

- **一句话：** 对按拓扑序追加的 DAG，新节点建自己的可达索引，不回写既有节点；锚点版本进一步减少重复存储。
- **学术价值：** 连接在线链分解与局部索引，并用锚点控制读时补全（§2–3）。
- **工业价值：** 为不可变历史的依赖图或版本谱系提供可评估的精确祖先判断机制。
- **直觉类比：** 新版本记录完整祖先目录，或只记相对某个旧版本新增的目录项，查询需要时再翻旧目录。

## claim

> We study the reachability problem in append-only DAGs: given two nodes u and v, is there a path from u to v?

引文出处：[原文入口](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/LIPIcs.SEA.2025.9/LIPIcs.SEA.2025.9.pdf)；摘要、§1–2、§3.1及§3.2开头、§3.3–4.3；未精读§5结果表和附录，不报告性能增益数字。。

摘要研究append-only DAG，将Jagadish静态索引与Felsner在线chain decomposition结合，使已存在节点的局部索引不因新增节点而改变；另提出更轻的anchor-based版本以调整时间/空间权衡。

出处：[原文入口](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/LIPIcs.SEA.2025.9/LIPIcs.SEA.2025.9.pdf)；摘要、§1–2、§3.1及§3.2开头、§3.3–4.3；未精读§5结果表和附录，不报告性能增益数字。。

## method

节点按拓扑序作为新sink插入。chain-based index为节点存其chain以及各chain中可达祖先的top vertex；新节点合并所有父节点的top sets。anchor-based版本只存相对anchor尚未覆盖的restricted top set，并在查询时沿anchor补回。模型允许多个父节点。

出处：[原文入口](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/LIPIcs.SEA.2025.9/LIPIcs.SEA.2025.9.pdf)；摘要、§1–2、§3.1及§3.2开头、§3.3–4.3；未精读§5结果表和附录，不报告性能增益数字。。

## evidence

§4给出控制size/width/degree的合成DAG及CARDS真实依赖图；统一用Python标准数据结构、内存内操作评估。空间按所存整数数量（含manifest）计算；query time是正负查询均值的平均；indexing time为完整建索引时间除节点数。发布复现实验脚本，但本次未运行。

出处：[原文入口](https://drops.dagstuhl.de/storage/00lipics/lipics-vol338-sea2025/LIPIcs.SEA.2025.9/LIPIcs.SEA.2025.9.pdf)；摘要、§1–2、§3.1及§3.2开头、§3.3–4.3；未精读§5结果表和附录，不报告性能增益数字。。

## limits

**我的判断：** 更新契约是拓扑序增加节点且旧节点索引immutable，不是任意边增删、目录重挂接或属性变更。摘要明确指出简单chain index空间依赖图宽度且不具备与近期索引竞争的空间表现；§3.1说明压缩版本最坏空间界仍依赖chain数量。§3.3的分布式创建和双向插入只是扩展讨论，明确未纳入实验。§4的内存计量也不是实际字节RSS。

**我的判断：** 



关联：[[filtered-search-cross-domain]]、[[predicate-semantics-and-inheritance]]。

元数据与公开入口：[来源 1](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SEA.2025.9)。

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
- [正式出版入口](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SEA.2025.9)
