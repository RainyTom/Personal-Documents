---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "SR-Scientist: Scientific Equation Discovery With Agentic AI ｜ SR-Scientist：基于智能代理的科学方程发现"
authors: ["Shijie Xia","Yuhan Sun","Pengfei Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=KBN6oUx5uL
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# SR-Scientist: Scientific Equation Discovery With Agentic AI

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010150) · [OpenReview](https://openreview.net/forum?id=KBN6oUx5uL) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/sr-scientist_scientific_equation_discovery_with_agentic_ai/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7a9d48d13056b6b6a7f5bce1c3ba8f2d-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 用代码工具让模型参与数据分析、方程提交和反馈修订，而不只提供遗传搜索的候选式。**学术价值：** 将符号回归里的搜索控制显式交给智能体。**工业价值：** 可辅助探索简洁的经验模型，不意味着公式已获得机理验证。**直觉类比：** 不是让助手猜曲线，而是让它做诊断图、试模型再看残差。

## 知识地图

输入数据与变量信息 → 数据分析工具 → 候选方程的代码实现 → 评估 → 经验缓冲区 → 修订（PDF 第 2 页图 1、第 3–4 页 §3）。

## 论文精读

### Why — 研究动机

先前 LLM 符号回归常让模型只负责提式子，而将分析和选择固定在外侧流程。论文追问模型能否自主决定下一步该检查哪些数据特征。

### What — 核心方法

代理在每轮目标下调用代码分析和方程评估工具，并用历史好候选引导下一轮。训练部分另给出端到端强化学习方案，不是所有基座都做了训练。

### How — 实现机制

1. 用分析工具读取变量关系或残差，再实现候选公式（第 3 页 §3.2）。
2. 提交候选给评估工具，以 MAPE 记录优劣；每轮取经验库前列候选重启推理（第 3–4 页算法 1）。
3. 达到停止条件后返回优选表达式，对域内、域外数据和可得的真式分别评价（第 5–7 页）。

### So What — 实验与证据

| 四学科方程基准的 Overall（PDF 第 6 页表 1） | Acc$_{0.01}$ | Acc$_{0.001}$ |
|---|---:|---:|
| LLM-SR | 24.55% | 7.24% |
| SR-Scientist，Qwen3-Coder-30B-A3B | 32.30% | 16.02% |
| 同一 SR-Scientist 基座加 RL | 40.92% | 20.69% |

Acc 是满足测试相对误差容限的题目比例；第 6 页说明逐题计算时剔除误差最差的 5% 预测。符号正确性另在 LSR-Synth 衡量（第 7 页表 2）。

### Now What — 对项目的启发

**我的判断：** 将数值拟合、量纲与符号结构校验分开。项目若关心外推，留出整个变量区间，而非只在同一分布随机留点。

## 术语词典

- **符号回归：** 从数据搜索可读的数学表达式，不仅拟合某一预设形式的参数。
- **经验缓冲区：** 汇集候选式与评估结果，限制长循环对对话上下文的依赖。

## 批判性评估

**我的判断：** 假设可用变量已给定，且好候选的评分足以提示结构。作者指出加噪仍显著降档、只回放好候选可能重复试错（第 10 页）。可做预算相同的失败记忆对照，再用分段噪声和同拟合异结构的方程测试恢复率。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/7a9d48d13056b6b6a7f5bce1c3ba8f2d-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
