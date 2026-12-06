---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MemGen: Weaving Generative Latent Memory for Self-Evolving Agents ｜ MemGen：为自我演化智能体编织生成式潜在记忆"
authors: ["Guibin Zhang","Muxin Fu","Shuicheng YAN"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=vI56m4Iu4e
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# MemGen: Weaving Generative Latent Memory for Self-Evolving Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006821) · [OpenReview](https://openreview.net/forum?id=vI56m4Iu4e) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/memgen_weaving_generative_latent_memory_for_self-evolving_agents/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/26407588dfb08e48c459c074ab6adb7d-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：模型可在推理过程中按需生成潜在记忆，而不是检索一段现成文字。
- 学术价值：让记忆何时介入、以什么表示介入成为独立建模问题。
- **我的判断：** 适合与等计算量的思维扩展和显式检索比较。
- 类比：写题时浮现一个无法逐字复述的中间思路。

## 知识地图

推理状态 → memory trigger → memory weaver → 潜在序列 → 后续推理。

## 论文精读

### Why — 研究动机

外部 RAG 通常返回可读文本；纯参数适配不显式区分调用时机。作者希望记忆能在一次推理的不同阶段适时介入。

### What — 核心方法

Trigger 监测当前状态并决定是否调用；Weaver 以状态为条件生成潜在 token 序列，交给后续模型推理。

### How — 实现机制

在推理过程中检查触发；触发时生成一段短潜在序列，插入到模型继续生成的上下文中；论文实现以 SFT 或 GRPO 更新 weaver 的变体（PDF 第 7 页实现说明）。

### So What — 实验与证据

同一 SmolLM3-3B 骨干下，ALFWorld 任务成功率由 GRPO 的 55.35% 对照到 MemGen GRPO 的 63.60%；GSM8K 准确率对应为 80.03% 与 83.47%（PDF 第 7 页表 1）。两列不直接互比。

### Now What — 对项目的启发

**我的判断：** 用相同新增推理 token 和工具预算比较触发、固定插入和无插入，区分选择性与纯算力收益。

## 术语词典

- 潜在 token：机器内部用的向量表示，不等于可读记忆条目。
- Weaver：根据当前推理状态构造潜在序列。

## 批判性评估

**我的判断：** 暂不能把潜在序列解释为可引用或可删除的具体历史。可对触发时机与向量内容分别打乱，并测准确率和干扰，帮助辨别它提供的是记忆还是额外计算。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/26407588dfb08e48c459c074ab6adb7d-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10006821)

项目：[[iclr-2026-agent-reading]]。
