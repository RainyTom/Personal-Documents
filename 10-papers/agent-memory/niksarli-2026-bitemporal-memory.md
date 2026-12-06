---
type: paper
status: inbox
created: 2026-11-30
updated: 2026-12-05
title: A Graph-Native Bitemporal Memory Store for Conversational AI Agents ｜ 用于对话式AI代理的图原生双时间记忆存储
authors:
  - Alp Niksarli
  - Gopesh Baheti
year: 2026
venue: arXiv preprint (cs.DB)
arxiv: "2607.26520"
doi: ""
url: https://arxiv.org/abs/2607.26520v1
pdf: 11-papers-pdf/agent-memory/niksarli-2026-bitemporal-memory.pdf
code: https://github.com/alpnix/Mem0-Diligence/tree/c33c5659b782a1488534852120f99195d1dfd522/from_scratch
rating: 4
key_claim: 同一身份的内容版本可按事实时间与记录时间检索；当前版本有专用向量索引，历史检索则从全历史 ANN 取 10k 个候选再过滤，不重建历史目录或关系图。
project: vector-index-frontier
tags:
  - paper
  - use/agent-memory
  - ann/filtered
  - venue/arxiv
---

# A Graph-Native Bitemporal Memory Store for Conversational AI Agents

## 论文定位

- **一句话：** 稳定的记忆身份连接多个双时态内容版本，当前与历史检索走不同 HNSW 索引。
- **学术价值：** 把历史语义的正确性和有限候选的完整性分开验证。
- **工业价值：** 适合讨论可纠正、可核对的对话记忆，历史范围越稀疏越需要检索诊断。
- **直觉类比：** 账本同时写“这事何时成立”和“我们何时得知”，但目录抽样仍可能漏掉那一页。

## claim｜这篇论文的「回到过去」查什么？

同一条记忆可以更正而不抹掉旧内容。**事实时间**回答「那时什么为真」，**事务时间**回答「截至那时，系统记录了什么」。例如，更正今天才写入，但可对上周生效：查询上周的事实时，必须说明是按当时所知还是按今天所知。作者以一套 Neo4j 内容记录、两套 HNSW 索引分别服务当前与历史语义查询（本地 PDF 第 1–3 页，§I、§III-A–C）。

## method｜数据怎样写，候选从哪里来

