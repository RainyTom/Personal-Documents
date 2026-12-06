---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "VideoMind: A Chain-of-LoRA Agent for Temporal-Grounded Video Reasoning ｜ VideoMind：一种用于时间约束视频推理的链式LoRA智能体"
authors: ["Ye Liu","Kevin Qinghong Lin","Chang Wen Chen","Mike Zheng Shou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=57EwidOnSf
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# VideoMind: A Chain-of-LoRA Agent for Temporal-Grounded Video Reasoning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011501) · [OpenReview](https://openreview.net/forum?id=57EwidOnSf) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/videomind_a_chain-of-lora_agent_for_temporal-grounded_video_reasoning/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5e84e4413268b713f0d4a1b23a9dae57-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 在同一个视频语言底座上切换角色适配器，把问题分流到定位、验证和作答阶段。
- **学术价值：** 区分视频答案正确与时间证据正确，让两者可以分别诊断。
- **工业价值：** 为可点击时间戳的视频问答提供模块化方案，可单独改进定位和作答能力。
- **直觉类比：** 编辑先找素材，再看片段是否切准，最后才写解说词。

## 知识地图

问题 → Planner 决定工作流 → Grounder 候选区间 → Verifier 复核 → Answerer 基于局部证据作答。

## 论文精读

### Why — 研究动机

视频问答答对，并不证明模型找到了对应片段。长视频里相似动作反复出现，既要找出相关事件，也要给出能定位证据的时间边界。

### What — 核心方法

Chain-of-LoRA 把角色拆成独立训练的低秩适配器，共享一个视频语言底座。Planner 可按问题选择联合定位与问答、仅定位，或直接问答，而不是每题固定跑全套（PDF pp. 4–6，图 2–5）。

### How — 实现机制

1. Planner 识别任务类型，必要时将问题改写成适合做事件检索的语句。
2. Grounder 用专用时间戳解码器给出多个候选段，Verifier 根据事件含义和时间边界复核。
3. 需要答案时，Answerer 可放大所选视频片段、用更高空间分辨率作答；运行时按顺序切换已加载的角色适配器。

### So What — 实验与证据

ReXTime（PDF p. 7，表 3）：

| 7B 方法 | 目标集微调 | R@0.5 | 答案 Acc | Acc@IoU |
|---|---|---:|---:|---:|
| VTimeLLM | 是 | 26.13 | 57.58 | 17.13 |
| VideoMind | 否 | 25.52 | 74.59 | 20.20 |

R@0.5 衡量达到时间重叠阈值 0.5 的检索表现；Acc@IoU 同时考虑答对与证据定位。表中 VideoMind 更强的是答案及联合指标，不是所有定位指标都更高。

### Now What — 对项目的启发

**我的判断：** 视频助手可把回答与可跳转片段绑定，独立跟踪定位召回、答案分及联合指标，并将低置信定位显式标记而非硬配时间戳。

## 术语词典

- **LoRA：** 在共享模型上外挂可训练的低秩参数。
- **时间 IoU：** 预测与参考时间区间的交集长度除以并集长度。
- **Grounded VideoQA：** 同时回答视频问题并指出证据出现在何时。

## 批判性评估

**我的判断：** 流程假设关键信息能被候选区间召回；Verifier 不能核对从未入选的片段。可按单段、跨段、重复事件分层，比较真实候选与人工给定候选的得分差，并记录切换角色和高分辨率重看带来的时延。

## 参考资料

- Liu 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5e84e4413268b713f0d4a1b23a9dae57-Paper-Conference.pdf)，图 2–5、表 2–4。

项目：[[iclr-2026-agent-reading]]。
