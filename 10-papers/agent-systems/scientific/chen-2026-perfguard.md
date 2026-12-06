---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "PerfGuard: A Performance-Aware Agent for Visual Content Generation ｜ PerfGuard：一种性能感知式视觉内容生成代理"
authors: ["Zhipeng Chen","zhongrui zhang","Chao Zhang","Yifan Xu","LAN YANG","Jun Liu","Ke Li","Yi-Zhe Song"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=tdN42GTv4S
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# PerfGuard: A Performance-Aware Agent for Visual Content Generation

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006962) · [OpenReview](https://openreview.net/forum?id=tdN42GTv4S) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/radiometrically_consistent_gaussian_surfels_for_inverse_rendering/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4e1acbce3bf13a555486c7b1c56cba5c-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：用分维度实测能力替代模糊工具说明，并让规划适应工具。学术贡献是不仅改选工具，也把工具约束反馈到子任务设计；产品可借鉴其版本化能力表。类比：按选手在不同赛项的成绩排接力，而不是只看简历。

## 知识地图

请求 → Planner 拆解 → PASM 评分调度 → Worker 执行 → Self-Evaluator 反馈；APU 更新能力表，CAPO 优化规划（PDF p. 4，图 2）。

## 论文精读

### Why — 研究动机

工具自称能编辑图像并不意味着空间关系、纹理或身份保持都可靠。若规划只考虑用户意图，不考虑工具胜任范围，失败会沿多步流程传播。

### What — 核心方法

PASM 为每个工具记录分维度表现；APU 更新排序所依赖的能力分；CAPO 学习把任务拆成当前工具更可能正确执行的步骤。

### How — 实现机制

1. 按生成或编辑基准初始化能力矩阵；2. 针对子任务估计各维度权重并加权排序，保留探索；3. 用实际表现与理论排名的偏差调整能力分；4. 自评器比较候选子任务的执行结果，为规划者提供优劣偏好对（PDF pp. 4–6）。

### So What — 实验与证据

| 同基准指标（越大越好） | T2I-Copilot | PerfGuard |
|---|---:|---:|
| T2I-CompBench 空间关系 | 0.3228 | 0.6120 |
| T2I-CompBench 复杂组合 | 0.3985 | 0.5007 |
| OneIG-Bench 文本生成 | 0.679 | 0.684 |

出处：PDF p. 8 表 1–2。空间指标收益明显，文本项差异小；表 4 的组合消融报告的是同一设置下各设计组合，不宜读成在所有工具集上单独成立。

### Now What — 对项目的启发

**我的判断：** 首先用少量固定视觉任务记录工具版本、能力维度和失败类型；工具升级后用同一批回放任务检查排程是否仍合适。

## 术语词典

- **能力矩阵**：工具与评估维度的交叉表。
- **偏好对**：同一规划位置上，由执行结果选出的相对优劣候选。

## 批判性评估

**我的判断：** 关键假设是自评器能识别真正的视觉改善，且离线分维度成绩对当前请求仍有参考价值。可固定工具、样本与调用预算，交叉交换规划器和排序器，并让独立人工盲评复杂编辑，以识别自我评分偏差。

## 参考资料

- [PerfGuard: A Performance-Aware Agent for Visual Content Generation：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/4e1acbce3bf13a555486c7b1c56cba5c-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
