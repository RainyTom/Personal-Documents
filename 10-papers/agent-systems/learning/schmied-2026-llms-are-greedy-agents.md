---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "LLMs are Greedy Agents: Effects of RL Fine-tuning on Decision-Making Abilities ｜ 大型语言模型是贪婪代理：强化学习微调对决策能力的影响"
authors: ["Thomas Schmied","Jörg Bornschein","Jordi Grau-Moya","Markus Wulfmeier","Razvan Pascanu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=weUP6H5Ko9
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# LLMs are Greedy Agents: Effects of RL Fine-tuning on Decision-Making Abilities

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006711) · [OpenReview](https://openreview.net/forum?id=weUP6H5Ko9) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/llms_are_greedy_agents_effects_of_rl_fine-tuning_on_decision-making_abilities/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/cf2fcda40de8520027af2eadcafdecd6-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 用可控决策任务拆解探索不足，再用环境奖励微调模型自己生成的推理和动作。
- **学术价值：** 把过早利用、上下文频次偏差和知行差距分开测量，而非统称为「推理弱」。
- **工业价值：** 为有限动作空间的代理提供行为审计思路；不仅检查解释，也检查它实际选择的动作。
- **直觉类比：** 明知应该试试没按过的按钮，却仍然反复按第一回合出过奖的那个。

## 知识地图

控制交互历史 → 观察动作覆盖与重复偏差 → 匹配解释和行动 → 环境奖励微调 → 在保留环境上检查后悔值。

## 论文精读

### Why — 研究动机

能写出探索原则不等于能使用它。若上下文里偶然重复某动作，语言模型可能把频繁出现误当成有利；若某动作早期看起来最好，模型也可能过早锁定它，不再收集其他回报。

### What — 核心方法

论文用多臂老虎机、上下文老虎机和井字棋分别测试决策行为，提出 RLFT：在交互中生成思考和行动，并以环境回报优化，而不依赖人工编写的正确思考文本（PDF pp. 2、4，图 1）。

### How — 实现机制

1. 构造含动作说明和最近状态、动作及奖励的上下文；用控制历史检验重复频率对下一动作的影响。
2. 模型生成理由及可执行动作，环境执行后反馈奖励；微调提高带来更高回报的决策序列的概率。
3. 在未参加训练的老虎机上比较累计后悔值，并单独查看动作覆盖率、理由与动作一致性；论文也检验强制尝试和探索奖励等机制。

### So What — 实验与证据

| 对照 | 结果 | 位置 |
|---|---|---|
| 中等噪声 Gaussian 多臂老虎机，Gemma2 2B/9B 与各自上下文学习版本 | RLFT 降低累计后悔值，即相对最优策略的损失 | PDF p. 7，图 6 |
| Gemma2 27B 的知行差距诊断 | 图注报告理由正确占 87%，正确理由中仍选择贪婪动作占 58% | PDF p. 6，图 5 |
| 井字棋，Gemma2 2B 对随机对手，ICL → RLFT | 平均回报 0.15 → 0.75 | PDF pp. 8–9，§4.5、图 9a |

### Now What — 对项目的启发

**我的判断：** 做决策回归测试时，故意重复低价值动作的历史记录，分别检查理由、动作和实际收益；不要用覆盖率上升替代任务效用。

## 术语词典

- **多臂老虎机：** 每个动作有未知回报分布，决策者须在探索和利用之间取舍。
- **频次偏差：** 因一个动作在上下文出现较多而倾向重复它，并非按其收益选择。
- **累计后悔值：** 到当前步为止，相对于最优策略的累积收益差。

## 批判性评估

**我的判断：** 测试假定动作容易枚举、环境可重复；方法在不可逆、动作代价高度不平衡的环境中未获同等验证。固定窗口也会影响与经典算法的对比（PDF p. 7，§4.3）。可在相同观察与记忆约束下，引入有成本的探测动作，报告净收益及理由—动作一致性，而不是只看多试了多少动作。

## 参考资料

- Schmied 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/cf2fcda40de8520027af2eadcafdecd6-Paper-Conference.pdf)，图 1、5–9。

项目：[[iclr-2026-agent-reading]]。
