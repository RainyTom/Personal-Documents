---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "An Information Theoretic Perspective on Agentic System Design ｜ 智能体系统设计的信息论视角"
authors: ["Shizhe He","Avanika Narayan","Ishan S. Khare","Scott Linderman","Christopher Re","Dan Biderman"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=isFHz8qf20
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# An Information Theoretic Perspective on Agentic System Design

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007928) · [OpenReview](https://openreview.net/forum?id=isFHz8qf20) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/an_information_theoretic_perspective_on_agentic_system_design/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/539843788c365d04de35b62bac925259-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：用互信息估计压缩器保留了多少原始上下文信息。
- 学术价值：让压缩器成为可独立度量的系统组件。
- **我的判断：** 对本地预处理与云端生成的选型有启发。
- 类比：先测通信链路损失，再决定接收端需要多好的解码器。

## 知识地图

原始上下文 X → 随机压缩 Z → 下游预测 Y；另用 X 与 Z 估计互信息。

## 论文精读

### Why — 研究动机

混合模型流水线通常靠压缩器 × 预测器全面试跑；这一开销让上下游贡献难以拆开。

### What — 核心方法

把摘要模型当作噪声信道，用保留信息量和每 token 的信息效率描述压缩，而不把某个具体答题任务当作唯一测量。

### How — 实现机制

生成配对摘要，利用推理引擎暴露的 token 对数概率求条件概率；估计摘要在其他输入条件下的边际概率，再用两者的对数比估计互信息（PDF 第 4 页）。

### So What — 实验与证据

PDF 第 1 页摘要报告：在文中的 Qwen-2.5 同族比较中，7B 压缩器比 1.5B 版本每 token 传递的估计互信息为 5.4 倍。该比值量的是单位摘要长度的信息量，不是正确率。

### Now What — 对项目的启发

**我的判断：** 保存摘要质量、下游得分与成本三列；模型配对前可用信息效率筛选，但不必拿它代替行为评估。

## 术语词典

- 互信息：看到 Z 后对 X 减少的不确定性。
- Compressor：产出短文本交给下游预测器的模型。

## 批判性评估

**我的判断：** “保留很多原始信息”和“保留稀有但关键的证据”不是一回事。可加入罕见实体、否定词和时间限定的定向扰动，在等摘要预算下报告信息估计与任务结果。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/539843788c365d04de35b62bac925259-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10007928)

项目：[[iclr-2026-agent-reading]]。
