---
type: idea
status: raw
created: 2026-11-22
updated: 2026-11-22
hypothesis: "在 MS MARCO 与 LoTTE-pooled 上，用 MaxSim 取 top-1000 候选后改用二部最大权匹配重排，相对同样 top-1000 的 MaxSim 重排，nDCG@10 至少提升 1 点（且在 HotpotQA 这种多跳/概念重复的查询上提升 ≥2 点），额外延迟 <15%"
next_action: "先在 MS MARCO dev 的 500 条查询上实现 Hungarian/auction 重排，比较与 MaxSim 重排的 nDCG@10 差与延迟"
evidence: ["[[dhulipala-2024-muvera]]", "[[bian-2025-igp]]", "[[gowda-2026-mv-ivf]]"]
project: vector-index-frontier
tags: [idea, ann/multivector]
---

# idea-matching-based-mv-retrieval

## 动机

MaxSim（Chamfer）是**允许一对多**的松弛：每个查询 token 各自取文档里最像的那个，同一个文档 token 可以被任意多个查询 token 复用。二部最大权匹配改成**一对一**，对「查询里出现重复概念、或文档 token 语义高度重复」的场景更严格。检索侧的结构差别是：MaxSim 是**逐行独立的 max 之和**，匹配是**分配的全局最优**——这决定了可用的剪枝与上界完全不同。

## 已知的结构事实（可在本库论文里核对）

- 匹配值 ≤ MaxSim 值（匹配是运输问题的一个可行解）。见 [[dhulipala-2024-muvera]] 的 Chamfer 定义：`Σ_q max_p ⟨q,p⟩` 允许复用。
- MaxSim 可分解为逐行 max → 任何行子集的和都是上界，因此「首次命中即取分」（[[bian-2025-igp]] Theorem 1）成立。
- 匹配不可分解 → 不存在免费的逐行上界；需要匈牙利/拍卖/SSAP，或 LP 对偶。
- 单调性仍成立（文档 token 集变大 → 可行匹配集合变大 → 最优值不减），所以树/图索引的「集合加粗即上界」逻辑仍可用（[[gowda-2026-mv-ivf]] 的中心点云路由）。

## 可搜索策略（待验证的清单）

| 策略 | 依据 | 代价 |
|---|---|---|
| MaxSim 作为可采信上界 → filter-and-verify | 匹配 ≤ MaxSim | 两阶段；bound 松紧由「碰撞」决定 |
| 碰撞修正上界 | 两行争同一 token 时，第二行只能取次优 → 上界可减 `s_i1 - s_i2^(2nd)` | 需每行 top-2，O(m·p) |
| 基数可行性剪枝 | 要匹配 t 对，文档至少要有 t 个 token（|P| ≥ t）；Hall 条件 | 元数据级，极便宜 |
| 对偶/拉格朗日界 | 分配问题的 LP 对偶给出每文档上界 | 对偶依赖查询，无法预计算 |
| 增量算法（auction / ε-scaling） | 价格可复用、可在阈值 τ 下提前终止 | 每文档 O(m²p) 级 |
| Sinkhorn / 熵正则 OT 作为中间层 | 可微、迭代便宜，但不是严格上界 | 只是近似代理 |

## 实验设计

- 数据：MS MARCO dev（8.8M 文档）、LoTTE-pooled、HotpotQA（多跳，概念重复最多）。
- 两阶段：MaxSim 取 top-1000（现有索引，行 [[lu-2026-simq]]/[[bian-2025-igp]] 的候选预算），对 1000 个候选分别用 MaxSim 重排 vs 匹配重排。
- 指标：nDCG@10、Recall@100、重排延迟（单核）。
- 判定：ΔnDCG@10 ≥ +1 点且延迟增幅 <15% → 支持；|Δ| <0.5 点 → 视为等价（ColBERTv2 是按 MaxSim 训练的，几何可能本就不需要一对一）。
- 风险：ColBERTv2 的 token 向量未经匹配目标训练，一对一约束可能惩罚正确文档（同义 token 复用是合理行为）；若出现负向，说明匹配只适合「概念精确重复」的查询子集。

## 关联

- 概念：[[multi-vector-retrieval]]
- 项目：[[vector-index-frontier]]