---
type: experiment
status: done
created: 2026-11-28
updated: 2026-11-29
date: 2026-11-28
seed: 20261127
config: "codes/dsq-bench/run.py --dataset wiki|arxiv --modes all --vectors（WIKI query 用重嵌 bge-m3 向量；ARXIV 用发布向量 + cosine）"
commit: "83de7f95"
metrics:
  wiki_rec_candidates: 1642831
  wiki_rec_resolve_mean_us_ov: 353243.4
  wiki_rec_resolve_mean_us_pe_online: 491277.0
  wiki_rec_resolve_mean_us_pe_offline: 74.8
  wiki_rec_e2e_mean_ms_pe_offline: 89.18
  arxiv_cat_rec_candidates: 615955
  arxiv_cat_rec_resolve_mean_us_ov: 1231.5
  arxiv_cat_rec_resolve_mean_us_pe_offline: 131.5
  arxiv_cat_rec_e2e_mean_ms_pe_offline: 58.42
  pe_offline_paper_lost_candidate_queries: 76
result: supported
project: vector-index-frontier
tags: [experiment, ann/filtered, ann/access-control]
---

# exp-20261128-dsq-triehi

一句话：在 TrieHI 论文发布的 WIKI-Dir / ARXIV-Dir 上跑完 DSQ（输入向量 + 目标目录 → 递归/非递归 top-k），对比 OpenViking 仓库实现、PE-ONLINE 与 TRIEHI（两种非递归语义）；**递归解析物化聚合一致最优，论文的非递归差集在多归属数据上既慢又错**。

## 设置

| 项 | WIKI-Dir | ARXIV-Dir |
|---|---|---|
| 条目 / 目录 | 1,941,679 / 363,467 | 2,763,543 / subject 159 + temporal 397（多类别绑定 5.9M 对） |
| query | 456（无发布目录约束） | 1000 category + 501 time（真实约束） |
| scope | GT-LCA 派生锚点；另加论文 Fig.10 深度分布（1/2/4/9 = 83/39/72/114） | 约束路径，递归/非递归两模式 |
| 向量 | 发布语料向量（1024d，已归一化） | 发布语料向量（1024d，未归一化 → cosine） |
| query 向量 | **重嵌** bge-m3（发布向量与语料不同空间，见下） | 发布向量（与语料同空间） |
| ANN | 精确 IP/cosine 暴力（OpenViking 本仓唯一原生执行器 BruteForceIndex；论文 PG/IVF 不在快照内） | 同左 |

四设计与论文的对应（**命名修正**）：

| 标签 | 实际实现 | 论文对应 |
|---|---|---|
| `ov` | OpenViking 代码：trie + 精确路径 posting；递归 = DFS 子树 + 叶位图并集 | **PE-ONLINE 语义**（枚举结构换成 trie），**不是 TRIEHI** |
| `pe-online` | 直接父 path posting + 排序键前缀枚举 | §III-A PE-ONLINE |
| `pe-offline` | 节点级 `Inc(v)` + 非递归读 `Local(v)` | **TRIEHI 的存储/递归查询**；非递归是为多归属做的修正，论文没有 |
| `pe-offline-paper` | 同一节点级 `Inc(v)` + 论文差集 `Inc(p) − ⋃Inc(child)` | **TRIEHI 的非递归语义**（PE-OFFLINE 定义相同；两者 DSQ 查询代价相同，差别在存储布局与 MOVE） |

论文真正的 PE-OFFLINE（扁平 path-key 祖先 posting）没有单独成臂：它与 TRIEHI 的 DSQ 代价相同（一次查表 + c 次子查 + 差集），区别在存储（重复路径字符串、无拓扑共享）与 MOVE（重写子树 path key vs 重挂节点）。

**位图分布与保真度**：trie 节点 468,030 = 363,467 个注册过精确路径的目录 + 104,563 个纯前缀节点；前者有位图，其中 70,358 个同时是内部节点。所以“位图全在叶节点”不成立——位图挂在**有 posting 的节点**（代码里 `is_leaf_` 指“有位图”，不是 trie 叶）。仓库 benchmark 的 `resource_uri` 在路径末尾追加条目 id（`.../<path>/<id>`），posting 因此落在每条目的叶子键上（每条 1 个 id），且后端固定 `target_depth=-1` 只走递归；本实验的 `ov` 绑定在逻辑父目录键（论文 PE-ONLINE 模型），是代码语义的理想化复刻。

**代码实现与论文 TRIEHI 的差异**：代码节点只有 `segment/children/parent/leaf_bitmap`，没有 `inclusive_ids`；递归查询靠 DFS + FastUnion（PE-ONLINE 同阶）；非递归是精确键查表；DSM 是应用层 URI 重写（O(子树记录数)），没有 trie MOVE/MERGE；删除只 `Unset` 不回收；ANN 只有 BruteForce（论文的 PG/IVF 不在快照）。

