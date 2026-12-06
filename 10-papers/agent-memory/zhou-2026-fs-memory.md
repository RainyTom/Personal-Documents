---
type: paper
status: read
created: 2026-11-20
updated: 2026-12-05
title: "Filesystem-Based Memory for LLM Agents: Organization, Evolution, and Sustainability ｜ 基于文件系统的LLM代理内存：组织、演变与可持续性"
authors: [Zhou, Yu, Wei, Wu, Ouyang, Jiao, Pan, McAuley, Zhang, Yu, Han]
year: 2026
venue: arXiv preprint (cs.CL)
arxiv: "2607.26637"
doi: ""
url: https://arxiv.org/abs/2607.26637
pdf: 11-papers-pdf/agent-memory/zhou-2026-fs-memory.pdf
code: ""
rating: 4
key_claim: "在所测 agent 中，组织化文件系统记忆只买到检索经济性（大材料下相对 verbatim dump 约 2.4×，PersonaMem 128k 3.9¢→1.6¢/query），没有一个 agent 把组织本身转化为更高的答案正确率；且更便宜的基线是 chunk RAG（1.1–1.4¢/query）"
project: vector-index-frontier
tags: [paper, use/agent-memory, ann/eval, venue/arxiv]
---

# Filesystem-Based Memory for LLM Agents: Organization, Evolution, and Sustainability

**发表：** arXiv preprint（cs.CL），v1 2026-07-29；未正式发表 ｜ **arXiv：** 2607.26637 ｜ **代码：** 无（附录 A 逐字给出全部 prompt）

UIUC/UCSD/UCMerced/Adobe/TAMU 的系统性测量论文：把「agent 自己读写一棵 markdown 目录树」这个工业默认，第一次当成研究对象拆开量。59 页，含完整 prompt 附录。

## 论文定位

- **一句话：** 分别测量谁负责组织、组织时保留什么，以及搜索者是否从目录结构获益。
- **学术价值：** 将记忆构建、在线查询和答题质量纳入同一实验矩阵。
- **工业价值：** 为 Markdown 记忆库提供成本拆账方式；是否继续整理，应看查询量及证据是否容易在整理中丢失。
- **直觉类比：** 图书馆的目录可能让找书更便宜，但把原文改写成摘要也可能删掉解题线索。

## 一句话结论（我的判断）

**这是评估论文，不是系统论文**——贡献在于把默认方案拆成四个可控轴并给出条件化结论，而不是提出更强的方法。最硬的一条结论被摘要写软了：PersonaMem 32k 上 agent 自建 store 只有 **37.5%**（chunk RAG 71.9%、闭卷 34.4%），即「组织」可以比**不记忆**只高 3 个点。最容易被误读的一条是「组织把检索成本减半」——那只对 verbatim dump 成立，对 chunk RAG 不成立（后者更便宜）。

## claim（作者主张）

> The study turns the filesystem default from an assumption into a design space for agent memory. (Abstract)

两条被检验的默认假设：① agent 能让不断增长的 store 保持有序；② 这种有序值得付钱。形式化（§2）：一个 store `M = {(p_f, d_f, c_f)}`（路径 + 一行描述 + 正文），**taxonomy = 目录名 + 文件名 + 文件内 markdown 标题**构成一棵连续的标签树；三个角色围绕它：**management agent**（整合/组织入流 chunk）、**search agent**（带引用作答）、**execution agent**（产生轨迹，被蒸馏成 skill）。declarative memory 与 skill 共用同一个 store。

五条 RQ（§1）→ 结论（§5）：
- **RQ1 组织**：management agent 长的是「按主题的树」，形状主要是**模型签名**而非对规模的响应；规模变大时它**合并而非分裂**（层级从目录搬进文件内标题）；唯一明确的退化行为是 reorganize pass 会静默压缩内容，除非加一条 preservation 规则。
- **RQ2 shape 的价值**：没有一种 shape 全面赢正确率；**组织唯一的无争议收益是检索成本**，且随材料变大而变大。skill 场景赢家随 execution agent 翻转（强 agent 要 verbatim episode log，弱 agent 要蒸馏后的 guidance）。
- **RQ3 backbone 能力**：对话场景 management agent 的强弱只买「组织风格」不买答案质量，**search agent 的强弱直接买分**；skill 场景能力是**阈值**——过了阈值，store 里装什么比谁执行更重要。
- **RQ4 可持续**：在所测 horizon 内 store 越用越有用；早期记忆存活（删除/重写是薄薄一片）；成本随规模涨的是**努力与体积**，curation 从不因规模变便宜；唯一随 store 增长的负债是 verbatim episode log 的「什么都端上来」式检索。
- **RQ5 harness**：加一个工具改变行为不改结果；**换整套工具会重塑 store 本身**（长对话上分片，skill 上合并），方向和收益由场景决定。

