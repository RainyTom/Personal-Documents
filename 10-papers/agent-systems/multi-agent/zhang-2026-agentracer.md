---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems? ｜ AgenTracer：谁在诱导LLM代理系统的失败？"
authors: ["Guibin Zhang","Junhao Wang","Junjie Chen","Wangchunshu Zhou","Kun Wang","Shuicheng YAN"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=l05DseqvuD
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems?

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007726) · [OpenReview](https://openreview.net/forum?id=l05DseqvuD) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/agentracer_who_is_inducing_failure_in_the_llm_agentic_systems/)

**英文标题：** AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems?  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/134ed7a477770f227f12450ef0cbb8f4-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/134ed7a477770f227f12450ef0cbb8f4-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 用可重放的错误轨迹训练归因模型，区分“谁错了”和“哪步错了”。

**学术价值：** 把错误归因定义为可评估的时间定位问题。**工业价值：** 可缩小排查范围，辅助回放式调试。**直觉类比：** 查传送链故障，不把最后发现坏件的人当作坏件来源。

## 知识地图

执行轨迹 → 沙箱反事实修正或受控故障合成 → TracerTraj 标签 → 双粒度归因 → 调试线索。

## 论文精读

### Why — 研究动机

下游代理常继承上游错误，最后报错不等于最早可修复点。长轨迹中还会出现不会改变结果的小偏差。

### What — 核心方法

作者将决定性错误定义为在重演时最早一个能因充分修正而令任务成功的动作，并构造代理级与步骤级训练信号。

### How — 实现机制

在可重放任务中替换某步动作并重演后续，以结果成功与否建立反事实标注；受控合成补足故障轨迹，再以代理与步骤粒度奖励训练 Qwen3-8B 归因模型（PDF 第 4–6 页）。

### So What — 实验与证据

Who&When 人工子集、无正确轨迹参考，PDF 第 7 页表 1：AgenTracer 的代理级/步骤级准确率分别为 63.82%/20.68%，Claude Sonnet 4 为 50.00%/18.97%，原 Qwen3-8B 为 39.50%/3.45%。步骤级准确率不能用代理级得分代替。

### Now What — 对项目的启发

保存 agent ID、步骤 ID、工具结果与环境快照；把归因输出视作排查候选，先在测试轨迹验证，再更改生产 system prompt。

## 术语词典

- **反事实回放：** 修改一项历史动作，重演后续并对照结果。
- **决定性错误：** 按文中定义，最早可经单步修正使任务成功的错误。

## 批判性评估

**我的判断：** 单步充分修正要求环境可重演，并假定故障能用单点修复表示。多处协同错误或外部工具漂移会破坏这个条件。可用固定工具响应测试单错与多错轨迹，验证模型的候选排序能否减少人工调试回合。

## 参考资料

- [ICLR 2026 Proceedings：AgenTracer: Who Is Inducing Failure in the LLM Agentic Systems?](https://proceedings.iclr.cc/paper_files/paper/2026/hash/134ed7a477770f227f12450ef0cbb8f4-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/134ed7a477770f227f12450ef0cbb8f4-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
