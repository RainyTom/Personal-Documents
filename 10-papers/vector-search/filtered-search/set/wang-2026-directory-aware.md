---
type: paper
status: read
created: 2026-11-19
updated: 2026-12-05
title: "Directory-Aware Query and Maintenance in Vector Databases ｜ 向量数据库中的目录感知查询与维护"
authors: [Wang, Gong, Hu, Fu, Sheng, Chen, Zhu]
year: 2026
venue: ICDE 2027 (accepted)
arxiv: "2606.16903"
doi: ""
url: https://arxiv.org/abs/2606.16903
pdf: 11-papers-pdf/vector-search/filtered-search/set/wang-2026-directory-aware.pdf
code: https://github.com/KurtPatrickHere/dir-vector-dataset
rating: 3
key_claim: "在 Viking 引擎上，把目录拓扑存成 Trie（节点持有 inclusive id 集合）可将 WIKI-Dir 的递归目录解析从 365 ms 均值降到 273 µs，并把 MOVE/MERGE 从 O(m_u) 路径键重写降为子树重挂"
project: vector-index-frontier
tags: [paper, ann/filtered, ann/dynamic, use/agent-memory, venue/arxiv]
---

# Directory-Aware Query and Maintenance in Vector Databases

**发表：** arXiv preprint（cs.DB），v1 2026-06-15；未正式发表 ｜ **arXiv：** 2606.16903 ｜ **代码/数据：** [dir-vector-dataset](https://github.com/KurtPatrickHere/dir-vector-dataset)（仓库存在但 README 为空）

字节 VikingDB + 杭电/浙大：把「目录语义」做成向量数据库的一等操作（DSQ 查询 / DSM 维护），并比较两种路径展开实现与 Trie 实现。

## 论文定位

- **一句话：** 将目录拓扑和后代条目的聚合 ID 集合存进 Trie，使递归检索和子树维护不再重复枚举目录键。
- **学术价值：** 把目录查询和目录维护定义为可独立评测的数据库操作，区分层级解析与向量召回。
- **工业价值：** 代码库和知识库的目录移动、递归搜索可以共享同一目录表示，无需把移动当成批量重写路径。
- **直觉类比：** 移动文件柜时把整层抽屉挂到新位置，再更新受影响的目录清单；不用给抽屉内每份文件改编号。

## 一句话结论（我的判断）

问题选得准（agent memory / 代码库 / 企业 wiki 的检索确实按目录划 scope，而现有系统只有 flat 标量过滤），**目录解析的收益可核验**（365 ms → 0.27 ms，P99.9 2.65 s → 4 ms）；但两条最想要的证据都没落地：DSM 只有图没有表，端到端收益（LOCOMO 24%→82%）无法归因到 Trie，且两个宣称已发布的制品（数据集仓库、OpenViking 中的实现）目前都是空壳。

## claim（作者主张）

> We formalize two core operators: Directory-Semantic Query (DSQ) for hierarchically scoped retrieval, and Directory-Semantic Maintenance (DSM) for structural updates. (Abstract)

拆成四条：
1. 目录不是 flat 属性：`/src/core/payment.py` 的语义由前缀继承，查询要按子树包含/排除 → 需要拓扑谓词，而不是 `path IN [...]`。
2. 三种实现的空间：PE-ONLINE（查询时展开）、PE-OFFLINE（写入时物化祖先）、TrieHI（把拓扑存成前缀树）。
3. 展开式设计的**结构性**缺陷：PE-ONLINE 递归查询延迟随子树目录数 `m_q` 增长；两者在结构变更时都按 `m_u` 重写路径键。
4. TrieHI：目录节点是稳定身份，递归查询 = 路径遍历 + 读节点聚合集，MOVE = 重挂子树 + 沿祖先链改聚合。

## method

**DSQ 原语**：递归（锚点子树全部条目）、非递归（仅直接绑定该目录的条目）；排除、兄弟、祖先查询由这两者派生。**DSM 原语**：MOVE（整棵子树换父）、MERGE（合并到已存在目标，递归解冲突）。

**PE-ONLINE**（§III-A）：只存直接父目录 posting + 辅助目录索引（前缀枚举）。递归 = 枚举子树全部目录键 `K` → 取每个键的 posting → 并集；成本 O(m_q)。MOVE = 把 `m_u` 个旧键重映射到新键。
**PE-OFFLINE**（§III-B）：ingest 时把条目写进**每个祖先**的 posting（深度 t → t 份）；递归 = 一次查表；非递归 = `SetTotal \ SetChildren`（c 次子查询 + 差集）；MOVE = O(m_u) 重映射 **+ O(t) 祖先 posting 增删**。

**TRIEHI**（§IV-A）：每个目录一个 `TrieNode{segment, children, parent, inclusive_ids}`，不变量

$$\mathrm{Inc}(v)=\mathrm{Local}(v)\cup\bigcup_{w\in\mathrm{Child}(v)}\mathrm{Inc}(w)$$

- 递归 DSQ = 根到锚点的路径遍历（O(t)）+ 读一次 `Inc`。
- 非递归 DSQ = `Inc(p) \ ⋃ Inc(children)`（O(t+c)）。
- MOVE = 用 `S=Inc(s)` 从旧独有祖先删、向新独有祖先加，再把 `s` 从旧父的 children 移到新父；**与子树目录键数无关**，只与源/目标路径和 bitmap 大小有关。
- MERGE = 祖先聚合同上，拓扑按冲突递归合并：无冲突子子树整棵重挂，同名子目录递归合并；成本 = 深度相关部分 + 冲突相关部分（最坏 r ≈ 源子树节点数）。
- 一致性：变更区域（源子树 + 目标路径）内串行化，固定顺序「取受影响集合 → 改 parent/children → 刷新 catalog 与祖先聚合 → 删除旧绑定」。
- 与 ANN 解耦：只产出候选 entry-ID 集合（Roaring bitmap），交给 PG/IVF 执行器排序；存储/构造/内存都不改。

## evidence（表/图/数字 + 出处）

实验床（§V-A）：Viking 引擎，PG 与 IVF 两种后端；WIKI-Dir（363,467 个目录，平均深度 11.95，194 万条目，1024-d bge-m3，456 query，1000 MOVE + 1000 MERGE）；ARXIV-Dir（276 万摘要，1024-d，168 学科目录 + 432 时间目录，1000 query）；48 核 Xeon 4310 / 125 GB；Roaring bitmap；GT = 约束内暴力搜索。

**目录解析延迟（仅解析，µs；表 IV）**

| 场景 | PE-ONLINE (mean / P99.9) | PE-OFFLINE | TRIEHI |
|---|---|---|---|
| WIKI-Dir 递归 | 365,000.80 / 2,654,322 | **235.23** / 4,233.83 | 273.10 / 4,004.53 |
| ARXIV-Dir 递归 | 1,089.20 / 5,380.60 | **0.12** / 1.43 | 0.43 / 3.43 |
| WIKI-Dir 非递归 | **29.07** / 993.47 | 1,037.07 / 8,228.40 | 945.17 / 7,528.43 |
| ARXIV-Dir 非递归 | **4.35** / 31.17 | 163.91 / 3,594.70 | 112.49 / 2,094.00 |

即：递归场景 PE-ONLINE 慢 3–4 个数量级（均值 365 ms、P99.9 2.65 s），但**两种非展开设计里 PE-OFFLINE 反而比 TRIEHI 快**（235 vs 273 µs；0.12 vs 0.43 µs）。非递归场景 PE-ONLINE 最优，PE-OFFLINE/TRIEHI 因差集降到 ~1 ms（仍只占端到端 1%）。

**检索质量（图 7/8）**：三种设计的曲线几乎重合 —— WIKI-Dir nDCG@10 ≈ 0.484–0.486，ARXIV-Dir Recall@100 ≈ 0.938–0.948，非递归 Recall@10 0.96–0.98。端到端均值延迟在 71.5–93 ms（WIKI/PG）到 150–250 ms 量级，随深度上升（PG 在 scope 变窄时图连通性变差，§V-E）。

**资源开销（表 V）**

| 数据集/后端 | 基线 | PE-ONLINE | PE-OFFLINE | TRIEHI |
|---|---|---|---|---|
| WIKI PG 建索引 (s) | 1491.27 | 1502.49 | 1515.25 | 1502.21 |
| WIKI PG 体积 (MB) | 7,925 | 8,143 | 8,213 | 8,326 (+5.1%) |
| ARXIV PG 体积 (MB) | 11,227 | 11,239 | 11,241 | 11,519 (+2.6%) |

构造时间增幅 <1.7%；目录元数据相对 1024-d 向量索引很小。

**DSM（图 9，无表）**：MOVE/MERGE 墙钟时间，PE-ONLINE/PE-OFFLINE 随子树规模放大且方差大，TRIEHI 只随源/目标路径与 bitmap 更新。**具体数值：[未验证]**（正文/表格均无）。

**端到端（表 VI/VII）**

| 集成 | accuracy | 平均查询时间 | 总输入 token |
|---|---|---|---|
| OpenClaw 原生记忆 | 24.20% | 95.14 s | 392.6M |
| OpenClaw + OpenViking | 82.08% | 38.8 s | 37.4M |
| Hermes 原生 | 33.38% | 82.4 s | 79.2M |
| Hermes + OpenViking | 82.86% | 27.9 s | 52.0M |
| Claude Code auto-memory | 57.21% | 49.1 s | 353.3M |
| Claude Code + OpenViking | 80.32% | 20.4 s | 130.0M |

HotpotQA：Naive RAG 62.50%（1,290 tok/QA，0.11 s）、HippoRAG 2 61.00%（726，20 s）、LightRAG 89.00%（28,443，75 s）、OpenViking top-5 72.75%（3,154，0.22 s）、**top-20 91.00%**（12,533，0.23 s）。

## limits（作者自述 + 我看到的失败模式）

作者自述：TRIEHI 的优势是「可复用的 scope + 树内维护」，代价是存储最大、非递归查询要算差集；不宣布单一表示全面占优（§V-D）。未来工作：更丰富的路径谓词（前缀/通配）与混合谓词的代价规划（§VII）。

我的观察：
1. **端到端收益无法归因到目录语义**。LOCOMO 从 24.20% 到 82.08% 是「OpenViking 整套」的效果——包含 L0/L1/L2 分层上下文、记忆管线、提示词与工具链；论文没有 `OpenViking − TRIEHI`（退回 flat path 过滤）的对照。这张表不能支持「DSQ 提升 agent QA」这一主张，只能支持「这个系统整体更好」。且 judge 是自选模型（doubao-seed-2-0-pro）+ 自家 benchmark 仓库，无方差/显著性。
2. **DSM 是全文最核心的动机，却没有一个数字**。图 9 无表、无 P99、无操作规模分桶；MERGE 最坏 r ≈ 源子树节点数，冲突分布的实测缺失。以「写放大」为主线主张的论文，维护成本应当给表。
3. **TRIEHI 在「解析」这一维度上不是最优**：递归查询 PE-OFFLINE 比它快 14%（WIKI 235 vs 273 µs）、3.6×（ARXIV）。TRIEHI 唯一确定优势是 DSM（无数据）加「拓扑是对象」这一可扩展性论证。论文没有给「给定 MOVE/MERGE 频率下总成本更低」的复合判据，所以「TrieHI 更好」目前是定性结论。
4. **端到端延迟里目录解析不是瓶颈**：µs 级解析对 ms 级 ANN（图 7/8 横轴 71.5–250 ms）。真正的痛点是 PE-ONLINE 的**尾部**（P99.9 = 2.65 s），但正文主要在讲均值；SLO 视角下应把尾部作为主指标。
5. **设计空间被裁窄，且最显然的方案把问题变成一维区间**。递归 scope 是树包含谓词，用先序编号（`tin`/`tout`）即可写成 `tin(p) ≤ tin ≤ tout(p)`；这是 nested set 的老办法，XML 侧 Zhang et al.（SIGMOD 2001, containment query）与 Grust et al.（SIGMOD 2002, staircase join）早已把结构包含归约成区间连接。它比 TrieHI 更省（1 个整数/条 + 1 个整数/节点，而不是每条 × 深度个祖先 ID），解析是一次区间判断，然后问题直接落进**范围过滤 ANN**（iRangeGraph/SeRF/DIGRA 那类），而这条线论文只在 related work 提了一句。等价地，路径前缀范围（`path ∈ [p, p+0xFF]`、ltree/GiST）也是同类方案，同样没测。只在「自己定义的两版展开 vs trie」里比较，等于排除掉了整个维度。
6. **TrieHI 只优化了元数据层，没碰索引层**。论文自己承认 scope 变窄会让 PG 连通性退化、端到端变慢（§V-E），而目录解析只占端到端 0.1–1%（表 IV vs 图 7）。真正能动到主要成本的是让 scope 变成**索引顺序**（按 DFS 序/scope 切分 IVF list、物理分块），论文没有做。
7. **因此 TRIEHI 的净贡献没有被证明为正**：递归解析输给 PE-OFFLINE（235 vs 273 µs；0.12 vs 0.43 µs），存储是三者最大（+5.1%），只在 DSM 上赢——而 DSM 没有任何数字。诚实的结论应是「三方权衡，按 MOVE/MERGE 频率选」，不是「Trie 更优」；DFS 区间标签在只读为主的负载下会同时赢下解析和存储，只在 MOVE 上付 O(子树) 重编号（可用 order-maintenance 标签摊还到 O(1)，代价是标签变长与 payload 写回）。
8. **制品是空壳**（2026-11-19 核查）：`KurtPatrickHere/dir-vector-dataset` 仓库存在但只有一份空 README（contents 仅 `README.md`，14 KB，正文为空）——所谓「释放 WIKI-Dir / ARXIV-Dir」目前不可用；OpenViking 仓库（8929 文件）里搜不到任何 trie/directory 索引实现文件，`docs/en/guides/26-pgvector-directory-filtering.md` 也是空的。→ 表 IV、图 9 当前**不可复现**。
9. **质量曲线重合是构造使然**：三种设计都是精确 scope 解析器，GT 又是「约束内暴力搜索」，所以 nDCG/Recall 只反映 ANN 侧噪声，不构成对设计的比较。真正的比较维度只有解析延迟、DSM、存储。
10. **WIKI-Dir 的外部效度**：把维基分类 DAG 剪成 canonical tree 后，平均深度 11.95，浅层锚点一次展开 23.7 万个子路径（图 10：depth-1 展开 236,903 个子路径，直接子目录仅 83）。真实代码库/企业 wiki 的深度与扇出更均衡，PE-ONLINE 的劣势可能被这个合成结构放大。

## 可复用点

- **不变量 `Inc(v) = Local(v) ∪ ⋃ Inc(child)`**：把「子树聚合」做成节点字段，就让 scope 成为可复用的对象，而不是每次现算的键集合。任何「层级 + 集合」的检索（目录、tag 树、org chart、版本分支）都适用。
- **MOVE 的正确代价分解**：旧独有祖先删 + 新独有祖先加 + 共同祖先不动（`A⁻`/`A⁺`），把这个写成明确的更新协议，可以直接搬到任何「聚合沿祖先链物化」的结构（包括文件系统、权限树）。
- **DSQ/DSM 的原语化**：把「读路径的 scope 解析」和「写路径的拓扑变更」拆成两个形式化算子，是写这类系统论文的干净模板；也方便定义正确性（scope correctness）与四个设计要求（§II-D）。
- **「非递归 = 聚合差集」**：非递归查询不需要额外索引，用 `Inc(p) \ ⋃Inc(children)` 就能得到，代价 O(c)。任何物化聚合的设计都该检查这个恒等式，否则会重复物化一份「直接子项」。
- 尾部视角：PE-ONLINE 的 P99.9 达 2.65 s，而均值 365 ms —— 报平均值会低估展开式设计的实际风险 7×。

## 关联

- 项目：[[vector-index-frontier]]
- 概念：[[directory-scope-filtering]]、[[filtered-vector-search]]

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
