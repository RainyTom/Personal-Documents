---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "AutoFigure: Generating and Refining Publication-Ready Scientific Illustrations ｜ AutoFigure：生成与优化可出版科学插图"
authors: ["Minjun Zhu","Zhen Lin","Yixuan Weng","Panzhong Lu","Qiujie Xie","Yifan Wei","Sifan Liu","QiYao Sun","Yue Zhang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=5N3z9JQJKq
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# AutoFigure: Generating and Refining Publication-Ready Scientific Illustrations

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011473) · [OpenReview](https://openreview.net/forum?id=5N3z9JQJKq) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/autofigure_generating_and_refining_publication-ready_scientific_illustrations/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b4e49c75933caedcc079b2d6289cb079-Paper-Conference.pdf)


**证据范围：** 全文

## 论文定位

**一句话：** 从长科学文本提取示意图布局，先反复修订结构，再渲染和修正文字。**学术价值：** 将科学图的布局、审美与文字保真拆成可检查环节。**工业价值：** 为编辑或研究团队提供示意图初稿。**直觉类比：** 先画只有内容关系的线框，再着色、校对和排字。

## 知识地图

长文与参考图语料 → 语义锚定与布局 → 批评—修订 → 图像渲染 → 文字校正 → 盲比与作者复核（PDF 第 5 页图 2、第 8 页图 4）。

## 论文精读

### Why — 研究动机

长篇科学文本不会逐条指定怎么画。直接生成容易画得好看却连错逻辑；代码式生成虽更易约束几何，视觉表达也需要额外打磨。

### What — 核心方法

FigureBench 汇集论文、综述、教材、博客的文本—示意图配对，共 3,300 对（PDF 第 1 页、第 3–4 页表 1、图 1）。AutoFigure 将布局求解与外观渲染拆为两段。

### How — 实现机制

1. 从文本抽取待画内容及关系，生成布局；批评器检查结构与排布，生成器依据反馈改稿（第 6 页 §4.1）。
2. 根据布局做视觉合成；识别和擦除渲染后的文字，按原布局标签核对 OCR，最后将校正文字以矢量文字叠回图中（第 7 页 §4.2）。
3. 分别检查视觉设计、传达和内容保真度；请领域作者做独立复核（第 7–9 页）。

### So What — 实验与证据

| FigureBench 类别 | AutoFigure Overall | 对参考图的盲比胜率 |
|---|---:|---:|
| 博客 | 7.60 | 75.0% |
| 综述 | 6.99 | 78.1% |
| 教材 | 8.00 | 97.5% |
| 论文 | 7.03 | 53.0% |

出处：PDF 第 7 页表 2、第 8 页 §5.1；Overall 是多维评分汇总，胜率是对原参考图盲比时被判更适合文本的比例，不是事实正确率。图 4（第 8 页）另报告 10 位第一作者对 21 篇自身论文的专家评估。

### Now What — 对项目的启发

**我的判断：** 将布局标签和对应原文保留成校样清单。审核先看箭头方向、条件分支和单位，再看色彩与图面，而不是从整体美观倒推内容正确。

## 术语词典

- **概念锚定：** 将画面中应表达的对象和关系映射到来源文本。
- **文字后处理：** 从渲染图识别文字，与原布局标签核对后重排。

## 批判性评估

**我的判断：** 方法假设关键概念能在布局阶段完整抽取；如果抽错，后期排字不会恢复缺失关系。论文类胜率比教材低，且偏好指标不能确认每条连线。可由独立专家按正文标注关系图，用锚点覆盖、方向正确和标签可读性分别验收。

## 参考资料

- [ICLR 2026 论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/b4e49c75933caedcc079b2d6289cb079-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
