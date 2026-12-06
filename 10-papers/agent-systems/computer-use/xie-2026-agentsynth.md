---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "AgentSynth: Scalable Task Generation for Generalist Computer-Use Agents ｜ AgentSynth：通用计算机使用代理的可扩展任务生成方法"
authors: ["Jingxu Xie","Dylan Xu","Xuandong Zhao","Dawn Song"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=CoBxmXThM6
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# AgentSynth: Scalable Task Generation for Generalist Computer-Use Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010827) · [OpenReview](https://openreview.net/forum?id=CoBxmXThM6) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/agentsynth_scalable_task_generation_for_generalist_computer-use_agents/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/fb0f9005938c5a80b1114a42156e99e2-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：生成器看得到每个子目标，评测代理只拿到组合后的任务。学术价值是用子任务组合控制评测难度；工业价值是为桌面代理持续补充验证样例。像先验证每道工序能做，再把工序组合成一张工单。

## 知识地图

用户画像 → 短子任务 → 真实执行与验收 → 摘要合并 → 多层难度任务。

## 论文精读

### Why — 研究动机

人工编写长程任务和执行轨迹成本高，而随意生成的指令又可能不可达；单独给出执行步骤则绕开了长程规划的难点。

### What — 核心方法

AgentSynth 利用生成时与评测时的信息不对称：生成过程顺序处理清晰的局部指令，最终代理面对聚合后的高层指令（PDF 第 3 页图 1）。

### How — 实现机制

由用户画像生成起始任务；逐步提议并执行子任务，由验证器判定，失败则改写描述；最后对成功链的不同长度前缀汇总，得到相应难度的任务和轨迹（第 3 页图 1）。

### So What — 实验与证据

第 8 页图 4 按组合难度报告端到端成功率，摘要概括为从难度 1 的 18% 下降到难度 6 的 4%；该趋势同时可能反映多步执行误差。第 5 页表 1 的人工质量评估分别报告可行与真实 91%、子任务连贯 90%、验证器准确 88%。

### Now What — 对项目的启发

**我的判断：** 应把完整子任务链留作调试标签，交给代理的则只有高层意图；这样能区分规划失败和局部执行失败。

## 术语词典

信息不对称：生成端得到局部目标，评测端须自行恢复子任务。验证器：判断执行是否达成已定义目标。

## 批判性评估

**我的判断：** 子任务数量只是难度代理变量；复杂度还受应用切换、目标依赖等因素影响。可以固定子任务数，正交改变依赖结构，以人工终态核验排除自动判定误差。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/fb0f9005938c5a80b1114a42156e99e2-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fb0f9005938c5a80b1114a42156e99e2-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
