---
type: paper
status: skimmed
created: 2026-11-30
updated: 2026-12-01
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
