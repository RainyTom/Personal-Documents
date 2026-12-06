---
type: paper
status: read
created: 2026-11-20
updated: 2026-12-05
title: "IGP: Efficient Multi-Vector Retrieval via Proximity Graph Index ｜ IGP：基于邻近图索引的高效多向量检索"
authors: [Bian, Yiu, Tang]
year: 2025
venue: SIGIR '25 (Padua)
arxiv: ""
doi: "10.1145/3726302.3730004"
url: https://doi.org/10.1145/3726302.3730004
pdf: 11-papers-pdf/multivector/bian-2025-igp.pdf
code: https://github.com/DBGroup-SUSTech/multi-vector-retrieval
rating: 4
key_claim: "在 MS MARCO 与 LoTTE-pooled 上，只生成 100–1,000 个候选（PLAID 需 20K–36K）即可达到同等 NDCG/Recall@100，查询延迟降到 PLAID 的 1/2、FLOQ 降到 1/5–1/24"
project: vector-index-frontier
tags: [paper, ann/multivector, ann/index, venue/sigir]
---

# IGP: Efficient Multi-Vector Retrieval via Proximity Graph Index

**发表：** SIGIR '25（Padua, Italy），10 页 ｜ **DOI：** 10.1145/3726302.3730004 ｜ **代码：** [DBGroup-SUSTech/multi-vector-retrieval](https://github.com/DBGroup-SUSTech/multi-vector-retrieval)（HTTP 200）

多向量检索（ColBERTv2 / MaxSim）的**候选生成**侧工作。核心不是新索引，而是把 PLAID 的「一次算 K×m 交互矩阵、再截断」换成「按查询向量逐个增量取最近的质心，每见到一个文档的向量就累加一次（且只累加一次）」，从而把候选数压到百级。

## 论文定位

**一句话：** IGP 给每个查询 token 一个可继续请求下一近邻的游标，在质心近邻图上按需扩张，并按命中结果组织文档候选。**学术价值：** 将逐 token 检索建模为可暂停、可重用状态的增量原语。**工业价值：** 优先优化昂贵的候选生成和重排，而不必替换现有文档表示。**直觉类比：** 每个关键词有一叠按相似度排列的索引卡，轮流翻卡，不先把所有卡摊开。

## 一句话结论（我的判断）

工程上真：候选数 20K→600、FLOQ 2.3B→0.4B、延迟 114→55 ms，且索引与 PLAID 共用残差存储（22.34 vs 22.33 GB）——**只换候选生成、不动存储**，这个定位干净。技术上薄：全文靠一条经验观察（Fig 5）支撑，而 Theorem 1 的前提（NF 严格按分数降序）在实现里被自己破坏（同质心内随机顺序），所以分数是启发式下界而非上界，缺口没有量化。

## claim（作者主张）

> We propose Incremental Greedy Probe (IGP) ... IGP achieves 2x-3x query throughput compared to existing methods at the same accuracy level. (Abstract)

拆成三层：
1. **现有方法贵在候选数**：要到 >84% recall，MS MARCO 上 PLAID/DESSERT/EMVB/MUVERA 分别要 36,724 / 4,096 / 30,949 / 8,192 个候选（§1、表 4b）。候选生成与精排两段都因此变贵（Fig 2 的延迟分解）。
2. **数据性质**：`F(Q,V)` 里真正贡献分数的文档向量，落在距查询向量最近的 5–10 个质心内（§3.4, Fig 5，在 LoTTE pooled 与 MS MARCO 上测）。→ 可以按「质心分数」贪心推进，而不必看全矩阵。
3. **算法**：`NF_q.GetNext()` 按 `⟨q,v⟩` 降序增量返回数据库向量；**Theorem 1**：doc V 与 q 的最大分只会在「第一次遇到 V 的任一向量」时出现 → 只在该 `(q, doc)` 首次命中时累加。于是 φ_cand 次调用就得到 top-φ_ref 候选，再对 φ_ref 做 SQ 重建 + 精确 MaxSim 精排。

## method

