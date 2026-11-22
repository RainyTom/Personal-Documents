---
type: concept
status: solid
created: 2026-11-20
updated: 2026-11-20
aliases: [filesystem memory, agent memory as files, markdown memory store]
sources: ["[[zhou-2026-fs-memory]]"]
tags: [concept, agent-memory, filesystem]
---

# filesystem-agent-memory

## 是什么

把 agent 的长期记忆存成一棵**目录树 + markdown 文件**，agent 用通用文件工具（ls/read/write/edit/grep）自己读、写、重组。工业默认：Anthropic memory tool、Claude Code 的 MEMORY.md、生态里的 agent skills 都是这个形态。

关键结构（[[zhou-2026-fs-memory]] §2.1）：

- 文件 `f = (path, description, content)`；目录只是路径前缀，本身不带内容。
- **taxonomy** = 目录名 + 文件名 + 文件内 markdown 标题，构成一棵连续的标签树；`description` 和文件名是 agent 打开文件前唯一的指路牌。
- declarative memory（事实、偏好、事件）与 procedural memory（skill）**同一个 store**，只是内容形态不同。

## 三角色

| 角色 | 职责 | 对应部署形态 |
|---|---|---|
| management agent | 把入流 chunk 整合进 store，去重、调和冲突、重组 | 后台/异步；在 coding agent 里可能与主 agent 是同一模型 |
| search agent | 遍历 store，返回**带引用**的答案 | 主 agent 的检索回合 |
| execution agent | 干活、产生轨迹；轨迹被蒸馏成 skill | 任务执行器（可选） |

三者只通过**可替换的工具 harness** 接触 store，因此 harness 是实验轴而不是透明包装。

## 四个实验轴与三类观测量

- 轴：memory shape（agent 自建层级 / verbatim dump / chunk RAG）、stream scale、harness（默认工具 / +BM25 / shell）、management 与 search 的模型强弱。
- 量：答案质量（correctness + attribution）、成本（uncached/cached/output token 分类拆、工具轮次、按费率折算）、**store health**（早期文件存活率、更新是否落地、taxonomy 遵循度）。

## 条件化结论（该买什么、不该买什么）

| 主张 | 状态 | 证据 |
|---|---|---|
| 组织降低检索成本 | **有条件**：只相对 verbatim dump，且只在大材料 | PM128k 3.9¢→1.6¢/query；但 chunk RAG 1.1–1.3¢ 更便宜 |
| 组织提升答案质量 | **未观测到**（4 个 benchmark） | LoCoMo 86.1 = chunk 81.6 之外无稳定排序；PM32k agent-curated 37.5 vs chunk 71.9 |
| store 会随增长失控 | **否**（horizon 内） | 强 agent 的 store 在链 1/4 处停止增长，之后只编辑 |
| 组织会腐化 | **是**（除最强 agent） | taxonomy 遵循度随规模侵蚀 |
| 换工具重塑 store | **是**，幅度≈换模型 | 2 文件 → 147 文件（同 store、同模型、只换 shell） |
| 谁的能力买分 | 对话看 search agent；skill 看 management agent（阈值效应） | nano store + 强 search 83.3%；skill 蒸馏质量决定成败 |

## 边界与坑

- **serving 形态比组织更值钱**：给强 agent 端 verbatim episode log，给弱 agent 端蒸馏 guidance；同一个 store 换个服务方式结论就翻转（ALFWorld：87.1 vs 76.4）。
- **reorganize 必须有 preservation 规则**：否则「整理」会静默压缩内容，REALTALK 上 77.6 → 41.2。
- **benchmark 对 shape 不敏感**是这类研究的天花板：质量分只测「找到没」，不测「导航成本 / 可信度 / 可维护性」。所以「组织无用」的结论应读作「在该判分口径下无用」。
- **horizon**：一条对话 / 140 task，不等于数月积累；「可持续」的证据只在小时级。
- **成本强依赖价目表与 reasoning 份额**；报 $ 必须同时报 token 分类拆解，否则不可迁移。
- **不要用「文件数少」当组织好的代理**：同一能力档内 2 文件与 122 文件的质量无差，强模型的 16 个 dense 文件才赢——赢在条目写什么，不在多少。

## 与向量检索的关系

两种正交选择：
1. **store 是组织层，检索层可插**：文件树负责「范围（scope）+ 命名」，检索负责在 scope 内排序。目录语义查询（[[directory-scope-filtering]]）就是把 scope 从「应用层 grep」提升成数据库算子。
2. **文件系统本身当索引**：grep/BM25 走文本，embedding 走 chunk 索引；文件树提供的是**可解释的导航**与**人工可编辑性**，不是召回率。

工程取舍：文件系统赢在 inspectable / portable / 工具已就绪；输在没有事务、没有并发控制、没有一致性保证，规模上去后 scope 解析与重组成本会变成主要矛盾（这正是 [[directory-scope-filtering]] 想解决的问题）。

## 元观察

本 vault（Obsidian + 纯 Markdown + `rg`）就是该论文所测的 setting 本身：目录契约（`10-papers/` 等）+ frontmatter description + 每篇至少一进一出链接 ≈ taxonomy contract。因此论文的两条结论可以直接当自检：
- 「组织只买到检索经济性」→ 若 vault 的链接与索引不能降低**找到证据**的 token 成本，这些结构就只是审美。
- 「taxonomy 遵循度随规模侵蚀」→ 规模变大后应定期跑校验（本库有 `90-meta/validate.py`），否则契约会静默退化。