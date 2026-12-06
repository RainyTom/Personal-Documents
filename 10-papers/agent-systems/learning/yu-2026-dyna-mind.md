---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Dyna-Mind: Learning to Simulate from Experience for Better AI Agents ｜ Dyna-Mind：通过经验学习模拟以构建更优AI智能体"
authors: ["Xiao Yu","Baolin Peng","Michel Galley","Hao Cheng","Qianhui Wu","Janardhan Kulkarni","Suman Nath","Zhou Yu","Jianfeng Gao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=F848aPzCJy
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Dyna-Mind: Learning to Simulate from Experience for Better AI Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010625) · [OpenReview](https://openreview.net/forum?id=F848aPzCJy) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/dyna-mind_learning_to_simulate_from_experience_for_better_ai_agents/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/372bd0e47f2d5bceca7e300e1446849c-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10010625)  

**证据范围：** 全文

## 论文定位

- **一句话：** 用真实交互树教模型预测备选行动的后果，再用真实回合的中间反馈改进模拟与决策。
- **学术价值：** 把“模型会不会预想下一状态”与“最终任务是否完成”分成可分别观测的指标。
- **工业价值：** **我的判断：** 对可重放的 UI 或流程仿真，成功日志之外，失败分支和中间状态也有监督价值。
- **直觉类比：** 推箱子之前先在脑内把几步走完；实际推过几次卡死的局面，才会对“这步看似能走”有更好的判断。

## 知识地图

实际交互 → 可比较的状态分支 → RESIM 理由轨迹 → SFT → Dyna-GRPO 利用结果与中间态 → 推理时不读取未来。

## 论文精读

### Why — 研究动机

长程交互不只要挑一个眼下合法的动作，还要识别下一步会不会增加恢复成本。面向最终答案的推理训练缺少这种与真实状态转移对应的练习。

### What — 核心方法

RESIM 用真实交互展开搜索树，从中构造结构化模拟轨迹。Dyna-GRPO 在在线训练中加入真实中间状态，让模型学会修正自己的模拟，而不是只从最终成功或失败接收信号。

### How — 实现机制

1. 从环境交互树提取选定动作及它的备选分支，构造有实际未来状态支撑的推理监督。
2. 用 RESIM 轨迹做 SFT；随后将普通策略 rollout 与训练时利用中间反馈的模拟修正区分开。
3. 优化最终任务结果并给有效的模拟修正提供学习信号。普通策略采样不访问未来状态（PDF 第 3–6 页，算法 1）。

### So What — 实验与证据

以相同 RESIM 蒸馏初始化比较两种 RL，表中为 ID 与 OOD 平均成功率（PDF 第 7 页表 1，三次运行）：

| 训练 | Sokoban | ALFWorld |
|---|---:|---:|
| GRPO | 73.1 ± 1.4 | 87.0 ± 1.8 |
| Dyna-GRPO | 77.1 ± 1.7 | 90.8 ± 0.9 |

Sokoban 的 OOD 做了房间布局尺寸变化，ALFWorld 用官方拆分（第 6 页）；第 9 页表 3 另考察 AndroidWorld。不同环境的泛化难度并不等价。

### Now What — 对项目的启发

**我的判断：** 采集失败前的中间态与相邻成功分支，让模型预测其差异；评测分开记录“模拟是否正确”与“实际是否据此选对行动”。

## 术语词典

- **RESIM：** 从真实交互分支生成人可读的模拟推理训练材料。
- **Dyna-GRPO：** 将中间态反馈与回合结果一起用于策略学习的变体。
- **OOD：** 与训练分布不同的任务设置，不等于跨产品部署。

## 批判性评估

**我的判断：** 该方法依赖可获得可信的中间状态及备选分支；UI 有不可逆操作时，这种信号未必好收集。模拟分数与成功率共变也不证明预测本身促成全部改进。后续可等算力对比真实中间态、打乱中间态和仅结果奖励，验证学习是否确实依赖状态动态。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/372bd0e47f2d5bceca7e300e1446849c-Paper-Conference.pdf)：第 3–6 页看两阶段与算法；第 7–9 页表 1–3 看成功率、模拟指标及 AndroidWorld。

项目：[[iclr-2026-agent-reading]]。
