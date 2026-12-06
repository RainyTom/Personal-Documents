---
type: paper
status: read
created: 2026-11-19
updated: 2026-12-05
title: "RACORN: Robust Predicate-Agnostic Filtered Vector Search under Extreme Selectivity ｜ RACORN：极端选择率下的稳健谓词无关过滤向量搜索"
authors: [Kim, Choe]
year: 2026
venue: arXiv preprint (cs.DB)
arxiv: "2607.00768"
doi: ""
url: https://arxiv.org/abs/2607.00768
pdf: 11-papers-pdf/vector-search/filtered-search/predicate-agnostic/kim-2026-racorn.pdf
code: https://github.com/naver/racorn
rating: 4
key_claim: "在 8 个 1M–100M 的无元数据 HNSW 索引上、选择性 ≤3% 的任意谓词下，RACORN-1（b=2）达到 recall@100=0.9 的延迟比 HNSW 低 1.3–8.4×，且在与 HNSW 相同的 deadline 下 recall 至少高 0.18"
project: vector-index-frontier
tags: [paper, ann/filtered, ann/index, venue/arxiv]
---

# RACORN: Robust Predicate-Agnostic Filtered Vector Search under Extreme Selectivity

**发表：** arXiv preprint（cs.DB），v2 2026-11-06；未正式发表 ｜ **arXiv：** 2607.00768 ｜ **代码：** [naver/racorn](https://github.com/naver/racorn)（HTTP 200）

Naver 的 filtered ANN 工作：**不建任何元数据索引**，只在已有的 pruned HNSW 上改「什么时候把不通过谓词的节点放进候选队列」，把 ACORN-1 在 <1% 选择性下的召回坍缩修回来。

## 论文定位

- **一句话：** RACORN 给 ACORN-1 加入有预算的回退，在合格邻域过稀时借用失配节点保持搜索推进。
- **学术价值：** 把极窄谓词下的失败分解为候选扩展耗尽与收敛速度，而不只看整体吞吐。
- **工业价值：** 可以评估在已有 HNSW 上改查询路径，避免为变化频繁的过滤条件重建图。
- **直觉类比：** 不能在中转站下车，不等于列车不能经过它；允许有限中转才能到达分散的目标站。

## 一句话结论（我的判断）

方法极简且工程价值高（不改图、不改构造、不改内存，只在 base-layer 的 expansion 里加 7 行），修的是 ACORN-1 **结构性**缺陷而不是调参；但「更快」的口径有一处自证成分：低 recall 目标的收益部分来自 HNSW 的 ef 是离散档位，而 deadline 实验的 deadline 直接由 HNSW 的填满时间定义。

## claim（作者主张）

> Adaptive Search Fallback (ASF) ... When the two-hop expansion of a node falls short of a target, failing nodes enter the candidate queue as bridges, under a per-expansion budget, but never enter the result queue. (Abstract)

三层主张，逐层可核验：
1. **ACORN-1 在 <1% 选择性下不是「慢」，是「错」**：候选队列会枯竭，查询返回 <k 条（结构性，不是 ef 调参问题）。
2. **把不通过谓词的节点当「桥」放进候选队列**（只进 C，永不进 W），可以让遍历跨过失配区域，且不污染结果集。
3. **等时间下更好**：用 deadline-based early termination，在 HNSW 自己填满结果队列的时刻，RACORN-1 的 recall 更高。

## method

**失效机制（§III-B）**：ACORN-1 只把通过谓词的节点放入候选队列 C。一次 expansion 返回的候选数 `|expand(u)|` 随选择性 s 单调下降；`|expand(u)|→0` 时候选队列空、W 未满，查询结束。实测（表 I）：s=0.1% 时 100% 查询返回不足 k 条，recall 0.003–0.005；把 ef 从 100 扫到 1600 也只到 0.53（s=0.5%）。

**ASF 规则（§IV-A，Alg. 1 第 12–18 行）**：
- `n` = 节点 u 的未访问一跳邻居数；目标 `τ=⌊b·n⌋`（b 为 bridge budget，唯一新参数）。
- 若本次 expansion 返回的通过节点 `|P|<τ`，且 `|W|<ef`：把失败的两跳节点 `F₂` 按 **stride sampling**（每隔 `⌊|F₂|/m⌋` 取一个，§IV-B）取 `τ−|P|` 个作桥，各算一次距离后压入 `C`，不进 `W`。
- 当次 expansion 触发的失败节点全部标记 visited（ACORN-1 不标记，导致低选择性下同一节点被反复评估）。
- 桥被弹出时按普通候选展开，其通过邻居进 W，其 expansion 不足时继续补桥 → 桥可以链式跨过整个失败区域（图 1）。
- b→0 退化为 ACORN-1；默认 b=2（§VI-F：在 8 数据集 × 4 选择性 × 2 recall 目标上，固定 b=2 的最坏情况最慢 1.66×，b=1 有 5 个 cell 达不到 0.95，b≥4 最坏 4.45×）。

![[fig-kim-2026-racorn-fig1-05.png]]

**说明：** 虚线框是 ACORN-1 唯一会看的「一跳 + 二跳」邻域——整片节点都不过谓词，所以 expansion 返回空、候选队列枯竭；粗虚线是 ASF 塞进候选队列的桥，桥与桥可串成链，穿过失败区域直达成片通过的节点（右侧灰块）。图例给出关键约束：桥只进 C、不进 W（`bridge: C only`）。
**出处：** Fig. 1, p. 5；`attachments/fig-kim-2026-racorn-fig1-05.png`

**未改动的东西**：构造、图、内存、filter-first 规则、两跳 expansion、上层的无谓词下降。这就是「系统已部署索引上直接开」的前提（Lucene/Weaviate/Qdrant/Vespa 都跑 ACORN-1，§II-B）。

## evidence（表/图/数字 + 出处）

实验床（§VI 开头）：8 个索引 1M–100M、128–960 维、L2 与 cosine；全部同一个 pruned HNSW（M=16, ef_c=100，Lucene/Qdrant 默认），USearch fork 里实现 7 种方法；k=100，每 cell 992 query，3 次运行取中位延迟；32 线程绑一个 NUMA node（双路 EPYC 7543 / 1 TB）。

**ACORN-1 的坍缩（表 I，ef=100, k=100）**

| 数据集 | s | ACORN-1 recall | 返回 <k 的查询占比 | HNSW recall | HNSW ms |
|---|---|---|---|---|---|
| GIST 1M (960d) | 3% | 0.628 | 1.1% | 0.908 | 65.3 |
| GIST 1M | 1% | 0.379 | 10.5% | 0.936 | 138.8 |
| GIST 1M | 0.1% | 0.005 | 100% | 0.965 | 590.2 |
| SIFT 100M | 1% | 0.403 | 2.4% | 0.970 | 100.9 |
| SIFT 100M | 0.1% | 0.005 | 100% | 0.989 | 754.6 |
| LAION 25M (512d) | 1% | 0.409 | 9.6% | 0.960 | 77.2 |
| LAION 25M | 0.1% | 0.003 | 100% | 0.969 | 616.7 |

**recall / cycles 随选择性（表 III，8 数据集区间，ef=100）**

| s | ACORN-1 recall | RACORN-1 b=2 recall | HNSW recall | RACORN b=2 cycles | HNSW cycles |
|---|---|---|---|---|---|
| 3% | 0.60–0.85 | 0.64–0.91 | 0.90–0.99 | 132–194 | 3.3k |
| 1% | 0.33–0.59 | 0.64–0.94 | 0.93–1.00 | 298–516 | 10k |
| 0.5% | 0.12–0.32 | 0.68–0.96 | 0.94–1.00 | 598–1.0k | 20k |
| 0.1% | 0.00–0.01 | 0.78–0.98 | 0.96–1.00 | 3.2k–6.0k | 96k–100k |

**主结果（§VI-A / Fig. 2–3）**：20 个 cell 全部在 recall 0.9 处快于 HNSW 1.2–10.0×；1% 选择性下 1.3–8.4×（摘要口径）；RACORN 在扫描范围内每个 cell 都 >0.95；ACORN-1 与 NaviX 在 ≤1% 处任何 ef 都到不了 0.9；3-hop ACORN 变体（Vespa 选项）达到 0.9 的 cell 上比 RACORN 慢 1.3–4.6×。

![[fig-kim-2026-racorn-fig2-09.png]]

**说明：** 5 数据集 × 3 档选择率的 QPS–recall 网格。3% 时全部方法聚在一起；1% 与 0.5% 时 ACORN-1 / 3-hop / NaviX 的曲线整体向左塌、在高 recall 端消失（没有点 = 任何 ef 都到不了），只有 RACORN 仍能爬升。纵轴是对数 QPS，塌陷是数量级而非几个百分点。
**出处：** Fig. 2, p. 9；`attachments/fig-kim-2026-racorn-fig2-09.png`

**相关性鲁棒性（§VI-B）**：自定义秩统计 `c_r`（式 2）与构造的 α 误差 <0.01；α=−0.8 时 ACORN-1/NaviX 在 1% 选择性下 recall <0.05，RACORN 在所有 cell 达到 0.9，比 HNSW 快 2.2–10.5×；HNSW 的 cycle 按 1/(1−|α|)（−0.8 时 5×）增长，实测偏差 ≤0.07。

![[fig-kim-2026-racorn-fig4-10.png]]

**说明：** 横轴是谓词与查询的相关性 α（0 → −0.8，通过项越来越远离查询）。HNSW 随 |α| 抬升约 5×，ACORN-1 与 3-hop 在 −0.8 处直接没有点（到不了 0.9），RACORN 仍是全网格最低那条。把「低选择率」与「逆相关」两个轴分开，说明收益不依赖某个数据集。
**出处：** Fig. 4, p. 10；`attachments/fig-kim-2026-racorn-fig4-10.png`

**真实过滤器（§VI-C/D）**：YFCC 10M 的 992 条 tag query 中 70% 选择性 <1%、47% <0.1%；RACORN 在**每一组**达到 0.9，<1% 组比 HNSW 早 1.9–10.3×。LAION 25M 上 46 组（6 属性合取 j=1..6、caption 关键词 6 档、caption∧像素窗口 4 组）：RACORN 46/46 达到 0.9，ACORN-1 缺 29 组、NaviX 缺 28、3-hop 缺 19；唯一例外是 Text2Image 40M 在 1.23% 合取处 HNSW 快 1.21×。

**等时间（§VI-E）**：deadline 取 HNSW 自己填满 W 的时刻 D₁₀₀/D₂₀₀；在 D₁₀₀ 与 D₂₀₀，RACORN 在**每个** cell recall 更高（D₁₀₀ 中位 +0.28、最少 +0.18），两者实测延迟中位比 1.00。

**代价（§IV-D）**：cycles 降低 25–56×，距离计算降低 20–97×，但**谓词评估上升 3–7×**；时间收益成立的条件是「一次谓词评估 < 0.86–1.57 次距离计算」。经验界 `ef/s ≤ T_RACORN ≤ M_avg·b`（式 1，b≥1, s≤3%, M=16）最大实测比值 0.7。

## limits（作者自述 + 我看到的失败模式）

作者自述：
- 不与 predicate-aware 索引（SeRF/iRangeGraph/DIGRA/Filtered-DiskANN/UNG/VecFlow）竞争，只在其不支持的场景（任意谓词、无 build-time 元数据、元数据可变）内比较（§III-C）。
- 给定通过集合的 pre-filter 在 0.1% 处仍比 RACORN 快 6–238×；扫描式 pre-filter 的交叉点在 YFCC 10M 与 LAION 25M 之间（§VI-A）。
- deadline 是 wall-clock，同查询在不同负载下结果不同；DET 不改变展开的候选，只砍收敛尾巴（§V-B）。
- 式 (1) 是「rough argument」，不是证明；保证只有 M_avg/b（9.88–21.80×），实测 25–56×。
- stride sampling 对 learned embedding 最多 +0.033 recall，对手工描述子（SIFT/GIST）最多 −0.008；默认开启（§VI-F）。

我的观察：
1. **「recall 0.9 处更快」部分来自 HNSW 的 ef 离散**。原文自己说："The lead widens on every cell as the recall target falls to 0.85, because HNSW has no setting that stops at 0.85"（§VI-A）——即 HNSW 在 ef=100 时已经 ≥0.85，低目标的加速比不是等 recall 比较，而是「HNSW 没有更小档位」。0.9 的结果仍然成立，但摘要里的倍数应理解为上界。
2. **deadline 实验的对比基准由 HNSW 定义**（D₁₀₀ = HNSW 填满 W 的时间）。作者的论证是「RACORN 更早填满 → 剩余时间用于收敛」，这确实是机制差异，但基准选择本身有利于 RACORN：任何「填 W 更快」的方法都会在这个 deadline 下赢。公平性靠 D₁₀₀/4 到 8D₂₀₀ 的 sweep 部分弥补。
3. **只报中位延迟，没有 p99/尾部**。服务侧说服力不足：ASF 在低选择性下把 cycles 从 ~100 提到 3.2k–6.0k，尾部可能变长，论文没有分布。
4. **ACORN-1 基线是被重新定义的**：本文的 ACORN-1 = 只在 base layer 过滤、上层无谓词下降、跑在 pruned 图上（§II-C），与原论文「所有层都两跳展开 + 不剪枝构造」不同。作者有充分理由（四个产品都这么跑，且 NaviX 报告不剪枝反而更差），但这意味着与 ACORN 原文数字不可比。
5. **NaviX 是重实现**，且删掉了 artifact 的两条规则（≤30k 通过时暴力、0.1% 以下返回空，§VI）：重实现风险 + 基线在 0.1% 处可能被人为削弱（虽然删规则是必要的）。
6. **entry gate 未消融**：≤30% 通过则 filter-first，否则退回 HNSW（§VI）。这在 33% 合取 cell 里多数查询走 HNSW，会同时抬高两者的成绩；单独贡献未测。
7. **predicate 成本假设**：3–7× 的谓词评估上升意味着在谓词昂贵（正则、子串、跨表字段）时结论可能反转；论文只在 §VI-D 的 caption 场景触到这一点（扫描比给定集合慢 14–47×）。
8. **致谢披露**：文本由 Claude 起草，实验/分析/绘图脚本由 Claude 在作者指导下编写运行（p.13）。方法本身可复现（代码开源），但脚本正确性依赖作者复核，值得在复现时重算关键 cell。

## 可复用点

- **「失败节点作桥」**是通用的图遍历连接性修复范式：只要「谓词通过率低导致候选队列枯竭」，就可以让不满足条件的邻居以「只进候选队列、不进结果集」的身份参与导航。可直接迁到带分数阈值的多向量检索（SIMQ 的 `n_c` 不足）或受限邻居扩展场景。见 [[filtered-vector-search]]。
- **stride sampling** 从块状候选池里均匀取样，零距离计算、避免「取前缀 → 单向推进」。任何「expansion 截断」环节都可套用。
- **失效判据 `|expand(u)|`**：用一个可测的 expansion 产出量作为「方法何时崩」的判据，比 recall 曲线更早、更可解释；这比调 ef 的诊断性强。
- **DET（deadline early termination）**：只在 W 填满后读时钟，保证 deadline 不改变候选质量；配合「填充时间占比」报告（HNSW 7–33%、RACORN 9–36%）是评估等时延的正确姿势。
- **相关性度量 `c_r`**（式 2，基于全通过集的秩统计）不依赖 k，比「k 近邻里通过比例」更稳，可复用到任何 filter-query 相关性实验。

## 关联

- 项目：[[vector-index-frontier]]
- 概念：[[filtered-vector-search]]
- 想法：（待提炼：把 ASF 的桥机制用到 SIMQ 的 cell 导航，在 n_c 不足时允许「非成员质心」参与导航但不计分）

## 术语词典

|术语|本文用途|
|---|---|
|ASF|合格扩展不足时启用的自适应搜索回退|
|桥点|不通过过滤但可被扩展、不可返回的节点|
|D100|等时实验中 HNSW 填满结果队列的参照时刻|

## 批判性评估

**假设：** 搜索允许读取失配节点，谓词只规定结果资格。**实验：** 同图比较能隔离遍历策略，但逐方案调参及 HNSW 的离散搜索宽度会影响目标召回交点。**边界：** [推断] 若权限约束连节点访问都禁止，不能把不入结果视为允许桥接。**后续工作：** 向不同类型的谓词施加不同求值延迟与局部聚集程度，检验预算策略是否稳定。

## 参考资料

- [本地原文](../../11-papers-pdf/vector-search/filtered-search/predicate-agnostic/kim-2026-racorn.pdf)：图 1–4、图 7–8、表 II。
- [RACORN 实现](https://github.com/naver/racorn)
