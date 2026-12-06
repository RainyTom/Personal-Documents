---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Real-Time Reasoning Agents in Evolving Environments ｜ 动态环境中的实时推理代理"
authors: ["Yule Wen","Yixin Ye","Yanzhe Zhang","Diyi Yang","Hao Zhu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=n1AvXiU2lu
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Real-Time Reasoning Agents in Evolving Environments

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007516) · [OpenReview](https://openreview.net/forum?id=n1AvXiU2lu) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/real-time_reasoning_agents_in_evolving_environments/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ccbe16043125599293b01dd467c260f3-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10007516)  

**证据范围：** 全文

## 论文定位

- **一句话：** 用并行的规划与反应线程，让代理在世界继续变化时既能赶上时限，又不必放弃长程推理。
- **学术价值：** 将环境更新时间与任务认知负荷分开调节，暴露快反应和慢规划各自的失效条件。
- **工业价值：** **我的判断：** 对会不断更新的协同面板，可先让快线程维护状态与时限，让慢线程承担可撤回的建议。
- **直觉类比：** 副驾边画路线边报已确定的路况，司机不用等整条路线画好才绕开眼前障碍。

## 知识地图

时间驱动环境 → 环境更新／默认动作 → 双线程分配预算 → 用最新观察校正慢线程的中间产物 → 及时行动。

## 论文精读

### Why — 研究动机

回合制测试在模型思考时冻结世界，掩盖了推理结果可能过期的问题。现实类任务中，太慢的正确动作和及时但短视的动作都可能失败。

### What — 核心方法

Real-Time Reasoning Gym 用 Freeway、Snake 和 Overcooked 建模动态障碍、机会及队友。AgileThinker 不等规划完成才通信，而让反应线程参考仍在流式输出的中间推理。

### How — 实现机制

1. 环境按规定间隔更新；到时没有合法动作就使用环境默认动作。
2. 规划线程基于一个状态快照持续生成多步思路，不必每次环境更新都中断重来。
3. 反应线程读取当前观察与已经可用的规划内容，在更新窗内给出动作。反应线程的 token 预算影响两条线程能提供的信息量（PDF 第 3–5 页，图 2、4）。

### So What — 实验与证据

实际 API 计时实验使用 6 分钟的环境更新间隔，同表横向比较的是每个环境的分数而非毫秒反应能力（PDF 第 8 页表 2）：

| 环境 | Reactive (V3) | Planning (R1) | AgileThinker |
|---|---:|---:|---:|
| Freeway | 0.24 | 0.12 | 0.88 |
| Snake | 0.37 | 0.04 | 0.45 |
| Overcooked | 0.57 | 0.00 | 0.89 |

原始任务指标分别关联通关步数、碰撞前吃到的苹果数和协作完成订单数（第 3 页表 1），不宜跨环境直接比较表 2 的分数。

### Now What — 对项目的启发

**我的判断：** 给慢线程产物带上状态版本号，快线程只在现有状态仍支持该建议时引用。仪表盘除了最终成功，还应统计超时和引用过期建议。

## 术语词典

- **环境更新窗：** 两次推进环境状态之间，代理还能做决策的时段。
- **TPOT：** 生成每个输出 token 平均耗时，用于近似推理时间。
- **认知负荷：** 由任务地图、障碍密度或队友协调难度控制的规划挑战。

## 批判性评估

**我的判断：** 双线程依赖未完成的推理已含足够参考信息；如果状态突变快于规划信息变得可用的速度，引用反而可能引入过期判断。第 8 页实际 API 结果也未覆盖网络拥塞和更紧时限。后续应注入延迟抖动，比较有无状态版本对齐时的过期动作率与任务成绩。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ccbe16043125599293b01dd467c260f3-Paper-Conference.pdf)：第 3–5 页表 1、图 2 与图 4 看任务和调度；第 8 页表 2 看实际计时对照。

项目：[[iclr-2026-agent-reading]]。
