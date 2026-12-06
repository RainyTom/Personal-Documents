---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Social Agents: Collective Intelligence Improves LLM Predictions ｜ 社交智能：集体智能提升大语言模型预测效果"
authors: ["Aanisha Bhattacharyya","Abhilekh Borah","Yaman Kumar Singla","Rajiv Ratn Shah","Changyou Chen","Balaji Krishnamurthy"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=73J3hsato3
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Social Agents: Collective Intelligence Improves LLM Predictions

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011333) · [OpenReview](https://openreview.net/forum?id=73J3hsato3) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/social_agents_collective_intelligence_improves_llm_predictions/)

**英文标题：** Social Agents: Collective Intelligence Improves LLM Predictions  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/1b4c78c268c0660b78b3e05c752b915a-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b4c78c268c0660b78b3e05c752b915a-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 为同一刺激生成一组带画像的独立判断，再估计人群均值。

**学术价值：** 把角色差异作为集成变量。**工业价值：** 可用作创意前测的候选筛选。**直觉类比：** 先让观众各自匿名投票，再看票数与理由，不组织讨论会。

## 知识地图

刺激与目标人群 → 画像条件化 → 独立打分与解释 → 聚合 → 对照真人标签。

## 论文精读

### Why — 研究动机

预测网页是否讨喜、视频是否容易记住，不等同于回答一道有唯一正确答案的题。单次 LLM 判断把真实受众差异压成一个声音。

### What — 核心方法

用人口统计特征与价值观、兴趣等心理特征构造合成受众。这里的多代理不是辩论，而是尽量保留意见独立性。

### How — 实现机制

按画像提示同一模型，分别读入刺激、给出分值与理由。数值任务汇总个体判断，理由保留用于回看分歧；论文表 2（PDF 第 16 页）列出画像示例。

### So What — 实验与证据

推文互动预测采用分类准确率。PDF 第 16 页表 4 中，相较相同 backbone 的无画像基线，GPT-4o、Qwen3 32B、LLaMA 3.3 70B 的相对准确率增幅分别为 23.68%、17.78%、23.79%。这些是相对变化，不是百分点，也不是实际点击率增幅。

### Now What — 对项目的启发

先在有真人标签的旧项目上，同预算比较画像集成与无画像多次抽样；保存个体理由以审计模型是否反复引用刻板印象。

## 术语词典

- **心理画像：** 用兴趣、价值观等补充人口标签。
- **群体智慧：** 聚合异质判断以抵消部分个体误差；相关误差并不会自动抵消。

## 批判性评估

**我的判断：** 核心假设是画像诱导出的判断差异与真人群体差异相关。指标支持特定预测任务，不证明任何单一真人会做出画像对应的判断。下一步应按人群和刺激分层做外部验证，同时匹配多次无画像抽样的成本，拆开画像与集成的贡献。

## 参考资料

- [ICLR 2026 Proceedings：Social Agents: Collective Intelligence Improves LLM Predictions](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1b4c78c268c0660b78b3e05c752b915a-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1b4c78c268c0660b78b3e05c752b915a-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
