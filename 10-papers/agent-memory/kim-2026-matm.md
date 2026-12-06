---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-05
title: "Multi-Agent Transactive Memory ｜ 多智能体交互记忆"
authors: ["To Eun Kim","Xuhong He","Dishank Jain","Ambuj Agrawal","Negar Arabzadeh","Fernando Diaz"]
year: 2026
venue: "arXiv"
arxiv: "2606.19911v2"
doi: ""
url: https://arxiv.org/abs/2606.19911v2
pdf: 11-papers-pdf/agent-memory/kim-2026-matm.pdf
code: ""
rating: 4
key_claim: "异构 Agent 可以从集中索引中检索其他 Agent 的历史动作轨迹，并将其用于新任务。"
project: vector-index-frontier
tags: [paper, use/agent-memory]
---

# Multi-Agent Transactive Memory

## 论文定位

- **一句话：** 将异构 agent 的历史行动轨迹作为共享检索对象，按对当前接收者的边际效用重排。
- **学术价值：** 把“相似轨迹”与“能帮助 agent 继续完成任务的轨迹”区分开。
- **工业价值：** 适用于同类任务反复发生、轨迹有可比较成败信号的团队自动化场景。
- **直觉类比：** 搜经验手册除了看问题像不像，还要看这条做法过去能不能帮接手的人完成工作。

## claim

异构 Agent 可以从集中索引中检索其他 Agent 的历史动作轨迹，并将其用于新任务。

## method

[§§3–4](https://arxiv.org/html/2606.19911v2#S3)：轨迹用滑动窗口切分；查询和索引键包括任务描述、先前步骤与当前观测，共用 E5-Base；候选可用生产者、消费者与轨迹特征重排。

## evidence

[§5，表 1](https://arxiv.org/html/2606.19911v2#S5.T1)在 ALFWorld、WebArena 比较无检索、dense 检索及重排，报告任务成功率与交互步数。索引构建材料来自训练划分。

[原版 PDF](../../11-papers-pdf/agent-memory/kim-2026-matm.pdf) · [正式来源](https://arxiv.org/abs/2606.19911v2)

[中文 PDF](../../11-papers-pdf/agent-memory/kim-2026-matm-cn.pdf)（机器译本）

## limits

共享单元是轨迹片段。其任务结果不能当作目录权限、版本替代或递归范围检索的证据。

关联：[[vector-index-frontier]]、[[draft-team-memory-dag-search]]。

## 术语词典

- **Producer / consumer：** 提供经验的 agent 与消费经验继续执行的 agent。
- **LTRT：** 由下游任务边际效用监督的轨迹重排。
- **RPP：** 联合评价成败和执行效率的成对偏好指标。

## 批判性评估

**我的判断：**

- **假设：** [推断] 过去的轨迹需具有足够稳定的任务和环境特征，才能迁移给新接收者。
- **实验：** 两套环境的效应不同；平均成功率不能说明每类 agent 都获益。
- **边界：** 没有测试题轨迹入库不等于没有近似环境，Appendix H 的近重复 oracle 可帮助解释上限。
- **后续工作：** [推断] 做工具升级和环境布局变化后的留出测试，并记录错误经验导致的退化。

## 参考资料

- [论文页面](https://arxiv.org/abs/2606.19911v2) · [原文 PDF](../../11-papers-pdf/agent-memory/kim-2026-matm.pdf)
- §§3–5；Tables 1–2、8。
