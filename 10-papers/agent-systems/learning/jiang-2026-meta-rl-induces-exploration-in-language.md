---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Meta-RL Induces Exploration in Language Agents ｜ 元强化学习为语言智能体引入探索"
authors: ["Yulun Jiang","Liangze Jiang","Damien Teney","Michael Moor","Maria Brbic"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=4GiBscHW1k
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Meta-RL Induces Exploration in Language Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011567) · [OpenReview](https://openreview.net/forum?id=4GiBscHW1k) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/meta-rl_induces_exploration_in_language_agents/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/06c6b876c4890d4d57442365d7e6d864-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 训练时就让代理连续重试同一任务，使第一局得到的信息能为后续得分服务。
- **学术价值：** 将探索的收益跨 episode 分配，并把反思纳入训练而非只在推理时拼接。
- **工业价值：** 对可重置的交互任务，可按允许的重试次数选择策略，而非只优化首轮成功。
- **直觉类比：** 第一次去图书馆先摸清分类和楼层，第二次直接去正确的书架。

## 知识地图

元强化学习外循环更新参数 → 内循环用文本记忆适应 → 跨局回报为探索和反思赋值 → 测试期冻结权重继续适应。

## 论文精读

### Why — 研究动机

用独立轨迹优化单次奖励时，前一次的试探对下一次没有训练价值。像扫雷这类部分可观测任务中，试探虽然可能失败，却能留下下一次可用的信息。

### What — 核心方法

LAMER 把同一任务的多次尝试串成一个元轨迹。每次结束后，代理总结上一轮并提出下一轮计划；后续回报使这种主动试探与反馈使用成为学习目标（PDF p. 5，图 2）。

### How — 实现机制

1. 为同一任务连续生成 episode，而非独立抽样；把轨迹历史与反思写入上下文记忆。
2. 对后续 episode 回报做跨轨迹折扣；反思文本本身也使用下一局奖励训练。
3. 基于 GiGPO 做外循环优化；对照实验匹配每次梯度更新的轨迹数。测试时保留反思适应但不做梯度更新（PDF pp. 5–6）。

### So What — 实验与证据

下表为 GiGPO → LAMER，pass@k 表示允许 k 次尝试时至少成功一次的比例（PDF p. 6，表 1）。

| 任务 | pass@1 | pass@3 |
|---|---:|---:|
| Sokoban | 41.6% → 42.4% | 44.1% → 55.9% |
| MineSweeper | 52.0% → 44.1% | 55.1% → 74.4% |
| Webshop | 73.4% → 67.8% | 75.2% → 89.1% |

扫雷与购物任务的优势出现在多次尝试，不应将其表述为首轮能力提升。

### Now What — 对项目的启发

**我的判断：** 记录重试中的新信息和对应动作变化，并报告成功率随重试上限的曲线；如果部署通常不允许重试，首轮表现要单设门槛。

## 术语词典

- **跨局折扣：** 控制未来尝试的回报能在多大程度上影响前面尝试的训练信号。
- **上下文策略适应：** 修改模型可见历史以改变决策，权重本身不动。
- **GiGPO：** 论文用于实现优化的组相对策略算法。

## 批判性评估

**我的判断：** 测试适应依赖任务重置后仍有足够相关的状态；若重试遭遇不同页面或规则，旧反思可能误导。匹配轨迹数不是匹配上下文 token 成本。可在固定总交互和 token 预算下对照独立重采样、只保留失败摘要和完整 LAMER，并逐步增大重试状态漂移。

## 参考资料

- Jiang 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/06c6b876c4890d4d57442365d7e6d864-Paper-Conference.pdf)，图 2–5、表 1–3。

项目：[[iclr-2026-agent-reading]]。
