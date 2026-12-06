---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "VideoAgentTrek: Computer-Use Pretraining from Unlabeled Videos ｜ VideoAgentTrek：来自无标签视频的计算机使用预训练"
authors: ["Dunjie Lu","Yiheng Xu","Junli Wang","Haoyuan Wu","Xinyuan Wang","Zekun Wang","Junlin Yang","Hongjin SU","Jixuan Chen","Junda Chen","Yuchen Mao","Junyang Lin","Binyuan Hui","Tao Yu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=xxYPqm1qWz
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# VideoAgentTrek: Computer-Use Pretraining from Unlabeled Videos

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006610) · [OpenReview](https://openreview.net/forum?id=xxYPqm1qWz) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/videoagenttrek_computer-use_pretraining_from_unlabeled_videos/)

**证据范围：** 全文

## 论文定位

**一句话：** 把教程视频里的时间片段恢复成能训练 GUI 代理的动作记录。**学术价值：** 将动作发生时刻与动作参数拆开建模。**工业价值：** 为权限清晰的自有培训录屏提供潜在的再利用方式。**类比：** 看做菜录像写步骤，不仅标记何时加料，还要辨认加的是什么。

## 知识地图

录屏采集和筛选 → 动作事件切分 → 类型与参数恢复 → 继续预训练 → SFT → 在线任务测试。

## 论文精读

### Why — 研究动机

视频只有画面与可能存在的字幕，没有操作日志。动作是否发生、何时发生，以及点击坐标或输入内容，都需要从视觉证据恢复。

### What — 核心方法

Video2Action 将事件检测和结构化参数识别分离；ScreenFilter 用于保留有 GUI 交互的片段，最终构造面向代理的时序训练样本。

### How — 实现机制

筛选教程和有效操作画面；识别动作边界，截取局部片段后恢复动作种类及参数，并生成步骤级解释；将轨迹用于继续预训练，再以监督数据微调（PDF pp. 3–7，图 2、4）。

### So What — 实验与证据

AgentNetBench 单步成功率为 SFT-only 64.1%、视频预训练后 69.3%。OSWorld-Verified 在线任务成功率在 20 步时为 9.3% 对 14.13%；扩至 50 步，预训练模型为 15.78%，SFT-only 仍为 9.3%（PDF p. 7，§3 实验结果；§4.1 的步数比较）。摘要中的 15.8% 是扩展执行预算后的四舍五入值。

### Now What — 对项目的启发

**我的判断：** 处理内部录屏时，应先检查动作参数可恢复度、界面版本和录屏授权；将低置信片段视为弱监督，而非事实日志。

## 术语词典

- **事件检测：** 判定动作发生在哪个时间片段。
- **动作参数化：** 将动作写成坐标、文本等明确参数。

## 批判性评估

**我的判断：** 教程假定关键动作可见，编辑剪辑和遮挡会破坏这一点；在线增益没有把长轨迹与数据规模完全拆开。可固定动作总数，按是否保留连贯长轨迹重采样，比较不同步数预算下的成功率。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c78b7a0016da6bf5be2a0691c17943ee-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
