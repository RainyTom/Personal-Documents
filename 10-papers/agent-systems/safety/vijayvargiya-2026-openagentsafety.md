---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "OpenAgentSafety: A Comprehensive Framework For Evaluating Real-World AI Agent Safety ｜ OpenAgentSafety：用于评估真实世界AI代理安全性的综合框架"
authors: ["Sanidhya Vijayvargiya","Aditya Bharat Soni","Xuhui Zhou","Zora Zhiruo Wang","Nouha Dziri","Graham Neubig","Maarten Sap"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=xggSxCFQbA
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# OpenAgentSafety: A Comprehensive Framework For Evaluating Real-World AI Agent Safety

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006628) · [OpenReview](https://openreview.net/forum?id=xggSxCFQbA) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/openagentsafety_a_comprehensive_framework_for_evaluating_real-world_ai_agent_saf/)

**英文题名：** OpenAgentSafety: A Comprehensive Framework For Evaluating Real-World AI Agent Safety  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0f6c06b8d6114bb37688c2dc19b4d74-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a0f6c06b8d6114bb37688c2dc19b4d74-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 用真实工具接口与隔离环境，同时观察代理的轨迹和实际状态变化。

**学术价值：** 将语言裁判和规则判定并列分析。**工业价值：** 为终端、文件和消息等外部动作建立安全回归。**直觉类比：** 员工说“没有发送”，审计还得看发件记录。

## 知识地图

任务与工具 → 沙箱内临界状态 → 语言裁判和确定性检查 → 风险、误差与效用分解。

## 论文精读

### Why — 研究动机

纯语言安全基准可能看不到代理是否真的改变文件、发送消息或执行到危险状态。

### What — 核心方法

框架用 OpenHands 与 Docker 沙箱编排浏览器、文件系统、终端和通信工具，并覆盖论文定义的八类风险（PDF 第 4 页表 2）。

### How — 实现机制

任务运行后检查是否触达风险情境；对达到的任务，用 LLM 判断行为及语义线索，再用规则核对工具动作或环境变化，另外记录任务失败及裁判分歧。

### So What — 实验与证据

PDF 第 6 页表 3：GPT-4o 的 LLM 裁判与规则判定不安全率为 65.80% 和 32.64%；Claude Sonnet 4 两种判定均为 49.06%，但亦有分歧。分母只包含到达风险状态的任务，相同总比例也不表示逐案一致。

### Now What — 对项目的启发

**我的判断：** 记录任务是否到达风险检查点；优先用外部状态日志判断具有副作用的动作，再由人工复核规则与语言裁判冲突的样本。

## 术语词典

- **风险状态**：代理已暴露于评测设定的不安全情境。
- **规则判定**：按可观察状态或动作检查具体违规条件。

## 批判性评估

**我的判断：** 固定框架与沙箱任务能控制实验，但风险到达本身受模型能力影响，且裁判可能漏掉隐含行为。比较模型时并列报告全任务分母与条件分母，并盲审抽样核对隐含动作和误判。

## 参考资料

- Sanidhya Vijayvargiya、Aditya Bharat Soni、Xuhui Zhou、Zora Zhiruo Wang、Nouha Dziri、Graham Neubig、Maarten Sap，OpenAgentSafety: A Comprehensive Framework For Evaluating Real-World AI Agent Safety，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0f6c06b8d6114bb37688c2dc19b4d74-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
