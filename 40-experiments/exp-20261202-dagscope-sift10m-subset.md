---
type: experiment
status: done
created: 2026-12-02
updated: 2026-12-02
date: 2026-12-02
seed: 20261201
config: code/dagscope/runs/sift10m-subset-12k-20261202/replay.sh
commit: "unversioned source; see sha256.txt"
metrics:
  recall@100: 0.9935652173913054
  qps: 4009.809504991923
  p95_ms: 0.34332
result: inconclusive
project: vector-index-frontier
tags: [experiment, ann/filtered, use/agent-memory]
---

# SIFT10M 前 12k：DAGScope 的四臂召回—吞吐对照

**在这批小作用域查询上，精确 PreFilter 最快。** 按 `recall@100 ≥ 99%` 选择每种方法最快的实测点，DAGScope 快于严格 PostFilter，低于 `iRangeGraph` 和精确扫描。Frontmatter 是 DAGScope `efSearch=128` 的原值。全量 SIFT10M 和非递归查询不在本次实验中。汇报入口：[[draft-report-20261202-dag-scope-ann]]；项目：[[vector-index-frontier]]。

![四种方法的 QPS–Recall 曲线，右侧放大高召回区域](../attachments/fig-dagscope-sift10m-subset-12k-frontier.svg)

线按扫参顺序连实测点，无插值结论。右图为同一数据的高召回视窗；PreFilter 无 `efSearch`，只画一次精确点。

| 方法 | 达到 ≥99% 的最快实测设置（`efSearch` / recall@100 / QPS） | 100% 召回最快实测点 |
|---|---|---|
| PreFilter（精确） | — / 100.00% / 12,481 | 12,481 QPS |
| iRangeGraph（逐区间） | 100 / 99.96% / 5,189 | 3,818 QPS，`efSearch=192` |
| DAGScope | 128 / 99.36% / 4,010 | 750 QPS，`efSearch=768` |
| PostFilter（hnswlib） | 4096 / 99.93% / 407 | 实测点未达到 |

**耗时和缺失怎么解释。** DAGScope 在 `efSearch=128` 平均算 522 次距离，PreFilter 算 1,315 次；前者仍更慢，距离次数不能替代延迟。应固定图、入口和 `efSearch`，逐项计成员过滤、邻接访问与堆操作，单独比较位图全行扫描和区间跳读。固定入口对 CSR 诱导子图做离线无界遍历，**11,500 个真值均可达**；DAGScope 在 `efSearch=100` 命中 11,357 个，提高到 768 后找全，因此这轮低 `efSearch` 的漏解不是入口到真值断路。无界遍历的越域边计数不能当线上扫描计数。证据：`reachable.json`、`sweep.json` 以及 `irg/irg_rows.json`。

**口径。** SIFT10M base 前 12,000 行，128 维，真实数据集 query 向量，平方 L2。合成 DAG：24 个目录、6 条目录链接、3,516 个多绑定文件；23 个非根目录各 5 条递归查询，共 115 条，作用域从 622 到 3,712。每点单查询线程、预热 3 条、完整查询计划重复 3 次；QPS 是 345 次查询除以逐查询搜索计时之和，不含 scope / 区间并构造、构建、预热或真值评分；区间检索与结果合并计时。三臂构建均设 `M=32, efConstruction=100`，但三者的图冗余与距离内核不同；`iRangeGraph` 使用 float32 原版距离接口及多层边，不能把差异全归因于图算法。PostFilter 用 `L=min(N,max(k,efSearch))` 请求全局候选再筛，不补足；未单独扫 $L$。`iRangeGraph` 平均 262.17 段，其中 250.52 段是单点、直接用相同 L2 内核打分；其余使用原版单区间搜索。上述数值分别来自 `dag/meta.json`、`queries.json` 与两份 sweep JSON。

**复现。** 在 i5-12600KF、Windows x64、MinGW GCC 13.2.0、CMake Release 上运行。代码目录没有 Git 元数据；`sha256.txt` 记录数据、构建和二进制指纹。工作区的 `graph.hpp` 在测量后发生变更，复跑用归档二进制及本轮 CSR，不从新源码重建。115 行有序 top-100 与独立的 NumPy/int32 精确扫描全部一致（`truth.json`、`truth-independent.json`）；本轮 `dagscope_contract` 通过。

- [原始结果、快照与脚本目录](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/runs/sift10m-subset-12k-20261202/)
- [全部 37 个数据点](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/runs/sift10m-subset-12k-20261202/frontier.csv) · [版本指纹](file:///C:/Users/24809/PersonalWorkspace/ScholarWorkspace/agent-memory-system-with-vector-database/code/dagscope/runs/sift10m-subset-12k-20261202/sha256.txt)

在实验仓库根目录复跑到新输出目录（需要本机 MinGW 运行库）：

```bash
bash code/dagscope/runs/sift10m-subset-12k-20261202/replay.sh
```

这是一份单快照初测，预热后的三次循环是计时重复，不是三个独立构建种子。下一轮按绝对作用域大小和非单点区间数分层，测出 PreFilter 的速度交叉点，再评估更大索引上的收益。
