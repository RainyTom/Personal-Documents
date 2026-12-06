---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Scaling Synthetic Task Generation for Agents via Exploration ｜ 通过探索为智能体扩展合成任务生成规模"
authors: ["Ram Ramrakhya","Andrew Szot","Omar Attia","Bogdan Mazoure","Anh Tuan Nguyen","Yuhao Yang","Zhe Gan","Harsh Agrawal","Alexander T Toshev"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=ng4KgSRAW8
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Scaling Synthetic Task Generation for Agents via Exploration

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007463) · [OpenReview](https://openreview.net/forum?id=ng4KgSRAW8) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scaling_synthetic_task_generation_for_agents_via_exploration/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c8a4dd7d9e13583d714ce8580da7bbc7-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 用代理亲自探索界面获得的截图、动作和状态，为另一模型提供出题依据。
- **学术价值：** 把环境探索与任务执行解耦，并检验合成任务是否能改善下游代理。
- **工业价值：** 为有可重置环境的 UI 测试构建训练样本，而不要求逐条手写脚本。
- **直觉类比：** 出题人先走一遍软件、看见有哪些功能，再设计考试；考试题不必复述其勘察路线。

## 知识地图

无目标探索 → 从截图和轨迹归纳界面 → 指南约束出题 → 执行器尝试 → 验证器判分 → SFT 或 RL。

## 论文精读

### Why — 研究动机

靠产品名称直接提示模型，生成的任务可能要求不存在的按钮，也可能反复围绕少数常用功能。给出实际状态和交互证据，可以把「语言上合理」与「环境中可做」分开。

### What — 核心方法

AUTOPLAY 将探索轨迹当作任务生成上下文，而不是把探索动作直接当专家示范。任务按领域指南生成，绑定探索的初始状态，随后由独立执行和验证流程获取训练监督（PDF pp. 4–6，图 2、算法 1）。

### How — 实现机制

1. 探索器根据截图和历史动作寻找不同界面状态，并生成轨迹摘要。
2. 任务生成器组合轨迹和任务指南，输出绑定初始状态的新目标。
3. 从该状态运行执行器；多模态验证器读取任务及动作和图像序列，判断成功或失败。成功轨迹进入 SFT；论文还用验证结果为移动代理提供 RL 奖励（PDF p. 6）。

### So What — 实验与证据

同尺寸 Qwen2.5-VL-7B 底座与 AUTOPLAY-7B（PDF p. 7，表 1）：

| 基准 | Pass@1 | Pass@5 |
|---|---:|---:|
| AndroidWorld | 19.5% → 40.1% | 27.7% → 58.4% |
| OSWorld | 3.7% → 11.4% | 4.1% → 12.1% |

Pass@1 是五次独立随机试验的平均成功率；Pass@5 是其中至少一次成功的任务比例。下游评测使用可读取特权环境信息的真值校验器，与合成数据阶段的多模态判分器不同。

### Now What — 对项目的启发

**我的判断：** 可在隔离的应用快照中同时建「已测功能覆盖」与「可执行目标」清单，用真实状态断言抽查验证器，避免把每次截图变化都算新任务。

## 术语词典

- **环境上下文：** 截图、历史动作及摘要构成的可行性交互证据。
- **任务指南：** 约束出题类型的领域提示，不是完成任务的示范。
- **特权校验器：** 能查看实际环境状态而非只用截图估计成败。

## 批判性评估

**我的判断：** 该管线假定能保存和重建初始状态，且验证器能从可见轨迹识别成功；后台同步等不可见结果可能破坏第二个假设。可专门构造「画面相似、后台状态不同」的任务，在未见应用或版本上对照任务覆盖、验证误判及单位成本的可用轨迹数。

## 参考资料

- Ramrakhya 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c8a4dd7d9e13583d714ce8580da7bbc7-Paper-Conference.pdf)，算法 1、表 1–3。

项目：[[iclr-2026-agent-reading]]。
