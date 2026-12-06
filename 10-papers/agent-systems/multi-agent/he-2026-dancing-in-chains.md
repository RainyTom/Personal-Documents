---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Dancing in Chains: Strategic Persuasion in Academic Rebuttal via Theory of Mind ｜ 链式舞蹈：通过心智理论实现学术反驳中的策略性说服"
authors: ["Zhitao He","Zongwei LYU","Yi R. Fung"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=zkCZDdeS9s
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Dancing in Chains: Strategic Persuasion in Academic Rebuttal via Theory of Mind

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006428) · [OpenReview](https://openreview.net/forum?id=zkCZDdeS9s) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/dancing_in_chains_strategic_persuasion_in_academic_rebuttal_via_theory_of_mind/)

**英文标题：** Dancing in Chains: Strategic Persuasion in Academic Rebuttal via Theory of Mind  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/7204434dcb9383a1454dc1e97e58ea9c-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7204434dcb9383a1454dc1e97e58ea9c-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 用心智理论分解审稿意见、回复策略和基于证据的正文。

**学术价值：** 将视角采择作为可训练中间步骤。**工业价值：** 可迁移到需逐项解释技术决策的协作写作。**直觉类比：** 在答疑前先把“看不懂”和“证据不够”分开。

## 知识地图

审稿意见 → 推断关切 → 组织澄清策略 → 起草 → 自动和人工评分。

## 论文精读

### Why — 研究动机

表面礼貌不解决信息不对称。相同措辞可能反映不同疑问，直接模仿历史答复不一定抓住正文应补的论证。

### What — 核心方法

TSR 把 Theory of Mind、Strategy、Response 串联；RebuttalBench 使用 critique-and-refine 合成训练样本，Rebuttal-RM 独立学习评估回复。

### How — 实现机制

先用监督微调学习关切分析与策略规划，再用自奖励强化学习调整质量；回复应组织论文中能引用的证据，而不是把审稿人状态当作已知事实（PDF 第 1、7–8 页）。

### So What — 实验与证据

R2-test 自动评分的平均分为 RebuttalAgent 9.42、o3 9.21（PDF 第 8 页表 2）。人工评估综合态度、清晰、说服力、建设性：RebuttalAgent 9.57，o3 9.26，GPT-4.1 奖励变体 9.59（第 9 页表 3）。人工结果并非本文配置对所有变体均领先。

### Now What — 对项目的启发

用作关切分类和证据清单；逐条由作者核对定位、可承诺的实验与修改。不要以猜测审稿人身份或偏好替代科学论证。

## 术语词典

- **ToM：** 对他人所知、所信及关切的假设。
- **Reward model：** 用来给候选回复打分的模型。

## 批判性评估

**我的判断：** 框架假设文本足以识别主要关切。偏好和说服力评分不等同于审稿人是否认可证据。可用盲评将事实一致性、关切覆盖和措辞分开，并专门加入信息不足、应承认不知道的案例。

## 参考资料

- [ICLR 2026 Proceedings：Dancing in Chains: Strategic Persuasion in Academic Rebuttal via Theory of Mind](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7204434dcb9383a1454dc1e97e58ea9c-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7204434dcb9383a1454dc1e97e58ea9c-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
