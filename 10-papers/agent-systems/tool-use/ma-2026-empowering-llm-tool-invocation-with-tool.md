---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Empowering LLM Tool Invocation with Tool-call Reward Model ｜ 使用工具调用奖励模型赋能LLM工具调用"
authors: ["Da Ma","Ziyue Yang","Hongshen Xu","Haotian Fang","Kai Yu","Lu Chen"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=LnBEASInVr
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Empowering LLM Tool Invocation with Tool-call Reward Model

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010005) · [OpenReview](https://openreview.net/forum?id=LnBEASInVr) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/empowering_llm_tool_invocation_with_tool-call_reward_model/)

**证据范围：** 全文

## 论文定位

**一句话：** TRM 独立评价每次工具调用，把局部效用与最终答案正确性共同用于 RL（PDF 图 2）。**学术价值：** 研究 agent 的信用分配粒度，并分别处理 PPO 与 GRPO 的训练接口。**工业价值：** 给搜索与代码执行型助理提供比终局验收更细的训练诊断。**直觉类比：** 即使算错最终结果，也给找对资料的步骤记分。

## 知识地图

交互轨迹 → 调用效用标签 → 工具调用奖励模型 → 回合奖励映射到 token → PPO／GRPO 优化。

## 论文精读

### Why — 研究动机

只有终局奖励时，正确调用可能跟着错误答案一起被罚；反过来，碰巧答对也可能抬高无关调用。直接叠加逐次惩罚则可能诱导模型不调用工具（PDF 第 1 页）。

### What — 核心方法

把「这次调用是否必要且质量足够」作为专门的过程评价，而不是对整段推理打一个总分。最终答案仍由结果奖励约束（PDF §3、图 2）。

### How — 实现机制

1. 采集产生工具调用的多轮轨迹，按必要性与调用质量标注回合，训练 TRM。
2. 每次工具调用的得分赋给相应动作最后一个 token；答案得分赋给答案最后一个 token，使回合粒度的监督能够用于 token 粒度的 PPO。
3. GRPO 对同一组轨迹按轮次独立归一化奖励，再映射到 token 并估计优势，而非只按整条轨迹的总奖励统一处理（PDF 第 4–6 页，图 2）。

### So What — 实验与证据

| 对照（同为 Qwen2.5-3B-Instruct） | 七个通用及多跳 QA 集平均表现（表中 Avg.） | 原文 |
|---|---:|---|
| Search-R1-PPO → Search-R1-PPO-TRM | 32.75 → 34.93 | PDF 第 7 页，表 1 |
| Search-R1-GRPO → Search-R1-GRPO-TRM | 42.33 → 43.49 | PDF 第 7 页，表 1 |

论文也在 Qwen2.5-Math 的 Python 工具场景与相应 ToRL 配方做对照（PDF 第 8 页，表 2）；不是用 QA 的数值替代数学任务结果。

### Now What — 对项目的启发

**我的判断：** 对带检索的助理，单独审核「要不要查、查得对不对、最后用没用」，再决定哪些标签适合给训练奖励。保留无需调用就能解决的题，否则难以发现策略是否在过度调用。

## 术语词典

- **TRM：** 只对工具调用效用给过程分的奖励模型。
- **优势估计：** 为策略更新提供某个动作相对参照表现的训练信号。

## 批判性评估

**我的判断：** 假设单次调用的必要性与质量可以稳定标注。搜索 QA 与代码数学没有单独验证昂贵、有副作用、补偿代价高的调用。下一步可在隔离环境加入成本不同但结果等价的工具，在同一评测脚本下比较终局准确率、不必要调用率、必要调用漏掉率和累计调用成本。

## 参考资料

- [ICLR 2026 Proceedings：Empowering LLM Tool Invocation with Tool-call Reward Model](https://proceedings.iclr.cc/paper_files/paper/2026/hash/39dc3d2c1b10d6a518e689852609cdb0-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/39dc3d2c1b10d6a518e689852609cdb0-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
