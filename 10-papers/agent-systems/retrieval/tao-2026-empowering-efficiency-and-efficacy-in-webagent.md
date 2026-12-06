---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Empowering Efficiency and Efficacy in WebAgent via Enabling Info-Rich Seeking ｜ 通过信息丰富搜索赋能WebAgent的效率与效能"
authors: ["Zhengwei Tao","Haiyang SHEN","Baixuan Li","Wenbiao Yin","Jialong Wu","Kuan Li","Zhongwang Zhang","Huifeng Yin","Rui Ye","Yong Jiang","Pengjun Xie","Fei Huang","Jingren Zhou","Wentao Zhang","Yun Ma","Zhiqiang Gao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=MVFGY1nS6b
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Empowering Efficiency and Efficacy in WebAgent via Enabling Info-Rich Seeking

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009940) · [OpenReview](https://openreview.net/forum?id=MVFGY1nS6b) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/empowering_efficiency_and_efficacy_in_webagent_via_enabling_info-rich_seeking/)

英文标题：Empowering Efficiency and Efficacy in WebAgent via Enabling Info-Rich Seeking  
作者：Zhengwei Tao、Haiyang SHEN、Baixuan Li、Wenbiao Yin、Jialong Wu、Kuan Li、Zhongwang Zhang、Huifeng Yin、Rui Ye、Yong Jiang、Pengjun Xie、Fei Huang、Jingren Zhou、Wentao Zhang、Yun Ma、Zhiqiang Gao  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/d7a16282998da055c394825599b12479-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** WebLeaper 合成需要搜齐较多目标实体的题目，再用覆盖和效率筛选训练轨迹。
- **学术价值：** 把目标实体的分布和答案之外的过程信号变成可实验操纵的变量。
- **工业价值：** **我的判断：** 对竞品表、资质核对等覆盖型任务，轨迹的缺项和冗余查询可以同时计量。
- **直觉类比：** 一个好采购员不只知道一家店在哪，还知道如何少跑几趟把清单找齐。

## 知识地图

Wikipedia 表 → 实体关系树 → Basic / Union / Reverse-Union 出题 → ReAct 轨迹 → 覆盖与步数过滤。

## 论文精读

### Why — 研究动机

少数目标实体即可答对的训练题，很难把覆盖完整且少走弯路的轨迹与偶然答对区分开。论文因此把任务本身做得信息更密集（PDF 第 1、3 页）。

### What — 核心方法

实体是节点、关系是边，题干给定一些节点、要求找出目标集合。Basic 从单棵关系树出题；Union 合并来源；Reverse-Union 先用间接描述隐去锚点，再借锚点引出跨来源汇合，减少照抄题干关键词即可答题的机会（PDF 第 4–6 页 §3.1）。

### How — 实现机制

1. 整理 Wikipedia 表并生成带已知实体集合的任务。
2. 让 ReAct Agent 通过搜索与浏览产生轨迹；维护能与目标集合比对的已收集实体。
3. 计算 ISR（找齐的目标比例）和 ISE（目标数除以轨迹步数）；按两项阈值保留有覆盖且高效的训练轨迹（PDF 第 3、6 页 §2.3、§3.2）。

### So What — 实验与证据

PDF 第 10 页表 4 中，Qwen3-4B-Thinking-2507 的 WebSailor-V2 训练对照与加入 Reverse-Union 数据的设置，在 BrowseComp 单次正确率为 16.2 / 17.7，WideSearch 的行级 F1 为 15.7 / 21.1。两个设置的数据构成不同，不能把差异单独归因于题型；第 8 页表 2 中 Basic 混合组也没有呈现同样走势。

### Now What — 对项目的启发

**我的判断：** 先从可查全的任务构建实体清单，用缺失实体定位搜索盲区，再决定要不要训练；别把实体匹配率作为来源可信度的替代品。

## 术语词典

- **ISR：** 答题过程中找回的目标实体数占全部目标实体数的比例。
- **ISE：** 论文以目标实体数除以轨迹总步数衡量；因此单用 ISE 不能保证覆盖完整。

## 批判性评估

**我的判断：** 方法依赖可列举的目标集合，真实研究往往不知道何时“找齐”。混合数据时样本总量与分布也发生变化。可等量抽样对照同一来源下的单树、Union 和 Reverse-Union，再用不依赖百科表的任务测试覆盖与动作轮数能否一同改善。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/d7a16282998da055c394825599b12479-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
