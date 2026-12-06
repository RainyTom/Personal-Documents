---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "PolySkill: Learning Generalizable Skills Through Polymorphic Abstraction For Continual Learning ｜ PolySkill：通过多态抽象学习可泛化技能以支持持续学习"
authors: ["Simon Yu","Gang Li","Weiyan Shi","Peng Qi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=KdEsujyiSV
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# PolySkill: Learning Generalizable Skills Through Polymorphic Abstraction For Continual Learning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010108) · [OpenReview](https://openreview.net/forum?id=KdEsujyiSV) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/polyskill_learning_generalizable_skills_through_polymorphic_abstraction_for_cont/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/e350897ed832f9cad6f2e223e7acad6d-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：把技能目标与站点操作拆开，避免每换网站就重学整个任务。
- 学术价值：用多态抽象处理技能复用和组合。
- **我的判断：** 对多个站点承载同类流程的授权自动化适用。
- 类比：同一个文件保存命令，按存储介质切换驱动。

## 知识地图

操作轨迹 → 抽象技能接口／站点实现 → 技能组合 → 交互中扩充实现。

## 论文精读

### Why — 研究动机

直接从轨迹提取技能，容易把特定网页按钮、定位方式和真正的任务目标绑定到一起。

### What — 核心方法

把抽象目标放入父类接口，把运行细节放进具体网站实现；组合技能呼叫抽象接口，减少重复定义。

### How — 实现机制

从经验提炼操作契约和实现；把共同任务组织成抽象技能类；在新站点实现缺少的操作，组合技能复用不变的高阶流程（PDF 第 5 页表 1）。

### So What — 实验与证据

Mind2Web Cross-task，GPT-4.1 且开启 online update：ASI + Update 的成功率为 59.4%，技能数 66；PolySkill + Update 为 63.2% 和 47（PDF 第 9 页表 2）。技能库条目数不是调用次数。

### Now What — 对项目的启发

**我的判断：** 选用新站点迁移成功率、修改接口次数和交互步数三项，避免只以库大小判断抽象质量。

## 术语词典

- 多态抽象：同一技能契约可绑定多个实现。
- 组合技能：由已有技能组成的更高层流程。

## 批判性评估

**我的判断：** 假设同类网站共享可对齐的业务语义，外观相似不代表副作用相同。可用规则差异与不可逆操作的沙盒测试，分开统计接口失配与实现失配。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/e350897ed832f9cad6f2e223e7acad6d-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10010108)

项目：[[iclr-2026-agent-reading]]。
