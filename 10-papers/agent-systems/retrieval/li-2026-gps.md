---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "GPS: Graph-guided Proactive Information Seeking in Large Language Models ｜ GPS：大语言模型中的图引导主动信息检索"
authors: ["Ruiqing Li","Yifeng Xu","Xinke Jiang","Zhibang Yang","Xinyu Ma","Yue Fang","Junfeng Zhao","Yasha Wang","Xu Chu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=xpKe5qMaY4
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# GPS: Graph-guided Proactive Information Seeking in Large Language Models

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006618) · [OpenReview](https://openreview.net/forum?id=xpKe5qMaY4) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/gps_graph-guided_proactive_information_seeking_in_large_language_models/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1f49b7fbd7c7afc52c1db0d4ed1a338d-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** GPS 用条件 DAG 组织对用户的澄清。**学术价值：** 把规则依赖从隐式文本推理变成可遍历结构。**工业价值：** 为资格、流程等条件型问答设计可审计追问。**直觉类比：** 先看分诊决策树，不把整张问卷都问一遍。

## 知识地图

用户问题与检索规则 → 条件 DAG → 已知事实剪枝 → 逐轮追问 → 剩余叶节点答案。

## 论文精读

### Why — 研究动机

知识库收录规则并不等于具备用户事实。若决定资格的条件没说清楚，直接回答会把假设当结论；一个无关紧要的追问也会拖长对话。

### What — 核心方法

图的内节点是用户条件，终端节点是候选答案。论文给出结构的逻辑完备性论证；这不保证 LLM 从不漏提取文档条件。

### How — 实现机制

先构图并按拓扑关系选取当前条件；把用户回答写入图中，删除不一致的路径，再查是否已能确定结论。训练以条件路径指导合成，使用同时约束结构与澄清效率的强化学习奖励（PDF 第 4–7 页）。

### So What — 实验与证据

ConditionalQA，Qwen2.5-7B-Instruct 消融（PDF 第 10 页表 2）：

| 设置 | SR | WCT |
|---|---:|---:|
| GPS | 73.4% | 2.91 |
| 无 RL | 67.7% | 3.63 |
| 无动态遍历 | 71.2% | 3.63 |

SR 是澄清成功率；WCT 对成功样本计实际平均轮数、失败样本计满预算 10 轮，再按比例加权（第 8 页式 14）。两项并非独立指标。

### Now What — 对项目的启发

**我的判断：** 可先在规则版本可控的问答中试验；追问记录应绑定命中的规则片段，并记录答复究竟剪去了哪些候选答案。

## 术语词典

- **DAG：** 有向无环图，适合表达条件到结论的依赖。
- **CNP：** Clarification Need Prediction，判断是否需要澄清。

## 批判性评估

**我的判断：** 方法假定检索片段足以构成一致的规则图；不完整检索或新旧规则相冲突时，效率指标不能分辨自信的错误终止。可将漏段、冲突段和用户答不知道做成三种干预测试，检查系统能否保留不确定性而不是过早剪枝。

## 参考资料

- [GPS: Graph-guided Proactive Information Seeking in Large Language Models · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1f49b7fbd7c7afc52c1db0d4ed1a338d-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
