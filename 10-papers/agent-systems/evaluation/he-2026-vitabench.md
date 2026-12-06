---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "VitaBench: Benchmarking LLM Agents with Versatile Interactive Tasks in Real-world Applications ｜ VitaBench：基于真实应用场景的多功能交互式任务评估大型语言模型智能体"
authors: ["Wei He","Yueqing Sun","Hongyan Hao","Xueyuan Hao","Zhikang Xia","Qi GU","Hui Su","Xunliang Cai"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=rtcX9qOBaz
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# VitaBench: Benchmarking LLM Agents with Versatile Interactive Tasks in Real-world Applications

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007108) · [OpenReview](https://openreview.net/forum?id=rtcX9qOBaz) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/vitabench_benchmarking_llm_agents_with_versatile_interactive_tasks_in_real-world/)

**英文标题：** VitaBench: Benchmarking LLM Agents with Versatile Interactive Tasks in Real-world Applications



**证据范围：** 全文

## 论文定位

VitaBench 测代理能否和模拟用户协商，在外卖、到店、在线旅行服务之间完成复合任务。它把意图变化纳入验收，不只检查有没有调用正确接口。像为家人安排聚餐和行程：问清忌口只是开始，人数变化后还得让新方案符合所有剩余约束。

## 知识地图

真实请求提供素材，组合后进入受控服务模拟；用户模拟器推动多轮澄清和需求变化；滑窗评委核验对话、工具轨迹和关键状态。真实的是请求来源，不是生产系统上的交易结果。

## 论文精读

### Why — 研究动机

如果用户的真实偏好没有在首轮说全，固定提示下的工具正确率不足以代表代理能力。且推荐或规划可能完全不改数据库，终态匹配会漏判有效结果。

### What — 核心方法

以跨场景和单场景多轮任务对照，通过手工拆解的原子 rubric 统一判分；每条轨迹必须满足全部条目，允许不同解决路线。

### How — 实现机制

1. 组合真实用户请求，写出常规目标与需交互才能暴露的信息，配套模拟服务 API。
2. 由模拟用户与被测代理多轮互动；代理选择澄清、提出建议或调用服务。
3. 用重叠窗口分段读取轨迹，传递和维护各 rubric 的满足状态；后文推翻早先决定时撤销原有通过标记。
4. 区分平均单次成功率 Avg@4、四次至少一次成功的 Pass@4，以及四次均成功的 Pasŝ4（PDF pp.6–8，表 3、图 4）。

### So What — 实验与证据

| 评测对象 | 观察 | 定位 |
|---|---|---|
| 任务覆盖 | 66 个工具；100 个跨场景任务、300 个单场景任务 | PDF pp.1、5，表 2 |
| 跨场景端到端完成 | 最优 Avg@4 为 30.0%；不等于四次试验中任一次成功的概率 | PDF pp.7–8，表 3 |
| 判分可靠性 | 作者报告与人工核验 Cohen’s κ ≥ 0.81，不是用户模拟器也达到同一一致度 | PDF pp.6、8，§3.3、§5.1 |

### Now What — 对项目的启发

**我的判断：** 将“已确认的信息”“当前暂定方案”和“用户修改过的约束”存成不同状态；回归样例专测一项已满足条件被后续纠正时，系统是否会相应撤销或重算。

## 术语词典

- **原子 rubric：** 单项可独立检查的验收条件。
- **滑窗判分：** 分段处理长轨迹，同时保留跨段验收状态。

## 批判性评估

**我的判断：** 拆分规则假定原子条目可以覆盖有实质差别的完成方案。判分与人工的一致性不等于模拟用户代表真实用户，尤其是反复改口和信息披露节奏。可对同一批任务做真人与模拟用户配对试验，再让人工盲审核同一套 rubric，区分行为偏差与评委偏差。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/93fab021315170101c92e8330a56fbdb-Paper-Conference.pdf)；页码均指 PDF 页。

项目：[[iclr-2026-agent-reading]]。
