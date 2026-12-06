---
type: paper
status: read
created: 2026-11-30
updated: 2026-12-05
title: "Memorix: Managing Memory Selections for AI Agents ｜ Memorix：AI智能体记忆选择管理"
authors: [Jing Zhang, Xiaguannan Song, Dong Du, Erhu Feng, Yubin Xia]
year: 2026
venue: arXiv preprint (cs.OS, cs.AI)
arxiv: "2611.00060"
doi: ""
url: https://arxiv.org/abs/2611.00060v1
pdf: 11-papers-pdf/agent-memory/zhang-2026-memorix.pdf
code: ""
rating: 4
key_claim: "把项目应该读的材料先选成不可变视图，按 generation 恢复成员与内容；没有给出历史目录内的向量 top-k 算法。"
project: vector-index-frontier
tags: [paper, use/agent-memory, venue/arxiv]
---

# Memorix: Managing Memory Selections for AI Agents

## 论文定位

- **一句话：** 将跨任务稳定的资料选择提前算好，定版后按环境挂载。
- **学术价值：** 把项目级资料选择、组合与运行时读取解耦，让版本交付成为可独立测量的对象。
- **工业价值：** 可复用项目文档与规则并追踪 agent 当时看到的资料版本；适合版本选择相对稳定的项目。
- **直觉类比：** 给项目发一份有目录、有版号的资料包，而不是每做一题临时抓取几张网页。

## claim｜预先固定可复用的项目记忆视图

**与 [[vector-index-frontier]] 最直接的交集是历史 scope 的定义，不是搜索算法。** 一个历史目录可以精确回答「这个版本的这个路径下有哪些文件」；要进一步回答「只在这些文件中，哪些向量离查询最近」，论文没有提出或评测相应的索引。对 [[filesystem-agent-memory]]，它提供了更具体的复用单位：不是复用上一轮的 prompt，而是复用带稳定身份的一组文件及其挂载布局。

## method｜从历史目录到项目实际读到的内容

| 环节 | 输入与结果 | 本地 PDF 证据 |
|---|---|---|
| Store | `rules/`、`docs/`、`chat/` 各有 generation 历史。文件内容按 SHA-256 寻址，目录对象记录子名称到 blob/tree hash 的映射。修改只重写到根的祖先链；删除路径写新一代，旧一代仍可还原。 | §4.1，pp. 6–7，图 5 |
| Selection IR → Derivation | locator 可选文件或整棵子树，绑 `@latest` 或显式 generation。构建时先选根，再沿路径枚举；`resolved_inputs` 固定所选各路径的 generation 和 blob，哈希得到 `derivation_id`。同一份 IR 在 `latest` 推进后可能生成另一份 Derivation。 | §4.1–4.2，pp. 7–8，图 6 |
| Derivation → Environment | 将各 Derivation 绑定到挂载路径，绑定集合的哈希标识 Environment。共享规则可以被多个项目挂载；改换项目专有部分时，共享部分不必重建。 | §4.2，pp. 7–8，图 6 的 E1/E2 共用 Ds |
| Quest → Profile | `find`/`grep` 搜 Quest 的意图文本。Store 路径到 Quest 的反向索引用来标记过期；接受更新才产生新结果。Profile 记录项目绑定历史，切换指针后用符号链接将所选 Environment 呈现为 `.memory/`。Store 的 `latest/` 则是硬链接树。 | §4.3–5，pp. 8–9，图 7 |

## evidence｜实验实际验证了什么

§6.4（pp. 11–12，图 13–14）给出最贴近版本语义的实验：LibEvolutionEval 子集的 212 道版本敏感补全题中，每个库版本作为不同 generation 导入；Pi agent 按给定目标版本选好 Environment，再把内容送入 prompt。作者报告所有任务交付的文件都仅来自正确版本，但补全通过率是 **68.4%**。前者衡量交付材料的版本纯度，后者衡量可执行测试结果；两者都不是历史目录近邻召回率。其他系统用相同文档、按题做原生检索，并非同索引、同查询算法的速度比较。

