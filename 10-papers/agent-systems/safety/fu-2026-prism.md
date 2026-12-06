---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "PRISM: Festina Lente Proactivity—Risk-Sensitive, Uncertainty-Aware Deliberation for Proactive Agents ｜ PRISM：快速反应主动决策——面向主动代理的风险敏感与不确定性意识审议方法"
authors: ["Yuxuan Fu","Xiaoyu Tan","Teqi Hao","Chen Zhan","Xihe Qiu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=rH6IsmeJrv
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# PRISM: Festina Lente Proactivity—Risk-Sensitive, Uncertainty-Aware Deliberation for Proactive Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007161) · [OpenReview](https://openreview.net/forum?id=rH6IsmeJrv) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/prism_festina_lente_proactivityrisk-sensitive_uncertainty-aware_deliberation_for/)

**英文题名：** PRISM: Festina Lente Proactivity—Risk-Sensitive, Uncertainty-Aware Deliberation for Proactive Agents  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba1293b663ddd4a29c6854e4d3bf766a-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ba1293b663ddd4a29c6854e4d3bf766a-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 同时估计用户需要帮助和愿意接受帮助，再决定要不要打断。

**学术价值：** 把主动服务转成成本敏感的选择性决策。**工业价值：** 让误报负担成为可调变量。**直觉类比：** 看到访客犹豫，不必立刻上前；必要时问一句是否需要帮忙。

## 知识地图

上下文 → 需求概率、接受概率 → 成本阈值 → 快判或慢判 → 提议或沉默。

## 论文精读

### Why — 研究动机

主动性不等于多干预；对用户没有价值的提示也会消耗注意力，而一律长推理会额外增加计算。

### What — 核心方法

PRISM 用非对称成本设置决策边界，仅在接受概率接近门槛时启用慢推理；用 Decision-Consistent Curation 筛选与决策目标一致的教师样本。

### How — 实现机制

第 4 页图 2：先估计需求和接受概率，再由需求和成本设置接受门槛；对明确样本快速决策，对边界样本补充推理后决定是否干预。

### So What — 实验与证据

PDF 第 6 页表 1，人类专家协议：PRISM 与教师 DeepSeek-R1 的召回率为 99.41% 对 99.05%，精确率为 74.01% 对 70.03%，论文表列 False-Alarm 为 25.91% 对 29.70%。精确率考察提出的干预有多少符合判定，召回率考察应干预时捕捉了多少；不要把该表误报列解释成所有负例上的 FPR。

### Now What — 对项目的启发

**我的判断：** 每个场景分别设误打扰成本与漏帮成本，维护需求、接受概率的校准报告；把高后果操作的授权检查留在门控之外。

## 术语词典

- **校准**：分数对应可观察的事件频率。
- **Slow-on-margin**：只有接近门槛的样本才使用更重的推理。

## 批判性评估

**我的判断：** 门控假设接受概率在目标人群中可校准；离线裁判无法替代用户长期接受度。可用低风险提示做受控线上比较，按群体报告实际接受率、取消率和延迟。

## 参考资料

- Yuxuan Fu、Xiaoyu Tan、Teqi Hao、Chen Zhan、Xihe Qiu，PRISM: Festina Lente Proactivity—Risk-Sensitive, Uncertainty-Aware Deliberation for Proactive Agents，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/ba1293b663ddd4a29c6854e4d3bf766a-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
