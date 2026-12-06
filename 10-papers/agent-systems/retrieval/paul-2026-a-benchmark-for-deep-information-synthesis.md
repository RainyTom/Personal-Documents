---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "A Benchmark for Deep Information Synthesis ｜ 深度信息合成的基准测试"
authors: ["Debjit Paul","Daniel Murphy","Milan Gritta","Ronald Cardenas","Victor Prokhorov","Lena Sophia Bolliger","Aysim Toker","Roy Miles","Andreea-Maria Oncescu","Jasivan Alex Sivakumar","Philipp Borchert","Ismail Elezi","Meiru Zhang","Ka Yiu Lee","Guchun Zhang","Jun Wang","Gerasimos Lampouras"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=0Dhpt9aY3n
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# A Benchmark for Deep Information Synthesis

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011957) · [OpenReview](https://openreview.net/forum?id=0Dhpt9aY3n) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/a_benchmark_for_deep_information_synthesis/)

英文标题：A Benchmark for Deep Information Synthesis  
作者：Debjit Paul、Daniel Murphy、Milan Gritta、Ronald Cardenas、Victor Prokhorov、Jun Wang、Gerasimos Lampouras（数据集贡献者另列于 PDF 首页）  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6b8c452854757ef263007bdac4096733-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** DeepSynth 用需要分析才能得到、却能客观判分的题目，测量 Agent 从多源材料得出新结论的能力。
- **学术价值：** 将信息综合与多跳事实检索区分开，并为导航、工具和综合推理提供可分析的中间过程。
- **工业价值：** **我的判断：** 可借这套题型验收调研或数据报告助手，而不是只抽查引文链接能否打开。
- **直觉类比：** 找到各地的年报是找材料，统一统计口径、算恢复率并筛出达标地区才是交付。

## 知识地图

多源材料 → 中间可验证步骤 → 比较、计数或趋势判断 → 封闭式答案；检索成功只是其中一环。

## 论文精读

### Why — 研究动机

传统检索题可以把一个已知事实写得很难找，却不一定需要分析。DeepSynth 反过来要求答案由操作生成，而不是藏在某个页面上（PDF 第 3 页 §2.1–2.2）。

### What — 核心方法

用现实场景组织可复核任务：材料可包括结构化和非结构化数据，最终答案保持稳定、可自动校验。数据统计为 120 题，覆盖 7 个领域、67 个国家，平均 7.54 个中间步骤、4.2 个网页（PDF 第 3 页 §2.1、第 5 页表 1）。

### How — 实现机制

1. 标注者先找官方数据来源，再提出值得分析的问题或假设。
2. 手工分析并记录中间步骤，形成不能直接通过网页照抄得到的答案；验证不合格则调整或丢弃（PDF 第 3–5 页 §2.2）。
3. 测试时以单次产出衡量答案质量；参考步骤另用于消融，不能把提供这些步骤的结果混入主榜（PDF 第 6 页表 2、第 8 页表 3）。

### So What — 实验与证据

| 切片 | 报告结果 | 定位 |
|---|---|---|
| 主评测，单次答题 | o3-deep-research 的答案 F1 为 8.97，LLM Judge 为 17.5%（评审平均精确率）；两列衡量方式不同 | PDF 第 6 页表 2 |
| 规划消融，同一 Smolagent（GPT-4.1） | 提供中间步骤后，答案 F1 从 3.75 到 10.50 | PDF 第 8 页表 3 |

### Now What — 对项目的启发

**我的判断：** 制作自己的评测题时，给每题配上来源快照、转换口径和中间答案；把工具找不到文件与文件已经拿到却算错分开记录。

## 术语词典

- **信息综合：** 对来自多个来源的证据做转换或比较，得出来源中没有直接陈述的答案。
- **答案 F1：** 对预测答案精确率与召回率的调和平均；不等同于评审认为陈述可信的比例。

## 批判性评估

**我的判断：** 封闭答案便于判分，但假设任务可以压成固定口径；开放分析报告的论证质量不由表 2 衡量。提供金标准步骤的消融也不能说明模型会自行规划。可做四路对照：原题、给来源、给步骤、两者皆给，并在人审报告中单独计量推导与引文。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6b8c452854757ef263007bdac4096733-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
