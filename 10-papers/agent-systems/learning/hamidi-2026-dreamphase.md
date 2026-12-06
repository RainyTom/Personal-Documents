---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "DreamPhase: Offline Imagination and Uncertainty-Guided Planning for Large-Language-Model Agents ｜ DreamPhase：面向大型语言模型代理的离线想象与不确定性引导规划"
authors: ["Shayan Mohajer Hamidi","Linfeng Ye","Konstantinos N. Plataniotis"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=81PJ2KPnmK
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# DreamPhase: Offline Imagination and Uncertainty-Guided Planning for Large-Language-Model Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011238) · [OpenReview](https://openreview.net/forum?id=81PJ2KPnmK) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/dreamphase_offline_imagination_and_uncertainty-guided_planning_for_large-languag/)

**英文题名：** MegaShop — Electronics  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/beb743f699ce0fc9e86f786b61f0c815-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：用学习到的潜空间世界模型预演多个短期后果，再把较可信的分支写成文本提示给冻结策略。学术价值是把规划与真实环境调用分开。**我的判断：** 工业上可把它理解为先在数字沙盘筛选，再用真实系统执行并核对。

## 知识地图

日志训练世界模型 → 冻结策略提出分支 → 潜空间短期推演 → 价值减不确定性 → 门控及自然语言反思 → 实际执行（第 3–7 页 §3）。

## 论文精读

### Why — 研究动机

逐个真实执行才能比较候选动作，在需要付费、等待或会产生副作用的环境不划算。单靠 LLM 文本展开又可能产生环境里根本不存在的状态。

### What — 核心方法

DreamPhase 为观测和转移学习潜空间表示，规划时用价值头和不确定性给想象分支打分；策略本身保持冻结，通过自然语言摘要与反思接受规划信号。

### How — 实现机制

1. 从任务训练划分的观测—动作—后继观测日志训练编码器、随机转移与解码器。
2. 冻结策略从各分支采样候选动作，预测下一个潜状态并解码供后续分支使用，不在环境中执行这些候选。
3. 用分支价值减去不确定性惩罚进行排序；不确定性用 dropout 下动作分布分歧估计。选中分支过门控后用于引导执行，不满足阈值时回查真实环境更新历史；将分支反思及摘要加进下一次策略提示（第 4–7 页 §3.2–3.6）。

### So What — 实验与证据

|WebShop 同 Llama-8B（第 9 页表 3）|ARMAP-M|DreamPhase|
|---|---:|---:|
|平均真实 API 调用/episode|39.8±1.1|9.3±0.4|
|单步延迟|约 255 ms|约 84 ms|
|任务成功率|60.2±0.6%|61.8±0.6%|

表 3 说明 ± 为标准误、比较使用相同硬件与解码设置；这是 WebShop 的交互成本结果，不应推广为其他界面一律等比例降本。

### Now What — 对项目的启发

**我的判断：** 最值得迁移的是将「分支评估」和「真实执行」分开计量。即使用了低不确定性门控，业务上的不可逆操作仍应由独立权限或确认机制保护。

## 术语词典

- **潜空间想象**：在压缩状态表示里推演动作后果的规划过程。
- **不确定性门控**：当模型信号不足时不依赖想象分支，而补充真实观测。

## 批判性评估

**我的判断：** 方法假设训练日志足以学习关键转移，且策略随机采样分歧能提醒模型自己可能错；但低分歧不代表世界模型准确。固定真实调用预算，在界面改版与少见状态上绘制「门控通过率—真实转移错误率」，再和不用不确定性惩罚的规划对照，才好判断门控是否会漏掉一致但错误的分支。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/beb743f699ce0fc9e86f786b61f0c815-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/beb743f699ce0fc9e86f786b61f0c815-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