对范围变化频繁的跨仓库搜索，作者自己指出预选不一定合适（§8，pp. 12–13）。选择错 Environment 仍可导致错误上下文；记录 Environment ID 能定位当时交付了哪批材料，不保证 agent 一定打开了每个文件。

## limits｜哪些语义能直接借用？

- **历史 scope，而非时间过滤。** §4.2 的 `docs/api/@generation/03` 从第 03 代的根进入 `api/`；查询的是当时的路径成员和当时的内容，不是从当前目录按文件创建/修改时间筛选。各类型独立演进，一份 IR 还能混用历史 docs 与最新 rules。论文没有定义跨类型的统一墙钟时刻查询（§4.1–4.2）。
- **跨版本共享，不等于同快照多父目录。** §4.1 规定新根复用未改子树，generation 链接前一代；这是跨快照共享不可变对象，不是可分支合并的多父提交协议。图 6 的同一 Derivation 被不同 Environment 挂载，是跨视图复用。目录对象按 hash 寻址允许内容相同的树被复用，但正文未给出在同一逻辑快照中创建具有独立身份的多父目录、沿多条父边更新其成员、或在多个路径间去重检索的接口。
- **视图内可读，不等于 scoped ANN。** Quest 反向索引跟踪更新依赖，不是向量候选索引。§8（p. 12）仅说对象可附 embedding 或摘要以对接其他检索方法；未说明在 `(generation, path)` 内执行近似 top-k 的候选生成、距离计算或过滤顺序，也没有 scoped recall/latency 数据。[推断] 可用其历史 locator 定义候选全集，作为测试历史 scope 正确性的参考；不能把它当成已实现的 ANN 对照组。

### 原文与实现可用性

- [本地 PDF](../../11-papers-pdf/agent-memory/zhang-2026-memorix.pdf) · [arXiv v1 PDF](https://arxiv.org/pdf/2611.00060v1) · [版本页](https://arxiv.org/abs/2611.00060v1)。v1 提交于 2026-10-13；PDF SHA-256：`489b095f6d2e78ffcb750b63b054eab36b936dacedf890ff8badadcf2aeefcdf`。
- [中文机器译本 PDF](../../11-papers-pdf/agent-memory/zhang-2026-memorix-cn.pdf)。
- [带页标的本地提取文本](../../attachments/agent-memory-sources/memorix/paper-v1.txt)；[arXiv 摘要页快照](../../attachments/agent-memory-sources/memorix/arxiv-abstract.html)。从本地 PDF 提取全文，重点阅读 §§3–5、§6.4、§8；检查全文链接，未逐篇复核参考文献。
- **实现由作者报告，未取到可归属的源码。** §5（p. 9）描述 C++ 原型、CLI skill 和发布链接树的方式；论文及摘要页未给出能归属到该原型的仓库。按[编号检索仓库 README](https://github.com/search?q=%222611.00060%22+in%3Areadme&type=repositories)、按系统名与 C++/SJTU 检索，并查题名和作者，未确认作者发布的实现。未用同名项目替代；不能据此断言未开源。原型行为与数字仅来自论文，未做代码级核验，未运行任何实现、下载数据集或构建向量索引。

## 术语词典

- **Generation：** 可引用的 Store 历史代次。
- **Derivation：** 固定选择结果及输入身份。
- **Environment：** 组织所选材料如何挂载到项目。

## 批判性评估

**我的判断：**

- **假设：** [推断] 适用性取决于项目内不同任务共享资料的程度，以及版本信息能否被准确定位。
- **实验：** 预计算开销需要随任务数摊销（Fig. 11），而 Fig. 12 中位端到端延迟与 MemOS 接近，不能把成本优势写成运行总是更快。
- **边界：** 论文量测预选资料和视图，不提供任意历史路径下的向量 top-k 算法。
- **后续工作：** [推断] 以频繁迁移版本、跨项目临时依赖为压力，观察预选视图的过时成本和任务时补读的收益。

## 参考资料

- [论文页面](https://arxiv.org/abs/2611.00060v1) · [原文 PDF](../../11-papers-pdf/agent-memory/zhang-2026-memorix.pdf)
- Fig. 1 与架构小节；Figs. 8、11–14（成功率、摊销开销、延迟及版本）。
