---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-05
title: "MAP-Graph: Provenance-Aware Shared Memory for Multi-Agent Workflows ｜ MAP-Graph：面向多智能体工作流的溯源感知共享记忆"
authors: ["Yiqi Wang","Zihao Yan","Jiaqi Zhang","Zhangkai Wu","Mingkai Zheng","Zequn Sun","Yanming Zhu","Taotao Cai"]
year: 2026
venue: "arXiv"
arxiv: "2608.10509v1"
doi: ""
url: https://arxiv.org/abs/2608.10509v1
pdf: 11-papers-pdf/agent-memory/wang-2026-map-graph.pdf
code: ""
rating: 4
key_claim: "共享记录的派生谱系可用于判断读取资格与行动支持，并可独立于语义相关性评分。"
project: vector-index-frontier
tags: [paper, use/agent-memory, ann/access-control]
---

# MAP-Graph: Provenance-Aware Shared Memory for Multi-Agent Workflows

## 论文定位

- **一句话：** 追踪共享记忆的祖先来源，先决定能否读，再评价可信度，最后判断证据能否支撑行动。
- **学术价值：** 将硬授权、可信度排序和行动级风险控制拆开做同条件消融。
- **工业价值：** 面对多角色共享的摘要和派生记录，可把来源纳入治理，而不是只留作审计。
- **直觉类比：** 档案可查阅，不等于它足够可靠，可以据此批准一项决定。

## claim

共享记录的派生谱系可用于判断读取资格与行动支持，并可独立于语义相关性评分。

## method

[§3 与附录 B](https://arxiv.org/html/2608.10509v1#S3)：记录来源、派生和使用关系；对任务内语义候选检查硬权限，按相关性与路径信任排序，在执行动作前再判断可否使用证据。

## evidence

[§4 表 1](https://arxiv.org/html/2608.10509v1#S4)使用跨三个场景域的 2,700 个合成任务，报告效用、读取和行动边界的指标，并测试撤权与派生记录。

[原版 PDF](../../11-papers-pdf/agent-memory/wang-2026-map-graph.pdf) · [正式来源](https://arxiv.org/abs/2608.10509v1)

[中文 PDF](../../11-papers-pdf/agent-memory/wang-2026-map-graph-cn.pdf)（机器译本）

## limits

评测是受控合成任务，主要结果来自单次运行。`derived_from` 属于溯源图，不能当作目录包含边。

关联：[[vector-index-frontier]]、[[draft-team-memory-dag-search]]。

## 术语词典

- **Admissibility：** 按主体、派生来源和用途判断证据是否可用。
- **Path trust：** 基于谱系路径汇总的可信度，不是读取权限。
- **Exact decision accuracy：** 输出决定与标注决定完全一致的比例。

## 批判性评估

**我的判断：**

- **假设：** [推断] 需要派生关系完整且授权、撤销信息在使用时可用。
- **实验：** Table 1 为受控单次运行；Table 3 是分层子样本上的模型迁移，不能作为完整重复。
- **边界：** 合成任务不能证明真实工作流中的谱系完整性或跨租户安全。
- **后续工作：** [推断] 独立施加来源缺失、撤销延迟和角色交接，观察授权与行动闸门各自的退化。

## 参考资料

- [论文页面](https://arxiv.org/abs/2608.10509v1) · [原文 PDF](../../11-papers-pdf/agent-memory/wang-2026-map-graph.pdf)
- Fig. 1、§§2–4；Tables 1–3、7。
