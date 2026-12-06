---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Tree Search for LLM Agent Reinforcement Learning ｜ 用于大型语言模型智能体的树搜索强化学习"
authors: ["Yuxiang Ji","Ziyu Ma","Yong Wang","Guanhua Chen","Xiangxiang Chu","Liaoni Wu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=ZpQwAFhU13
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Tree Search for LLM Agent Reinforcement Learning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008772) · [OpenReview](https://openreview.net/forum?id=ZpQwAFhU13) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/tree_search_for_llm_agent_reinforcement_learning/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/8c7304e77c832ddc70075dfee081ca6c-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 把独立采样整条交互轨迹换成共享前缀的树，再用终局奖励比较不同分支。
- **学术价值：** 区分采样效率和信用分配；不引入逐步标注也能利用局部分支偏好。
- **工业价值：** 对可重放的工具调用链，可以把预算更多分给真正分歧的步骤。
- **直觉类比：** 从同一个存档试不同的下一手，比每次从序章打到分岔口更省。

## 知识地图

终局奖励稀疏 → 前缀共享 → 同树对比得到局部偏好 → 跨树对比稳定整体基线 → 更新策略。

## 论文精读

### Why — 研究动机

在多轮检索问答里，答错可能源于某次检索，也可能源于最后的证据整合。线性 rollout 同时更换许多步骤，结果不同不容易定位差异；相同开头还会反复消耗 token 和工具调用。

### What — 核心方法

Tree-GRPO 的树节点表示一次完整智能体交互，而非一个 token。树内样本共享一段上下文，因而最终回报的相对排序可以用于比较分支；论文将树内优化目标联系到步骤级直接偏好学习（PDF pp. 4–6，图 3、式 6）。

### How — 实现机制

1. 对同一问题生成树状交互路径，重用公共前缀并从选定位置展开备选续程。
2. 给完整路径打最终结果分，在同一树和同一问题下所有树分别计算标准化相对优势。
3. 将树内与树间优势相加，用于策略更新。前者利用共享前缀，后者减轻单树样本少造成的基线不稳。

### So What — 实验与证据

相同 Qwen2.5-3B、每题约两条完整轨迹成本的预算下（PDF p. 8，表 3）：

| 数据组 | 指标 | 链式 | 树式 |
|---|---|---:|---:|
| NQ、TriviaQA、PopQA | 平均 Exact Match | 46.5 | 49.7 |
| HotpotQA、2Wiki、MuSiQue、Bamboogle | 平均 Exact Match | 14.9 | 31.6 |

Exact Match 检验预测是否与参考答案精确匹配。该结果比较的是相近采样成本下的训练方案，不等同于证明模型在所有线上预算下都更划算。

### Now What — 对项目的启发

**我的判断：** 可先在离线检索环境中缓存前缀；按工具调用量和 token 分别对齐预算，比较链式、只改树采样、树采样加局部优势三种设置。

## 术语词典

- **Rollout：** 从当前策略采样得到的交互路径。
- **组相对优势：** 用组内奖励均值和标准差对路径奖励进行比较。
- **信用分配：** 把终局结果转化为对早期决策有用的更新信号。

## 批判性评估

**我的判断：** 前缀复用假定同一状态可安全分叉；外部状态持续变化或动作不可逆时，该条件可能不成立。即使共享前缀，不同续程仍可能混淆第一处分支的贡献；可在可克隆环境中多次重采样同一分支，检验排序稳定性，并报告真实 wall-clock 和调用成本。

## 参考资料

- Ji 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/8c7304e77c832ddc70075dfee081ca6c-Paper-Conference.pdf)，图 3、表 1–3。

项目：[[iclr-2026-agent-reading]]。
