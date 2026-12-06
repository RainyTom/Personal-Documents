---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Repurposing Synthetic Data for Fine-grained Search Agent Supervision ｜ 用于精细搜索智能体监督的合成数据再利用"
authors: ["Yida Zhao","Kuan Li","Xixi Wu","Liwen Zhang","Ding-Chu Zhang","Baixuan Li","Maojia Song","Zhuo Chen","Chenxi Wang","Xinyu Wang","Kewei Tu","Pengjun Xie","Fei Huang","Jingren Zhou","Yong Jiang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=CByVWPpb8T
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Repurposing Synthetic Data for Fine-grained Search Agent Supervision

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010881) · [OpenReview](https://openreview.net/forum?id=CByVWPpb8T) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/repurposing_synthetic_data_for_fine-grained_search_agent_supervision/)

英文标题：Repurposing Synthetic Data for Fine-grained Search Agent Supervision  
作者：Yida Zhao、Kuan Li、Xixi Wu、Liwen Zhang、Dingchu Zhang、Baixuan Li、Maojia Song、Zhuo Chen、Chenxi Wang、Xinyu Wang、Kewei Tu、Pengjun Xie、Fei Huang、Jingren Zhou、Yong Jiang  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1801a817e29e8e69711dd7935651691c-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** E-GRPO 将合成题生成时的实体清单保留下来，用它为部分查对却没答对的轨迹提供奖励。
- **学术价值：** 将合成数据中的中间结构与 RL 奖励对接，区分终局都失败的候选轨迹。
- **工业价值：** **我的判断：** 适合已积累结构化题库的搜索系统，能先挖掘现有题库的监督信息，而非立即另造一套人工步骤标签。
- **直觉类比：** 解题时找到了正确作者但抄错作品，和从头找错人不应该得到完全相同的反馈。

## 知识地图

实体式合成问答及实体清单 → 同题多条搜索轨迹 → 字符串匹配 → 同题归一化 → 错误轨迹部分奖励 → 组相对策略优化。

## 论文精读

### Why — 研究动机

结果奖励把同组所有错轨迹都记为失败，不能区分完全跑偏与接近答案的搜索；合成题原本包含的实体信息可以补足这部分反馈（PDF 第 4–5 页）。

### What — 核心方法

匹配率是轨迹思考文本中精确出现的题目实体占比。论文先观察它与最终正确率的关系，再将同题内归一化的匹配率用于错答的部分奖励。奖励细化的是整条轨迹，并非给每个搜索动作打分（PDF 第 4–5 页 §3.1–3.2）。

### How — 实现机制

1. 合成阶段保留每题真实实体；训练阶段在同题采样多条 ReAct 轨迹。
2. 对思考文本做实体全短语匹配；将命中比率除以同题组最高值，最高值为零时归一化结果也为零。
3. 答对得满分；正常错答得由权重缩放后的归一化匹配奖励；格式或超长等错误得零。用这些整轨奖励计算组相对优势（PDF 第 4–5 页式 1–5）。

### So What — 实验与证据

| 环境／基准 | GRPO → E-GRPO | 定位 |
|---|---|---|
| Local-7B，同在本地评测七个 QA 基准 | 平均 Pass@1 61.4 → 64.2 | PDF 第 7 页表 1、第 8 页正文 |
| Web-7B，BrowseComp | Pass@1 6.3 → 9.3，Pass@3 11.7 → 16.1 | PDF 第 8 页表 2 |

Pass@1 看一次尝试正确率；Pass@3 关注三次尝试中是否出现正确答案，不代表系统能无误地选出该答案。

### Now What — 对项目的启发

**我的判断：** 训练数据应保存实体和支持来源；验收时另测“只复述实体但关系错误”的轨迹，防止策略学会刷中间奖励。

## 术语词典

- **Near-miss：** 最终答案不对，但轨迹包含部分目标实体的样本。
- **组相对优势：** 将同题不同采样的奖励放在一起比较，形成策略更新信号。

## 批判性评估

**我的判断：** 字符串出现被当作进展代理，无法区分找到证据、凭记忆提及和纯粹堆词；别名又可能造成漏记。实体命中与正确的相关性不证明命中就是推理原因。可对比精确匹配、别名归一化和必须匹配证据片段的奖励，按实体覆盖与关系正确分别审计。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1801a817e29e8e69711dd7935651691c-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
