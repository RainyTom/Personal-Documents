---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: iclr-2026-agent-reading
---

# 长程 Agent 论文精读 | MEM1：让每轮记忆兼做下一轮的推理状态

**原题：** MEM1: Learning to Synergize Memory and Reasoning for Efficient Long-Horizon Agents  
**作者：** Zijian Zhou、Ao Qu、Zhaoxuan Wu、Sunghwan Kim、Alok Prakash、Daniela Rus、Bryan Kian Hsiang Low、Paul Pu Liang  
**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5fc8b3bdfbb9167b5144df5d3fae4616-Paper-Conference.pdf)  
笔记：[[zhou-2026-mem1]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- 一句话：每轮更新共享状态并截断旧轨迹，把增长中的全文变成紧凑工作区。
- 学术价值：让“保留什么”直接接受端到端任务反馈。
- **我的判断：** 对轮次很长且需要控制峰值上下文的任务值得比较。
- 类比：值班人员在交接条上保留下一班要用的状态，不抄整天日志。

## 知识地图

旧状态＋新观察 → 更新共享状态／行动 → 截断旧轨迹 → 下一轮。

## 论文精读

### Why — 研究动机

全文拼接带来上下文增长，历史里还混有重复或失效信息；独立总结器又不一定知道下一步需要什么。

### What — 核心方法

MEM1 将工作记忆与当前推理编码到同一个模型生成状态，端到端学习何时丢掉冗余以及保留关键信息。

### How — 实现机制

每步读入上一轮状态与观测，生成更新状态并决定行动；rollout 截断不再保留全部过往文本，使训练时也暴露于这种受限观测（PDF 方法节）。

### So What — 实验与证据

WebShop（PDF 第 8 页表 2）：表中 MEM1-WebShop 平均最终奖励 70.87、峰值上下文 0.81 ± 0.10 千 token；AgentLM-13B 为 70.80 和 2.36 ± 0.46 千 token。峰值 token 不是硬件内存数。

### Now What — 对项目的启发

**我的判断：** 对每类目标单独测旧状态事实保留率，再与长程解题奖励合看，避免均值隐藏早期目标被忘掉。

## 术语词典

- 共享状态：同时承载保留的历史和当前推理所需内容。
- 轨迹截断：在 rollout 中移除不再显式传给模型的旧交互。

## 批判性评估

**我的判断：** 假设紧凑状态在训练任务外仍足够。跨多个目标的早期原文可能在末轮才需要；可用带后置依赖的任务对照固定状态、外部原文回访和全文输入。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/5fc8b3bdfbb9167b5144df5d3fae4616-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10008961)
