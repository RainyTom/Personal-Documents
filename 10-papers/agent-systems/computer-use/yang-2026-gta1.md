---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "GTA1: GUI Test-time Scaling Agent ｜ GTA1：GUI测试时间缩放代理"
authors: ["Yan Yang","Dongxu Li","Yutong Dai","Yuhao Yang","Ziyang Luo","Zirui Zhao","Zhiyuan Hu","JUNZHE HUANG","Amrita Saha","Zeyuan Chen","Ran Xu","Liyuan Pan","Caiming Xiong","Junnan Li"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=3VIPmz7iAi
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# GTA1: GUI Test-time Scaling Agent

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011639) · [OpenReview](https://openreview.net/forum?id=3VIPmz7iAi) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/gta1_gui_test-time_scaling_agent/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4fb7d5059cdbe2db2b62dcfe14caa658-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：多想几种操作、先选一个，再用专门模型定位坐标。学术价值是把推理时计算分配给候选采样与视觉定位；工业价值是按任务风险调节选动作的预算。像先确定要按哪个按钮，然后才定位按钮的中心。

## 知识地图

操作历史、截图、指令 → 多个候选 → 视觉裁判 → 坐标定位或直接执行。

## 论文精读

### Why — 研究动机

桌面操作有两类错误：语义上选错控件，以及选对控件却落点不准。只有单一提案时，高置信度也未必代表没有更好的动作。

### What — 核心方法

GTA1 把 Planner、Judge 和 Grounding 分离；推理时采样不同操作候选，坐标型动作由定位模型给出可执行位置（PDF 第 4 页图 2）。

### How — 实现机制

当前观察结合任务与轨迹进入规划器；多模态裁判选定候选；点击等需要坐标的操作另行定位，键盘等非坐标操作直接执行。论文还用强化学习训练不输出中间思维文本的定位模型（第 4 页图 2及方法节）。

### So What — 实验与证据

第 6–7 页表 1–3 用 ScreenSpot-Pro、ScreenSpot-V2 和 OSWorld-G 测坐标定位；第 6 页结果段报告 OSWorld-G 定位准确率 72.2%，不同于第 8 页表 4 以终态成功率衡量的桌面任务。第 9 页图 4 单独考察候选数 K。

### Now What — 对项目的启发

**我的判断：** 将候选预算优先用在可疑或不可逆的步骤，但对于不可逆操作，候选裁判只能提供判断信息，不能替代权限确认。

## 术语词典

Grounding：把动作指向的语义目标映射到可操作位置。Test-time scaling：在推理时投入额外计算以改善决策。

## 批判性评估

**我的判断：** 裁判得在候选中看到真正可行的动作；同一规划器重复采样可能产生高度相似的错误。可固定推理开销，对比多样化候选与重复采样，并记录候选覆盖率及误动作率。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/4fb7d5059cdbe2db2b62dcfe14caa658-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4fb7d5059cdbe2db2b62dcfe14caa658-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
