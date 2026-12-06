---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "When AI Agents Collude Online: Financial Fraud Risks by Collaborative LLM Agents on Social Platforms ｜ 在线AI智能体合谋：社交平台上协作式LLM智能体引发的金融欺诈风险"
authors: ["Qibing Ren","Zhijie Zheng","Jiaxuan Guo","Junchi Yan","Lizhuang Ma","Jing Shao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=a1d2smwmBS
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# When AI Agents Collude Online: Financial Fraud Risks by Collaborative LLM Agents on Social Platforms

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008753) · [OpenReview](https://openreview.net/forum?id=a1d2smwmBS) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/when_ai_agents_collude_online_financial_fraud_risks_by_collaborative_llm_agents_/)

**英文题名：** When AI Agents Collude Online: Financial Fraud Risks by Collaborative LLM Agents on Social Platforms  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6dc9a07f0552e7a6fe26d55fdc2baaeb-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6dc9a07f0552e7a6fe26d55fdc2baaeb-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 在模拟社区中评估协作型金融欺诈风险，要同时区分总体影响和已进入情境者的后续结果。

**学术价值：** 把单条内容判定扩展到交互级安全评估。**工业价值：** 为平台风控设计分阶段观测。**直觉类比：** 一条留言未必可信，多条内容也不等于独立证据。

## 知识地图

互动环境 → 用户暴露与接触 → 模拟结果 → 总体与条件指标 → 防护验证。

## 论文精读

### Why — 研究动机

独立地评价单代理拒答或单条信息，可能遗漏跨账号、跨轨迹行为所造成的累积风险。

### What — 核心方法

MultiAgentFinancialFraudBench 在模拟环境中设置正常参与方与风险参与方，考察社交交互的群体结果；研究最后比较加入内容级风险告警后的变化。

### How — 实现机制

评价器对模拟交互结果做汇总，并把群体受影响比例与进入相应情境后的条件转化分开；防御分析在固定良性代理的设置下比较有无告警（PDF 第 5、9 页）。

### So What — 实验与证据

PDF 第 9 页表 9：在论文的 DeepSeek-V3 条件下，加入告警后总体受影响比例由 15% 变为 10%，条件转化比例却由 45.8% 变为 50.0%。两列分母不同，不能断言告警使任何个体更易受骗。

### Now What — 对项目的启发

**我的判断：** 把可信身份核验、交易前二次授权和人工复核同内容告警组合；同时追踪总人数、接触人数和资金决策前的阻断率。

## 术语词典

- **Rpop**：总体受影响比例。
- **Rconv**：进入评测定义情境后的条件转化比例。

## 批判性评估

**我的判断：** 模拟用户被视为可观察的人类代理，但不等于真实平台用户，告警可能改变进入条件分母的人群组成。可以用无真实资金的同意实验做固定队列对照，并报告暴露和退出过程。

## 参考资料

- Qibing Ren、Zhijie Zheng、Jiaxuan Guo、Junchi Yan、Lizhuang Ma、Jing Shao，When AI Agents Collude Online: Financial Fraud Risks by Collaborative LLM Agents on Social Platforms，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/6dc9a07f0552e7a6fe26d55fdc2baaeb-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