## 证据

下表沿用实现标识：`pe-offline` = TRIEHI-Local（节点级 Inc + 非递归读 Local），`pe-offline-paper` = TRIEHI 差集；`ov` = OpenViking 代码（PE-ONLINE 语义 + trie 枚举），`pe-online` = 论文 PE-ONLINE。

**WIKI-Dir（µs；search 为四设计共享）**

| 场景 | 设计 | 候选均值 | 解析 mean | 解析 p99 | 检索 mean | e2e mean |
|---|---|---:|---:|---:|---:|---:|
| derived rec | ov | 1,642,831 | 353,243 | 451,325 | 89,110 | 442.4 ms |
| derived rec | pe-online | 1,642,831 | 491,277 | 625,875 | 89,110 | 580.4 ms |
| derived rec | **triehi (Local)** | 1,642,831 | **74.8** | 152.8 | 89,110 | **89.2 ms** |
| derived non-rec | ov / pe-online / triehi(Local) | 32 | 16.1 / 15.8 / 13.8 | ≤39.9 | 300 | 0.31–0.32 ms |
| paper-depths rec | ov | 23,519 | 5,647 | 173,267 | 2,050 | 7.70 ms |
| paper-depths rec | **triehi (Local)** | 23,519 | **12.0** | 82.2 | 2,050 | **2.06 ms** |

**ARXIV-Dir**

| 场景          | 设计                          |          候选均值 |                解析 mean |           解析 p99 | 检索 mean |     e2e mean |
| ----------- | --------------------------- | ------------: | ---------------------: | ---------------: | ------: | -----------: |
| cat rec     | ov                          |       615,955 |                1,231.5 |            3,177 |  58,290 |     59.52 ms |
| cat rec     | pe-online                   |       615,955 |                1,172.6 |            2,970 |  58,290 |     59.47 ms |
| cat rec     | **pe-offline**              |       615,955 |              **131.5** |            261.4 |  58,290 | **58.42 ms** |
| cat non-rec | ov / pe-online / triehi(Local) |        59,911 |     47.2 / 47.2 / 46.8 |             ≤192 |  14,070 |     14.12 ms |
| cat non-rec | pe-offline-paper            | **37,022（错）** |                    194 |            2,446 |  14,070 |     14.26 ms |
| time rec    | ov / pe-online / pe-offline |        79,852 | 34.7 / 35.6 / **12.3** | 115 / 105 / 33.7 |  21,220 |      21.2 ms |

![[fig-dsq-resolve.svg]]

![[fig-dsq-e2e.svg]]

**正确性**：四设计递归候选集逐一相等（`set_equal=True`）；ARXIV 发布 GT 全部落在递归 scope 内（cat 1000/1000、time 501/501）。

**关键发现**：TRIEHI 的非递归差集（`pe-offline-paper`；图例 TRIEHI paper diff-set）在**多归属**下丢候选——76 条 ARXIV 查询受损（候选 59,911 → 37,022 均值，最坏归零）。原因：条目同时绑定 v 与 v 的后代时，`Inc(v) − ⋃Inc(child)` 会把它从 v 的直接绑定中减掉。正确实现必须保留 Local(v) posting（`pe-offline`）。

## 判定

- **递归**：物化聚合（TRIEHI；PE-OFFLINE 查询代价同）比 OV/PE-ONLINE 快 4,700× / 6,600×（WIKI 深层锚）、9.4× / 8.9×（ARXIV cat），与论文方向一致。
- **非递归**：三设计同阶（µs 级）；论文差集变体更慢（0.194 vs 0.047 ms）且候选错误。
- **端到端**：候选集大时 ANN 主导（ARXIV cat 检索 58 ms，解析 <2%），与论文「解析只占端到端 0.1–1%」一致；候选集小时解析重新成为差异（WIKI paper-depths：7.7 ms → 2.06 ms）。
- **边界**：本实验是 Python 实现 + 精确暴力 ANN，绝对值不可对标论文 C++ 的 Table IV；PG/IVF 执行器不在代码快照内。

## 数据完整性（前置核验）

| 项 | WIKI | ARXIV |
|---|---|---|
| 文件/条数/维度 | 7,960,883,900B = N×4100，1024d ✓ | 11,330,526,300B = N×4100，1024d ✓ |
| 范数 | ≈1（bge-m3 归一化） | ≈16.8（未归一化） |
| query↔语料同空间 | **否**（到 GT 文档 cos≈随机） | 是（0.853 vs 随机 0.392） |
| GT 是否向量 top-k | 否（中位 rank 592,926/1.94M） | 否（3/100 进 top-100，中位 rank 3,641/14,294） |

