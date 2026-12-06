---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Web-CogReasoner: Towards Multimodal Knowledge-Induced Cognitive Reasoning for Web Agents ｜ Web-CogReasoner：面向Web代理的多模态知识诱导认知推理"
authors: ["Yuhan Guo","Guocong","Aiwen Sun","Hongliang He","Xinyu Yang","Yue Lu","Yingji Zhang","Xuntao Guo","Dong Zhang","Jianzhuang Liu","Jiang Duan","Yijia Xiao","Liangjian Wen","Haiming Xu","Yong Dai"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=siXHlHBYIe
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Web-CogReasoner: Towards Multimodal Knowledge-Induced Cognitive Reasoning for Web Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007037) · [OpenReview](https://openreview.net/forum?id=siXHlHBYIe) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/web-cogreasoner_towards_multimodal_knowledge-induced_cognitive_reasoning_for_web/)

**会议：** ICLR 2026  
**原文：** [ICLR Proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/3d14c058074f6a5476a7e5cbe9c0f4c1-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：把网页能力拆成记忆、理解和探索，而非只记录最终按钮点对没有。学术价值是将图文知识与操作轨迹对应；实际可用于诊断网页自动化在哪一层掉链子。类比：读懂车站标牌、知道换乘规则、最后实际走通。

## 知识地图

事实性知识 → Memorizing；概念性知识 → Understanding；程序性知识 → Exploring（PDF pp. 1–2，图 1）。

## 论文精读

### Why — 研究动机

网页截图能看懂，不等于知道控件背后的作用，更不等于一连串操作能到达目标。仅用任务成功率很难定位这些断点。

### What — 核心方法

Web-CogKnowledge 为知识分类，Web-CogDataset 提供训练数据，Web-CogBench 按认知阶段组织评测。

### How — 实现机制

1. 组织元素属性、页面变化等识别任务；2. 以元素功能等任务训练解释能力；3. 纳入单步与多步网页探索；4. 分开报告知识任务和在线交互结果（PDF pp. 4–7）。

### So What — 实验与证据

同表比较 Qwen2.5-VL-7B 与 Web-CogReasoner：Web-CogBench 总分 69.8 与 84.4（PDF p. 8 表 2；综合多种子任务指标）；VisualWebBench 总分 76.0 与 86.3（p. 8 表 3）。但 WebVoyager 的在线任务平均成功率为 2.2% 与 30.2%，同表 Gemini 2.5 Pro 为 54.9%（p. 8 表 4）。离线得分和在线成功率不可混读。

### Now What — 对项目的启发

**我的判断：** 为网页代理分别保留元素识别、动作选择和目标达成日志；优先用在线任务检查知识训练没有覆盖的动态状态。

## 术语词典

- **Element grounding**：把指令中的目标对应到实际界面元素。
- **Exploring**：目标导向的动作规划和执行。

## 批判性评估

**我的判断：** 认知分层能否跨站迁移，依赖训练与评估站点是否共享界面惯例。同基座的结果支持整套训练有效，尚不能推出任何一个知识阶段单独足够。下一步按网站模板做隔离，再用等量数据比较各阶段，并记录错误恢复率。

## 参考资料

- [Web-CogReasoner: Towards Multimodal Knowledge-Induced Cognitive Reasoning for Web Agents：ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/3d14c058074f6a5476a7e5cbe9c0f4c1-Paper-Conference.pdf)（页码均按 PDF 文件计）。

项目：[[iclr-2026-agent-reading]]。