## method

- 数据集：**LoCoMo**（长对话用户记忆 QA，带 source attribution）、**PersonaMem 32k / 128k**（偏好/人格记忆，多选题精确匹配）、**REALTALK**（长对话）、**ALFWorld**（具身任务，140 task，skill 场景）。
- 四个轴：memory shape（agent-curated 层级 / verbatim dump / chunk retrieval 三条基线）、stream scale、harness（Center 默认工具 / Center+BM25 / Shell）、management 与 search 的模型强弱（gpt-5.4-nano / mini / gpt-5.4）。
- 观测三类：答案质量（ correctness + attribution）、成本（按 token 类别拆：uncached/cached/output、工具轮次与调用数、按三种费率算钱）、**store 健康**（逐 chunk 快照、逐 task 快照：早期文件存活率、更新是否落地、taxonomy 遵循度）。
- 评价口径：persona 用 exact match（无 judge）；LoCoMo 五次重复 judge 的噪声底 ≈ **±1.3 分**（约两个问题），作者明确要求把单问题级差距读作噪声。
- 可复现性资产：附录 A 逐字给出全部 prompt；表 11 给出解析后的完整配置；表 12 给出每个 cell 用的工具与参数。**没有代码/数据仓库链接**。

## evidence（表/图/数字 + 出处）

**答案质量（%，correctness；表 I，p.·）**

| Memory | LoCoMo | PM 32k | PM 128k | REALTALK |
|---|---|---|---|---|
| Closed-book（无记忆） | 18.4 | 34.4 | 47.6 | 10.6 |
| Chunk retrieval（RAG 基线） | 81.6 | **71.9** | 66.7 | 71.8 |
| Verbatim dump | 84.2 | 78.1 | 69.0 | 77.6 |
| Foldered sessions | **86.1** | 62.5 | **76.2** | **77.6** |
| Reorg（preserve） | 82.9 | 56.2 | 59.5 | 77.6 |
| Reorg（condense） | 79.1 | 68.8 | 54.8 | **41.2** |
| Agent-curated store | **86.1** | **37.5** | 66.7 | 75.3 |

**检索成本（¢/query，表 II）**

| Memory | LoCoMo | PM32k | PM128k | REALTALK |
|---|---|---|---|---|
| Chunk retrieval | 1.4 | 1.1 | 1.3 | 1.3 |
| Verbatim dump | 2.4 | 4.0 | 3.9 | 3.2 |
| Foldered sessions | 2.4 | 2.9 | 3.5 | 3.6 |
| Reorg（preserve） | 2.5 | 1.4 | 1.6 | 3.4 |
| Agent-curated | 2.4 | 2.5 | 2.6 | 3.1 |

→ 「组织减半」只在 **verbatim → 组织化** 这一对比上成立且只在大材料（PM128k 3.9→1.6，2.4×）；**chunk RAG 在所有数据集上都比任何文件系统 store 便宜**。

**构造成本（表 III，LoCoMo）**：verbatim $0 / 0 tool calls / 30 文件；foldered $0.33 / 49 calls；reorg-preserve $3.61 / 341；reorg-condense $4.60 / 239；**agent-curated $12.93 / 1,660 calls**，产出 1 个目录、3 个文件、116 个 section、136 KB。组织不是免费的：agent 自建 store 的构造费是 foldered 的 39 倍。

**builder ladder（表 VI，同一条 PM128k 对话、固定 search agent）**

