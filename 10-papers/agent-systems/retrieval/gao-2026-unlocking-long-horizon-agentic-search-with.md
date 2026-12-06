---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Unlocking Long-Horizon Agentic Search with Large-Scale End-to-End RL ｜ 利用大规模端到端强化学习解锁长期自主搜索"
authors: ["Jiaxuan Gao","Wei Fu","Minyang Xie","Shusheng Xu","Chuyi He","Zhiyu Mei","Banghua Zhu","Yi Wu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=MfPDdPUGKi
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Unlocking Long-Horizon Agentic Search with Large-Scale End-to-End RL

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009929) · [OpenReview](https://openreview.net/forum?id=MfPDdPUGKi) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/unlocking_long-horizon_agentic_search_with_large-scale_end-to-end_rl/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/af125cae03cf4c7198f93060a7edec1f-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** 以两阶段数据和异步长程 RL，把基础搜索与浏览变成单模型反复取证的能力。**学术价值：** 将训练长度与任务难度纳入消融。**工业价值：** 为不依赖商用模型 API 的搜索架构提供参考。**直觉类比：** 不止延长考试时间，还要有必须多步才能解开的练习。

## 知识地图

开源 QA / 两阶段合成 → 单模型搜索与浏览 → 异步长轨迹 RL → 基础推理 / 推理时扩展。

## 论文精读

### Why — 研究动机

现有开放搜索代理可能依赖更强闭源模型提供专家轨迹或摘要。作者问的是：能否让基础模型在可验证问答中自己练出更长的搜索策略？

### What — 核心方法

ASearcher 由 QwQ-32B 同时承担搜索控制、页面阅读与答案综合；重点在训练，而非通过堆叠更强的推理工具来转移瓶颈。

### How — 实现机制

先筛选开源多跳 QA，再用两阶段代理流程生成训练问答，以更具挑战的后阶段样本延续训练。搜索和浏览的返回进入同一模型历史；异步 rollout 避免一批短轨迹被慢轨迹拖住，训练上限为 128 个动作（PDF 第 1、3–6 页）。推理可另外接摘要器并聚合平行轨迹，这是另一配置。

### So What — 实验与证据

训练消融（PDF 第 10 页表 2）：

| 设置 | 训练期间平均工具调用 | GAIA | xBench-DeepSearch |
|---|---:|---:|---:|
| 完整 | 26.59 | 58.7 | 51.1 |
| 训练上限 10 轮 | 3.48 | 49.2 | 39.3 |
| 仅 Stage 1 数据 | 5.40 | 51.6 | 43.0 |

表中使用问答 Pass@1（单次答案正确率）。此处采用消融表本身的口径；主结果与消融不混列。

### Now What — 对项目的启发

**我的判断：** 应联合记录轨迹长度分布和任务难度，不能把调用量当作质量指标。项目可以先按证据缺口对题目分层，再分别为长短任务设评测预算。

## 术语词典

- **Rollout：** 从问题出发执行到回答/终止的一整条交互轨迹。
- **异步 RL：** 不要求等待一组轨迹全部完成才继续采样与训练。

## 批判性评估

**我的判断：** 训练题的可验证终答隐含假设：答对可作为更好的搜索代理。消融未区分有效交叉验证与单纯重复调用；可固定总工具预算，人工标记冲突证据，并检查模型是否在最终答案中正确处理冲突。

## 参考资料

- [Unlocking Long-Horizon Agentic Search with Large-Scale End-to-End RL · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/af125cae03cf4c7198f93060a7edec1f-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
