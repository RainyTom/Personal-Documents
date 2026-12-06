---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "CoDA: Agentic Systems for Collaborative Data Visualization ｜ CoDA：协作式数据可视化代理系统"
authors: ["Zichen Chen","Jiefeng Chen","Sercan O Arik","Misha Sra","Tomas Pfister","Jinsung Yoon"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=M4RKeHIAxw
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# CoDA: Agentic Systems for Collaborative Data Visualization

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009977) · [OpenReview](https://openreview.net/forum?id=M4RKeHIAxw) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/coda_agentic_systems_for_collaborative_data_visualization/)

**英文标题：** CoDA: Agentic Systems for Collaborative Data Visualization  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7bba023351f8262c22e3328e42645ec-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7bba023351f8262c22e3328e42645ec-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 将自然语言出图拆成理解数据、规划编码、调试和看图复核。

**学术价值：** 把运行可靠性与视觉语义分开度量。**工业价值：** 可用作多文件分析需求的出图初稿。**直觉类比：** 数据分析师、制图师与校对员共享同一张任务单。

## 知识地图

查询与多文件 → 数据摘要 → 数据到视觉通道映射 → 代码执行 → 成图反馈。

## 论文精读

### Why — 研究动机

能生成绘图库调用，不代表找对了文件、联对了字段，或把用户想比较的量放到了正确的轴上。多文件与迭代修改会把这些错误放大。

### What — 核心方法

CoDA 以共享中间产物连接专职代理，不让代码生成器独自承担整个分析链。

### How — 实现机制

Query Analyzer 维护全局待办，Data Processor 概括 schema 和统计量，VizMapping 决定编码与聚合；Search 与 Design Explorer 提供示例和设计，Code Generator 产出脚本，Debug Agent 处理运行错误，Visual Evaluator 看成图并给出修订意见（PDF 第 5 页表 1）。

### So What — 实验与证据

PDF 第 6–7 页、表 2：Gemini-2.5-Pro 的 CoDA 在 MatplotBench 上 EPR 99.0%、VSR 79.8%、OS 79.5%；在 Qwen Code Interpreter 上分别为 93.3%、95.4%、89.0%。EPR 只问代码是否成功执行；VSR 在成功案例内衡量成图质量；OS 在全体查询上联合代码和图形评分。

### Now What — 对项目的启发

建立分别负责数据口径和成图复核的状态，图形评分不能代替对 JOIN、过滤和单位的确定性核验。

## 术语词典

- **VizMapping：** 将分析意图映射到聚合、过滤与视觉编码。
- **条件成功率：** VSR 的分母只含可执行案例。

## 批判性评估

**我的判断：** 摘要保留了制图所需信息是重要假设；罕见类别或错误关联可能被摘要掩盖。PDF 第 9 页表 5 报告了推理开销，不能只用综合分决策。可追加含重复键与单位混杂的任务，检查错误能否被复核捕获，并在相同时间预算下比较。

## 参考资料

- [ICLR 2026 Proceedings：CoDA: Agentic Systems for Collaborative Data Visualization](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7bba023351f8262c22e3328e42645ec-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7bba023351f8262c22e3328e42645ec-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
