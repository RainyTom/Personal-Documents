---
type: concept
status: solid
created: 2026-11-30
updated: 2026-11-30
aliases: [Letta MemFS, Letta Shared Memory]
sources: ["[[filesystem-agent-memory]]"]
project: vector-index-frontier
tags: [concept, use/agent-memory]
---

# Letta：共享仓库在哪一层

一个 agent 的 MemFS 和多个 agent 共同使用的 repository 是两个对象。后者属于组织，每个获准访问的云端 agent 在自己的 MemFS **旁边**保留 checkout；修改经过 commit、push、pull 才在其他 checkout 可见。这里的共享关系连接的是 `agent_id → repository_id`，不能据此把单个 checkout 的目录拓扑解释为多父 DAG。

## 已核对的读写路径

- **绑定。** 客户端向 `/v1/agents/{agent_id}/repositories` 提交 `repository_id`，等绑定可见后同步 checkout，并通过挂载目录中是否存在 `.git` 区分“绑定成功”和“本地挂载已创建”。解除绑定使用同一对身份。见[固定版本客户端](https://github.com/letta-ai/letta-code/blob/ad001b38d66b85a7c7541c5df34a4945cf40e85a/src/cli/subcommands/shared-memory.ts#L334-L385)；本地源码包内同路径、同行号。
- **版本。** CLI 的 versions 请求按 repository 寻址（同文件 325–330 行）。[本地 MemFS 文档](../attachments/agent-memory-sources/letta/memfs.txt)第 68–74 行说明提交历史与工作树；[本地共享文档](../attachments/agent-memory-sources/letta/shared-memory.txt)第 25–37、58–62 行说明相邻 checkout、同步和云端限制。这里可以追查写入版本，但未见按事实有效时间求值的契约。
- **检索。** `memfs.txt:54–66` 说明默认是文件查找，语义/混合检索需可选扩展；对话历史检索与 MemFS 分开。不能把文档中针对 `$MEMORY_DIR` 的可选索引，当作已经索引旁边的全部共享 checkout，更不能推出原生历史目录 top-k。

**我的判断：** 适合作为“多 agent 共用有版本的工作记忆”的产品基线。Git 历史能定位文件树快照；要回答某天某个 agent 是否能经目录 `B` 访问对象 `f`，还需要当时的绑定和目录可达关系。所读文档和 CLI 只证实了当前 attach/detach、查询仓库版本等操作，未核实服务端是否保留并暴露历史绑定。未启动客户端、云服务或检索扩展。

## 本地材料

| 本地快照 | 来源 | SHA-256 |
|---|---|---|
| [memfs.txt](../attachments/agent-memory-sources/letta/memfs.txt) | [官方文档](https://docs.letta.com/concepts/memfs.md) | `f181f55f9d014b2af22145be13281b49a09df684b9107cb4442540feb51afe68` |
| [shared-memory.txt](../attachments/agent-memory-sources/letta/shared-memory.txt) | [官方文档](https://docs.letta.com/concepts/shared-memory.md) | `d6080069de3e4d5e101e6f11c8c04e35b29467f294249d7b8deefbc2491c5ea4` |
| [letta-code 源码 ZIP](../attachments/agent-memory-sources/letta/letta-code-ad001b38d66b85a7c7541c5df34a4945cf40e85a.zip) | [官方客户端 commit](https://github.com/letta-ai/letta-code/tree/ad001b38d66b85a7c7541c5df34a4945cf40e85a)，非云服务端 | `466deefc10d25c103950e85747a23d538e1c47129065cfd87f4b34c70a6e2584` |

关联：[[vector-index-frontier]]、[[filesystem-agent-memory]]、[[directory-scope-filtering]]。
