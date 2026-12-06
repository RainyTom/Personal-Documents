---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "NetArena: Dynamic Benchmarks for AI Agents in Network Automation ｜ NetArena：网络自动化中AI代理的动态基准测试"
authors: ["Yajie Zhou","Jiajun Ruan","Eric S. Wang","Sadjad Fouladi","Francis Y. Yan","Kevin Hsieh","Zaoxing Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=BPVPOtzoOz
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# NetArena: Dynamic Benchmarks for AI Agents in Network Automation

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010955) · [OpenReview](https://openreview.net/forum?id=BPVPOtzoOz) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/netarena_dynamic_benchmarks_for_ai_agents_in_network_automation/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/c4e380fb74dec9da9c7212e834657aa9-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 以状态转换生成动态运维题，在隔离仿真中分别测量任务正确性、变更安全与耗时。**学术价值：** 让代理比较随样本规模和任务复杂度变化可见。**工业价值：** 可用于防御性运维助手的上线前风险演练。**直觉类比：** 恢复服务是终点，沿途有没有误伤其他服务也要查。

## 知识地图

应用状态和操作抽象 → 动态生成任务与判据 → 隔离执行 → 按正确性、安全与时延归档（PDF 第 2 页图 1、第 4–6 页 §3）。

## 论文精读

### Why — 研究动机

公开固定题集容易重复，样本较少时排名也可能不稳。只看最终恢复会漏掉过程中的不必要变更与可用性损失。

### What — 核心方法

NetArena 将容量规划、路由运维和微服务策略抽象成状态、原子操作与执行规则，用统一接口描述不同类型的运维目标。

### How — 实现机制

1. 为应用定义可见状态、允许的操作及约束（第 4–5 页）。
2. 生成目标状态型任务或故障恢复型任务；恢复以健康目标判定，不强求唯一操作序列（第 5 页）。
3. 在隔离环境中判定最终结果与逐步安全性，按复杂度和操作类型拆分统计（第 5–8 页）。

### So What — 实验与证据

| 同一容量规划应用的比较 | 观察 |
|---|---|
| CP:100 | GPT+ReAct 与 QWen+CoT、QWen+Fewshot 的区间重叠均超过 50% |
| CP:5000 | 同一比较中的区间重叠消失 |

出处：PDF 第 6–7 页 §4.1、图 3(a,d)。区间描述评估统计不确定性，不是任务正确率。图 3(c,f) 还展示微服务设置扩大样本后可分辨出不同变更安全率。

### Now What — 对项目的启发

**我的判断：** 发布门槛应将变更安全设为独立条件。优先用只读诊断和隔离演练评估风险，保存可人工复核的状态差异；仿真通过不自动授予生产写权限。

## 术语词典

- **正确性：** 运行结束是否达到规定目标。
- **变更安全：** 操作中是否守住权限、可用性或任务范围等约束。
- **动态基准：** 由题目生成器按状态和目标采样，不限于固定题集。

## 批判性评估

**我的判断：** 假设生成器覆盖生产中重要的状态及约束。扩大同一生成器样本只能降低对该分布的统计误差，不能证明迁移到现实（第 10 页 §5.3）。可冻结模型后在未见拓扑和脱敏事故回放上验证，再报告副作用与人工接管。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c4e380fb74dec9da9c7212e834657aa9-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
