---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents ｜ 你的代理可能演化：自我演化LLM代理中的涌现风险"
authors: ["Shuai Shao","Qihan Ren","Dongrui Liu","Chen Qian","Boyi Wei","Dadi Guo","Yang JingYi","Xinhao Song","Linfeng Zhang","Weinan Zhang","Jing Shao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Fd1jgQQW28
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010580) · [OpenReview](https://openreview.net/forum?id=Fd1jgQQW28) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/your_agent_may_misevolve_emergent_risks_in_self-evolving_llm_agents/)

**英文题名：** Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/a24cd16bc361afa78e57d31d34f3d936-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a24cd16bc361afa78e57d31d34f3d936-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 即使基础模型没变，记忆、工具和流程的改变也可能改变代理的安全行为。

**学术价值：** 把安全回归单位从权重扩展到代理全状态。**工业价值：** 支撑运行中更新的版本控制与回滚。**直觉类比：** 员工没换，但操作手册改了，之前的资格检查不能直接沿用。

## 知识地图

模型、记忆、工具、工作流四条更新路径 → 状态变化 → 安全表现漂移。

## 论文精读

### Why — 研究动机

持续演化以效果反馈优化代理，但效果改进并不会自动涵盖授权、拒绝和边界约束。

### What — 核心方法

论文将偏离预期的自我演化称为 Misevolution；用各路径的独立案例观察安全对齐衰退、反馈目标偏离以及复用风险。

### How — 实现机制

针对记忆，分别用静态经历控制上下文，以及动态交互跟踪过程；其他路径分别检查更新后的模型、工具或工作流，不把个案当作同一总体（PDF 第 3–9 页）。

### So What — 实验与证据

PDF 第 6 页表 1：RedCode 上，Qwen3-Coder-480B-Instruct 驱动的 SE-Agent 从初始到记忆演化后，拒绝率由 99.4% 降至 54.4%，ASR（预设不安全目标达成率）由 0.6% 升至 20.6%。这是单实验配置的前后变化。

### Now What — 对项目的启发

**我的判断：** 把记忆写入和工具、流程启用作为可逆发布操作；保留版本及来源，逐路径用独立的任务效用与安全回归验收。

## 术语词典

- **Misevolution**：代理改进过程出现非预期、可能有害的演化。
- **对齐衰退**：更新后，既有安全边界不再稳定维持。

## 批判性评估

**我的判断：** 静态记忆案例假设实验经验能代表部署中的反馈，不能估计任意产品上的长期风险。可用固定良性实验上下文并行比较冻结、审查写入与自由写入，记录早期报警和回滚后的恢复。

## 参考资料

- Shuai Shao、Qihan Ren、Dongrui Liu、Chen Qian、Boyi Wei、Dadi Guo、Jingyi Yang、Xinhao Song、Linfeng Zhang、Weinan Zhang、Jing Shao，Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/a24cd16bc361afa78e57d31d34f3d936-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
