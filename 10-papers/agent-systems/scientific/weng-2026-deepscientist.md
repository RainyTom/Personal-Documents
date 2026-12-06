---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively ｜ DeepScientist：逐步推进前沿科学发现"
authors: ["Yixuan Weng","Minjun Zhu","Qiujie Xie","QiYao Sun","Zhen Lin","Sifan Liu","Yue Zhang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=cZFgsLq8Gs
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008492) · [OpenReview](https://openreview.net/forum?id=cZFgsLq8Gs) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/deepscientist_advancing_frontier-pushing_scientific_findings_progressively/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4f64494ecc3442f1c9261baa036378bc-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 给定人设立的研究目标，系统用累计发现记忆反复提出、筛选、验证假设。**学术价值：** 将长期研究组织成带高成本验证的优化过程。**工业价值：** 可借鉴其研发记录和预算分配设计，不宜把该系统当通用研究替代品。**直觉类比：** 实验室的组会不仅听新想法，也要翻出相似失败。

## 知识地图

候选假设 → 低成本评分 → 平衡探索与利用的采集函数 → 实验验证 → Findings Memory 更新（PDF 第 4 页图 2）。

## 论文精读

### Why — 研究动机

生成原创点子与持续推进指定问题不同。缺乏跨轮记忆时，无效思路可能重复出现，表现好的局部方向也未必得到后续检验。

### What — 核心方法

作者把过程写成贝叶斯优化问题：语言模型作为代理评价器，以旧实验为上下文估计效用、质量和探索价值，而实际评估仍交由实验。

### How — 实现机制

1. 从已有发现中检索相关成功和失败并生成新的 Idea Findings（第 4 页）。
2. 用低成本代理生成结构化评分；以上置信界风格的加权规则挑选昂贵实验（第 4–5 页）。
3. 记录执行结果，把经验证和未验证的发现区分维护，供后续构思查阅。

### So What — 实验与证据

| 任务 | 论文指定基线与结果 | 出处 |
|---|---|---|
| Who&When 智能体错误归因，算法生成子集 | All at Once + GPT-OSS-120B 16.67，A2P 47.46（论文报告的 performance score） | PDF 第 6 页图 3(b) |
| MBPP 推理加速，解码吞吐 | Token Recycling 190.25，ACRA 193.90 token/s | 第 5 页表 1、第 6 页图 3(c) 及正文 |

论文另报告 RAID 文本检测的时延—性能曲线（第 6 页图 3(d)）；它不能同归因分数或吞吐量合并为一个提升。人工评审的对象是生成论文而不是全体实验（第 7 页表 3）。

### Now What — 对项目的启发

**我的判断：** 最先复用的可以是发现账本：登记验证前的预期、结果、复现实验和失败原因。预算按同一评估口径分配，不能只给最终跑赢的点子算账。

## 术语词典

- **Findings Memory：** 累积未验证想法和实验发现的记录库。
- **采集函数：** 根据代理评分选择下一项真实实验的规则。

## 批判性评估

**我的判断：** 假设是明确而稳定的任务指标值得长期优化。第 5–7 页的达标结果不等于同算力、同起点时代理优于人工团队，也未排除对固定评测集的适配。值得做等预算、等基模型的记忆与随机选案对照，并使用未见任务和冻结测试集验收。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/4f64494ecc3442f1c9261baa036378bc-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
