---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "EXP-Bench: Can AI Conduct AI Research Experiments? ｜ EXP-Bench：AI能否进行AI研究实验？"
authors: ["Patrick Tser Jern Kon","Qiuyi Ding","Jiachen Liu","Xinyi Zhu","Jingjia Peng","Jiarong Xing","Yibo Huang","Yiming Qiu","Jayanth Srinivasa","Myungjin Lee","Mosharaf Chowdhury","Matei Zaharia","Ang Chen"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=KjgyAm383Z
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# EXP-Bench: Can AI Conduct AI Research Experiments?

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010099) · [OpenReview](https://openreview.net/forum?id=KjgyAm383Z) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/exp-bench_can_ai_conduct_ai_research_experiments/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/c411f5b2d9c55f1685e72db224ad8b0e-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：把论文实验改造成从设计到结论的端到端任务。学术价值是把实验可信度拆解；实际可用于研究工程自动化的验收。类比：不只交代码，还要交实验设计、原始结果和解释。

## 知识地图

论文与公开仓库 → 抽取实验单元 → 部分起始代码与题目 → 设计、实现、执行、结论逐级评测（PDF pp. 3–7，图 2）。

## 论文精读

### Why — 研究动机

补全一个函数与做对整场实验不是一回事。程序可能跑完却缺少正确对照；漂亮的结论也可能没有日志支撑。

### What — 核心方法

给定研究问题、高层方法及不完整的起始代码，要求代理完成可以核查的原论文实验。基准从 NeurIPS 和 ICLR 2024 的 51 篇论文抽取任务（PDF p. 2）。

### How — 实现机制

1. 选取论文与公开仓库；2. 半自动抽取具体实验和依赖；3. 制作用于解题的 starter code 以及评分标准；4. 区别实验阶段质量、可执行性和最终联合通过（PDF pp. 4–7）。

### So What — 实验与证据

PDF p. 6 表 1 中，同为 OpenHands，Claude-3.7 Sonnet 的实现评分 I 为 35.0，o3-mini 为 20.3；加入可执行条件的全阶段通过率 All·E✓ 分别为 0.4% 和 0.5%（指标见 p. 7）。二者体现阶段分与联合通过是不同问题。

### Now What — 对项目的启发

**我的判断：** 验收执行代理时应绑定设计、运行日志与结论文档的版本；不允许仅凭一份写得完整的总结替代实验输出。

## 术语词典

- **Starter code**：保留任务所需部分接口的未完成起始代码。
- **All·E✓**：满足设计、实现、结论的联合通过条件且可执行。

## 批判性评估

**我的判断：** 关键假设是忠实复现抽取出的程序足以评估实验能力；它不能代表开放选题或替代实验设计能力（PDF p. 9）。可补充由盲评专家判定等效的多解任务，并把执行环境问题与科学设计失误分开。

## 参考资料

- [EXP-Bench: Can AI Conduct AI Research Experiments?：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c411f5b2d9c55f1685e72db224ad8b0e-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
