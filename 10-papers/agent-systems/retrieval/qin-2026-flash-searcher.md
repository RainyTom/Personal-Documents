---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Flash-Searcher: Fast and Effective Web Agents via DAG-Based Parallel Execution ｜ Flash-Searcher：快速有效的网页代理系统"
authors: ["Tianrui Qin","Qianben Chen","Sinuo Wang","He Xing","King Zhu","He Zhu","Dingfeng Shi","Xinxin Liu","Ge Zhang","Jiaheng Liu","Xitong Gao","Yuchen Eleanor Jiang","Wangchunshu Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=QuaJ6kJaBm
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Flash-Searcher: Fast and Effective Web Agents via DAG-Based Parallel Execution

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009545) · [OpenReview](https://openreview.net/forum?id=QuaJ6kJaBm) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/flash-searcher_fast_and_effective_web_agents_via_dag-based_parallel_execution/)

英文标题：Flash-Searcher: Fast and Effective Web Agents via DAG-Based Parallel Execution  
作者：Tianrui Qin、Qianben Chen、Sinuo Wang、Xinyu Yang、Kang Zhu、He Zhu、Dingfeng Shi、Xinxin Liu、Ge Zhang、Jiaheng Liu、Xitong Gao、Yuchen Eleanor Jiang、Wangchunshu Zhou  
会议：ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4a975de3dd9f9c06109e3015b51c587b-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** Flash-Searcher 用有向无环图显式表达子任务依赖，让确实独立的检索并发执行。
- **学术价值：** 将运行时的依赖调度与并行轨迹的训练迁移放在同一研究框架，但分别评估。
- **工业价值：** **我的判断：** 对需要同时核对多个信源的任务，图结构可让等待和失败归属到具体分支。
- **直觉类比：** 查三条互不依赖的政策可分头开工；只有拿齐政策依据，才能比较它们的适用范围。

## 知识地图

复杂问题 → 依赖图 → 就绪任务并发 → 回收中间摘要、更新图 → 汇总作答；另一路把图式推理轨迹用于训练单模型。

## 论文精读

### Why — 研究动机

串行链把彼此独立的查询也排成队；盲目并发则可能在上游实体还没确定时执行下游查询。论文要并行的是无依赖部分，而不是所有工具调用（PDF 第 1 页）。

### What — 核心方法

每个节点是一个子任务，边表示先后依赖。运行时依中间发现动态更新工作流，并在汇总模块整合各条证据路径；训练轨迹则用于移植这种推理习惯（PDF 第 1、3 页）。

### How — 实现机制

1. 将用户问题拆成子任务，标注输入依赖；没有未完成前驱的节点同时交给执行器。
2. 执行器搜索并回传结果，由摘要模块压缩分支产出；根据新发现调整后续图，仍保留必要的依赖顺序。
3. 汇合结果生成答案。作者另外筛选高质量并行推理轨迹做后训练；蒸馏模型的指标不能直接当作完整多 Agent 框架的指标（PDF 第 1、3、8 页）。

### So What — 实验与证据

以一次答对的 Pass@1 衡量，PDF 第 8 页表 1 在 Qwen-2.5-32B 分组给出的 Flash-Searcher 与 AFM-RL 分别为：BrowseComp 14.4 / 11.1，xbench-DeepSearch 63.0 / 58.0，GAIA 57.3 / 55.3。该表包含论文转引行，数字是表内参照，不是标准化延迟对照。

### Now What — 对项目的启发

**我的判断：** 从最粗粒度独立任务开始并发；保留工作量、关键路径和墙钟时间三套日志，别用“代理轮数下降”冒充端到端提速。

## 术语词典

- **DAG：** 无环依赖图；没有未完成前驱的节点可以启动。
- **关键路径：** 决定依赖调度下限的最长串行链，与总工具调用量不同。

## 批判性评估

**我的判断：** 依赖可以部分提前识别，是并行收益成立的前提；实体要逐步解歧的任务可能没有宽图。表 1 的正确率不能回答调度和摘要的净延迟，建议在同模型、同检索接口、同调用上限下，按图宽分桶比较串行、静态图和动态图，并分别报告 p95 墙钟延迟和调用总量。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4a975de3dd9f9c06109e3015b51c587b-Paper-Conference.pdf)。文中页码为 PDF 页码。

项目：[[iclr-2026-agent-reading]]。
