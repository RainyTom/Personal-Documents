---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "WebSeer: Training Deeper Search Agents through Reinforcement Learning with Self-Reflection ｜ WebSeer：通过自我反思强化学习训练更深入的搜索智能体"
authors: ["Guanzhong He","Zhen Yang","Jinxin Liu","Bin Xu","Lei Hou","Juanzi Li"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=YCXWIfVakj
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# WebSeer: Training Deeper Search Agents through Reinforcement Learning with Self-Reflection

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008909) · [OpenReview](https://openreview.net/forum?id=YCXWIfVakj) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/webseer_training_deeper_search_agents_through_reinforcement_learning_with_self-r/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ad922aa85d4027ff3502e8e5f406e828-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** WebSeer 用可重提交的搜索轨迹统一 SFT 和强化学习。**学术价值：** 将修正失败答案变成训练过程，而不是只学成功示范。**工业价值：** 有参考答案的任务可用来学习纠错。**直觉类比：** 练习先交草稿，知道没答对后再查证。

## 知识地图

候选解答 → 反馈 → 续搜/修订 → 反思轨迹冷启动 → SRRL。

## 论文精读

### Why — 研究动机

搜索链一旦以貌似可信的答案结束，就不会在同一轨迹里练习补查。中途获取的不相关证据还会累积并影响随后决策。

### What — 核心方法

把提交答案做成显式工具；训练时对提交结果给出 F1 反馈，在阈值未满足时允许对话继续。SFT 示范和在线 RL 使用同一反思交互模式。

### How — 实现机制

先构造带尝试、反馈和修订的轨迹做 SFT；然后模型可搜索、打开页面、执行辅助推理和提交；环境把提交分数写回历史，模型可再行动，按轨迹奖励优化正确性与尝试次数（PDF 第 4–6 页）。

### So What — 实验与证据

PDF 第 9 页图 5 的单次提交对照（不是主表设置）：

| 版本 | HotpotQA 准确率 | SimpleQA 准确率 |
|---|---:|---:|
| SFT | 68.75% | 76.17% |
| 加 GRPO | 67.27% | 75.98% |
| 加 SRRL | 70.90% | 78.91% |

PDF 第 7 页表 2 另外报告 WebSeer 在其 SimpleQA 主评测为 90.0%，同表使用网页搜索的 Qwen2.5-14B 为 85.7%。

### Now What — 对项目的启发

**我的判断：** 纠错学得好不好，应看从第一次候选答案到第二次答案之间补进了什么证据，而不是统计反思话语或搜索次数。

## 术语词典

- **SRRL：** Self-Reflective Reinforcement Learning。
- **F1 反馈：** 用待判答案与参考答案的重合程度向训练模型提供信号，不是部署时可假定获得的反馈。

## 批判性评估

**我的判断：** 训练把答案重合近似为可用纠错信号；开放问题的替代表述可能被低估。可在固定搜索预算下比较精确答案评分、语义评分和只给证据一致性反馈三种训练条件，并在无参考反馈时测错误修复率。

## 参考资料

- [WebSeer: Training Deeper Search Agents through Reinforcement Learning with Self-Reflection · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ad922aa85d4027ff3502e8e5f406e828-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
