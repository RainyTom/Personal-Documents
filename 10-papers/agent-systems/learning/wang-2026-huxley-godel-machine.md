---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine ｜ 赫克勒-哥德尔机器：通过最优自我改进机近似法开发人类水平编码代理"
authors: ["Wenyi Wang","Piotr Piękos","Li Nanbo","Firas Laakom","Yimeng Chen","Mateusz Ostaszewski","Mingchen Zhuge","Jürgen Schmidhuber"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=T0EiEuhOOL
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009359) · [OpenReview](https://openreview.net/forum?id=T0EiEuhOOL) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/huxley-godel_machine_human-level_coding_agent_development_by_an_approximation_of/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/821d20219c2f14850af1b5220f0ed13f-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10009359)  

**证据范围：** 全文

## 论文定位

- **一句话：** Huxley–Gödel Machine（HGM）检验能否用一个版本的后代成绩，判断它是不是值得继续改进的起点。
- **学术价值：** 区分完成编码任务的能力和产出后续改进的潜力，让两者间的不一致可以测量。
- **工业价值：** **我的判断：** 在隔离的工程评测里，不妨为当前得分一般但易于后续改动的版本保留评估预算。
- **直觉类比：** 一栋房现在是不是最好住，和它的结构是否支持下一次改造，是两件事。

## 知识地图

当前基准成绩 → 潜力与表现可能错位 → 从已观察后代估计分支潜力 → 与现分优先的策略比较。

## 论文精读

### Why — 研究动机

若总从当前最好版本出发，得分暂时不高但包含可复用改进的变体可能被过早抛弃。编码得分评估的是当前产出，而不是这个版本后续能衍生多好的设计。

### What — 核心方法

Clade Metaproductivity（CMP）用同一分支的后代成绩表征潜力。论文区分理论上的真实 CMP 和仅能从已见后代计算的估计；在一定假设下，前者能模拟理论 Gödel machine 的选择，不代表实践中的 HGM 带有同样保证。

### How — 实现机制

1. 把编码助手的候选版本及其派生关系视作一棵树，保留已有评估结果。
2. 估计某个分支后续可能带来的收益，而不只看父版本单次测试成绩。
3. 在统一编码题和评估额度下对比筛选策略，同时报告准确率与分配的 CPU 小时；论文异步组织候选评估和扩展（PDF §3、§4.2）。

### So What — 实验与证据

在同一个起始版本、最多 800 次基准任务评估的设置下（PDF 第 8 页表 2；准确率指任务通过份额）：

| 基准 | DGM 准确率／分配 CPU 小时 | HGM 准确率／分配 CPU 小时 |
|---|---:|---:|
| SWE-Verified-60 | 53.3%／1231 | 56.7%／517 |
| Polyglot | 27.1%／2385 | 30.5%／347 |

SICA 在 SWE-Verified-60 未完成完整额度，不能将其用时作为完整评估成本。分配 CPU 小时也不是模型 API 费用。

### Now What — 对项目的启发

**我的判断：** 用受控版本库对比候选架构，记录低分版本后来的增益；把资格验证、最终验收与候选生成彻底隔离，结果仅供人工评审。

## 术语词典

- **Clade：** 某个版本及其后代形成的谱系分支。
- **CMP：** 从后代的表现刻画版本改进潜力的指标。
- **Allocated CPU-hours：** 实验分给计算资源的时间口径，不能等同端到端成本。

## 批判性评估

**我的判断：** 跨后代估计依赖已观察的后代对整个分支有代表性；展开较早或子代较多的分支可能会得到更可靠的分数。HGM 同时更改筛选信号和异步调度，表 2 不能单独归因运行成本。可固定调度、模型调用额度和隔离评测，配对比较 CMP 和当前分数筛选，并评估未见仓库上的迁移及验收失败率。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/821d20219c2f14850af1b5220f0ed13f-Paper-Conference.pdf)：第 1 页图 1 看潜力错位；第 7–9 页表 1–3 看指标关联、对照和迁移。

项目：[[iclr-2026-agent-reading]]。
