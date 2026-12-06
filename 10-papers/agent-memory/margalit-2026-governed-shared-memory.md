---
type: paper
status: inbox
created: 2026-11-30
updated: 2026-12-05
title: Governed Shared Memory for Multi-Agent LLM Systems ｜ 面向多智能体大语言模型系统的受治理共享记忆
authors:
  - Yanki Margalit
  - Nurit Cohen-Inger
  - Erni Avram
  - Ran Taig
  - Oded Margalit
year: 2026
venue: arXiv
arxiv: 2606.24535v1
doi: 10.48550/arXiv.2606.24535
url: https://arxiv.org/abs/2606.24535v1
pdf: 11-papers-pdf/agent-memory/margalit-2026-governed-shared-memory.pdf
code: https://github.com/caura-ai/argusfleet
rating: 4
key_claim: 在多 agent 共享记忆中，语义相关性不足以保证返回结果有权读取且仍然有效；MemClaw 的生产测量发现了访问范围执行不一致，以及去重抢在冲突解决之前的问题。
project: vector-index-frontier
tags:
  - paper
  - use/agent-memory
  - ann/access-control
  - ann/eval
  - venue/arxiv
---

# Governed Shared Memory for Multi-Agent LLM Systems

| 项 | 值 |
|---|---|
| 作者 | Yanki Margalit、Nurit Cohen-Inger、Erni Avram、Ran Taig、Oded Margalit |
| 发表状态 | 2026 年 arXiv 预印本，[2606.24535v1](https://arxiv.org/abs/2606.24535v1)；正式会议或期刊发表 [未验证] |
| PDF | [本地 PDF](../../11-papers-pdf/agent-memory/margalit-2026-governed-shared-memory.pdf) · [中文机器译本](../../11-papers-pdf/agent-memory/margalit-2026-governed-shared-memory-cn.pdf) · [arXiv v1 PDF](https://arxiv.org/pdf/2606.24535v1) |
| 代码 / 数据 | [caura-ai/argusfleet](https://github.com/caura-ai/argusfleet) 是评测工具仓库，不是 MemClaw 服务端源码。论文 §6.2 给出运行记录 commit `2c55bb5`。 |
| 阅读日期 | 2026-11-30 |

## 论文定位

- **一句话：** 把跨 agent 记忆看作受策略控制的分布式状态，并在生产接口上检验。
- **学术价值：** 把发现、访问、传播、替代与来源还原拆成可独立测量的性质。
- **工业价值：** 实测暴露了接口间策略不一致及写入流水线的次序问题（§§8–9）。
- **直觉类比：** 档案室不在目录里展示文件，并不代表所有借阅窗口都执行同样的规则。

## Claim：记忆从相关文本变成共享运行状态

作者把 **fleet memory** 定义为多个 agent 跨任务共同读写、下游会依赖其内容采取行动的运行状态。相关度只回答「像不像我要找的内容」；共享记忆还必须回答「我能不能看、哪个版本有效、是谁写的、更新何时对其他 agent 可见」。扩大上下文不能提供这些保证（[§§1–3](https://arxiv.org/html/2606.24535v1#S3)）。

### 研究动机：默认检索为什么不够

起点不是单轮问答漏召回，而是一个 agent 写入的状态变更会改变其他 agent 后续决策。例如，客服更新业务记录后，规划、分析和审计应当分别收到其有权读取的有效状态。单 agent 的长上下文、相似度排名和追加式记录，在角色不同、多方写入、事实变化的场景里没有约定怎样完成这件事。论文因此从后果倒推四个系统要求（[§4](https://arxiv.org/html/2606.24535v1#S4)）：

| 失败模式 | 默认做法没有解决什么 | 因此需要什么 |
|---|---|---|
| Unauthorized leakage（越权泄漏） | 文本相关不意味着调用者有权读取；一个入口过滤正确也不代表其他入口一致 | 依据调用者身份与记忆范围授权，所有读取路径执行同一策略 |
| Stale propagation（陈旧传播） | 已写入不等于其他 agent 已可见；读不到新条目也可能是排名漏召回 | 定义受权读者的写后可见窗口，分开测传播和检索召回 |
| Contradiction persistence（冲突持续） | 追加会保留互不相容的事实，语义去重又可能把真正的更新当成重复 | 显式记录 supersession，让旧版本可追溯但不再作为当前态返回 |
| Provenance collapse（溯源丢失） | 仅返回内容无法判断谁写入、来自哪里、由哪些记录衍生 | 保存写入者、来源与 derivation lineage，支持回溯 |

## Method：用治理规则决定哪些候选有资格返回

论文将系统写作 $F=(A,M,G,P,T)$：agent 集合、共享存储、治理策略、溯源元数据与时序替代规则。写入是状态转移，条目携带写入者、范围、时间和 lineage；读取需结合调用者和时序判断。架构先生成语义候选，再做权限过滤、版本处理、补充溯源，最后排序交付。版本替代和衍生关系不是同一个概念：前者决定有效状态，后者解释一条事实从哪里来（[§§3、5](https://arxiv.org/html/2606.24535v1#S5)）。

![MemClaw 与 ArgusFleet 系统总览](https://arxiv.org/html/2606.24535v1/figure_1_system_overview.png)

**说明：** MemClaw 承载状态并执行治理；ArgusFleet 从外部测量该生产服务的治理行为。  
**出处：** arXiv v1，Fig. 1、[§6](https://arxiv.org/html/2606.24535v1#S6)。

[MemClaw](https://memclaw.net) 是多租户记忆服务。ArgusFleet 是可对接兼容后端的开源评测 harness，使用有种子的合成工作负载和预期行为对照，并记录结果；它既不是生产服务，也不是另一个比较基线（[§§6–7](https://arxiv.org/html/2606.24535v1#S7)）。

## Evidence：生产环境测到了什么

| 维度 | 生产实例上的观察与解释 |
|---|---|
| 范围 | 生产服务的读取路径对租户内的 agent/fleet 范围执行不一致。作者报告针对该缺口进行了修复和复测。租户级凭证本来就有租户范围权限，其读取结果不能当成 agent 级越权证据（[§8.1，Table 3](https://arxiv.org/html/2606.24535v1#S8.T3)；[§9.1](https://arxiv.org/html/2606.24535v1#S9.SS1)）。 |
| 溯源 | 控制写入速率后，深度为 4 的 50 条衍生链全部重建并正确归属写入者；这是线性链的结果，不是对任意溯源 DAG 的验证（[§8.2](https://arxiv.org/html/2606.24535v1#S8.SS2)，Table 2、Fig. 4）。 |
| 传播 | 同 fleet 的探测中 117/120 可见，跨 fleet 的 80 次探测未观察到泄漏；作者将同 fleet 的遗漏归因于 top-$k$ 排名。单独的低争用测量里，strong 模式下 8 条事实均在提交后的首次搜索可见；这反映一次搜索往返，而非证明所有写入即时可见。批量探测曾把 harness 排队计入传播时延（[§8.3](https://arxiv.org/html/2606.24535v1#S8.SS3)，Figs. 5–6；§9.4）。 |
| 替代 | 在两条冲突写入都被接纳的 90 组样本中，旧记录均被标为过时、新记录均建立替代关系。同步去重可先于异步冲突检测拒绝写入，因此这个分母不能代表端到端成功率（[§8.4](https://arxiv.org/html/2606.24535v1#S8.SS4)，Table 2；§9.2）。 |

![MemClaw 衍生链逐跳读取时延](https://arxiv.org/html/2606.24535v1/provenance_fetch_latency.png)

**说明：** 直方图统计已成功重建的固定深度链的单跳读取成本，不是整条链或任意形状图的时延。  
**出处：** arXiv v1，[Fig. 4](https://arxiv.org/html/2606.24535v1#S8.F4)。

![MemClaw 写入完成至搜索可见时延](https://arxiv.org/html/2606.24535v1/propagation_time_to_visibility.png)

**说明：** 计时从 strong 写入完成开始，包含搜索往返；不包含提交前的同步写入成本。  
**出处：** arXiv v1，[Fig. 6](https://arxiv.org/html/2606.24535v1#S8.F6)。

**作者提出、未在 v1 验证的改动：** 让结构化冲突判断先于语义去重，或对结构化写入调整去重门槛；把 fleet 内共享与跨范围的管理性迁移拆成不同权限操作（[§§9.2–9.3](https://arxiv.org/html/2606.24535v1#S9.SS2)）。传播实验测到了既定配置的可见性，不等于这些策略已经实现或验证。

## Limits：证据边界与课题关联

这是同团队对单个生产服务、单租户合成负载的自评，没有长上下文或其他记忆服务的对照，不能据此比较效果。租户内暴露与跨租户隔离不是一回事；后者未做独立多租户测量。已修复的历史范围缺口依赖作者当时的观察，不能在现网回放，修复后的结论来自后续样本。supersession 实验确认了行状态变更，但不足以完整刻画各读者停止读到旧版本所需的时间；strong 模式的可见性样本也不能推出高负载或跨区域一致性（[§10](https://arxiv.org/html/2606.24535v1#S10)）。

**我的判断：** [推断] 在 [[filesystem-agent-memory]] 与 [[vector-index-frontier]] 的课题里，可以把这个治理问题具体化成「对指定 agent，在指定目录版本上，只对可达、已授权且未被替代的记录做 top-$k$」。多 agent 版本化目录 DAG、分支合并和受限 top-$k$ 是我们的延伸，不是 MemClaw 的已测贡献。评测时分别记录越权或读到旧版的正确性错误，以及合法候选没有进入 top-$k$ 的召回错误；排序结果不能替代授权或版本一致性的证据。

## 术语词典

- **Scope：** 由身份、所属群组及策略确定的可见范围。
- **Supersession：** 保留旧事实踪迹，同时标明其已被替代。
- **Write-to-visible：** 从写入到合规读者能够观察到事实的时间。

## 批判性评估

**我的判断：**

- **假设：** [推断] 面向下游的记忆事实需要稳定的来源身份和可声明的传播边界。
- **实验：** 这是一项单服务测量，不是与其他系统的横向基准；不同探针不能互代。
- **边界：** 未观察到传播越界只描述测试条件，不能证明所有部署和读写模式安全。
- **后续工作：** [推断] 对同一组更正前后状态同时验证版本可见性、授权一致性和索引及时性。

## 参考资料

- [论文页面](https://arxiv.org/abs/2606.24535v1) · [原文 PDF](../../11-papers-pdf/agent-memory/margalit-2026-governed-shared-memory.pdf)
- §§4–9；Tables 2–3、Figs. 4、6；[ArgusFleet](https://github.com/caura-ai/argusfleet)。
