---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs ｜ 深度无知：通过筛选预训练数据为开放权重大语言模型构建可抵御篡改的安全保障"
authors: ["Kyle O'Brien","Stephen Casper","Quentin Gregory Anthony","Tomek Korbak","Robert Kirk","Xander Davies","Ishan Mishra","Geoffrey Irving","Yarin Gal","Stella Biderman"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=xcf0QcTcGS
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006630) · [OpenReview](https://openreview.net/forum?id=xcf0QcTcGS) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/deep_ignorance_filtering_pretraining_data_builds_tamper-resistant_safeguards_int/)

**英文题名：** Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/3bf80b34f731313b8292f4578e820c90-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3bf80b34f731313b8292f4578e820c90-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 预训练数据治理可作为开放权重安全的第一层，但不能替代上下文与工具权限管理。

**学术价值：** 区分知识习得、知识调用与拒答。**工业价值：** 帮助组织制定权重发布的防御验证范围。**直觉类比：** 教材没收录某一章，不意味着考试中给了材料也不会答。

## 知识地图

语料治理 → 学习分布 → 闭卷与开卷代理指标 → 叠加防御与失效边界。

## 论文精读

### Why — 研究动机

开放权重允许模型被重新调整，仅用后训练抑制回答不一定能在模型变化后保持，因而研究将安全控制向上游前移。

### What — 核心方法

比较定向预训练过滤、不过滤基线与表示层干预（Circuit-Breaking），分开检查通用能力和受限主题代理指标。

### How — 实现机制

第 3 节：分别训练对照模型；用不同题型检查目标知识是否内化；再比较模型变化及提供外部资料时的残余能力。不复述受限材料、筛选实现或压力测试复现细节。

### So What — 实验与证据

PDF 第 6–8 页图 3–6：过滤下的闭卷代理指标低于未过滤基线，但不同题型下与表示层防护的相对结果并不一致。向上下文提供相关材料后，过滤模型仍能在开卷知识题上表现良好；论文所测组合压力下，没有一种防御保住这一边界（图 6）。

### Now What — 对项目的启发

**我的判断：** 分开验收权重内化风险、检索读取权限与外部动作；对发布工件做分层审查，不用闭卷得分替代部署风险判断。

## 术语词典

- **闭卷／开卷测试**：分别不提供或提供与答案相关的上下文，用于区分记忆和即时读取。
- **Circuit-Breaking**：一种表示层安全干预。

## 批判性评估

**我的判断：** 论文假设知识问答可作为能力风险的代理；答题表现不等同真实危害，结果也不能外推到任意训练规模。可让独立团队用无害替代主题评估误过滤、领域可用性与受控检索下的剩余风险。

## 参考资料

- Kyle O'Brien、Stephen Casper、Quentin Gregory Anthony、Tomek Korbak、Robert Kirk、Xander Davies、Ishan Mishra、Geoffrey Irving、Yarin Gal、Stella Biderman，Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/3bf80b34f731313b8292f4578e820c90-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
