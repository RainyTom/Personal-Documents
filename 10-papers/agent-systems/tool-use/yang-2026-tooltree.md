---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ToolTree: Efficient LLM Tool Planning via Dual-Feedback Monte Carlo Tree Search and Bidirectional Pruning ｜ ToolTree：通过双反馈蒙特卡洛树搜索与双向修剪实现高效LLM工具规划"
authors: ["Shuo Yang","Caren Han","Yihao Ding","Shuhe Wang","Eduard Hovy"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Ef5O9gNNLE
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ToolTree: Efficient LLM Tool Planning via Dual-Feedback Monte Carlo Tree Search and Bidirectional Pruning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010656) · [OpenReview](https://openreview.net/forum?id=Ef5O9gNNLE) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/tooltree_efficient_llm_tool_planning_via_dual-feedback_monte_carlo_tree_search_a/)

**证据范围：** 全文

## 论文定位

**一句话：** ToolTree 在多步工具规划树的分支扩展前后分别打分和剪枝。**学术价值：** 将预计效用与观察到的效用作为两类搜索反馈。**工业价值：** 为候选工具较多且分支可安全试跑的任务提供规划结构。**直觉类比：** 出门前先按地图筛路线，上路后再按实况排除堵死的支路（PDF 图 2）。

## 知识地图

对话上下文 → 类型兼容候选 → 执行前预评估 → 工具试跑 → 执行后复评估 → 回传分数和继续搜索。

## 论文精读

### Why — 研究动机

贪心选择只问下一步何者看起来合适：眼前输出可能有效，却接不上后面的工具。扩大搜索能看见替代路径，但无筛选的工具执行会花掉大量预算（PDF 第 1–3 页）。

### What — 核心方法

在 MCTS 式规划中，状态表示不断更新的对话和工具轨迹。执行前根据上下文、工具说明与参数草稿估计效用；执行后根据真实工具输出重新评估（PDF 第 3–5 页）。

### How — 实现机制

1. 依据访问次数、历史回传分数和先验信号选分支；仅为类型相容且达到预评估门槛的高分候选扩展节点。
2. 执行选定调用，把返回追加进状态；一次 rollout 内相同调用可复用返回。
3. 用实际返回打分，对缺乏价值的分支做后剪枝，并将分数回传以更新路径估计；最终预测器基于搜索取得的高分轨迹作答（PDF 第 4–5 页，图 2）。

### So What — 实验与证据

| 同一 GPT-4o 后端，对比 ReAct → ToolTree | 表内综合分（工具、参数、规划与执行 F1 分项汇总） | 原文 |
|---|---:|---|
| GTA | 58.46 → 66.95 | PDF 第 6 页，表 1 |
| m&m | 81.46 → 88.61 | PDF 第 6 页，表 1 |

开放工具集合另用 RestBench、ToolBench 测试；通过率、胜率与上表 F1 不能直接并列比较。步骤上限实验还指出其运行时间高于 ReAct；更紧凑的搜索并不等于更低延迟（PDF 第 7–8 页，图 3）。

### Now What — 对项目的启发

**我的判断：** 用只读查询或可回滚的隔离环境验证这种规划；分别记录预评估误剪率、实际执行数、token 和墙钟时间，按延迟约束挑预算，而非把树搜当默认路径。

## 术语词典

- **MCTS：** 利用访问次数与历史回报平衡探索和利用的树搜索。
- **Rollout：** 搜索树中一次沿路径试探并取得反馈的过程。

## 批判性评估

**我的判断：** 方法假设当前上下文足以预测后续可用性、工具可安全试跑。现有消融能比较成本与任务得分，但不直接衡量被前剪掉的稀有可行路径；对非幂等工具，调用结果也不应当作无副作用或对重复输入恒定。可在模拟环境按依赖深度分层，对照不剪枝搜索，标注成功路径在哪一步被剪除。

## 参考资料

- [ICLR 2026 Proceedings：ToolTree: Efficient LLM Tool Planning via Dual-Feedback Monte Carlo Tree Search and Bidirectional Pruning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3428db291b383208dce69ed572f2b437-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/3428db291b383208dce69ed572f2b437-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
