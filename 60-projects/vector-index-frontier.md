---
type: project
status: active
created: 2026-11-22
updated: 2026-11-30
goal: "把向量索引（ANN）前沿读成一张可推理的图：每条工作回答『改哪个环节、为什么现在才做得到、被谁取代』，并为自己的实验找可证伪的缺口"
deadline: 2026-12-31
tags:
  - project
  - ann
  - survey
---

# vector-index-frontier

本项目的唯一产出物是**判断**，不是摘要：每读一篇，就在下面的地图上放一个点，并回答三件事——它改的是哪一层、它的假设什么时候失效、它被谁取代。

## 领域地图（2026-11）

```mermaid
flowchart TB
  Q["问题形态<br/>top-k × 约束"] --> A1["① 候选生成<br/>质心 / 图 / 哈希"]
  Q --> A2["② 打分与压缩<br/>SQ / PQ / 1-bit"]
  Q --> A3["③ 过滤与谓词<br/>range / label / 拓扑"]
  Q --> A4["④ 存储层级<br/>DRAM / SSD / GPU"]
  Q --> A5["⑤ 动态性<br/>插入 / 删除 / 重组"]
  Q --> A6["⑥ 多向量打分<br/>MaxSim"]
  A1 --> S["系统层<br/>VSAG / VikingDB / Milvus"]
  A2 --> S
  A3 --> S
  A4 --> S
  A5 --> S
  A6 --> S
  A3 --> E["评测层<br/>VecBench / 硬度受控生成器"]
  E --> S
```

六个轴的划分是**工程判据**而不是 taxonomy 上的分类：一个方法必须能落在至少一个轴上，且换成另一个轴的做法时能说清代价。

## 每轴现状（截至 2026-11，均为可核查链接）

