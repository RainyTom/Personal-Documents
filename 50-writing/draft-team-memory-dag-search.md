---
type: writing
status: draft
created: 2026-11-30
updated: 2026-11-30
target: 团队记忆文件系统的研究背景与问题定义
deadline: ""
project: vector-index-frontier
tags: [writing, use/agent-memory, ann/filtered]
---

# 从树形目录搜索到团队记忆的共享目录

## 1. 从目录树上的两种搜索开始

给定查询向量 `q`、锚点 `/orion` 和 `k=2`，要找“部署和回滚的步骤”。树中每个子目录只有一个父目录；先设每个文件只有一个直接归属。TrieHI 论文把这类检索称为 **DSQ** [8, §II]。

![同一个查询只改递归标记，候选和返回结果随之变化](../attachments/fig-team-memory-dsq-modes.svg)

**图 1｜两种 DSQ。** 非递归只查 `/orion` 直接绑定的文件，所以仅返回 `handoff.md`；递归也查 `runbooks/` 和 `notes/`，示例中排在前两位的是部署和回滚手册。图中排序是手算示例。

## 2. TrieHI 位图与范围过滤

![TrieHI 目录节点的位图、递归与非递归候选，以及共享 ANN 索引](../attachments/fig-team-memory-triehi-ann.svg)

**图 2｜TrieHI 的两层索引。** 写入时，目录节点的 `Inc` 位图记录自身及全部后代的文件 ID。查询先按路径定位锚点；递归直接读 `Inc[u]`，非递归在当前单绑定假设下读 `Inc[u] − ⋃ Inc[child]`。候选掩码和 `q` 再交给同一个 ANN 执行器（论文使用 PG 或 IVF），无需给每个目录建一张向量索引 [8, §§IV–V]。图里的位串是教学表示，论文实现使用 Roaring bitmap。

![属性树、DFS 先序和 Orion 的闭区间 4 到 6](../attachments/fig-team-memory-dfs-range.svg)

**图 3｜另一条路线：DFS 编号 + 单属性范围过滤。** 从左到右先序遍历目录，进入 `/orion` 时编号为 4，离开时子树内最后一个编号是 6。每个文件携带其直接目录的编号 `parent_pre`：递归用 `4 ≤ parent_pre ≤ 6`，非递归用 `parent_pre = 4`。静态树的递归 DSQ 可因此直接调用一次单窗口 ANN [12]。

## 3. ARXIV-Dir 打破的是文件单归属

![ARXIV-Dir 每篇论文直接绑定的不同学科路径数量分布](../attachments/fig-team-memory-arxiv-memberships.svg)