处置：WIKI 仅重嵌 456 条 query（bge-m3，`cos(GT)=0.44–0.51` vs 随机 0.24–0.27）；发布 GT 仅用于 scope 包含验证，召回用自算 in-scope 暴力 GT。

## 复现

```bash
cd agent-memory-system-with-vector-database/code
python dsq_bench/run.py --dataset arxiv --modes all
python dsq_bench/run.py --dataset wiki --modes all --vectors \
  --query-vectors ../data/WIKI-Dir/dbpedia_dir_2m_query_vectors.bge-m3.fvecs
```

CSV：`experiments/dsq_{wiki,arxiv}_{resolve,search,e2e,summary}.csv`；代码与归档结果在 `Agent-Vector-Database/codes/dsq-bench/`（commit `83de7f95`）。

## exp2：单归属三臂 ANN（2026-11-29）

本节是后续独立运行，不替换上面的精确检索实验；frontmatter 的 seed、config、commit 与 result 仍描述前一实验。exp2 代码与产物归档在 commit `79042f77`，执行时基线为 `b83b3b04`。

来源：[复现记录](https://github.com/RainyTom/Agent-Vector-Database/blob/79042f77/codes/dsq-bench/exp2-reproduction-log.md) §1–4；[完整曲线 CSV](https://github.com/RainyTom/Agent-Vector-Database/blob/79042f77/codes/dsq-bench/experiments/exp2_summary.csv)。

设置：WIKI-Dir，N=1,941,679，1024d，单归属；456 行递归、88 行非递归；自算 in-scope IP top-10。语料单位范数，IP 与 L2 排序同序。WSL2 Ubuntu，16 逻辑核；TrieHI/HNSW 与 iRangeGraph 的 M=16、efConstruction=200。种子未统一固定，构建存在并发争用；命令与环境见复现记录 §2、§6。

**递归扫描网格中的最高 recall 点**（不是等 recall 性能排名）：

| arm / 参数 | recall@10 | 解析均值 ms | 检索均值 ms | 构建 s | 峰值 RSS GiB |
|---|---:|---:|---:|---:|---:|
| TrieHI-Local + hnswlib，ef=400 | 0.9461 | 0.106 | 8.884 | 918.20 | 17.50 |
| iRangeGraph，ef=1600 | 0.7735 | 0.003 | 9.420 | 8061.19 | 14.11 |
| EnhancedRNSG，beam=256 / trunc=96 | 0.7814 | 未单独计时 | 11.829 | 970.92 | 21.94 |

口径核对与解释边界：

- recall 固定除以 10，GT 不足补 `-1`。递归可达上限为 0.9928，非递归为 0.6432；低于 1 不全是 ANN 漏召回（复现记录 §1）。
- 递归 scope 中位数为全库，不能代表窄 scope；本轮没有 DAG、多路径展开或 MOVE/MERGE（复现记录 §1、§3）。
- TrieHI 是本仓 TrieHI-Local + hnswlib 组合，非论文 PG/IVF 执行器。`|scope|≤4096` 走精确扫描：递归 33/456 行、非递归 86/88 行。非递归 ef=400 的检索均值 19.88 ms、中位 0.12 ms，长尾集中于另两行 scope=4105 的 ANN 查询（复现记录 §2、§4.1）。
- TrieHI 的 `set(bitmap)` 在解析与检索计时之间，未计入任一列；这两列相加不是完整 e2e（[代码 L87–118](https://github.com/RainyTom/Agent-Vector-Database/blob/79042f77/codes/dsq-bench/exp2_triehi_arm.py#L87-L118)）。iRangeGraph 的原始 `filtertime` 为 s/query，汇总乘 1000；R-NSG 的 resolve CSV 写 0，但实际为未单独计时，不解释为零成本（[汇总代码 L54–93](https://github.com/RainyTom/Agent-Vector-Database/blob/79042f77/codes/dsq-bench/exp2_summary.py#L54-L93)）。
- 构建时间是在资源争用下取得，不能据此宣称独占机器上的构建加速；最高参数点也不能直接比较检索速度。未插值出不存在的等 recall 测点。

**我的判断：** 当前已测参数网格中，只有 TrieHI-Local + hnswlib 达到 recall@10≥0.9。iRangeGraph 与 EnhancedRNSG 的高参数结果趋近 0.78，但“剪枝导致图质量上限”仍是未做消融的归因，不能作为已证实原因。该结果不判定 [[idea-scope-aligned-ann]] 的小 scope PQ 扫描假设，也不判定 [[idea-dag-scope-contiguity]] 的 DAG 区间数假设。

## 关联

- 项目：[[vector-index-frontier]]
- 论文：[[wang-2026-directory-aware]]
- 概念：[[directory-scope-filtering]]、[[filtered-vector-search]]、[[access-controlled-vector-search]]
