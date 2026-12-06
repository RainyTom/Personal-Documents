---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MC-Search: Evaluating and Enhancing Multimodal Agentic Search with Structured Long Reasoning Chains ｜ MC-Search：通过结构化长推理链评估与提升多模态智能搜索"
authors: ["Xuying Ning","Dongqi Fu","Tianxin Wei","Mengting Ai","Jiaru Zou","Ting-Wei Li","Hanghang Tong","Yada Zhu","Hendrik Hamann","Jingrui He"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=JEGDp1E4OH
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MC-Search: Evaluating and Enhancing Multimodal Agentic Search with Structured Long Reasoning Chains

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010223) · [OpenReview](https://openreview.net/forum?id=JEGDp1E4OH) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mc-search_evaluating_and_enhancing_multimodal_agentic_search_with_structured_lon/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/0d46e6f166d05ce51bad7fa42ad9cdd5-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** 给图片和文本多跳搜索标注逐跳依据，并用这些轨迹训练代理。**学术价值：** 将终答、检索覆盖和轨迹长度分开测。**工业价值：** 可定位视觉代理究竟是没查图片、查错文本还是多做了无用步骤。**直觉类比：** 不只判最后一行答案，要看每一问查的是什么材料。

## 知识地图

推理拓扑 → 逐跳子问题与证据 → HAVE 验证 → Agentic MM-RAG → 测过程或用 Search-Align 微调。

## 论文精读

### Why — 研究动机

多模态问答如果只有最终答案，就无法知道系统是否选择正确的信息模态，也无法区分合理少搜与碰巧猜对。

### What — 核心方法

MC-Search 为图像起始链、文本起始链、纯文本链、多图分叉、图文并行分叉标出中间答案和检索依据。基准固定可查知识库，通过 HAVE 验查各跳的必要性。

### How — 实现机制

先按推理模板生成样本，再过滤冗余跳、缩减链并复核；清除可能绕过标注链的库中干扰证据。代理循环构造子问题、选择图像或文本检索并综合；Search-Align 在验证过的对话轨迹上做过程监督（PDF 第 3–6 页）。

### So What — 实验与证据

基准 3,333 题、平均 3.79 跳（PDF 第 4 页表 2）。同一 Qwen2.5-VL-7B 在图像起始链上的对照（PDF 第 7 页表 3）：

| 设置 | 最终答案 F1 | HPS | RD |
|---|---:|---:|---:|
| 骨干模型 | 8.65 | 16.51 | 4.04 |
| Search-Align | 28.05 | 33.59 | 0.70 |

HPS 衡量黄金链证据的逐跳命中，RD 是预测与黄金轨迹跳数的绝对差（第 5 页式 4–5）。

### Now What — 对项目的启发

**我的判断：** 可用模态混淆和多搜/少搜把失败样本拆开，分别改检索路由与停止策略；仅看终答无法决定该修哪个组件。

## 术语词典

- **HAVE：** Hop-wise Attribution and Verification of Evidence，逐跳归因与证据核验。
- **Search-Align：** 用已验证检索轨迹做多模态代理的过程监督。

## 批判性评估

**我的判断：** 去除等价证据能让逐跳评分更明确，但也弱化了开放检索中的多条有效路线。后续可重放具有等价来源的任务，用人工或语义等价标注复核 HPS，再考察其与最终答案的关联是否保持。

## 参考资料

- [MC-Search: Evaluating and Enhancing Multimodal Agentic Search with Structured Long Reasoning Chains · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0d46e6f166d05ce51bad7fa42ad9cdd5-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
