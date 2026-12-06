---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Helmsman: Autonomous Synthesis of Federated Learning Systems via Collaborative LLM Agents ｜ Helmsman：通过协作式大语言模型智能体自主构建联邦学习系统"
authors: ["Haoyuan Li","Mathias Funk","Aaqib Saeed"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Voiy13SK3r
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Helmsman: Autonomous Synthesis of Federated Learning Systems via Collaborative LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009105) · [OpenReview](https://openreview.net/forum?id=Voiy13SK3r) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/helmsman_autonomous_synthesis_of_federated_learning_systems_via_collaborative_ll/)

**英文标题：** Helmsman: Autonomous Synthesis of Federated Learning Systems via Collaborative LLM Agents  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/1c364d98a5cdc426fd8c76fbb2c10e34-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1c364d98a5cdc426fd8c76fbb2c10e34-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 让人确认联邦学习计划，再交给代理分模块实现并在模拟中验证。

**学术价值：** 评估对象从代码片段扩大到去中心化学习系统。**工业价值：** 可生成有约束的原型供工程审查。**直觉类比：** 先批准施工图，再分别施工，最后在试验场联调。

## 知识地图

用户规格 → 互动规划 → 模块化实现与监督 → 沙箱训练调试 → AgentFL-Bench 比较。

## 论文精读

### Why — 研究动机

联邦学习设计要同时应对客户端数据差异、资源约束与任务目标；选择聚合算法只是整体实现的一部分。

### What — 核心方法

Helmsman 把人工参与放在计划与需求澄清，把代码和验证交给受监督的代理组。

### How — 实现机制

结构化自然语言说明任务和约束；规划组交付研究计划，编码组按接口拆模块；在隔离仿真中运行整套联邦学习流程，用运行信息反馈调试（PDF 第 5–6 页）。

### So What — 实验与证据

PDF 第 7 页表 2，三次独立运行的均值±标准差：CIFAR-10N 标签噪声任务上 Helmsman 81.62±0.62，FedProx 78.78±0.49，专用 FedNS 80.55±0.47；CIFAR-100-C 特征偏移上 Helmsman 39.75±0.30、FedNS 42.79±0.67。不同任务不能互比；自动合成也不是全面替代专门算法。

### Now What — 对项目的启发

把方案验收写成约束检查和可执行评测；先在虚拟客户端验证交换接口与聚合，再交人工检视真实部署要求。

## 术语词典

- **客户端异构：** 各节点的数据分布或算力不同。
- **AgentFL-Bench：** 面向完整联邦系统生成的任务评测。

## 批判性评估

**我的判断：** 模拟环境能代表关键部署约束是主要假设。分类实验不验证通信抖动、客户端退出或隐私承诺。下一步用可控的掉线率与带宽预算做压力实验，并单列训练质量和总通信开销。

## 参考资料

- [ICLR 2026 Proceedings：Helmsman: Autonomous Synthesis of Federated Learning Systems via Collaborative LLM Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1c364d98a5cdc426fd8c76fbb2c10e34-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1c364d98a5cdc426fd8c76fbb2c10e34-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
