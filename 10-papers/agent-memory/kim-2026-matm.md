---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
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