| Management | Corr | ¢/query | 构造 tool calls | 目录/文件/section/KB |
|---|---|---|---|---|
| gpt-5.4-nano | 73.8 | 3.2 | 2,720 | 12 / 122 / 413 / 286 |
| gpt-5.4-mini | 66.7 | 2.6 | 1,986 | 1 / 2 / 210 / 151 |
| gpt-5.4 | 71.4 | 3.8 | 3,921 | 4 / 105 / 561 / 340 |

→ 同一能力档内，形状差异巨大（2 文件 vs 122 文件），正确率无单调趋势。§4.3 更直接：nano 老老实实归档了 12 条 heating 相关条目，heat 类只对 6%；gpt-5.4 只有 2 条 dense 条目却到 75%。

**search agent grid（表 VII，固定三个 store）**：同一 nano store 上 nano 搜索 64.3 / mini 73.8 / gpt-5.4 83.3（18.5¢）→ search 能力强弱**单调买分**，management 强弱不买。

**skill 场景（表 V，140 task，三链）**

| Memory | exec gpt-4.1 | exec gpt-4.1-mini |
|---|---|---|
| No store | 73.6 | 52.9 |
| Episode log | **87.1** | 66.4 |
| Curated skills | 80.7 | 65.7 |
| Curated skills+mem | 75.7 | 55.0 |
| Curated skills+mem (GS) | 82.1 | **76.4** |

→ 赢家翻转：强 exec 下 episode log 领先（+7/140，p≈0.23，不显著）；弱 exec 下 GS 领先（+14，p≈0.02）。机制：invalid-action rate，episode log 19%→36%，GS 12%→22%。记忆对弱 agent 更值钱（+23.5 vs +13.5 点）。

**成长（§4.4，图 5/7/8）**：gpt-5.4 的 store 在链条 1/4 处停止增长（最终 16 个文件里 14 个在 task 35 前就存在），之后只编辑合并；episode log 无界增长到 140 文件 / 270 KB，per-task 检索价随之涨，140-task 总价 **$7.88 vs GS $2.97**。早期文件存活率高（删除/重写是薄片），强 curation 表现为「就地编辑更多」而非替换；curation 成本恒定 6–12 轮/episode，无规模经济；**taxonomy 遵循度随 store 变大而侵蚀，只有最强 management agent 维持**。

**harness（表 IX/X）**：正确率几乎不动（LoCoMo 86.1/86.7/86.1；PM128k 66.7/64.3/61.9），但 store 形状被工具集重塑：PM128k 从 Center 的 **2 文件/151 KB** → BM25 1 文件/177 KB → **Shell 147 文件/275 KB**；LoCoMo Shell 39 文件/150 KB。这个跨度与换模型造成的跨度同量级（表 VI：122 vs 2 vs 105 文件）。

## limits（作者自述 + 我看到的失败模式）

作者自述：
- 「质量 benchmark 基本对 shape 无感」是明确写出的开放问题：horizon 只有一条对话 / 140 task，"nothing here measures months-long accumulation"（§4.4）。
- PersonaMem 32k 的 cell 是**三条对话的均值**；LoCoMo judge 噪声 ±1.3 分；REALTALK 未做重复 judge。
- Center+BM25 / Shell 是发现两处 prompt 措辞缺陷后的 clean re-run，原文数据被替换并说明（§D.3）。

