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

# 团队记忆文件系统：从目录树检索到 DAG 作用域检索

**贯穿案例：** 新项目 Orion 要查“部署和回滚的步骤是什么？”。它先链接历史项目 Atlas 的 Runbooks，再把自己验证过的 Canary 部署方案追加到私有目录。以下是手算案例，非实测结果；路径略去公共前缀 `/projects`。

## 1. 同一份历史目录，能否出现在两个项目下？

![树中的目录副本与 DAG 中共享的 Atlas Runbooks](../attachments/fig-team-memory-project-paths.svg)

**图 1｜复制目录 vs. 链接目录。** 树方案把历史目录复制到新项目；DAG 方案让两条路径指向同一个 `dir_id=C`。只共享单个文件不会让目录多父。这里的逻辑目录边不依赖 Linux 目录硬链接；导入 symlink 要检查环 [1, 2]。见 [[directory-scope-filtering]]。

## 2. 如何保留历史原件，又追加项目自己的更正？

![Orion 在私有目录追加部署版本，Atlas 原件保持不变](../attachments/fig-team-memory-project-append.svg)

**图 2｜原件只读，改动另写。** Atlas 保留 `v1`，Orion 在 `/orion/notes/` 追加同一记忆对象的 `v2`，仅在 Orion 的私有视图采用它。目录链接提供访问路径；`derived_from` 只记录来源，不扩大可见范围。团队若要采用 `v2`，另行授权发布 [3, 4]。如果只需共享一个团队根、无需把同一历史目录挂到不同项目下，普通树就够。

## 3. 搜索问题：递归与非递归分别查什么？

![同一个 Orion 查询，非递归只查直接绑定，递归还查子目录](../attachments/fig-team-memory-dsq-modes.svg)

**图 3｜TrieHI 的两种 DSQ [8, §II]。** 查询输入相同：向量 `q`、锚点 `/orion`、`k=2`；只切换递归标记。非递归的候选只有直接挂在 `/orion` 的 `handoff.md`，所以只返回一项；递归的候选还包含 `runbooks/` 和 `notes/` 的文件，图中假定部署与回滚文档排在前两位。这是挂载后的独立手算例；图 5 的跨快照例不含 `handoff.md`。

## 4. 属性树：如何把一次递归搜索变成一个范围查询？

![属性树、DFS 先序和 Orion 的闭区间 4 到 6](../attachments/fig-team-memory-dfs-range.svg)

**图 4｜记录 DFS 的进入序号。** 从左到右先序遍历目录：`projects → Atlas → Atlas/runbooks → Orion → Orion/runbooks → Orion/notes → Vega`。在退出 `/orion` 之前不会访问 `Vega`，所以 Orion 子树恰好是 `4–6`。给每条单绑定记忆附上其直接目录的序号 `parent_pre`：递归条件是 `4 ≤ parent_pre ≤ 6`，非递归条件是 `parent_pre = 4`。这让静态属性树的递归 DSQ 可调用一次单属性范围过滤检索 [12]；一个文件若有多个直接归属，不能只取一个编号。

## 5. 同一句查询，三个快照各返回什么？

![链接前、链接后、追加后，Orion 的部署与回滚查询结果](../attachments/fig-team-memory-project-search.svg)

**图 5｜从 `/orion` 递归取 top-2。** `s0` 中 Atlas 的文件已存在，但 Orion 尚未链接，所以搜索为空；`s1` 找到两份历史文件；`s2` 换成 Orion 的部署版本，回滚仍取自 Atlas。查询按当时的目录边解析范围，为每个 `memory_id` 选一版、检查权限，再排序。覆盖版若不可读，不自动回退到旧版。

## 6. 为了返回这两份文件，索引实际读什么？

![同一个 Orion scope 的 Local、Inc 和多区间索引读法](../attachments/fig-team-memory-project-index.svg)