- 存储沿用 ColBERTv2：VQ（`n_c` 个质心）+ SQ（`B=2` bits 残差）+ 倒排表（§3.2）。
- **图只建在质心集 D̂ 上**，不是 token 上：LoTTE 上 D̂ 规模远小于 D→ 的 266M（§4.2 原文写 13K，见下方 discrepancy）；图用 ip-NSW 的底层（`M=64, efConstruction=200`），构建 <3 min（MS MARCO）。
- **增量图搜索**（Alg. 2）：把上一次搜索的 `S_vis/S_out/S_rtn` 状态缓存下来，下一次 `GetNextCentroid(n_b)` 只从 `A = S_vis − S_out` 继续，避免重复打分与重复遍历。返回 `n_b` 个质心 → 从倒排表取它们的成员向量 → 逐个 `Dequeue()`（**随机顺序**）。
- 参数（表 6）：`n_b=8, bs=16`（由网格搜得），`φ_cand = φ_pb·n_ivf`，检索期网格搜 `φ_pb ∈ {1..64}`、`φ_ref ∈ {k..60k}`。
- 更新（§4.4）：量化索引天然可更（文档条目独立），建议定期重建；图建在质心上、不需频繁更新。**删除/原地更新未解，作者把更新列为 future work。**

## evidence（表/图/数字 + 出处）

数据（表 3）：Quora 522K doc / 8M vec / 1,000 q；LoTTE pooled 2.4M / 266M / 2,931 q；HotpotQA 5.2M / 283M / 7,405 q；MS MARCO 8.8M / 596M / 6,980 q。h=128，ColBERTv2；Xeon Gold 5318Y（96 线程）+ A10，512 GB；**所有方法单线程搜索**，GPU 只做查询编码。

**MS MARCO，k=10（表 4a）**

| Method | QT (ms) | FLOQ | # cand | MRR@10 |
|---|---|---|---|---|
| BM25 | 5.3 | 35M | — | 18.4 |
| PLAID | 113.9 | 2.3B | 20K | 39.4 |
| DESSERT | 103.3 | 2.1B | 2K | 36.3 |
| EMVB | 90.8 | 2.2B | 17K | 36.4 |
| MUVERA | 124.2 | 2.4B | 4K | 38.3 |
| **IGP(8,600)** | **54.8** | **0.4B** | **600** | **39.0** |
| IGP(4,100) | 32.4 | 0.1B | 100 | 37.8 |

**MS MARCO，k=100（表 4b）**：PLAID 160.4 ms / 2.8B / 36K / R@100 90.6 / NDCG 51.2；IGP(32,1K) **86.1 ms / 0.6B / 1K / 89.2 / 50.7**；IGP(8,500) 52.2 / 0.3B / 500 / 87.5 / 49.9。

**LoTTE pooled，k=10（表 5a）**：PLAID 64.4 ms / 1.4B / 16K / MRR 54.0；IGP(8,400) **31.9 ms / 0.3B / 400 / 53.8**。k=100（表 5b）：PLAID 103.0 / 1.8B / 29K / R@100 70.6；IGP(8,1K) **66.2 / 0.6B / 1K / 70.7**；IGP(8,500) 42.1 / 0.4B / 500 / 69.2。

**索引（表 7，MS MARCO）**：体积 GB — DESSERT 40.09、PLAID 22.33、EMVB 13.45、MUVERA 5.65、**IGP 22.34**（其中 20 GB 是 SQ、2.3 GB 是 VQ、其余 <0.5 GB）；构建 h — 1.44 / 1.88 / 1.96 / 0.53 / 1.96。

**增量搜索的价值（Fig 10）**：`φ_pb=1` 时 IncrG 每查询 2,022 次向量打分，增量 LSH 需 16,053 次 → 8×。

**消融（Fig 9）**：去掉候选生成（随机选候选）或去掉精排（直接用哈希表分数返回）都明显变差。

## limits（作者自述 + 我看到的失败模式）

作者自述：
- 更新未解，列为 future work（§6）。
- FLOQ 降 24× 但时间只降 2–3×，原因是哈希表更新与图遍历的**随机内存访问**（§5.2）。——这是全文最实用的工程结论：MVR 瓶颈已从 FLOPs 转到访存。
- 图建在质心集上（规模小），图构建 <3 min。

