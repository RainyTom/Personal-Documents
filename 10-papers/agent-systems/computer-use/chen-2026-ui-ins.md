---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "UI-Ins: Enhancing GUI Grounding with Multi-Perspective Instruction as Reasoning ｜ UI-Ins：通过多视角指令提升GUI锚定能力作为推理"
authors: ["Liangyu Chen","Hanzhang Zhou","chenglin cai","Jianan Zhang","Panrong Tong","Xu Zhang","Quyu Kong","Chen Liu","Yuqi Liu","Wenxuan Wang","Yue Wang","Qin Jin","Steven HOI"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=dsQHm7YX9c
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# UI-Ins: Enhancing GUI Grounding with Multi-Perspective Instruction as Reasoning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008376) · [OpenReview](https://openreview.net/forum?id=dsQHm7YX9c) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/ui-ins_enhancing_gui_grounding_with_multi-perspective_instruction_as_reasoning/)

**证据范围：** 全文

## 论文定位

**一句话：** 让 GUI 定位模型自己选择描述目标的视角。**学术价值：** 把指令质量与指令多样性显式纳入训练。**工业价值：** 针对同一组件有多种叫法的界面，提供比盲目追加长推理更具体的方案。**类比：** 找按钮可以读字，也可以看图标或找它旁边的控件。

## 知识地图

用户目标 → 多视角描述 → 坐标定位；指令歧义是独立于视觉识别的误差来源。

## 论文精读

### Why — 研究动机

既有数据可能多项匹配，也可能没有任何对应控件；同一个目标换一种描述，模型定位能力就会变化。论文将这两个现象分别拆开考察（PDF pp. 3–4，图 2、4）。

### What — 核心方法

Instruction-as-Reasoning 不把指令当成不可变文本，而把不同表达当成定位目标的可选推理路径。

### How — 实现机制

先合成对同一目标的多视角描述，用 SFT 教模型表达这些路径；再通过强化学习利用定位结果选择、组合路径；推理时从当前截图与输入表达生成更有效的定位依据（PDF pp. 5–6）。

### So What — 实验与证据

UI-Ins-32B 的定位准确率为 UI-I2E-Bench 87.3%、MMBench-GUI L2 84.9%、ScreenSpot-Pro 57.0%（PDF pp. 7–8，表 1–2）。AndroidWorld 的 74.1% 是 GPT-5 规划器与 UI-Ins-7B 定位执行器组合的任务成功率，不是定位模型独立执行（PDF p. 8，表 3）。

### Now What — 对项目的启发

**我的判断：** 项目评测可给同一个 UI 元素配上文本、空间关系和用途几类描述，先检测同义表达是否改变点击落点。

## 术语词典

- **Grounding：** 指令到界面元素或坐标的映射。
- **SFT：** 监督式微调。

## 批判性评估

**我的判断：** 该框架依赖目标本身明确；重述不能替用户消解多个同样合理的对象。建议单列真实歧义样本，对比继续定位与请求澄清，报告误操作与弃答率。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5965f3a748a8d41415db2bfa44635cc3-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
