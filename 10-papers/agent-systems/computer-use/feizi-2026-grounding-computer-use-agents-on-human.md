---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Grounding Computer Use Agents on Human Demonstrations ｜ 基于人类示范的计算机使用代理构建"
authors: ["Aarash Feizi","Shravan Nayak","Xiangru Jian","Kevin Qinghong Lin","Kaixin Li","Rabiul Awal","Xing Han Lù","Johan Obando-Ceron","Juan A. Rodriguez","Nicolas Chapados","David Vazquez","Adriana Romero-Soriano","Reihaneh Rabbany","Perouz Taslakian","Christopher Pal","Spandana Gella","Sai Rajeswar"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=9WiPZy3Kro
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Grounding Computer Use Agents on Human Demonstrations

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011105) · [OpenReview](https://openreview.net/forum?id=9WiPZy3Kro) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/grounding_computer_use_agents_on_human_demonstrations/)

**证据范围：** 全文

## 论文定位

**一句话：** 从专家真实桌面操作中收集截图，为可交互元素做密集标注。**学术价值：** 将桌面图标与小控件纳入数据质量讨论。**工业价值：** 为专业软件的组件定位建立可核验的数据方案。**类比：** 一张地图不仅标出专家经过的路，也给沿途各个门牌编号。

## 知识地图

专家操作 → 截图及元素框 → 多样化定位指令 → GroundNext → 独立定位和在线操作评估。

## 论文精读

### Why — 研究动机

网页和手机更容易获得结构化监督，但桌面专业软件的高分辨率、工具栏密度和无文字图标让自动标注面临不同的问题。

### What — 核心方法

GroundCUA 数据集从真实示范构建，以人类核验的元素框为核心；GroundNext 是用该数据训练的定位模型，而不是另一个数据集。

### How — 实现机制

专家先提供操作示范；保留截图并标注画面中的元素；再围绕元素生成不同表达的指令；最后分别通过监督微调与后续强化学习训练并比较模型（PDF pp. 4–8）。

### So What — 实验与证据

数据覆盖 87 个应用、12 个类别，约 5.6 万张截图、逾 356 万个经人核验的标注（PDF p. 1、p. 3 表 1）。GroundNext-3B 从 SFT 到 RL 后，五个定位基准平均分从 66.4 到 68.4，ScreenSpot-Pro 从 48.6 到 49.8（PDF pp. 7–8，表 2–3）。端到端电脑操作另外评估（PDF p. 9，表 4）。

### Now What — 对项目的启发

**我的判断：** 标注预算不足时，可先审计无文字小图标和多实例控件，而不是继续增加有醒目文字的样本。

## 术语词典

- **元素框：** 目标控件在截图内的矩形区域。
- **GroundNext：** 根据指令与截图预测目标位置的模型系列。

## 批判性评估

**我的判断：** 专家示范假设常用操作能覆盖判别难点；现有结果未隔离密标注和应用覆盖各自的贡献。可固定截图池与样本量，分别训练只标示范点击目标与密标注的模型，再按按钮大小分桶报告命中率。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/0961fffb7adb81388b9b24ab6a3ff7ab-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