以下行号均指下方 ZIP 中的 `from_scratch/agent.py`，与[固定提交源码](https://github.com/alpnix/Mem0-Diligence/blob/c33c5659b782a1488534852120f99195d1dfd522/from_scratch/agent.py)一致。

| 操作 | 实际路径 | 证据 |
|---|---|---|
| 新建、更正、删除 | `Memory` 是稳定身份；内容、向量和两组半开区间放在 `MemoryVersion` 上。更正关闭旧 `tx_to`、移除旧 `CurrentVersion` 标签并创建新版本；删除关闭当前版本的 `tx_to` 与 `valid_to`，不物理删除版本。 | PDF §III-A/B、图 1；代码 L230–269、L273–340、L349–363 |
| 当前语义检索 | 在仅含 `:CurrentVersion` 的 cosine 索引中先取 `k`；只保留两个结束时间为空的版本。它查「当前记录」，没有输入 `valid_at`，也不比较 `valid_from` 与今天。 | PDF §III-C；代码 L125–142、L402–419 |
| 指定时间的语义检索 | 在全体 `:MemoryVersion` 的向量索引上取 `10 × k`，再测试 `valid_from ≤ valid_at < valid_to` 与 `tx_from ≤ tx_at < tx_to`（空上界为开放；未给的轴不筛），最后按向量分数取 `k`。虽另建两组时间属性索引，未见时间条件传入 HNSW 遍历；未核验实际 Cypher 执行计划。 | PDF §III-B/C；代码 L118–142、L421–456、L559–574、L652–659 |
| 历史列表与图邻居 | 历史列表按给定 `memory_id` 找版本、按 `tx_from` 排序。写入后在当前索引中找相似项（阈值 0.75、排除自身、最多 5 项），用身份间的 `RELATED_TO` 连边；更新时删掉该身份的旧关联再重建。邻居读取只返回对端的当前版本，不接受历史时间。 | PDF §IV-D；代码 L16–20、L194–228、L339–340、L458–489 |

一个容易踩到的边界：更新**不关闭旧版本的 `valid_to`**，且未指定新 `valid_from` 时沿用旧值。只传 `valid_at` 会跳过事务时间约束，查询也未按身份去重。**我的判断：** [推断] 对追溯更正，两个内容版本的事实区间可能重叠；如果问题问的是「当时系统认为哪个版本正确」，不能只传 `valid_at`（L298–327、L434–448）。论文 §IV-B 主要举 `valid_at` 的例子；公开工具接口实际上同时接受两轴。

## evidence｜论文的分母，以及本地能核验的内容

作者从 LongMemEval 六类各抽 10 题（共 60 题，seed 42）；每题重建库，只写长度至少 20 个字符的用户发言，以会话日期作 `valid_from`。所谓 R@k 是前 k 条检索结果是否命中参考答案（≥50% token overlap），不是最后生成答案的正确率，也不是相对精确向量近邻的 ANN recall。只对 knowledge-update 和 temporal-reasoning 两类另测历史路径，按 `valid_at` 筛，不是对两轴全组合的评测（PDF §V-A、表 I）。

| 比较口径 | 作者报告 | 可用来说明什么 |
|---|---|---|
| 当前路径，全部 60 题 | R@10 46.7%；单会话用户陈述 90%，助手陈述 20% | 语料只含用户发言，助手类低分不是 HNSW 召回率（表 I、§IV-C、§V-C/D）。 |
| knowledge-update，同 10 题 | 两条路径 R@10 均为 80% | §V-F 说查询时刻的事实仍是最新值；不能据此推论历史索引优于当前索引。 |
| temporal-reasoning，只比同题 | 对两条路径均有可比较返回的 8 题，当前 5/8，历史 3/8；另有 2 题历史路径按时间正确返回空，被作者排除 | 表 I 当前全 10 题是 50%，历史 37.5% 的分母是 8；不可直接作同分母差值。作者将失败归因为有限候选经时间过滤后的稀释；没有逐候选执行轨迹或更换 over-fetch 倍数的消融（§V-E）。 |

## limits｜与目录作用域检索的边界

| 本项目关心的问题 | 这份实现能作什么证据 |
|---|---|
| 同一快照中，记忆能否同时属于多个目录？ | 未见目录节点、路径、目录成员边或子树查询。一个身份有多个 `RELATED_TO` 语义邻居不等于多父目录；`category`、`tags` 是版本属性，不是父目录（图 1；代码 L194–228、L243–259、L365–399）。 |
| 能否处理分叉/合并的版本 DAG？ | `HAS_VERSION` 从同一身份分别指向它的版本；按时间得到列表，没有版本到父版本的边、分支名或 merge 操作。它不是目录 DAG，也不是分支版本控制（图 1；L298–327、L458–472）。 |
| 能否恢复过去某目录下有哪些对象？ | 能筛的是**内容版本**的两个区间。关系本身未以双时间区间保留，且更正时重建 `RELATED_TO`。没有历史目录成员集合或历史邻居快照的查询（L215–221、L339–340、L421–489）。 |
| 是否提供 scoped ANN？ | 对固定的「当前版本」集合有专用 ANN；对任意历史时间是**全历史 ANN → 后过滤**。没有以目录或可达子图为输入的 ANN，没有目录内精确 top-k、路径变更代价、按作用域选择率测得的 recall/latency 曲线（PDF §III-C、§V；L402–456）。 |

**我的判断：** 对 [[vector-index-frontier]]，这是一条有实际代码的**历史版本后过滤基线**。对 [[filesystem-agent-memory]]，它贡献的是一个必须分开的语义：按时间挑出若干有效版本，并不等于按同一时刻的目录拓扑挑出可见对象。若要检验后者，应让文件内容不变、只改目录成员关系；这篇论文没有做这个实验。另外，「本地」指可自管存储，不等于端到端离线：论文测试用 Aura、embedding 用 Bedrock；此提交的 embedding 后端为 Bedrock 或 Voyage（PDF §I、§IV-A；代码 L54–109）。

### 来源与静态阅读边界

- **论文**：[[niksarli-2026-bitemporal-memory.pdf|本地 PDF]]；[arXiv v1](https://arxiv.org/abs/2607.26520v1) / [固定 PDF](https://arxiv.org/pdf/2607.26520v1)，2026-07-29。已读 PDF 全 5 页（§I–VI、图 1、表 I），SHA-256 `71621f7af12364385c83708fdf710897fbe535d98f2dcc0ec6d2858f335fb8a3`。归档目录 `attachments/agent-memory-sources/bitemporal-memory/` 下 `paper-v1.txt` 是从该 PDF 导出的可搜索文字；按页分隔，表格与双栏以 PDF 为准。
- [中文机器译本 PDF](../../11-papers-pdf/agent-memory/niksarli-2026-bitemporal-memory-cn.pdf)。
- **作者源码**：[一作作品页](https://alpniksarli.com/) 可核对 `alpnix` 账号；[仓库固定目录](https://github.com/alpnix/Mem0-Diligence/tree/c33c5659b782a1488534852120f99195d1dfd522/from_scratch) 的数据模型、两索引名、迁移函数、时间检索名、`10 × k` 及建边参数与论文 §§III–IV 对应。固定提交 `c33c5659b782a1488534852120f99195d1dfd522`（2026-05-15）早于预印本。可确认是作者公开的对应实现；论文没有给出实验所用 commit，**[未验证] 表 I 是否由此提交产生**。仓库根目录的 `benchmark.py` 与 `results/` 属于另一项 Mem0 组合推理评测，不冒充论文评测脚本（归档内根 README L5–10、L24–31、L64–66）。
- **源码包**：[本地源码 ZIP](../../attachments/agent-memory-sources/bitemporal-memory/mem0-diligence-c33c5659b782-source.zip)。为避免拉取仓库附带的数据集，按固定 Git tree 单独下载 6 个原始 blob、按各自 Git blob SHA-1 核对后组包，不是 GitHub 全仓 ZIP。收录根 `README.md`、`bedrock_llm.py` 及 `from_scratch/{README.md,agent.py,requirements.txt,.env.example}`；ZIP SHA-256 `0ff4fe8206384ee6359671394c454116ca523eed813877ccc8af690c0715e65f`。已静态核读核心 `from_scratch/agent.py` 的 schema、迁移、CRUD、查询和工具参数，如上所引；未逐行审计聊天循环与外围文件。
- **作者文档**：同目录 `from-scratch-readme.txt` 是[固定提交的原 README](https://github.com/alpnix/Mem0-Diligence/blob/c33c5659b782a1488534852120f99195d1dfd522/from_scratch/README.md) 原字节快照，SHA-256 `c1186d1cb7284d0efa82ead219fb14408e3694e53a7c88f8911a4b43932bfbea`；L7–35 解释版本，L39–56 解释检索路径。未下载数据集、未安装依赖、未启动服务、未运行源码或生成向量；所有指标均来自论文。

## 术语词典

- **Valid time：** 事实在外部世界成立的时间。
- **Transaction time：** 系统在某时段将该版本视为已记录事实。
- **Post-filter dilution：** 不合时态的版本占据有限候选位，压缩合规材料的召回空间。

## 批判性评估

**我的判断：**

- **假设：** [推断] 版本时间的质量取决于上下游能否区分事件发生与获知事件。
- **实验：** 抽样与答案词重叠判定适合作诊断，不足以支持对端到端任务的外推。
- **边界：** 历史检索不等于按历史重建目录拓扑或关系视图；本评测主要摄入用户发言。
- **后续工作：** [推断] 在跨度、更新频度及选择性正交变化的工作负载上，与精确范围过滤做同口径比较。

## 参考资料

- [论文页面](https://arxiv.org/abs/2607.26520v1) · [原文 PDF](../../11-papers-pdf/agent-memory/niksarli-2026-bitemporal-memory.pdf)
- 双时间版本与检索策略小节；LongMemEval 实验、Table I 及时间推理误差分析。
