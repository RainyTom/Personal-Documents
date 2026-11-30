---
type: concept
status: solid
created: 2026-11-30
updated: 2026-11-30
aliases: [Memory Engine, Memory Engine temporal paths]
sources: ["https://docs.memory.build/concepts/", "https://github.com/timescale/memory-engine/tree/030965d77acfa4b288e7829a18fcf4b2cbc96e42"]
project: vector-index-frontier
tags: [concept, agent-memory, filesystem, vector-search]
---

# Memory Engine：当前路径检索与历史路径审计

Memory Engine 能在**当前可读子树**内按语义检索，也能查某条记忆**曾在哪条路径上被修改**。两者是不同查询：前者查带 embedding 的当前记录；后者查事件当时保存的路径与内容，不做向量排名。不能把二者合称为“回到某时刻，在当时的子树中做 ANN”。

## 路径、身份与版本

- 每个空间的当前 `memory` 行有一个稳定 UUID、一个 `tree ltree`，可选名称与 `temporal tstzrange`。改名或移动不改变身份；`tree/name` 是可变地址。普通前缀匹配节点及后代；`lquery` 可限定层数，`ltxtquery` 可按标签组合。因此它像 [[filesystem-agent-memory]] 的目录接口，但底层是数据库行，不是磁盘上的文件。见 `concepts.html` 的 **Tree Paths / Addressing & Conflicts / Meta vs. tree** 和 `incremental/001_memory.sql:4–14`。
- **单快照目录不是多父 DAG。** 同一当前行只有一个 `tree`；多值元数据可以分类，`$prev/$next/$thread` 可以串联其他记忆，但都不是该行同时隶属多个目录的父边（`concepts.html`，**Reserved thread-link keys / Meta vs. tree**）。
- **有版本，不等于有版本 DAG。** `memory_event` 按修改记录 `memory_id`、操作、时间、整条状态及版本号和哈希；`operation_id` 将同批操作分组，不是父版本 ID。`revert` 把旧状态作为一个新版本写回，不分叉、不重写旧记录。已读表和接口未见分支、合并或多父版本边。见 `incremental/007_memory_version.sql:2–24`、`incremental/008_memory_event.sql:4–30`、`revert.txt` 开头及 **Parameters**。

## 三种“时间查询”不能互换

| 问题 | 接口真正读取的对象 |
|---|---|
| 当前 `/a` 里哪些记忆的有效区间包含日期 T？ | `search(tree, temporal.contains)` 对当前行的 `tree` 与 `temporal` 求交。点用闭区间，时段按左闭右开约定；还支持 `before/after/overlaps/within`，多个条件取交。见 `incremental/001_memory.sql:33–47`、`idempotent/002_search.sql:212–265`。 |
| 时间窗内 `/a` 下发生了哪些修改？ | `history(tree, since, until)` 读取事件自身的树，检查调用方对该路径的读权限，以 `since ≤ at < until` 限定事件。移动前后权限不同，看到的历史也可能不完整；窗口内一直未改的记忆不会仅因存在而出现。见 `history.txt` 开头、`idempotent/004_memory_event.sql:143–156`。 |
| T 时刻的完整 `/a` 子树中，哪些旧内容与查询最相近？ | 上述两者均不直接回答。事件是行级状态而非整树快照，事件表没有 embedding；当前搜索不读取历史事件。已读接口未见 `asOf + subtree + vector top-k`。[未验证] 其他部署是否另有历史向量服务。 |

例：一条记忆由 `/a` 移至 `/b` 后，即便其 `temporal` 仍覆盖昨天，今天在 `/a` 上执行 `search(temporal.contains=昨天)` 也不会把它移回。查它的历史 UUID 可以看到有权读取且仍保留的旧事件，但查事件不等于恢复昨天整个 `/a`。保留期也有部署差别：`incremental/008_memory_event.sql:32–60` 仅在安装 TimescaleDB 时配置 30 天策略，普通表路径跳过该配置。

## 子树限定的 ANN 到哪一层