我的观察：
1. **Theorem 1 的前提被实现破坏**。定理要求 NF 严格按 `⟨q,v⟩` 降序返回；但 §4.3 明写「同一质心内的向量随机返回」（"randomly return a document vector that is quantized to the centroid"），质心序本身也只是近似序。既然 Algorithm 1 在 `(q, doc)` 首次命中后把 `isSeen[q]=true`，之后更近质心里该 doc 的**更大**向量分不会被采纳 → 累计分是**下界/启发式排序分**，不是上界。φ_cand 之外漏掉的召回没有界，论文也没量化这个 gap（只靠 φ_ref 精排兜底）。
2. **整篇建立在一个二维数据集的经验观察上**（Fig 5：相关文档向量位于最近的 5–10 个质心）。没有反例分析、没有随质心数 `n_c` 的敏感性。这决定了 IGP 的召回天花板，也解释了为什么必须精排。
3. **加速比口径混用**。摘要说 2–3×，但表 4/5 的等精度点是 1.9–2.1×（114→55、160→86、64→32）；3.5×（32.4 ms）那一档 MRR 掉 1.6 点。真正的 2–3× 来自 Pareto 图（Fig 7/8），而图里的等精度比较依赖各方法都有自己的参数网格——不对称。
4. **基线可能欠调**。只有 IGP 做了检索期网格搜并挑验证集最优；baselines 用「推荐参数」，且"available implementations when possible; otherwise we implement them in C++"。QPS–accuracy 曲线部分缓解，但 IGP 有 2 个自由参数、baselines 基本只有 nprobe/ef。
5. **索引无优势**：22.34 vs 22.33 GB，收益纯在查询。且 20/22.3 GB 是 SQ —— 说明 IGP 与 PLAID 共用残差存储，只换候选生成。这是优点（可与 PLAID 生态共存）也是限制（没有存储侧故事）。
6. **一处数值对不上，需澄清**：表 6 写 `n_c = 16√N_v`，但 §4.2 说 LoTTE 上 `D̂` 只有 13K 而 `D→` 是 266M。按公式 16×√266M ≈ **261K**，与 13K 差 20 倍 [按数值验算]。这直接影响「图有多小 / 构建为何只要 3 分钟」的判断，也影响复现。
7. **无 p99 / 无方差**：只有单点 QT 与 QPS；随机访存为主的实现，尾部风险没测。

## 可复用点

- **「首次命中即最大值」的可增量规则**：任何「按分数降序拉取、只能看到部分候选」的检索都能用；但必须保证**严格有序**，否则会引入系统性低估（见 limits 1）。工程上正确的做法是按质心块内也保持有序，或允许每个 `(q, doc)` 被更新（放弃 isSeen，用一个上界剪枝）。
- **增量图搜索的状态缓存**（`S_vis / S_out / S_rtn` 三分法）：把图搜索从「每次从头」变成「续跑」，省掉重复打分与重复遍历。可直接用于任何需要 top-φ 递增的场景（早停、预算控制、交互式检索）。
- **候选数才是 MVR 的一等指标**：同时报 FLOQ、候选数、延迟三者，才能区分「算得少」与「记得少」。这篇是这么做的，后续 SIMQ/RACORN 也沿用。
- **瓶颈迁移的判断**：FLOQ ↓24× 而时间 ↓2× ⇒ 优化目标应改访存布局（紧凑的行/块、预取），而不是再降 FLOPs。这条结论比方法本身寿命长。

## 关联

- 概念：[[multi-vector-retrieval]]（已补 IGP 的候选生成轴）
- 后续工作：[[lu-2026-simq]]（把质心图从 ~10⁵ 级扩到 ~10⁷ 级，用逐 token 图搜替换 IGP 的增量取质心）、[[kim-2026-racorn]]（同为图遍历+预算控制，但对象是 filtered ANN）
- 项目：[[vector-index-frontier]]
- 备注：SIMQ 论文把 IGP 当基线（其实现是 PLAID 式残差 + 质心 HNSW + 残差解码精排）；两者机器/线程/指标口径不同（EPYC 9T24 16 线程 vs Xeon 5318Y 单线程），数字**不可直接对比**。

## 术语词典

- **Next-similar fetch：** 对固定查询向量连续获取更靠后的近邻的状态化原语。
- **倒排表：** 质心到量化成员及其所属文档的映射。
- **Refinement：** 对已经入池的文档用更高保真的分数排序。

## 批判性评估

- **假设：** 查询与文档可在同一向量空间做内积，最终按 MaxSim 排序，不适用于动态多字段加权或硬过滤语义。
- **实验：** 单点 MRR/NDCG 的接近不等于精确 MaxSim top-k 重合；复验应并列报告两类真值。
- **边界：** 共享质心可能让一次 probe 展开大量文档；图遍历与量化可能改变首次命中顺序。索引不是加密层。
- **后续工作：** 对长查询、罕见 token 与 posting list 偏斜分桶，报告每轮新候选及尾延迟。

## 参考资料

- [归档 PDF](../../11-papers-pdf/multivector/bian-2025-igp.pdf)，§4–5；[作者实现](https://github.com/DBGroup-SUSTech/multi-vector-retrieval)。
