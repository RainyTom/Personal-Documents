---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Efficient Agent Training for Computer Use ｜ 计算机使用高效智能体训练"
authors: ["Yanheng He","Jiahe Jin","Pengfei Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=cDuA6ZNvCl
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Efficient Agent Training for Computer Use

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008530) · [OpenReview](https://openreview.net/forum?id=cDuA6ZNvCl) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/efficient_agent_training_for_computer_use/)

**证据范围：** 全文

## 论文定位

**一句话：** 用少量人类交互轨迹锚定界面状态，让教师离线合成更多决策样本。**学术价值：** 对照真人示范、直接蒸馏和基于真人状态的扩展。**工业价值：** 减少教师在虚拟机中重新执行任务的需要。**类比：** 拿棋谱里的真正局面练不同走法，而不是让老师重新比赛。

## 知识地图

人类操作 → 思路补写 → 同一状态上扩展决策 → 代理训练 → Windows 沙箱任务判分。

## 论文精读

### Why — 研究动机

真实动作覆盖狭窄，逐次运行教师采集轨迹则消耗环境时间；论文问能否留住真实状态、把昂贵的多样性生成移到离线。

### What — 核心方法

PC Agent-E 用人类屏幕与动作记录作为锚点，并区分解释已有动作的 Thought Completion 和扩展备选决策的 Trajectory Boost。

### How — 实现机制

收集 312 条人类轨迹；教师 Claude 3.7 Sonnet 结合当前截图、历史和已知动作补出解释；再沿人类状态生成其他候选决策，构成轨迹树，并用于训练（PDF pp. 4–5，表 1、图 4）。

### So What — 实验与证据

WindowsAgentArena-V2 任务成功率：基座 14.9%，仅人类轨迹训练 17.2%，Trajectory Boost 后 36.0%（PDF pp. 8–9，表 3、图 7）。失败案例分析指出明显变化集中在规划和自我纠正，未发现同样明显的知识或定位改善（PDF p. 8）。

### Now What — 对项目的启发

**我的判断：** 离线扩展必须区分真实执行过的分支与教师提议；后者适合训练，前者才适合当成功轨迹验收。

## 术语词典

- **Thought Completion：** 用已知动作补写解释。
- **Trajectory Boost：** 围绕记录状态采样不同决策。

## 批判性评估

**我的判断：** 方法假定教师建议在真实状态中可行；离线合成不等于备选分支已执行验证。可抽样重放备选决策，分别报告可执行率及其与训练收益的关系。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c909b3fa0b4a87fd0f8d314bcc41a825-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
