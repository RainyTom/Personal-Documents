---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ReVeal: Self-Evolving Code Agents via Reliable Self-Verification ｜ ReVeal：通过可靠自我验证实现自我演进的代码代理"
authors: ["Yiyang Jin","Kunzhao Xu","Hang Li","Xueting Han","Yanmin Zhou","Cheng Li","Jing Bai"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=q56ZI1Co43
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ReVeal: Self-Evolving Code Agents via Reliable Self-Verification

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007284) · [OpenReview](https://openreview.net/forum?id=q56ZI1Co43) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/reveal_self-evolving_code_agents_via_reliable_self-verification/)

**英文题名：** ReVeal: Self-Evolving Code Agents via Reliable Self-Verification  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/f24e8cc1c1c06a689850ee766a7357b2-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f24e8cc1c1c06a689850ee766a7357b2-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 单独训练验证环节，让多轮修订不只是反复重写。

**学术价值：** 同时测量误改和纠错。**工业价值：** 支持设计面向普通代码任务的质量门控。**直觉类比：** 校对不只找错字，还要避免把正确的内容改错。

## 知识地图

候选程序 → 测试与验证 → 修订 → 独立测试；验证质量不等于生成质量。

## 论文精读

### Why — 研究动机

只给最终程序通过测试的奖励，不能直接衡量中间的验证判断是否可信。

### What — 核心方法

ReVeal 把生成、验证与修订做成多轮学习过程，并用联合可验证奖励监督输出结果及验证行为。

### How — 实现机制

方法将初次解答和验证作为分开的训练环节；借助代码执行反馈检查候选，保留或修订，再以评测用测试裁定最终结果（PDF 第 3–6 页）。

### So What — 实验与证据

PDF 第 6 页表 1：基于 DAPO-Qwen-32B，ReVeal×25 对单轮 RL 的 Pass@1 在 LiveCodeBench V6 为 38.7% 对 32.8%，在 CodeContests 为 33.6% 对 21.0%，推理预算不同。相同 ×8 消融中，LiveCodeBench V6 的正确解被改坏比例为联合奖励 0.0%、仅结果奖励 1.32%；该结果不等于生产缺陷率。

### Now What — 对项目的启发

**我的判断：** 代码评审同时记录修回错误率和误改率，模型的旧正确解须能恢复；部署前仍需独立测试与人工评审具外部影响的改动。

## 术语词典

- **RLVR**：由可验证的信号形成奖励。
- **Pass@1**：最终提交一个候选时通过评测的比例。

## 批判性评估

**我的判断：** 实验假设评测测试能代表题目正确性；竞赛题不能充分验证业务语义、并发和安全属性。可在同预算下用未见回归测试和人工确认的语义缺陷分别评价验证器。

## 参考资料

- Yiyang Jin、Kunzhao Xu、Hang Li、Xueting Han、Yanmin Zhou、Cheng Li、Jing Bai，ReVeal: Self-Evolving Code Agents via Reliable Self-Verification，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/f24e8cc1c1c06a689850ee766a7357b2-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
