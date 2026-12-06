---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Spinning Straw into Gold: Relabeling LLM Agent Trajectories in Hindsight for Successful Demonstrations ｜ 将稻草纺成金：事后重命名LLM智能体轨迹以实现成功演示"
authors: ["Zichao Li","Gang Wu","Zichao Wang","Ruiyi Zhang","Wanrong Zhu","Ryan A. Rossi","Vlad I Morariu","Jihyung Kil"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=QNfmqMSR7r
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Spinning Straw into Gold: Relabeling LLM Agent Trajectories in Hindsight for Successful Demonstrations

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009594) · [OpenReview](https://openreview.net/forum?id=QNfmqMSR7r) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/spinning_straw_into_gold_relabeling_llm_agent_trajectories_in_hindsight_for_succ/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/efcf4c92de26fdd19b64ce553636d422-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 让辅助模型回看动作和观察，把轨迹实际达成的其他目标写成新的自然语言指令。
- **学术价值：** 把事后目标重标引入语言智能体的监督微调与偏好优化管线。
- **工业价值：** 支持从历史日志挖掘训练样本，不把昂贵的交互数据只按原工单成败丢弃。
- **直觉类比：** 学生做错了指定菜，但确实完成了另一道菜；可以把录像用作后者的教程，不必把前者判成成功。

## 知识地图

收集已有轨迹 → 挖掘已达成目标 → 对不同目标识别动作相关性 → 补充 SFT 或 DPO 后训练。

## 论文精读

### Why — 研究动机

原目标的二元成功标签遗漏了轨迹中已经完成的子技能和非预期结果；一条失败轨迹可包含若干对其他目标可用的示范。难点是这些轨迹比专门为该目标收集的专家示范更容易含有绕路动作。

### What — 核心方法

Hindsight Supervised Learning（HSL）把真实动作轨迹与事后归纳的目标配对。目标不是让模型事后辩解，而是把同一序列置于一个由观察支持的新任务条件下（PDF p. 4，图 2）。

### How — 实现机制

1. 辅助 LLM 查看已完成轨迹，写出实际达成的自然语言目标。
2. 针对每个新目标标记动作相关性；无关动作从监督损失中屏蔽，不需要把原始交互记录删掉。
3. 给重标演示重新加权，减少低效示范对学习的影响；把 HSL 损失与原始任务上的 SFT 或 DPO 后训练结合（PDF §3.4）。

### So What — 实验与证据

PDF p. 8 表 1：ALFWorld 未见环境的成功率，SFT 从 78.36% 到 SFT+HSL 的 97.76%，DPO 从 82.84% 到 DPO+HSL 的 94.78%。图 3 另显示，在该未见划分上，DPO+HSL 使用 800 条真实演示达到 92.5%；全量真实演示的 DPO 为 82.8%。这比较的是真实演示用量，不是把重标轨迹生成成本也算进去的总数据效率。

### Now What — 对项目的启发

**我的判断：** 可先对有结构化终态的任务做目标重标，把语言归纳的「完成了什么」与数据库状态或任务校验器交叉核对，再抽样评估动作掩码。

## 术语词典

- **Hindsight relabeling：** 用已经出现的结果重写任务条件。
- **动作掩码：** 取消不相关动作的训练损失，而非假装它没发生过。
- **DPO：** 直接偏好优化，通过偏好对更新模型。

## 批判性评估

**我的判断：** 前提是观察日志足以证明目标达成；部分可观测时，辅助模型可能把相似状态错当成功。值得在固定交互及标注成本下，对比可验证目标与仅 LLM 判断的目标，并按目标类型公布重标精度和迁移成功率。

## 参考资料

- Li 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/efcf4c92de26fdd19b64ce553636d422-Paper-Conference.pdf)，图 2–4、表 1。

项目：[[iclr-2026-agent-reading]]。