**图 6｜三种索引读出同一对候选。** `Local` 存直接绑定；`Inc[u] = Local[u] ∪ ⋃ Inc[child]` 按逆拓扑序物化。`m1` 的两条绑定只占一个名额。区间方案在示例编号下跳过无关目录 15，可先合并为 bitmap 再搜一次，也可按统一的版本规则逐段检索，最后按 `memory_id` 去重合并 [12–14]。

| 树上基线 | 查同一个 `/orion` 时怎么做 |
|---|---|
| PE-Online | 枚举下级路径，合并直接 posting。 |
| PE-Offline / TrieHI | 分别按完整路径 / trie 节点直读预聚合候选，再交给向量执行器 [8]。 |
| DFS 单区间 | 历史目录复制进 Orion 后，静态树的 Orion 子树可对应一个连续编号区间；单归属可用单窗口 ANN [12]。 |

删掉 Orion 的链接后，Atlas 仍可读 `C`，共同祖先的 `Inc` 不能直接减去 `Inc[C]`。若不同路径采用不同覆盖或权限，也不能只按裸 `dir_id` 缓存最终可见版本。评测先用 [[exp-20261128-dsq-triehi]] 的暴力打分器作为排序对照，核对 `(memory_id, version_id)` 集合，再固定允许集和目标 recall 比较检索。

## 7. ARXIV-Dir：多父发生在论文对象上

![ARXIV-Dir 每篇论文直接绑定的不同学科路径数量分布](../attachments/fig-team-memory-arxiv-memberships.svg)

**图 7｜同一篇论文直接挂到多个学科目录。** 对发布的 `arxiv_corpus_metadata.json` 中全部 **2,763,543** 篇论文，按 `id` 读取 `categories`，去首尾 `/` 并在篇内去重。**1,721,822 篇（62.30%）** 有多个直接学科归属；其中 **873,903 篇**（占全部论文 **31.62%**）至少有一对归属路径满足严格祖先–后代关系，判断条件为 `child.startswith(parent + "/")`。这证明**论文对象多父**，不证明学科目录节点本身多父。只统计 subject，不混入时间目录。来源：[发布仓库](https://github.com/KurtPatrickHere/dir-vector-dataset)及本地元数据（SHA-256：`93a4e0db140c82a2e154274d7b80bf4e95ade0152d79a63424e02ff3b3874a0f`）；与既有 DSQ 实验的关系见 [[exp-20261128-dsq-triehi]]。

![父目录和后代都直接绑定同一论文时，Inc 差集误删而 Local 保留](../attachments/fig-team-memory-local-bitmap.svg)

**图 8｜为什么每个目录节点额外保留 `Local` bitmap。** 实际条目 `id=270` 同时直绑 `/Physics/nlin/` 与 `/Physics/nlin/nlin.SI/`。对前者做非递归查询时，这篇论文应入候选，但 `Inc[u] − ⋃ Inc[child]` 会误删它。在物化 `Inc` 的实现中，每个节点再保留一张存直接 `doc_id` 的 `Local` bitmap：**递归读 `Inc`，非递归读 `Local`**。必须保留的是直接绑定信息；多父目录本身不使差集失效，祖先与后代同时直绑才会。

## 8. 现有系统能覆盖哪一步？

| 案例中的一步 | 可参考的系统 |
|---|---|
| 复用历史材料 | Claude 的只读 store、Letta 的共享仓库、Memorix 的固定 generation 挂载 [5, 6, 11]。 |
| 控制更正何时可见 | YoloFS 的暂存与提交；Governed Shared Memory 的可见性和版本替代 [3, 4]。 |
| 在指定范围内检索 | OpenViking 以 schema 生成路径，TrieHI 解析目录候选；Redis 按 namespace 分组，AWS `namespacePath` 支持层级检索 [7–10]。 |

这些资料分别对应复用、隔离和检索；未把图 5 的历史挂载、私有覆盖与目录 top-k 作为同一个查询评测。详见 [[filesystem-agent-memory]]。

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

关联项目：[[vector-index-frontier]]。
