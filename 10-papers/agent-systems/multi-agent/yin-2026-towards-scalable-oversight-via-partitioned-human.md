---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Towards Scalable Oversight via Partitioned Human Supervision ｜ 通过分块人工监督实现可扩展的监督"
authors: ["Ren Yin","Takashi Ishida","Masashi Sugiyama"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=IoxBlRhANV
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Towards Scalable Oversight via Partitioned Human Supervision

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010265) · [OpenReview](https://openreview.net/forum?id=IoxBlRhANV) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/towards_scalable_oversight_via_partitioned_human_supervision/)

**英文标题：** Towards Scalable Oversight via Partitioned Human Supervision  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/b6f03ce953cf7f07dafa20891d2539e3-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b6f03ce953cf7f07dafa20891d2539e3-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 用多个窄域专家可给出的否定标签，估计模型的 top-1 准确率。

**学术价值：** 将排除证据转为有抽样保证的评估信号。**工业价值：** 可作为跨部门质量评审的标注协议。**直觉类比：** 没有一位评委能断定获胜者，但各自能判断某个选项是否不成立。

## 知识地图

随机分配选项 → 专家判是/否 → 正常标签或互补标签 → 准确率估计 → 用少量真值校准。

## 论文精读

### Why — 研究动机

跨域问题可能没有一个足以核对全题的专家。要求全量正标签会把大量局部知识排除在监督之外。

### What — 核心方法

作者推导只用互补标签的无偏准确率估计，并给出逆方差加权和联合最大似然以结合两类标签。

### How — 实现机制

在多选任务上均匀抽取选项索引，交给相应专家判断；“是”进入普通标签集，“否”保留对应错项。根据模型预测与错项撞上的频率，利用已知错项抽样概率反推准确率（PDF 第 3–6 页）。

### So What — 实验与证据

PDF 第 7 页表 1，MMLU-Pro 的普通标签准确率估计为 78.33±1.73，仅用同样本量的互补标签为 77.00±12.49，混合 IVW 77.97±1.58；为三随机种子的均值±标准差。接近的均值不意味着一样稳定。

### Now What — 对项目的启发

为各专业定出允许判断的范围，保存抽样索引；留出少量会审题作为标定集，单独统计错标和弃权。

## 术语词典

- **互补标签：** 已知错误的选项，而非正确选项。
- **逆方差加权：** 方差更小的估计进入混合时权重更大。

## 批判性评估

**我的判断：** 无偏性依赖错项采样机制和足够可靠的是非判断。真实专家可能只挑容易排除的错项，开放回答也未必有封闭选项集。应先做真实专家随机派单，比较难题弃权与错标对估计的影响。

## 参考资料

- [ICLR 2026 Proceedings：Towards Scalable Oversight via Partitioned Human Supervision](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b6f03ce953cf7f07dafa20891d2539e3-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b6f03ce953cf7f07dafa20891d2539e3-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
