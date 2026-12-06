---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "K²-Agent: Co-Evolving Know-What and Know-How for Hierarchical Mobile Device Control ｜ K²-Agent：用于分层移动设备控制的共演化知识-技能系统"
authors: ["Zhe Wu","Donglin Mo","Hongjin Lu","Junliang Xing","Jianheng Liu","Yuheng Jing","Kai Li","Kun Shao","Jianye HAO","Yuanchun Shi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=9BKg0BAWrb
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# K²-Agent: Co-Evolving Know-What and Know-How for Hierarchical Mobile Device Control

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011138) · [OpenReview](https://openreview.net/forum?id=9BKg0BAWrb) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/k%C2%B2-agent_co-evolving_know-what_and_know-how_for_hierarchical_mobile_device_contr/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b078eaadc927d7f7ae67371c1363195b-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：一个模块学怎样拆任务，另一个模块学怎样把步骤做成。学术价值是把可修订的任务知识与低层策略训练置于同一框架；工业价值是把流程文档和操作执行器分开迭代。像领班修正工序手册、操作者反复练动作。

## 知识地图

单条任务演示 → SRLR 精炼知识 → 高层给出子任务 → 低层执行与课程训练 → 执行反馈反哺。

## 论文精读

### Why — 研究动机

长程手机任务既会因为“不知该做什么”失败，也会因为“知道却点不准”失败；只靠单一端到端监督不容易针对性改错。

### What — 核心方法

高层维护陈述性任务知识，低层负责截图条件下的动作；用 SRLR 修订前者、用课程式 GRPO 训练后者（PDF 第 3 页图 2）。

### How — 实现机制

从每个任务的一条演示归纳知识；执行后按总结—反思—定位—修订更新；低层利用分解后的奖励构造平衡采样池，并按训练情况动态注入演示，辅助生成成功轨迹（第 5–6 页图 3–4）。

### So What — 实验与证据

第 8 页表 1：仅截图输入的 K²-Agent 在 AndroidWorld 端到端任务成功率为 76.1% ± 1.0（3 次独立运行的均值与标准差）。第 8–9 页表 2、3 还另外测了低层执行器在 AitW 和 ScreenSpot-v2 的迁移，不能与端到端成功率直接混读。

### Now What — 对项目的启发

**我的判断：** 产品栈可为高层计划、低层动作分别保留故障标签，并隔离审核不同类型的更新。

## 术语词典

Know-what：描述任务及步骤的陈述性知识。Know-how：把步骤落实为操作的程序性能力。SRLR：总结、反思、定位并修订。

## 批判性评估

**我的判断：** 演示能否代表任务变体是重要假设。低层定位迁移不等于高层知识能跨 App 复用；可以冻结执行器，把知识移到替代 App，分别测目标选择与操作成功。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/b078eaadc927d7f7ae67371c1363195b-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/b078eaadc927d7f7ae67371c1363195b-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