**图 4｜论文可以直接归属不止一个学科。** 对发布的 `arxiv_corpus_metadata.json` 全部 **2,763,543** 篇论文，对每篇的 `categories` 去首尾斜杠后去重。**1,721,822 篇（62.30%）** 有多个直接学科归属；**873,903 篇（31.62%）** 至少有一对路径满足严格祖先–后代关系（`child.startswith(parent + "/")`）。这是**文件对象多父**，不能据此说学科目录节点也多父。数据来源：[发布仓库](https://github.com/KurtPatrickHere/dir-vector-dataset)，本地文件 SHA-256 `93a4e0db140c82a2e154274d7b80bf4e95ade0152d79a63424e02ff3b3874a0f`。

![同一篇论文直绑父目录和后代，非递归差集丢失该论文，Local 保留](../attachments/fig-team-memory-local-bitmap.svg)

**图 5｜TrieHI 要保留 `Local`。** 实际条目 `id=270` 同时直绑 `/Physics/nlin/` 与 `/Physics/nlin/nlin.SI/`。对前者做非递归查询，差集会把论文误删；每个目录额外存 `Local` bitmap 后，**递归读 `Inc`，非递归读 `Local`**。递归集合仍按 ID 取并，向量仍可只存一份。

**范围过滤要从单值改成多值或绑定表。** 同一条目的所有 `parent_pre` 都要保留。递归判定是“**存在**一个归属编号落入区间”，非递归是“**存在**一个归属编号等于锚点”。可按编号索引 `(parent_pre, doc_id)`，取到绑定后按 `doc_id` 去重，再搜索一次；若直接复用单值范围 ANN，则需索引绑定视图，且在截断至 `k` 个结果前处理重复文件。只选一个规范编号会漏掉另一处归属，用 `min/max` 把多个编号填成一整段则可能误纳中间目录。实测背景见 [[exp-20261128-dsq-triehi]]。

## 4. Agent Memory：什么时候目录本身需要多父？

新项目 Orion 想在自己的递归搜索里读到历史项目 Atlas 的整套 Runbooks。普通树可以复制目录或额外查 Atlas；如果希望新旧项目通过各自路径看到**同一目录对象**，就让两个父目录引用同一个 `dir_id=C`。被允许跟随的目录边必须无环；这属于逻辑命名空间，不依赖 Linux 目录硬链接 [1, 2]。

![历史手册可复制到两个目录，也可让 Atlas 和 Orion 共同引用一个目录](../attachments/fig-team-memory-project-paths.svg)

**图 6｜从文件多归属到共享子目录。** 这里共享的是 Runbooks 目录本身。它的部署手册与回滚手册随同一目录引用进入 Orion 的递归 scope。若只有一个公用入口，不要求项目下也可递归访问，普通树就足够。

![Orion 在私有目录追加部署版本，Atlas 原件保持不变](../attachments/fig-team-memory-project-append.svg)

**图 7｜链接历史目录，更新另写。** Orion 把 `deploy.md@v2` 追加到自己的 `notes/`，不改 Atlas 的 `v1`。范围边负责可达性，`derived_from` 只记来源；写入私有层不等于向团队发布 [3, 4]。

## 5. 把 DAG 展开成树，复用树上的检索

![一个共享目录 C 展开成两条路径上的节点副本，DFS 分别编号为 3 和 5](../attachments/fig-team-memory-dag-unfolding.svg)

**图 8｜复制路径节点，再编号。** 从根沿每条路径展开，共享目录 `C` 变成 `C@Atlas` 和 `C@Orion`，编号分别是 **3** 和 **5**，仍引用同一批文件 ID。Orion 子树因此又成为 `[4,6]`，可以复用图 3 的范围过滤，也可以直接在展开树上用 TrieHI。若锚点是一条路径，查对应的单个副本；若按 `dir_id` 查询其全部路径视图，则需覆盖所有匹配副本，并应用各自的可见性规则。向量按稳定文件版本存储，不必随路径复制；需要复制的是路径节点和绑定引用。

![Orion 的部署与回滚查询在链接前、链接后和追加后的结果](../attachments/fig-team-memory-project-search.svg)

**图 9｜同一个历史查询的结果。** 链接前 Orion 范围为空；链接后返回 Atlas 的部署与回滚文件；追加私有更正后，只将部署项换成 Orion 版。最终按快照和权限选择版本，再按 `memory_id` 去重排序。这个独立手算例未在 `/orion` 根下放 `handoff.md`。

展开树的代价随**可达路径数**增长，共享子树嵌套时可能远多于原节点数。另一条基线是在原图上只遍历一次每个可达目录、按 ID 合并 `Local`，或物化 `Inc`；还可给原图做多区间过滤 [13, 14]。这些方案应使用同一允许集和排序规则对比。删边时若仍有另一条路径到 `C`，祖先的 `Inc` 不能直接减去 `Inc[C]`。若权限或覆盖随路径变化，缓存最终可见版本时也不能只用裸 `dir_id`。

Claude、Letta 和 Memorix 提供共享材料或固定视图的参照 [5, 6, 11]；OpenViking、Redis 和 AWS 提供树状路径或 namespace 搜索的参照 [7–10]。这些接口不等于已经实现了上述多路径与历史版本联合检索。见 [[filesystem-agent-memory]] 与 [[directory-scope-filtering]]。

## 6. 工业对照：TencentDB 的团队级记忆中心

![Atlas 团队在 Memory Hub 集中管理同一批资产，并为开发和评审 Agent 配置不同的记忆](../attachments/fig-team-memory-tencentdb-assets.svg)

**图 10｜团队共用记忆中心，Agent 按角色取用。** TencentDB 将 Chat Memory、Skill、LLM-Wiki、CodeGraph 注册为团队记忆资产，由 Memory Hub 集中管理所有者、版本、可见性和绑定。以 Atlas 为例，部署 Wiki 可供开发与评审共用，发布 Skill 可只绑定给开发 Agent；中心先按身份和授权确定候选范围，再按当前查询检索 [15]。

| 可见性 | 在 Atlas 发布场景中的含义 |
| --- | --- |
| `private` | 私人排障笔记只对 owner 开放。其他人即使是团队 admin，也在进入 ACL 检查之前被拒绝。按所查实现，共享应先调整可见性；仅新增 ACL 不会放行。`canBindAsset` 只允许同团队、同 owner 的 Agent 绑定。 |
| `team` | 部署 Wiki 默认团队成员可读、owner / admin 可写；普通成员如需写入，可走显式 ACL。同团队 Agent 符合绑定资格，不意味着系统已把 Wiki 自动绑定给每个 Agent。 |
| `restricted` | 事故复盘仅向指定对象开放：对非 owner、非 admin 的团队成员，跳过角色默认权限，必须有匹配该操作的 `allow` ACL。ACL 主体可以是 `user`、`team_role` 或 `agent`；后者须提供匹配的 Agent ID。owner 和 admin 的默认权限仍生效。 |
| `agent` | 发布 Skill 可以定向装备给开发 Agent。`canBindAsset` 校验同团队，具体装备给谁由绑定记录确定；资产标签本身不会强制只能绑定一个 Agent，也不等于其他团队成员不能通过用户权限接口读取。 |

表中区分 `checkPermission`（谁能读、写、分配或分享）与 `canBindAsset`（资产能否绑定给该 Agent）。它聚焦团队记忆共享；同一源码还处理 `task` 范围 [15, 16]。

**对目录检索的启发：把授权与路径范围分开。** 从 `/orion` 递归查 Atlas Runbooks 时，目录边决定文件是否可达，授权规则决定当前调用主体能否使用它。在草稿的查询模型里，只有两项都满足的版本才能进入候选。TencentDB 提供了团队级资产治理的实例；已核对的材料未说明其支持多父目录递归检索或按路径、快照选择版本。

## 参考文献与产品文档

1. Bohrium SciencePedia. [无环图目录系统](https://www.bohrium.com/sciencepedia/feynman/introduction_to_operating_systems_undergraduate-acyclic-graph_directory_systems)。教学背景。
2. Linux man-pages. [`link(2)`](https://man7.org/linux/man-pages/man2/link.2.html)；[`symlink(7)`](https://man7.org/linux/man-pages/man7/symlink.7.html)。引用平台行为以手册为准。
3. Zhong et al. [*Don't Let AI Agents YOLO Your Files: Information and Control in Agent-Native Filesystems*](https://doi.org/10.1145/3830418.3843858). SOSP 2026，§§3–5、8。[[zhong-2026-yolofs]]。
4. Margalit et al. [*Governed Shared Memory for Multi-Agent LLM Systems*](https://arxiv.org/abs/2606.24535v1). arXiv, 2026，§§3–7。[[margalit-2026-governed-shared-memory]]。
5. Anthropic. [Using agent memory](https://platform.claude.com/docs/en/managed-agents/memory)；[自托管 sandbox 的冲突规则](https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes-memory#conflicts)。产品文档。
6. Letta. [MemFS](https://docs.letta.com/concepts/memfs)；[Shared memory](https://docs.letta.com/concepts/shared-memory)。产品文档。
7. OpenViking. [Memory API](https://docs.openviking.ai/en/api/16-memory)；[Memory Schema YAML](https://docs.openviking.ai/en/guides/10-prompt-guide#memory-schema-yaml)；[Context Layers](https://docs.openviking.ai/en/concepts/03-context-layers)。当前产品文档，不等同于论文运行版本。
8. Wang et al. [*Directory-Aware Query and Maintenance in Vector Databases*](https://arxiv.org/html/2606.16903). arXiv, 2026，§§III–V。[[wang-2026-directory-aware]]。
9. Redis. [Agent Memory Namespaces](https://redis.io/docs/latest/develop/ai/context-engine/agent-memory/namespaces)。产品文档。
10. AWS. [AgentCore Memory organization](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-organization.html)；[RetrieveMemoryRecords](https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_RetrieveMemoryRecords.html)。产品文档。
11. Zhang et al. [*Memorix: Managing Memory Selections for AI Agents*](https://arxiv.org/html/2611.00060v1#S4). arXiv, 2026，§4。[[zhang-2026-memorix]]。
12. Engels et al. [*Approximate Nearest Neighbor Search with Window Filters*](https://proceedings.mlr.press/v235/engels24a.html). ICML 2024；窗口定义与树框架见正式摘要。
13. Agrawal, Borgida, and Jagadish. [*Efficient Management of Transitive Relationships in Large Data and Knowledge Bases*](https://doi.org/10.1145/66926.66950). SIGMOD 1989；区间编码用途据公开摘要。[[agrawal-1989-transitive-relationships]]。
14. Ye, Yan, and Lo. [*Compass: General Filtered Search across Vector and Structured Data*](https://arxiv.org/html/2510.27141v4). arXiv, 2025，§§2.1、5.4。
15. Tencent Cloud. [Team Memory 发布说明](https://www.tencentcloud.com/dynamic/news-details/101465)；[TencentDB Agent Memory 技术架构](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/README.md#technical-implementation)；同提交的[资产权限与绑定](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryCore/src/metadata/service/permission-checker.ts)和[对话记忆关系](https://github.com/TencentCloud/TencentDB-Agent-Memory/blob/3eb5b04fcf6a19d9690467cbce0dbd515b239040/MemoryPanel/src/panel/domain/chat-memory-governance.ts)。
16. 锤同学。[彻底弄懂 TencentDB Agent Memory 5：团队治理与 ACL](https://zhuanlan.zhihu.com/p/2071294495006762536)，2026。二手解读；绑定与权限语义以官方仓库为准。

关联项目：[[vector-index-frontier]]。
