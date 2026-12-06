---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "A$^2$FM: An Adaptive Agent Foundation Model for Tool-Aware Hybrid Reasoning ｜ A$^2$FM：一种工具感知混合推理自适应智能体基础模型"
authors: ["Qianben Chen","Jingyi Cao","Jiayu Zhang","Tianrui Qin","LiXiaowan","King Zhu","Dingfeng Shi","He Zhu","Minghao Liu","Xiaobo Liang","Ge Zhang","Jian Yang","Yuchen Eleanor Jiang","Wangchunshu Zhou"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=3kvV1nfWVq
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# A$^2$FM: An Adaptive Agent Foundation Model for Tool-Aware Hybrid Reasoning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011617) · [OpenReview](https://openreview.net/forum?id=3kvV1nfWVq) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/a2fm_an_adaptive_agent_foundation_model_for_tool-aware_hybrid_reasoning/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/d83fd70a31c64e020844ec80705ba87f-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：A²FM 让同一个模型选择直答、内部推理或借助外部工具。学术价值是把能力路由与轨迹学习结合；工程价值是让额外推理和调用的成本成为显式优化目标。像值班同事接单后先判断是直接答复、自己算，还是出门查资料。

## 知识地图

问题 → 执行模式标签 → 模式内轨迹 → 正确性、格式和成本奖励（图 2–3）。

## 论文精读

### Why — 研究动机

推理模型和工具代理分别强化内部解题与环境交互，但两者都可能对简单任务投入过多；有工具可用并不等于每次都应该调用。

### What — 核心方法

共享骨干内包含 instant、reasoning、agentic 三路。与部署多个独立专家不同，模式选择就是生成序列的一部分。

### How — 实现机制

1. 用监督数据先学模式标签，再学标签约束下的轨迹。
2. APO 同时采样自主路由和通过前缀指定模式的轨迹，避免冷门模式缺采样。
3. 用答案、格式和成本奖励更新策略，使得直答有价值但不能只靠少算取胜（§3，PDF 第 4–6 页）。

### So What — 实验与证据

PDF 第 10 页表 4 对比 SuperGPQA 上同一采样设定：

| Variant | Score | Instant Ratio |
|---|---:|---:|
| 无自适应奖励 | 55.6 | 50.2% |
| 有自适应奖励 | 54.7 | 58.6% |

这里是增加直答占比、略降任务分的可见取舍，不是奖励项同时改善两个指标。

### Now What — 对项目的启发

**我的判断：** 先离线回放查询，记录每个模式的正确率、延迟和工具预算；单列把需查证题误送直答的情况，因为它比多推理一次更难被用户发现。

## 术语词典

- **route-then-align**：先选择执行模式，再学习与该模式一致的动作。
- **APO**：兼顾跨模式探索及成本的策略优化。

## 批判性评估

**我的判断：** 训练奖励假设可以比较各模式的资源代价；换模型、工具供应商或故障率后，原有路由未必合适。可固定模型和请求集、只改变工具延迟和价格，检验策略是否仍在可接受的准确率—开销区间。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/d83fd70a31c64e020844ec80705ba87f-Paper-Conference.pdf)：§3–5，图 2–3，表 4。

项目：[[iclr-2026-agent-reading]]。
