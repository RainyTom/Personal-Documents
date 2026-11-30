---
type: concept
status: solid
created: 2026-11-30
updated: 2026-11-30
aliases: [TencentDB Agent Memory, TencentDB Team Memory, TencentDB Memory Hub]
sources: ["[[margalit-2026-governed-shared-memory]]", "[[wang-2026-directory-aware]]", "[[zhou-2026-fs-memory]]"]
project: vector-index-frontier
tags: [concept, agent-memory, team-memory, filtered-search]
---

# TencentDB Agent Memory：团队级记忆中心如何做检索

TencentDB 把共享建在**资产绑定和身份范围**上，把内容相关性留给检索后端。源码中有按 Agent 分路召回、合并再注入的路径；是否用 ANN 由后端和配置决定。核对版本：[开源仓库提交 `3eb5b04`](https://github.com/TencentCloud/TencentDB-Agent-Memory/tree/3eb5b04fcf6a19d9690467cbce0dbd515b239040)。以下为源码与文档静态核验，未部署或复跑供应商实验。

## Memory Hub 管资产，Proxy 给当前会话装配记忆

| 组件 | 职责 |
| --- | --- |
| MemoryPanel / Memory Hub | 管理 Team、Agent、Task、资产所有者、版本、可见性、ACL、固定绑定。Chat Memory、Skill、LLM-Wiki、CodeGraph 在产品层都是资产，但不共用一个检索算子。 |
| MemoryCore | 保存原始对话及提取的记忆，按检索接口和后端能力走全文、向量或混合召回。 |
| MemoryProxy | 从会话上下文取得身份，以最后一条用户消息为查询，调用记忆服务并把召回结果插入本轮上下文。 |
| MemoryKnowledge | Wiki 与 CodeGraph 通过授权后的工具按需访问。Wiki 有从 BM25 种子沿页面链接做有界 BFS 的实现；这条路径不能用来推断 Chat Memory 或 CodeGraph 的向量索引。 |

出处：[腾讯 Team Memory 发布说明](https://www.tencentcloud.com/dynamic/news-details/101465)、[架构 README](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/README.md#technical-implementation)、[Wiki 图检索](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryKnowledge/src/engines/wiki/graph-search.ts#L2-L15)。四种主要共享可见性见 [[draft-team-memory-dag-search]] §6；资产操作权限、能否绑定、记录召回的隔离谓词是三个不同判定，不能互相替代。

## 向量化的是文本记录，身份和绑定保留为元数据

- **写入。** L0 是原始对话消息，L1 是抽取的原子事实、偏好或约束；公开架构把 L2 场景块和 L3 长期画像用于上下文启动，这里核实的是 L0/L1 搜索路径。客户端 dense 模式把 L1 的 `record.content` 交给 embedding service 再写库；服务支持配置 OpenAI-compatible 模型或本地 EmbeddingGemma。TCVDB dense 模式则给集合配置由 `text` 生成 `vector`，L0 的对应输入是 `message_text`。[L1 写入](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/record/l1-writer.ts#L390-L420) · [Embedding provider](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/embedding.ts#L608-L653) · [TCVDB 表结构](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/tcvdb/memory-store.ts#L393-L451)。
- **在线召回。** L1 有原生词法、原生混合和应用层双路三类调用；双路用同一个查询并行取全文与向量候选，再按 `record_id` 合并，给每个命中的榜单排名加分 $1/(60+r)$，$r$ 从 1 开始。RRF 融合的是名次，未直接比较余弦与 BM25 的分值。`memory_search` 中 `type` / `scene` 在候选召回后再筛。[召回路由与 RRF](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/tools/l1-candidate-recall.ts#L59-L173) · [工具候选截断](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/tools/memory-search.ts#L134-L165)。
- **跨 Agent 是分路召回。** 以 Orion 借入 Atlas 的历史排障经验为例，所查 Proxy 路径分别向当前 Agent 和每个已配置借入 Agent 发带 `teamId/userId/agentId` 的搜索请求；各路候选拼接后，直接按返回 `score` 排序截断，再注入并标识来源。在这段合并代码里没看到跨路重算 RRF 或按稳定记忆对象去重；也没看到沿借入关系递归遍历。[Proxy L1 注入](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryProxy/src/injection/injectors/tdai-l1-recall-injector.ts#L45-L105)。

## 同是 Chat Memory，三种后端走不同索引

| 后端 | 稠密 / 词法与过滤位置 |
| --- | --- |
| SQLite | `sqlite-vec` 的 `vec0` cosine KNN + FTS5；这里没有 HNSW/IVF。L1 dense 先从向量表取有限候选，再用 `rowMatchesIsolation` 检查记录归属。因此即使向量距离搜索是精确的，也不保证取得隔离范围内的精确 top-k。[SQLite DDL](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/sqlite/memory-store.ts#L538-L599) · [dense 候选及过滤](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/sqlite/memory-store.ts#L1333-L1404) · [sqlite-vec 算法说明](https://alexgarcia.xyz/blog/2024/sqlite-vec-stable-release/#only-brute-force-search-for-now)。 |
| 腾讯云 VectorDB（TCVDB） | 此提交的 `embeddingEnabled` 默认关，此时走稀疏 BM25 倒排，`FLAT` 仅是占位。开 dense 后，用服务端文本 embedding、cosine，建集合先尝试 `DISK_FLAT`，识别到不支持该索引的错误才尝试 HNSW。混合请求携带 RRF 和身份标量过滤；这证明条件传入服务端，不能据此确认内部过滤与图访问顺序；[云产品规格](https://cloud.tencent.com.cn/document/product/1709/126862) 还注明 `DISK_FLAT` 暂不与稀疏向量共用，不能从建表代码断定该组合可部署。[配置默认值](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/config.ts#L748-L766) · [创建索引](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/tcvdb/memory-store.ts#L313-L375) · [标量范围](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/tcvdb/memory-store.ts#L189-L200) · [混合请求](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/tcvdb/memory-store.ts#L1047-L1105)。 |
| MongoDB | 此版本是词法路径：L0/L1 的 dense search 返回空；BM25 的身份条件放进 `$search.compound.filter`，随后才 `$limit`。[后端能力](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/mongodb/memory-store.ts#L251-L259) · [L1 查询](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/mongodb/memory-store.ts#L395-L410) · [隔离过滤](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/core/store/mongodb/memory-store.ts#L576-L605)。 |

## 论文能支撑哪些论点

截至 2026-11-30，用 `paper-search search 'TencentDB Agent Memory' -n 3 -s openalex,crossref,arxiv` 及公开网页交叉查询，未找到直接介绍该开源系统且报告多 Agent 团队检索实验的论文。[Memory Tax](https://arxiv.org/html/2610.34073v1#S3) 引用项目仓库，但表 1 没有把 TencentDB 列进主实验；它适合支撑“拿直接历史 RAG 作消融基线”的评测设计。

| 论文 | 能支撑的论点与边界 |
| --- | --- |
| Cormack、Clarke、Buettcher，[RRF，SIGIR 2009](https://doi.org/10.1145/1571941.1572114)；Bruch 等，[Hybrid Retrieval Fusion](https://arxiv.org/abs/2210.11934) | 原始工作给出按名次融合的算法；后者（仅看摘要）把 RRF 与稠密/词法分值融合对照，支持做融合规则消融，不支撑 RRF 在 TencentDB 上必优。 |
| Sarthi 等，[RAPTOR](https://arxiv.org/abs/2401.18059) | 摘要给出跨抽象层检索的研究先例：对 chunks 递归聚类和总结。它不是 TencentDB L0–L3 的实现或团队共享证据。 |
| Jiang 等，[PersonaMem §2、§4.4](https://arxiv.org/html/2504.14225v2#S4.SS4) | 动态用户偏好下的个性化回答选择；论文的外部记忆实验比较 RAG、Mem0 和 vanilla 模型。腾讯另在[产品文档](https://cloud.tencent.com/document/product/1813/132100)报告准确率 48% → 76%，按供应商自报记录；该数字不衡量多 Agent 权限、目录 scope、ANN recall 或后端延迟。 |
| [[margalit-2026-governed-shared-memory]]；[[wang-2026-directory-aware]] | 前者给出团队共享的作用域、更新替代和溯源语义；后者给出目录作用域下的递归 / 非递归向量查询。两者是研究对照，非腾讯产品实现。 |

**我的判断：** [[directory-scope-filtering]] 可以借 TencentDB 的多 scope 扇出作**启发式基线**：将目录展开或遍历得到的范围分别检索，再合并；另设基线先计算“路径可达 ∩ 当前主体允许 ∩ 快照有效”的唯一记忆集合，再对同一集合做精确向量 top-k。固定 embedding、查询和 $k$ 后比较检索 recall、结果不足、重复及延迟，才能分清候选截断和图范围计算的影响。[推断] 在两阶段 RRF 里，各 scope 的局部名次不等于统一候选集上的全局名次；因此不能把 Proxy 分数归并直接当作 DAG 检索的精确参照。适合作为反例的是 [[filesystem-agent-memory]] 中仅修改 `B → C` 生效时间的回查任务，再叠加一次撤销权限，检查两种过滤是否独立生效。

关联：[[vector-index-frontier]]。
