---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models ｜ 智能上下文工程：用于自我改进语言模型的动态上下文"
authors: ["Qizheng Zhang","Changran Hu","Shubhangi Upasani","Boyuan Ma","Fenglu Hong","Vamsidhar Kamanuru","Jay Rainton","Chen Wu","Mengmeng Ji","Hanchen Li","Urmish Thakker","James Zou","Kunle Olukotun"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=eC4ygDs02R
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008343) · [OpenReview](https://openreview.net/forum?id=eC4ygDs02R) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/agentic_context_engineering_evolving_contexts_for_self-improving_language_models/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/8a94ff6f922d995d7d3f4ebf4143e442-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：把上下文做成可逐条修改的策略手册，而非反复重写的整段提示。
- 学术价值：将生成、反思、整理分为可比较角色。
- **我的判断：** 适合需要追踪经验增删来源的系统。
- 类比：维护带变更历史的团队手册，不每次重写全部章。

## 知识地图

执行轨迹 → Generator／Reflector／Curator → 条目级增量更新 → 后续轨迹。

## 论文精读

### Why — 研究动机

面向短上下文的改写常优先删冗长细节；反复整段压缩后，有用的领域知识可能被逐次磨掉。

### What — 核心方法

ACE 把 playbook 结构化为条目，用局部 delta 更新积累经验，再以 grow-and-refine 控制冗余。

### How — 实现机制

Generator 生成任务轨迹；Reflector 根据反馈提炼经验与陷阱；Curator 生成条目级更新并合并到手册，而不是重新生成全部上下文（PDF 第 4 页图 4、第 5 页 §3.1–3.2）。

### So What — 实验与证据

AppWorld 在线适配、DeepSeek-V3.1-671B、反思器无真实标签：ReAct + DC (CU) 总体平均 51.9，ReAct + ACE 为 59.5（PDF 第 7 页表 1；指标是同表任务/场景通过率汇总）。金融任务缺少可靠反馈时呈现不同权衡（第 8 页表 2）。

### Now What — 对项目的启发

**我的判断：** 给每条经验保存触发条件和失败反例；先离线回放验证，再让它参与在线适配。

## 术语词典

- Delta update：局部新增或修订条目。
- Context collapse：迭代重写导致上下文失去原细节。

## 批判性评估

**我的判断：** 假设执行反馈足以识别有用策略。部分成功或工具偶发故障可能催生错误通则；可注入可控噪声并统计手册撤回率、任务成功率和新增冗余。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/8a94ff6f922d995d7d3f4ebf4143e442-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10008343)

项目：[[iclr-2026-agent-reading]]。