当前行表分别建 `tree` GiST、`temporal` GiST、`meta` GIN、内容 BM25 和 `embedding halfvec_cosine_ops` HNSW，不是每个目录各有一个 HNSW（`incremental/001_memory.sql:16–31`）。语义分支设置 `hnsw.iterative_scan = strict_order`，按余弦距离排序；树、时间与可读路径进入同一 SQL 并限制返回数。混合检索把相同过滤条件传给全文与向量两支，各取有界候选，再按加权 RRF 融合（`idempotent/002_search.sql:96–122,166–265,281–310,387–457`）。因此可作为 [[vector-index-frontier]] 中“**当前范围约束下的检索接口 + 可采用迭代 HNSW 的实现**”实例，不宜当成子树专属索引、精确子树 top-k 或历史 ANN 的证据。没有运行 EXPLAIN、查询或 benchmark；实际物理计划、召回和延迟均未验证。

## 本地来源与阅读范围

[本地材料目录](../attachments/agent-memory-sources/memory-engine/)；下列 SQL 路径均相对于源码包内的 `packages/database/space/migrate/`。固定源码为[官方仓库该提交](https://github.com/timescale/memory-engine/tree/030965d77acfa4b288e7829a18fcf4b2cbc96e42)，并非仅有客户端：`packages/database/space/migrate/` 提供上述服务端 SQL，而官网 TypeScript client 文档描述向 `/api/v1/memory/rpc` 发请求的 SDK。身份链：[官网 SDK](https://docs.memory.build/typescript-client/) → [`@memory.build/client@0.9.4` 发布元数据](https://registry.npmjs.org/@memory.build%2fclient/0.9.4) → `repository` 指向 `timescale/memory-engine`。包版本只用于核对归属，不表示在线服务部署该提交。

| 本地文件 | 官方出处 / 静态阅读范围 | SHA-256 |
|---|---|---|
| [源码 ZIP](../attachments/agent-memory-sources/memory-engine/memory-engine-030965d77acfa4b288e7829a18fcf4b2cbc96e42.zip) | [提交归档](https://codeload.github.com/timescale/memory-engine/zip/030965d77acfa4b288e7829a18fcf4b2cbc96e42)；定点阅读上述建表、检索、审计与恢复 SQL，非全仓审计 | `56bda5f2b65cf13e00af646a213c277bedfa8d24dd3daddbca67db0381d1d511` |
| [concepts.html](../attachments/agent-memory-sources/memory-engine/concepts.html) | [Core Concepts](https://docs.memory.build/concepts/)：身份、目录、元数据、时间、搜索 | `2b3be3bdd714f95d0d84b5cc13f8fe3b58ea7a653c68be24ddf09fcb3639c491` |
| [search.html](../attachments/agent-memory-sources/memory-engine/search.html) | [MCP Search](https://docs.memory.build/mcp/me_memory_search/)：模式、过滤和分数 | `d177d9b2a60895a8d1cd9ffc2faa1c40d69f0324aaa6e38430d3f03c85a7c6ec` |
| [client.html](../attachments/agent-memory-sources/memory-engine/client.html) | [TypeScript Client](https://docs.memory.build/typescript-client/)：RPC、move、tree、search 的参数 | `60ecf9d13970da73f96c5a7fa5e3bdf626636bf2d091d0a97db67efd1041c414` |
| [history.txt](../attachments/agent-memory-sources/memory-engine/history.txt) | [固定版 MCP history](https://github.com/timescale/memory-engine/blob/030965d77acfa4b288e7829a18fcf4b2cbc96e42/docs/mcp/me_memory_history.md)：逐事件权限、路径与时间窗；从 ZIP 原样保存 | `1c6011fc41f082c72f8d5193274c14549fc194707c4672a4a3f2c07ad4260bba` |
| [revert.txt](../attachments/agent-memory-sources/memory-engine/revert.txt) | [固定版 MCP revert](https://github.com/timescale/memory-engine/blob/030965d77acfa4b288e7829a18fcf4b2cbc96e42/docs/mcp/me_memory_revert.md)：单行回退、恢复删除及版本连续性；从 ZIP 原样保存 | `d3d4697e028bb35286e9a95a859cb91064fe7087d1177b4191536c9bf5904b76` |
