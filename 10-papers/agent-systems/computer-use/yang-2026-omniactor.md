---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "OmniActor: A Generalist GUI and Embodied Agent for 2D&3D Worlds ｜ OmniActor：适用于2D和3D世界的通用GUI与具身智能体"
authors: ["Longrong Yang","Zhixiong Zeng","Yufeng Zhong","Huang Jing","Liming Zheng","Lei Chen","Haibo Qiu","Zequn Qin","Lin Ma","Xi Li"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=oJAIjUDxkZ
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# OmniActor: A Generalist GUI and Embodied Agent for 2D&3D Worlds

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007425) · [OpenReview](https://openreview.net/forum?id=oJAIjUDxkZ) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/omniactor_a_generalist_gui_and_embodied_agent_for_2d3d_worlds/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/9df0263b6032123e0ed65be3e42506f5-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：把软件界面与机器人控制装进一个模型，但不强迫两者全层共用参数。学术价值是用层间更新差异指导共享；工业价值是为数字和实体交互复用感知模型。像共用读图能力，但不同工种用独立操作规程。

## 知识地图

GUI 与具身数据 → 统一表示 → 浅层共享 → 深层分专家 → 各域输出与评估。

## 论文精读

### Why — 研究动机

桌面点击和具身控制都要理解视觉场景，却对输出动作有不同要求；直接混训可能互相干扰。

### What — 核心方法

OmniActor 对齐两类任务的数据格式，并设计 Layer-heterogeneity MoE：浅层用共享参数，深层按任务域分开（PDF 第 5 页图 2、第 6 页图 3）。

### How — 实现机制

将两域数据组织进共同的多模态任务格式；通过浅层处理输入，再把深层计算交给相应任务专家；用参数更新方向相似度检查共享设计是否与训练现象相符（第 6 页图 3、第 9 页图 4）。

### So What — 实验与证据

第 9 页表 2 的任务成功率对比：

| 策略 | LIBERO-90 | AndroidControl-Low |
|---|---:|---:|
| 直接混训 | 50.5 | 86.3 |
| 全部深度近乎分开（hard） | 59.5 | 85.6 |
| 浅层共享、深层分开 | 69.5 | 87.5 |

这是并列基准，不能推出同一长程任务能连续跨域成功。

### Now What — 对项目的启发

**我的判断：** 若项目同时支持 GUI 和实体设备，可先建立分域指标，并检查在哪些层共享能带来正迁移；实体动作仍应由独立安全联锁控制。

## 术语词典

MoE：用不同专家参数处理不同任务。参数更新相似度：衡量两个域的参数更新方向是否一致。

## 批判性评估

**我的判断：** 结构依赖任务域能被清楚区分。独立基准尚不足以证明共享模型在跨域切换中保留状态和目标；可在仿真中定义需交替操作界面与实体的任务并检查跨域交接错误。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/9df0263b6032123e0ed65be3e42506f5-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9df0263b6032123e0ed65be3e42506f5-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
