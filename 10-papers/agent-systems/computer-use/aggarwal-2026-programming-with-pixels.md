---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Programming with Pixels: Can Computer-Use Agents do Software Engineering? ｜ 像素编程：计算机使用智能体能否进行软件工程？"
authors: ["Pranjal Aggarwal","Sean Welleck"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=9N4Ps9Psfr
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Programming with Pixels: Can Computer-Use Agents do Software Engineering?

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011120) · [OpenReview](https://openreview.net/forum?id=9N4Ps9Psfr) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/programming_with_pixels_can_computer-use_agents_do_software_engineering/)

**证据范围：** 全文

## 论文定位

**一句话：** 用同一个 IDE 环境拆解通用电脑代理做软件工程时的接口瓶颈。

**学术价值：** 把纯视觉能力与通过结构化工具完成任务的能力分开测。**工业价值：** 为 IDE 集成选择提供实验依据。**类比：** 同一个工程师，分别只准用屏幕、允许直接操作文件、允许调用 IDE 工具。

## 知识地图

软件工程任务 → IDE 交互协议 → 执行结果判分；关键对照不是换模型，而是换交互通道。

## 论文精读

### Why — 研究动机

通用代理的点击与输入能覆盖许多程序，但软件工程还涉及终端、跨文件编辑和对照渲染结果；简单界面任务无法回答这些能力是否够用。

### What — 核心方法

PwP 提供可视觉操作的 IDE；PwP-Bench 纳入代码生成、多模态、领域专项和通用操作等专业任务，并提供 Lite 子集用于集中比较。

### How — 实现机制

从截图和鼠标键盘动作开始；再给同一类代理增加文件编辑和 Bash 接口；最后进一步加入 IDE 文本工具。任务输出由各自的评价程序判断，不能用执行过多少 UI 动作代替任务得分（PDF pp. 2–7）。

### So What — 实验与证据

PwP-Bench-Lite 上，纯视觉 Claude Sonnet 4.0 的整体得分为 22.3±0.5%，其中多模态任务为 37.3±0.6%，领域专项为 6.7±0.0%（PDF p. 7，表 1）。论文的工具分组结果显示文件/Bash 接口缓解了部分瓶颈；截图错误案例还包括把搜索框误作实际设置项（PDF p. 8，图 5）。

### Now What — 对项目的启发

**我的判断：** 软件代理应优先使用可验证的结构化读写，保留视觉通道来检查本来就需要看的东西，如布局和图表。

## 术语词典

- **PwP-Bench-Lite：** 完整任务体系的轻量评估子集。
- **视觉 grounding：** 把描述定位到实际可操作的界面对象。

## 批判性评估

**我的判断：** 对照依赖所选工具能代表现实 IDE 能力；综合得分不能分离工具降低动作数与工具提供额外观测的贡献。可固定模型与任务，分别开放结构化只读观测和结构化写操作，再测完成率和失败位置。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/bce96750dcb64f3257ceabadf0b9c9bf-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