| 轴 | 问题形态 | 代表工作 | 当前判断 |
|---|---|---|---|
| ① 候选生成 | 一查询要触达多少条目 | PLAID 交互矩阵；[IGP](https://arxiv.org/abs/2607.00768) 增量取质心；[[lu-2026-simq]] 10⁷ 采样质心图 | 「候选数」比「FLOPs」更能解释延迟；瓶颈已迁到访存 |
| ② 压缩 | 每条向量占多少字节 | [RaBitQ](https://arxiv.org/html/2405.12497) 1-bit + 误差界；[Extended RaBitQ](https://dl.acm.org/doi/10.1145/3725413) 渐近最优；[RaBitQ/TurboQuant 对比](https://arxiv.org/html/2604.19528v2)；[GPU-native IVF-RaBitQ](https://www.vldb.org/pvldb/vol19/p3454-shi.pdf) | 压缩从「工程技巧」变成「有界的估计器」，1-bit 已可做默认 |
| ③ 过滤/谓词 | 约束与向量的交叉选择率 | [RNSG](https://www.vldb.org/pvldb/vol19/p2839-zou.pdf) 范围感知图；[MSTG](https://arxiv.org/abs/2605.26474) 任意 区间-区间 谓词（containment/overlap，KDD'26）；[CGIF](https://www.vldb.org/pvldb/vol19/p3663-luo.pdf) 图+倒排支持任意谓词；[[kim-2026-racorn]] 谓词无关的极低选择率 | 2026 最拥挤的一轴；关键词从「单属性范围」转向「任意谓词 + 拓扑/集合语义」 |
| ④ 存储层级 | 数据放哪、I/O 怎么省 | [OdinANN](https://www.usenix.org/system/files/fast26-guo.pdf) 直接插入；[PipeANN](https://dl.acm.org/doi/10.1145/3793926) 对齐 BFS 与 SSD；[I/O 设计空间](https://arxiv.org/html/2602.21514v2)；[GPU 图依赖解耦](https://www.usenix.org/system/files/osdi26-zhao.pdf)；[InSituANN](https://arxiv.org/html/2608.08751) | 亿级已不再靠 DRAM；GPU 与 SSD 两条路线在抢同一批负载 |
| ⑤ 动态性 | 结构变更的代价 | [SPFresh](https://www.vldb.org/pvldb/vol19/p495-yu.pdf) 的分区流式更新被当作基线；[DGAI](https://arxiv.org/html/2510.25401v4) 解耦磁盘图；[[wang-2026-directory-aware]] 目录重组 | 「更新」从附属能力变成主指标（写放大、P99） |
| ⑥ 多向量 | MaxSim 的近似 | PLAID / [MUVERA](https://arxiv.org/abs/2405.19504) / [[bian-2025-igp]] / [[gowda-2026-mv-ivf]] / [[lu-2026-simq]] / GEM | 三条路线已成型：归约（FDE）、过滤-重排（PLAID/IGP/SVH）、原生索引（MV-IVF/MV-Vamana）；MUVERA v2（2026-06）把 FDE 维度上界从 `O(m/δ)^{O(1/ε)}` 修正为 `O(m/(εδ))^{O(1/ε²)}`，即「有理论保证」的代价比 v1 声称的更高 |
| 评测 | 结论能不能复现 | [VecBench](https://dl.acm.org/doi/10.1145/3802125)；[属性过滤实证研究](https://arxiv.org/html/2508.16263)；[硬度受控基准生成器](https://www.vldb.org/pvldb/vol19/p2763-lim.pdf) | 2026 的新动向：基准本身成为贡献，「随机均匀谓词」被证明高估了方法 |

> 判断的落点：**过滤 + 动态 + 评测** 三轴正在重写 2023–24 的结论；纯「更快的图」已接近饱和（图构建/搜索的常数优化收益 <2×）。

## 词表（写笔记时只用这些 tag，禁止临时造词）

| 维度 | 取值 | 用法 |
|---|---|---|
| 类型 | `paper` `concept` `idea` `experiment` `project` | 与 frontmatter `type` 重复也无害，便于跨类型检索 |
| 轴 | `ann/index` `ann/filtered` `ann/multivector` `ann/quant` `ann/disk` `ann/gpu` `ann/dynamic` `ann/access-control` `ann/eval` | 一篇文章最多两个 |
| 场景 | `use/rag` `use/agent-memory` `use/code-search` `use/recommend` | 可选 |
| 会场 | `venue/sigir` `venue/vldb` `venue/sigmod` `venue/kdd` `venue/neurips` `venue/osdi` `venue/fast` `venue/arxiv` | 可选 |
| 非 ANN 问题 | `spatiotemporal/privacy/contact-tracing` `spatiotemporal/privacy/trajectory-matching` | 时空数据 → 隐私查询 → 接触追踪/轨迹匹配；不属于 `ann/filtered` |
| 时空隐私方法 | `method/secure-encoding` `method/geo-indistinguishability` `method/mpc` `method/lattice-cryptography` `method/identity-based-encryption` | 方法是次轴，不作为论文主要问题归档依据 |

## 命名（全库唯一，供 wikilink 解析）

| 对象 | 规则 | 例子 |
|---|---|---|
| 论文笔记 | `10-papers/<问题域>/<一作姓>-<年>-<关键词>` | `vector-search/filtered-search/predicate-agnostic/kim-2026-racorn` |
| 论文配图 | `attachments/fig-<论文slug>-<fig编号>.png` | `fig-kim-2026-racorn-1.png` |
| 概念 | `20-concepts/<slug>` | `filtered-vector-search` |
| 实验 | `40-experiments/exp-<YYYYMMDD>-<slug>` | — |
| PDF | `11-papers-pdf/<问题域>/<论文slug>.pdf`；中文译本同目录加 `-cn` | `11-papers-pdf/vector-search/filtered-search/predicate-agnostic/kim-2026-racorn.pdf` |
| 时空隐私论文 | `10-papers/spatiotemporal/privacy/<问题>/<论文slug>.md`；PDF 在 `11-papers-pdf/` 镜像同一层级 | `contact-tracing/lu-2025-epcqp`、`trajectory-matching/jiang-2026-ibftm` |
| 通用 Agent 论文 | `10-papers/agent-systems/<子域>/<论文slug>.md`；记忆与上下文管理仍在 `agent-memory/` | [[iclr-2026-agent-reading]] |

> 关键词取方法名（首选）或问题名（次选），全小写；不复用已存在的 slug，先 `rg -l "<slug>"` 查重。

**写作用模板：** `90-meta/templates/paper.md`。硬性要求——H1 用论文原标题；元信息表写清**发表会议/期刊 + 年份**；**顺序固定**为 问题背景 → 问题定义 → 方案（数据与预处理 / 索引构建 / 查询逐步 / 打分与误差 / 参数 / 复杂度 / 更新）→ 实验 → 结论；图**就近插在它解释的小节里**（不设图墙），全文 ≥3 张、每张一句「说明」+ 出处；方案必须细到能照着实现（一条查询从进入到返回结果的每一步）。

## 阅读清单

| 论文 | 轴 | 会场/年 | 一句话判决 | 状态 |
|---|---|---|---|---|
| [[gowda-2026-mv-ivf]] | multivector / index | arXiv'26 | 原生 IVF + Chamfer (k,s)-median；Prop.1 可复用，检索侧无误差界 | read |
| [[dhulipala-2024-muvera]] | multivector / quant | NeurIPS'24 | 唯一有归约式理论的多向量方案；理论渐近、v2 还修坏了界 | read |
| [[bian-2025-igp]] | index / multivector | SIGIR'25 | 候选生成补丁，非新索引；瓶颈已迁访存 | read |
| [[lu-2026-simq]] | index / multivector | arXiv'26 | 质心数放大 100× 换掉交互矩阵；理论比较对象不是 MUVERA | read |
| [[ma-2026-sjg]] | index / 多度量 | arXiv'26 | 逐分量 Skyline 选边（权重无关）+ 单层免同步；只保候选集内最小距离，单分量主导权重时输 2.2× | read |
| [[kim-2026-racorn]] | filtered | arXiv'26 | 桥机制修 ACORN 的结构性枯竭；DSM 无数字 | read |
| [[wang-2026-directory-aware]] | filtered / dynamic | arXiv'26 | 目录语义做成算子；只优化元数据层，制品为空壳 | read |
| [[zhou-2026-fs-memory]] | use/agent-memory | arXiv'26 | 评估论文：组织只买到检索经济性 | read |
| [[zhang-2026-memorix]] | use/agent-memory | arXiv'26 | 历史目录视图可复用；未给出历史目录 ANN | read |
| [[niksarli-2026-bitemporal-memory]] | use/agent-memory / filtered | arXiv'26 | 内容双时态；历史向量检索在全历史索引取候选后过滤 | read |
| [[zhong-2026-yolofs]] | use/agent-memory | SOSP'26 | 从文件误操作归纳可观测性与控制缺口，用暂存、快照和提交约束生效 | read |
| [[margalit-2026-governed-shared-memory]] | use/agent-memory / access-control | arXiv'26 | 将共享记忆读写中的可见性、版本、溯源和传播变成可验证的语义 | read |
| [[zhou-2026-chronos]] | use/agent-memory / dynamic | arXiv'26 | 文件、关系与向量存储共享分支可见性；不处理目录多父 | skimmed |
| [[wu-2026-collabmem]] | use/agent-memory / eval | EMNLP'26 | 固定协作轨迹，诊断按角色读取、来源和版本 | skimmed |
| [[kim-2026-matm]] | use/agent-memory | arXiv'26 | 跨 Agent 共享轨迹的 dense 召回与重排 | skimmed |
| [[wang-2026-map-graph]] | use/agent-memory / access-control | arXiv'26 | 用派生谱系计算可读资格和信任；谱系边不是目录边 | skimmed |
| [[pedada-2026-selective-persistent-memory]] | use/agent-memory | REALM'26 Workshop | 按工作区复用结构化任务约束与配置 | skimmed |
| [Honeybee](https://arxiv.org/abs/2505.01538) | access-control | SIGMOD'26 | 角色级重叠分区 + 解析模型 + 贪心；13.5×/1.24× | skimmed |
| [Veda/EffVeda](https://arxiv.org/abs/2605.01342) | access-control | arXiv'26 | 角色组合互斥块 + 访问格 copy/merge + pure-first 剪枝 | skimmed |
| [SIEVE](https://www.vldb.org/pvldb/vol18/p4723-li.pdf) | access-control / filtered | PVLDB'25 | 按历史负载挑过滤组合建索引；未见过角色退化 | skimmed |

## 开放问题（可证伪，按可做性排序）

1. **候选数 vs 延迟的分离实验**：固定 recall@100=0.90，在 MS MARCO 上把候选数从 1K 扫到 32K，测 incidence（随机访存次数）与延迟的相关性；若 R²>0.9，则「访存而非 FLOPs」成立并可据此设计布局。基线：[[bian-2025-igp]] 表 4b。
2. **区间标签替代 Trie 的目录索引**：把 [[wang-2026-directory-aware]] 的 WIKI-Dir 用 DFS 序 `[tin,tout]` 重建，对比目录解析延迟与存储；预期解析降 2–3 个数量级、存储降 10×，MOVE 成本上升为 O(子树)。
3. **谓词无关方法在「真实谓词」上的失效边界**：用 VecBench 的硬度受控生成器，测 [[kim-2026-racorn]] 的桥预算 b 随相关性 `c_r` 的退化曲线；预期 b 的最优值随 |c_r| 上升。
4. **1-bit 量化下多向量的可行性**：把 RaBitQ 接到 MaxSim 的逐 token 打分上，测 recall@100 的损失；若损失 <2 点，则残差存储可被替换（当前 PLAID/IGP/SIMQ 都未做）。

## 关联

- 概念：[[multi-vector-retrieval]]、[[filtered-vector-search]]、[[directory-scope-filtering]]、[[filesystem-agent-memory]]
- 上游问题来源：RAG 检索、agent 记忆（[[zhou-2026-fs-memory]]）、企业知识库
- 共享记忆产品对照：[[letta-shared-memory]]、[[memory-engine-temporal-paths]]、[[tencentdb-agent-memory]]；版本与搜索边界见 [[filesystem-agent-memory#版本化共享记忆：本地材料对照]]。
- 团队记忆研究动机：见 [[filesystem-agent-memory#团队记忆的两个系统问题：写入何时生效，读取哪一版]]，区分文件修改生效与共享记忆版本可见性。
- 研究背景与问题定义：[[draft-team-memory-dag-search]]（团队记忆架构、树与 DAG 的检索基线，以及历史作用域语义）。
- 待建：`20-concepts/graph-ann`、`20-concepts/quantization-rabitq`、`20-concepts/candidate-generation`、`20-concepts/multi-metric-search`（前三块内容散在论文笔记里；第四个对应 [[ma-2026-sjg]] 打开的「加权多分量」问题族，词表暂无对应轴）
- 想法：[[idea-scope-aligned-ann]]（静态层级 scope：让索引分区对齐 scope，而不是全局图 + 位图）
- 实验：[[exp-20261128-dsq-triehi]]（TrieHI 发布数据集上的 DSQ：OV 基线 vs PE-ONLINE/PE-OFFLINE，含多归属差集失效证据）
- 实现与基准：`code/dagscope`（方案 dagscope：Local/S 位图 + 逆拓扑合成 + 唯一有界 CSR；四臂对比 PreFilter / PostFilter / iRangeGraph；SIFT1M-100k 与 SIFT10M 全量结果见 [[draft-report-20261202-dag-scope-ann]] §10）
- 实验：[[exp-20261202-dagscope-sift10m-subset]]（SIFT10M 前 12k、115 条递归查询；DAGScope / PreFilter / PostFilter / iRangeGraph 的同口径曲线）。
- 汇报： [report-tree-dag-scope.html](../50-writing/report-tree-dag-scope.html)（14 页：树 → 区间 → 软链接 DAG → MOVE / MERGE）
- 学术报告：[目录约束下的向量近邻检索](../50-writing/attribute-tree-range-search-v4.pptx)（全库 ANN、过滤次序与图可达性、目录作用域、DFS 区间与多归属的配对实验；文献随页列出）。
- 2026-12-02 组会汇报提纲：[[draft-report-20261202-dag-scope-ann]]（HNSW/hnswlib 目录过滤无效导航 → TrieHI 下层 ANN 瓶颈 → 树上 DFS 转 iRangeGraph → ARXIV 多归属与 DAG 多范围碎片化 → 逆拓扑合并唯一有界图方案）。

## 跨领域过滤文献

- [[filtered-search-cross-domain]]：从关系数据库、XML、计算几何、图可达性与授权系统扩展过滤搜索文献；各笔记保留原文出处与实际阅读范围。
- [[predicate-semantics-and-inheritance]]：区分结构闭包、有效属性、有效授权与受限排名；供后续场景定义使用。