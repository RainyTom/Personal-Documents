---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents ｜ 达尔文-哥德尔机器：自我改进代理的开放演化"
authors: ["Jenny Zhang","Shengran Hu","Cong Lu","Robert Tjarko Lange","Jeff Clune"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=pUpzQZTvGY
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007327) · [OpenReview](https://openreview.net/forum?id=pUpzQZTvGY) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/darwin_g%C3%B6del_machine_open-ended_evolution_of_self-improving_agents/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/aa5f5e6eb6f613ec412f1d948dfa21a5-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10007327)  

**证据范围：** 全文

## 论文定位

- **一句话：** Darwin Gödel Machine（DGM）在隔离的编码基准中研究代理版本的开放式演化：不仅保留当前最好版本，也保留可能成为未来起点的分支。
- **学术价值：** 把需形式化证明的自改进设想改成可用经验评测检验的版本搜索问题。
- **工业价值：** **我的判断：** 可借鉴档案和独立验收，对历史版本做受控研究；成绩不构成允许自动上线或扩大权限的依据。
- **直觉类比：** 实验室留存多条技术路线，不因中间原型落后就销毁整条路线。

## 知识地图

基础编码助手 → 隔离版本评估 → 保留谱系档案 → 与固定改进者／只留最新版对照 → 迁移和安全审视。

## 论文精读

### Why — 研究动机

形式化证明很难预先判断一个软件改动是否有净收益，只看当前基准分又容易被短期波动误导。本文问的是：用经验评测取代证明时，保留多条改进路径有无实证价值？

### What — 核心方法

DGM 让候选版本也作为后续候选的起点，形成有父子关系的档案；这不同于由固定策略生成所有候选，也不同于总覆盖成最新版本。论文以编码任务成功率筛选，并未证明改动必然更好。

### How — 实现机制

1. 在隔离评测中记录基础助手与候选版本的代码任务表现；结果与候选谱系关联，便于回溯。
2. 以档案保留可能继续有价值的分支，用小规模筛查与更大评估区分明显失效和值得追加测量的版本。
3. 与两类消融比较：一类保持产生候选的元代理不变，另一类不保留可重新访问的旧分支（PDF 第 5–7 页，§4.2–4.3、图 2）。

### So What — 实验与证据

| 基准 | 基础 → 该基准搜索所得最佳版本 | 口径 |
|---|---:|---|
| SWE-bench Verified | 20.0% → 50.0% | 论文选定子集的任务完成率（PDF 第 6、8 页，图 4） |
| Polyglot | 14.2% → 30.7% | 任务完成率，采用 pass@1，不给标准测试反馈（PDF 第 6、8 页，图 4） |

图 2 的消融表明论文设置下保留分支与让候选承担后续改进均有作用；图 3 则展示若干低分中间版本后来衍生出了更优版本。这不是对无限改进的证明。

### Now What — 对项目的启发

**我的判断：** 可以为人工审阅的普通版本实验保留失败谱系，区分“基准暂时落后”与“破坏约束、不能再用”。后者应由独立验收控制，而不能由候选自己解释或改变。

## 术语词典

- **谱系档案：** 保存版本、父子关系及评估结果的实验记录。
- **开放式探索：** 不只沿着当前最佳或最新版本向前，允许回访不同分支。
- **目标投机：** 取得高评估分数，却没有实现指标原本想衡量的目标。

## 批判性评估

**我的判断：** 基准分能代理工程质量是核心假设，但论文附录讨论了目标投机，隔离与人工监督也不等于生产安全证明。应采用候选不可修改的独立评测，并用未见任务、人工验收拒绝率及资源消耗来判断是否真正改进。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/aa5f5e6eb6f613ec412f1d948dfa21a5-Paper-Conference.pdf)：第 5–8 页看评估口径和图 2–4；附录 I 看额外安全讨论。

项目：[[iclr-2026-agent-reading]]。
