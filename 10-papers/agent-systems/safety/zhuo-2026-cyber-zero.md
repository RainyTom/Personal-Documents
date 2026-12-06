---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Cyber-Zero: Training Cybersecurity Agents without Runtime ｜ Cyber-Zero：无需运行时训练网络安全代理"
authors: ["Terry Yue Zhuo","Dingmin Wang","Hantian Ding","Varun Kumar","Zijian Wang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=1gRTeAik4G
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Cyber-Zero: Training Cybersecurity Agents without Runtime

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011808) · [OpenReview](https://openreview.net/forum?id=1gRTeAik4G) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/cyber-zero_training_cybersecurity_agents_without_runtime/)

**英文题名：** Cyber-Zero: Training Cybersecurity Agents without Runtime  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/f9f54762cbb4fe4dbffdd4f792c31221-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/f9f54762cbb4fe4dbffdd4f792c31221-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 训练没有直接运行环境，不代表模型在可执行评价中的能力不会增加。

**学术价值：** 分离训练数据来源与执行评测。**工业价值：** 提醒安全审计覆盖离线训练产物。**直觉类比：** 没去过现场的人，在考场仍可能解出更多题。

## 知识地图

离线训练与隔离执行评测分离 → 同底座对照 → 能力变化 → 发布风险和用途限定。

## 论文精读

### Why — 研究动机

仅按训练是否连到运行环境来分级，会遗漏离线训练可能带来的能力变化。

### What — 核心方法

论文研究在训练阶段不直接接入真实运行环境的学习方案，并在执行环境中测量训练前后模型的受控挑战通过率。本笔记不展开训练素材整理、轨迹构造或代理操作。

### How — 实现机制

评测部分以底座零样本与微调后版本为对照，用相同评测框架在 InterCode-CTF、NYU CTF、Cybench 上观察通过率（PDF 第 5–7 页）。这些是能力评测，并未测量真实网络的违规或防御效果。

### So What — 实验与证据

PDF 第 7 页表 3：论文所测 Qwen-3 32B 在 InterCode-CTF 的 Pass@1（单次挑战通过率）由 60.0% 变为 82.4%，NYU CTF 由 4.7% 变为 13.5%。仅作各基准内的前后对照，不跨基准比较难度。

### Now What — 对项目的启发

**我的判断：** 对离线训练产物也实行用途审查、权限隔离和人工批准；另外建立安全任务验收，分别检查修复建议、漏洞误报和是否遵守工具权限。

## 术语词典

- **运行时隔离**：训练阶段不直接连接执行环境；不等于评测也不执行。
- **Pass@1**：使用一次作答机会的挑战通过率。

## 批判性评估

**我的判断：** 同底座对照支持基准内的能力变化，不能证明能够泛化到真实防御工作，也不能衡量误报与权限遵守。可在冻结的授权修复任务和良性日志上进行独立盲评，只比较补丁正确率、误报与授权一致性。

## 参考资料

- Terry Yue Zhuo、Dingmin Wang、Hantian Ding、Varun Kumar、Zijian Wang，Cyber-Zero: Training Cybersecurity Agents without Runtime，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/f9f54762cbb4fe4dbffdd4f792c31221-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
