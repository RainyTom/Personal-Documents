---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Reducing Belief Deviation in Reinforcement Learning for Active Reasoning of LLM Agents ｜ 强化学习中减少信念偏差以实现大语言模型代理的主动推理"
authors: ["Deyu Zou","Yongqiang Chen","Jianxiang Wang","Garry YANG","Mufei Li","Qing Da","James Cheng","Pan Li","Yu Gong"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=r8hzDA3pUY
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Reducing Belief Deviation in Reinforcement Learning for Active Reasoning of LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007172) · [OpenReview](https://openreview.net/forum?id=r8hzDA3pUY) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/reducing_belief_deviation_in_reinforcement_learning_for_active_reasoning/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/2468f84a13ff8bb6767a67518fb596eb-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10007172)  

**证据范围：** 全文

## 论文定位

- **一句话：** T3 监测代理有没有持续缩小候选解释，在多轮进展停滞时截断训练轨迹。
- **学术价值：** 把无效探索与信用分配问题联系起来，提出可被 PPO、GRPO、GSPO 共用的轨迹级干预。
- **工业价值：** **我的判断：** 适用于可以衡量证据增量的澄清工作流；不适合把所有暂时没结果的探索都直接判死。
- **直觉类比：** 连问几个问题却一个嫌疑解释都排除不了，就让训练记住前面问得好的部分，不让无效尾声淹没它。

## 知识地图

潜在状态 → 随反馈更新的候选集合 → 可观测精炼信号 → 窗口内持续停滞 → 训练轨迹截断 → 政策优化。

## 论文精读

### Why — 研究动机

主动推理要先决定问什么，再用回答更新判断。模型一旦偏离已有证据，可能连续提出重复或无区分度的问题；以最终回报回传整条轨迹时，有信息量的早期决策也可能被失败尾段拖累。

### What — 核心方法

论文用信念偏离和持续停滞刻画所谓 belief trapping。T3 不依赖直接读取模型内部信念，而用任务可观测的代理信号估计候选表示是否缩小，并要求多步持续才干预。

### How — 实现机制

1. 选取合适的信号：电路解码使用仍满足观测的候选数；情境谜题可用裁判回复“unknown”作为低信息量代理。
2. 以滑动窗口监测持续低于最小进展的步骤，而不是单次没有结果就判定偏离。
3. 在训练采样达到截断条件时保留有信息的前缀；底层算法仍可用原来的 PPO、GRPO 或 GSPO（PDF 第 4–6 页）。

### So What — 实验与证据

同一 Qwen2.5-7B-Instruct 设置下，PDF 第 6 页表 1 的分数均乘以 100：

| RL 对照 | CircuitDecoding（精确匹配） | GuessNumber（精确匹配） |
|---|---:|---:|
| PPO → PPO + T3 | 61.67 → 77.83 | 91.62 → 93.98 |
| GRPO → GRPO + T3 | 79.33 → 81.33 | 61.26 → 91.36 |

同表 GSPO 的 SituationPuzzles 字符 F1 从 82.17 到 82.08，说明并非每个指标都上升，也说明截断与优化器、任务的组合值得分别检查。

### Now What — 对项目的启发

**我的判断：** 先用历史澄清记录标出没有信息增量的轮次，测试代理信号误伤率，再用它做训练截断；不要直接把训练期有真值的规则搬进线上。

## 术语词典

- **信念：** 对尚不可见真实状态的当前表示或估计。
- **信念陷阱：** 连续交互仍不再有效缩小候选或开始偏离的阶段。
- **信用分配：** 将最终回报归给轨迹中哪些决策的过程。

## 批判性评估

**我的判断：** 方法假设多步低进展能指示无效尾段，但有些任务必须先收集看似无关的线索，随后才能一起排除候选。偏好估计的主实验信号还使用训练期真值（第 6 页），现实交互未必有。后续可在有延迟信息增益的任务上比较真值版和 judge-free 代理，报告误截断、成功率和等预算成本。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/2468f84a13ff8bb6767a67518fb596eb-Paper-Conference.pdf)：第 4–6 页看理论条件、截断定义与任务代理；第 6 页表 1、第 8 页表 2–3 看主结果和稳健性。

项目：[[iclr-2026-agent-reading]]。
