---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "TRAJECT-Bench:A Trajectory-Aware Benchmark for Evaluating Agentic Tool Use ｜ TRAJECT-Bench：用于评估智能工具使用的轨迹感知基准"
authors: ["Pengfei He","Zhenwei Dai","Bing He","Hui Liu","Xianfeng Tang","Hanqing Lu","Juanhui Li","Jiayuan Ding","Subhabrata Mukherjee","Suhang Wang","Yue Xing","Jiliang Tang","Benoit Dumoulin"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=TZWnWvsQ0X
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# TRAJECT-Bench:A Trajectory-Aware Benchmark for Evaluating Agentic Tool Use

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009304) · [OpenReview](https://openreview.net/forum?id=TZWnWvsQ0X) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/traject-bencha_trajectory-aware_benchmark_for_evaluating_agentic_tool_use/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/64ebb6617526d284ef623a6887d3e119-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：TRAJECT-Bench 在最终答案外记录选工具、传参和轨迹满足度。学术价值是按并行宽度与串行依赖诊断工具能力；工程价值是帮助定位检索、参数绑定和编排故障。像核对报销，不只看总额，还要看用了哪些凭证。

## 知识地图

可执行工具 → 并行任务或依赖链 → 直接查询 / 原生调用 / ReAct → 轨迹指标与答案指标（§3–4）。

## 论文精读

### Why — 研究动机

最终答案可能掩盖误选工具、参数碰巧正确或不必要调用；同样，路径看似合理也不保证最终汇总无误。

### What — 核心方法

按真实 API 风格组织工具，再合成不同结构的查询和参考轨迹。并行查询要求若干独立调用，串行查询要消费前一步得到的结果（图 1）。

### How — 实现机制

1. 策展各领域工具并基于其参数与依赖构造任务。
2. 给模型全量、同域或检索得到的目录；另评估多轮 ReAct 的静态与动态检索。
3. 分别匹配工具名、参考工具覆盖和参数，并用 LLM 评审轨迹是否满足任务及答案是否正确（PDF 第 5–6 页，§4.1）。

### So What — 实验与证据

PDF 第 8 页表 2，同域给工具、Claude-4 的简单并行任务与困难并行任务：工具名精确匹配 EM 从 0.846 到 0.445，参数匹配 Usage 从 0.839 到 0.794，最终答案准确率 Acc 从 0.905 到 0.517。这里比较题组难度，不是单独改变并行宽度的因果实验。

### Now What — 对项目的启发

**我的判断：** 按可用工具、参数有效性和依赖结构单列诊断；对于顺序无关的并行调用，设置交换顺序也应通过的回归任务。

## 术语词典

- **Inclusion**：预测轨迹覆盖了多少参考工具。
- **Traj-Satisfy**：LLM 评审预测轨迹能否解决该查询。

## 批判性评估

**我的判断：** 参考路径和评审器假设可辨别等价解、冗余调用与遗漏；工具替代或合法并行重排可能让精确匹配偏低。后续可对同一任务构造多条可执行等价路径，用确定性状态断言校准评审器。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/64ebb6617526d284ef623a6887d3e119-Paper-Conference.pdf)：§3–4，图 1–2，表 2–4。

项目：[[iclr-2026-agent-reading]]。
