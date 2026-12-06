---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Aria: an Agent for Retrieval and Iterative Auto-Formalization via Dependency Graph ｜ Aria：基于依赖图的可检索与迭代自动形式化代理"
authors: ["Hanyu Wang","Ruohan Xie","Yutong Wang","Guoxiong Gao","XintaoYu","Bin Dong"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=CPxZClPMiy
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Aria: an Agent for Retrieval and Iterative Auto-Formalization via Dependency Graph

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010860) · [OpenReview](https://openreview.net/forum?id=CPxZClPMiy) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/aria_an_agent_for_retrieval_and_iterative_auto-formalization_via_dependency_grap/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/13d08d8dee96cacff8ccac07d512bf2e-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** Aria 用依赖图把自然语言定理陈述翻译成 Lean，并单独检查数学语义。 **学术价值：** 将定义缺失、编译失败和语义漂移分开处理。 **工业价值：** 对形式化规格及其人工审阅有架构参考价值。 **直觉类比：** 先找出所有术语及其定义依赖，再合成译稿，请第二人逐个核对术语，而不只查语法。

## 知识地图

非形式化陈述 → 自顶向下展开概念图 → 检索 Mathlib 锚定叶节点 → 自底向上合成 → Lean 编译与独立语义检查（PDF 第 4–6 页，图 1–2）。

## 论文精读

### Why — 研究动机

模型可能选错近义定义，或在缺少库定义时发明貌似合理的名称。即便 Lean 能接受一条陈述，它也可能表达了不同的数学命题。

### What — 核心方法

Aria 以概念依赖图协调「查库」与「新定义合成」；AriaScorer 取回正式定义供语义审查。评测对象是定理或猜想的陈述形式化，不是完成证明。

### How — 实现机制

1. 每个概念先经 LeanSearch 检索、由模型核对是否存在正确的 Mathlib 定义；找不到就继续拆解前置概念。
2. 从已锚定的依赖出发逐层生成定义，把编译报错交给模型修订，最终合成整条陈述。
3. AriaScorer 查阅实际 Lean 术语的定义，再与原文对照，识别编译无法发现的语义变化（§3.1–3.2）。

### So What — 实验与证据

表 1（PDF 第 7 页）区分编译成功率和最终准确率，后者在主基准还要求通过语义审查；猜想集由人工核对。

| 评测集 | Aria 编译率 | Aria 最终准确率 | 参照最终准确率 |
|---|---:|---:|---|
| ProofNet | 91.6% | 68.5% | Goedel-V2 pass@1：32.0% |
| FATE-X | 69.0% | 44.0% | Goedel-V2 pass@128：24.0% |
| 同调猜想集 | 未单列 | 42.9% | 表中其他方法：0% |

各系统的候选预算不同，不把这些结果解释为等算力收益；ProofNet 上编译与最终准确率的差异本身就是独立语义验收的理由。

### Now What — 对项目的启发

**我的判断：** 形式化工具应输出新增定义、依赖项及检索依据；人审优先检查易改变命题含义的假设、类型约束和量词，而不是只看编译日志。

## 术语词典

- **Lean / Mathlib：** 形式化语言及验证系统，以及用其编写的数学库。
- **概念依赖图：** 节点是待表达的数学概念，边指向概念定义所需的先决概念。

## 批判性评估

**我的判断：** 图方法依赖题意能分解成可锚定的前置概念；语义判分仍不是等价性的机器证明。可固定 Mathlib 版本，让专家盲审一组自然语言相近但量词、假设或类型不同的陈述，对照 AriaScorer 的误判并报告预算。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/13d08d8dee96cacff8ccac07d512bf2e-Paper-Conference.pdf)：图 1–2、表 1–2。

项目：[[iclr-2026-agent-reading]]。