我的观察：
1. **摘要的「减半」是相对于最弱的基线**。相对 verbatim dump 成立（PM128k 3.9→1.6¢），相对 **chunk RAG 完全不成立**（1.1–1.3¢，且 PM32k 上还更准）。论文正文没有隐瞒这一点（表 II 摆在那里），但摘要与标题的措辞会让读者以为「组织 = 更省钱」。
2. **最该被引用的数字在表里而不在摘要里**：PersonaMem 32k 上 agent-curated 37.5%，只比闭卷 34.4% 高 3 个点、比 chunk RAG 低 34 个点。这是「工业默认方案在标准 benchmark 上可能接近无用」的直接证据，也是全文最强的动机，但摘要只说 "organization erodes"。
3. **n=3 的 cell 承担了最大结论**。PersonaMem 32k 三个对话取均值，而 agent-curated 与 foldered 差 25 个点（37.5 vs 62.5）——在 n=3 上这种量级的差距需要看每对话分布，论文未给。
4. **「组织不买答案」可能部分是 benchmark 不敏感的产物**。作者自己把这一点列为开放问题；但结论段仍然写成 "no agent converts organization itself into better answers"，语气强于证据。正确的表述应是「在所测 4 个 benchmark 的判分口径下观测不到」。
5. **taxonomy 契约是作者自定义的**（5 条原则，写进 management prompt），所以「taxonomy adherence 侵蚀」度量的是「对这份 prompt 的服从度」，不是「对检索有用性」。这一点影响 RQ1/RQ4 的解释力。
6. **成本强依赖价目表**（gpt-5.4-nano/mini/5.4 三档）。好的一面：按 uncached/cached/output 三类 token 拆开报，可换价重算；坏的一面：$ 结论随价格与推理份额（output 中 reasoning 占 62–99%）漂移。
7. **无代码/数据发布**；但逐字 prompt 附录 + 完整配置表 + 工具参数表，实际可复现性高于同类测量论文。这是权衡得当的取舍。
8. **skill 结论只在 ALFWorld、140 task、两档 exec agent 上**；「能力阈值」与「蒸馏质量而非结构」的判断都建立在这一个环境。
9. **机制层没有新东西：整篇的被测对象就是 prompt + 工具接口 + 文件 schema**（§2.2：shell / Anthropic memory tool 的 6 个操作 / +regex grep / +BM25），没有新索引、新表征、新算法。作者自己撞到两处 prompt 措辞缺陷并做了 clean re-run（§D.3），恰好说明结论是 prompt-sensitive 的：「没有任何 agent 把组织转化为更好的答案」应读作「在我们试过的这些 prompt 下」。这使得它的定位必须是评估/基线论文，而不是方法论文。

## 可复用点

- **三角色 + 四个轴的实验骨架**：management / search / execution 与 shape / scale / harness / model-strength 是可直接复用的对照表；任何「记忆表示」研究都该同时报 quality、cost（按 token 类别拆）、store health 三类量。见 [[filesystem-agent-memory]]。
- **store health 的可操作定义**：逐 chunk / 逐 task 快照 → 早期文件存活率、更新是否落地（dated update vs stale live trait）、taxonomy 遵循度。这三条比「最终答案分」更能暴露长期退化。
- **「形状是模型签名」这个诊断**：用「目录数 / 文件数 / 文件内 section 数 / KB」四元组刻画 store，就能看出换模型换工具时形状漂移而质量不动——一个便宜的健康度监控指标。
- **preservation 规则**：reorganize pass 必须显式禁止压缩内容（REALTALK 上 condense 版把 77.6 打到 41.2，直接腰斩）。任何「让 agent 整理记忆」的 prompt 都该默认带上这条。
- **serving 形态比组织更重要**：episode log vs 蒸馏 guidance 的翻转说明，决定收益的是「给谁看」（消费者能力），不是「整理得多好」。

## 关联

- 项目：[[vector-index-frontier]]
- 概念：[[filesystem-agent-memory]]、[[directory-scope-filtering]]
- 外部解读：tonybai 的《AI智能体的记忆……五个反直觉答案》（2026-08-05）即本文的中文导读，其「五个反直觉答案」对应本文 RQ1–RQ5；该页在本机网络下超时，未取到原文，仅据标题与检索片段记录。

## 术语词典

- **Verbatim dump：** 原样存放源会话文件。
- **Reorg. (preserve)：** 移动和重组，不将原内容改写成摘要。
- **Attribution support：** 对答案引用证据支持程度的评价，与答案正确性不同。

## 批判性评估

**我的判断：**

- **假设：** [推断] 只在读者能从布局利用有效提示、且材料没有被误删时，整理可能换来质量收益。
- **实验：** PersonaMem 按选项精确匹配，LoCoMo 的评审复测显示小差距有评审波动（Table 1 注）。
- **边界：** 查询成本依赖模型、缓存价格、文件工具和任务，不可直接移作生产报价。
- **后续工作：** [推断] 用相同答案目标比较分层检索与纯向量检索，并单独追踪因策展被遗漏的证据。

## 参考资料

- [论文页面](https://arxiv.org/abs/2607.26637) · [原文 PDF](../../11-papers-pdf/agent-memory/zhou-2026-fs-memory.pdf)
- §§3–4；Tables 1–3（正确性、在线搜索与建库）；Table 5（技能场景）。
