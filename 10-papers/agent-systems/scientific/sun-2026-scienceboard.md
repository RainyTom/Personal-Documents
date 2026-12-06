---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ScienceBoard: Evaluating Multimodal Autonomous Agents in Realistic Scientific Workflows ｜ ScienceBoard：评估多模态自主智能体在真实科学工作流中的表现"
authors: ["Qiushi Sun","Zhoumianze Liu","Chang Ma","Zichen Ding","Fangzhi Xu","Zhangyue Yin","Haiteng Zhao","Zhenyu Wu","Kanzhi Cheng","Zhaoyang Liu","Jianing Wang","Qintong Li","Xiangru Tang","Tianbao Xie","Xiachong Feng","Xiang Li","Ben Kao","Wenhai Wang","Biqing Qi","Lingpeng Kong","Zhiyong Wu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=bJvwJahJeF
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ScienceBoard: Evaluating Multimodal Autonomous Agents in Realistic Scientific Workflows

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008621) · [OpenReview](https://openreview.net/forum?id=bJvwJahJeF) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scienceboard_evaluating_multimodal_autonomous_agents_in_realistic_scientific_wor/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/7a9745f251508a053425a256490b0665-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** ScienceBoard 把专业科学软件放进可重置的评测环境，检查代理能否产出可验收结果。 **学术价值：** 把科学软件操作与纯文本答题分开测。 **工业价值：** 适合参考其验收设计，为内部科研工具助手做上线前评估。 **直觉类比：** 不让考生口述怎么画图，而让他提交能检查的图和结果文件。

## 知识地图

专家任务与参考操作 → 软件环境及观测接口 → GUI/CLI 动作序列 → 对文件、数值或应用状态执行评估（§3–5）。

## 论文精读

### Why — 研究动机

知道一个分析概念，并不等于能在专业软件中选择正确对象、协调多步交互并持久化结果。面向真实操作的基准要同时测领域理解、交互和结果验证。

### What — 核心方法

作者将专业应用部署在虚拟环境，组织人工设计与复核的任务，覆盖代数、GIS、天文、形式证明等领域。任务不要求复刻唯一操作路径，重点是产物或状态满足验收规则。

### How — 实现机制

1. 提供任务指令和初始化环境，允许代理在对应场景使用 GUI、CLI 或两者。
2. 对照不同观测形式：截图、无障碍树、二者合并与带编号区域的截图。
3. 按产物编写精确匹配或允许数值区间的评估器，由不同标注者在独立虚拟机交叉验证（PDF 第 5、7、8 页）。

### So What — 实验与证据

表 2（PDF 第 7 页）包含 169 项任务、6 个领域，其中 38 项为 GUI、33 项为 CLI、98 项支持二者。表 3（PDF 第 9 页）以任务通过验收计成功：GPT-5 在仅截图条件下 Overall 为 9.20%；同观察条件下 GPT-5.5 为 18.31%，其 GIS 为 11.76%、文档任务为 25.00%。这些数值衡量基准中的软件工作流完成度，不衡量独立科研发现。

### Now What — 对项目的启发

**我的判断：** 先选无敏感风险的制图、数据汇总与报告生产任务，保存输入快照、应用版本和产物验证器，不用主观评价代替文件验收。

## 术语词典

- **a11ytree：** 系统暴露的无障碍元素及属性树，可为界面理解提供结构化文本。
- **Set-of-Marks：** 给截图中的候选区域加编号，帮助代理引用界面位置。

## 批判性评估

**我的判断：** 分领域比较假设任务难度和可用接口差异可被解释，但截图密度、软件易用性与学科知识同时变化。后续可选择数学绘图或公开地图的同一任务，构造 GUI/CLI 成对版本、固定预算，再用统一产物评分隔离接口因素。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/7a9745f251508a053425a256490b0665-Paper-Conference.pdf)：表 1–3、§5.2。

项目：[[iclr-2026-agent-reading]]。
