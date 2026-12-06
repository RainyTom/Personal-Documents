---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents ｜ Memory-T1：多会话智能体中的时序推理强化学习"
authors: ["Yiming Du","Baojun Wang","Yifan Xiang","Zhaowei Wang","Wenyu Huang","Boyang XUE","Bin Liang","Xingshan Zeng","Fei Mi","Haoli Bai","Lifeng Shang","Jeff Z. Pan","Yuxin Jiang","Kam-Fai Wong"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=vQf2YR2Kpd
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Memory-T1: Reinforcement Learning for Temporal Reasoning in Multi-session Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006811) · [OpenReview](https://openreview.net/forum?id=vQf2YR2Kpd) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/memory-t1_reinforcement_learning_for_temporal_reasoning_in_multi-session_agents/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/6010a57158b77359f5f531d9af69181c-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：用强化学习训练证据会话选择，而不只是训练答案生成。
- 学术价值：将答案、证据与时间一致性拆成独立反馈。
- **我的判断：** 对跨会话查询，先做证据路由值得与扩大上下文做预算对照。
- 类比：查日记先圈日期，再确认页内的事件日期。

## 知识地图

跨会话日志 → 时间与相关性过滤 → 会话证据选择 → 时序推理。

## 论文精读

### Why — 研究动机

较长的历史中，不同时间的相似事件会互相干扰；会话发生时间也不一定是话语中提到的事件时间。

### What — 核心方法

Memory-T1 把历史裁成候选会话，再让策略选择支持答案的证据。时间奖励分别检查会话的时间接近程度和话语层面的时间忠实性。

### How — 实现机制

先按相关性及时间线索形成候选池；然后选择候选会话并作答；训练将正确性、证据落地和时序一致性作为奖励（PDF 方法节与图 3）。

### So What — 实验与证据

| Time-Dialog，3B 消融 | Overall |
|---|---:|
| 完整 Memory-T1 | 66.9 |
| 去除时序一致性奖励 | 63.5 |
| 去除证据落地奖励 | 60.8 |
| 只留答案奖励 | 51.9 |

来源：PDF 第 9 页表 2；分数是基准总体评分，不是统一的逐题 exact match。PDF 第 10 页图 4 另按输入长度分桶比较。

### Now What — 对项目的启发

**我的判断：** 评测时分开记录候选证据召回与最终排序，只看答对率容易把漏召回误判成推理失败。

## 术语词典

- 证据落地：所选会话确实支撑答案。
- 话语级时间忠实性：尊重发言内容中的事件先后，而非盲从会话时间戳。

## 批判性评估

**我的判断：** 方法假设过滤仍能保留证据。真实对话可能同时包含相对日期与错误时间戳；适合在双重扰动下测候选召回、正确作答率和错误拒答率。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6010a57158b77359f5f531d9af69181c-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10006811)

项目：[[iclr-2026-agent-reading]]。
