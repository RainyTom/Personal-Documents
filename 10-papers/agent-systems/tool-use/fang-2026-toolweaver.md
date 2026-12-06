---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ToolWeaver: Weaving Collaborative Semantics for Scalable Tool Use in Large Language Models ｜ ToolWeaver：为大型语言模型构建可扩展的工具使用协作语义"
authors: ["Bowen Fang","Wen Ye","Yunyue Su","Jinghao Zhang","Qiang Liu","Yesheng Liu","Xin Sun","Shu Wu","Jiabing Yang","Baole Wei","Liang Wang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Ge1DKuzWTO
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ToolWeaver: Weaving Collaborative Semantics for Scalable Tool Use in Large Language Models

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010472) · [OpenReview](https://openreview.net/forum?id=Ge1DKuzWTO) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/toolweaver_weaving_collaborative_semantics_for_scalable_tool_use_in_large_langua/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/92d3d2a9801211ca3693ccb2faa1316f-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：用可组合的层级代码代替一工具一 token。学术价值是让常配套的工具在表示中共享可学习成分；工程价值是为更大的目录减轻词表膨胀。像给馆藏分配由多个符号构成的索书号，不另造一个汉字给每件藏品。

## 知识地图

工具说明和共同使用轨迹 → 协作感知量化 → 层级代码 → 检索对齐 → 使用轨迹对齐 → 受限代码解码（图 1，§3）。

## 论文精读

### Why — 研究动机

只按工具描述排序可能忽视其组合；直接生成独立 ID 又使配套信息只能从稀疏的 ID 共现中学习。作者尝试把描述和共同使用写入同一代码。

### What — 核心方法

ToolWeaver 先得到文档语义向量，再用带协作约束的残差量化生成多级工具代码；不同工具可共享部分代码，而完整序列负责标识工具。

### How — 实现机制

1. 编码工具文档，依据共同使用信号引导残差量化，再处理代码冲突。
2. 先用查询—工具对教模型生成代码，再用完整交互轨迹联合学习代码、参数及答复。
3. 工具选择时用合法代码的前缀树约束搜索；约束不施加给其他文本生成（PDF 第 4–6 页，§3）。

### So What — 实验与证据

在 ToolBench 的 I3 多工具设置，作者复现的 ToolGen 与 ToolWeaver 的 NDCG@1 为 81.00 与 88.00（PDF 第 7 页表 1），表 2 的可解任务通过率 SoPR 为 36.34 与 52.19（PDF 第 8 页）。I2 的 SoPR 则为 45.13 与 44.03；因此端到端结果并非所有切分都领先。

### Now What — 对项目的启发

**我的判断：** 做目录评测时将候选首位命中与最终完成分开；尤其要测常一起用、但描述不像的工具是否更容易被同时找对。

## 术语词典

- **残差量化**：每一级量化前一级未能表示的部分。
- **Trie**：工具码前缀树，用于过滤非法后继符号。
- **NDCG@1**：只看第一候选的归一化排序得分。

## 批判性评估

**我的判断：** 共用信号假设历史协作可迁移，而目录换版本后，共现也可能只是旧流程偏好。可按时间划分训练与测试，评估工具替换后更新码本和模型所需成本，以及旧组合的退化。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/92d3d2a9801211ca3693ccb2faa1316f-Paper-Conference.pdf)：§3–4，图 1–2，表 1–2。

项目：[[iclr-2026-agent-reading]]。
