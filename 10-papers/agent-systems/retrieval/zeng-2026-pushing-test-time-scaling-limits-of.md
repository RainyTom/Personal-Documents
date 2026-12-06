---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Pushing Test-Time Scaling Limits of Deep Search with Asymmetric Verification ｜ 通过不对称验证提升深度搜索的测试时间扩展极限"
authors: ["Weihao Zeng","Keqing He","Chuqiao Kuang","Xiaoguang Li","Junxian He"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=hxL4Uf9tR3
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Pushing Test-Time Scaling Limits of Deep Search with Asymmetric Verification

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008007) · [OpenReview](https://openreview.net/forum?id=hxL4Uf9tR3) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/pushing_test-time_scaling_limits_of_deep_search_with_asymmetric_verification/)

英文标题：Pushing Test-Time Scaling Limits of Deep Search with Asymmetric Verification  
作者：Weihao Zeng、Keqing He、Chuqiao Kuang、Xiaoguang Li、Junxian He  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/bc26087d3f82e62044fc77752e86737e-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 当核验候选比从零找到候选更容易时，把部分测试时算力从搜索转给独立验证。
- **学术价值：** 将加预算拆成三个可比较维度：加给谁、怎么加、如何聚合答案。
- **工业价值：** **我的判断：** 对具有多条可独立查证线索的查找任务，可让候选复核与初始探索使用不同配额。
- **直觉类比：** 在成千上万份书目中识别一本书很难；手里已有候选书名时，核对出版年份和版次较容易。

## 知识地图

单轨延长或并行采样 → 候选生成 → 依据条件核验 → 最高置信度／加权投票 → 精度与两端合计调用量。

## 论文精读

### Why — 研究动机

增加调用上限不一定改变 Agent 的停止决策；强制再搜虽可能初期改善，也可能把单条轨迹拖进冗余，甚至压低表现（PDF 第 4–5 页图 2 与 §2.4）。

### What — 核心方法

验证端与搜索端大体共用 ReAct 框架和工具，只改任务：搜索端探索解空间，验证端针对指定候选检查是否符合题目条件并给置信度（PDF 第 6 页 §3.2）。

### How — 实现机制

1. 对同题采样多条搜索轨迹，形成候选答案；不加验证时可用多数投票作为参照。
2. 给验证器问题和候选，允许它自己找证据，给出关于正确性的置信判断。
3. 比较最高分选择和置信度加权投票；分别改变搜索或验证端预算，并将两端调用都计入成本轴（PDF 第 6–8 页）。

### So What — 实验与证据

| 观察 | 数值及口径 | 定位 |
|---|---|---|
| 同模型单次搜索与验证的成本差 | BrowseComp 上 GLM-4.5 平均工具调用 75.3 / 18.0 | PDF 第 6 页表 1 |
| 组合扩展的效果 | BrowseComp 上 GLM-4.5 充足上限的 Pass@1 为 19.0%，Heavy 准确率 54.0%；后者投入额外轨迹与核验开销 | PDF 第 8 页表 2 |

### Now What — 对项目的启发

**我的判断：** 先用同一批题测找答案和查答案各需要多少工具调用，再选择加候选还是加验证；若候选普遍同错，应优先改善候选覆盖。

## 术语词典

- **预算强制（Budget Forcing）：** 主动促使模型继续调用工具，而非只提高调用上限。
- **不对称验证：** 知道候选后核验条件所需的搜索成本低于从零发现它；并非每类题都满足。

## 批判性评估

**我的判断：** 优势以互相可检索的约束及候选集中存在正确答案为前提。调用次数不是墙钟、Token 或费用；表 2 不提供等成本对照。后续可冻结候选池、为朴素投票和验证分配等费用预算，并按候选覆盖及信源冲突程度报告正确率与延迟。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/bc26087d3f82e62044fc77752e86737e-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
