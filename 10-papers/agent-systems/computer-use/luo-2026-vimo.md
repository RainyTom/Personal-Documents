---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ViMo: A Generative Visual GUI World Model for App Agents ｜ ViMo：用于应用代理的生成式视觉GUI世界模型"
authors: ["Dezhao Luo","Bohan Tang","Kang Li","Georgios Papoudakis","Jifei Song","Shaogang Gong","Jianye HAO","Jun Wang","Kun Shao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=mWoMyDEfbM
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ViMo: A Generative Visual GUI World Model for App Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007565) · [OpenReview](https://openreview.net/forum?id=mWoMyDEfbM) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/vimo_a_generative_visual_gui_world_model_for_app_agents/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/beb0f70e479c495f1903ffdea40adef6-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：先预测点击之后会看到怎样的界面，再决定要不要点。学术价值是把 GUI 视觉预测拆成图形变化与可读文字两个问题；工业价值是为候选动作提供不必先操作真实 App 的预览。直觉上像先排版，再把正确的文字填回去。

## 知识地图

截图与动作 → 文字符号化 → 图形预测与文本预测 → 合成未来截图 → 候选动作决策。

## 论文精读

### Why — 研究动机

文字式世界模型能说出“打开了设置”，却可能漏掉决定下一步的布局和控件；直接生成截图则可能画对布局、写错文字。

### What — 核心方法

ViMo 用 Symbolic Text Representation（STR）保留界面图形和文本位置，把文字内容以符号占位；另一路预测后继界面文字（PDF 第 4 页图 2）。

### How — 实现机制

先从当前截图识别文字并形成 STR；再按候选动作预测后继 STR 及文字，将两者合成截图；最后用预测结果辅助选择实际执行的动作（第 4 页图 2、第 6 页算法 1）。

### So What — 实验与证据

论文分别测界面质量和行动选择。第 6 页表 1 用界面一致性、指令准确性和动作反映等指标比较生成结果；第 8 页表 2 在同一批 App 上比较加入 ViMo 前后的逐步动作准确率。表 4 的零样本实验里，Gemini-2.0-Flash 驱动的 M3A+ViMo 为 47.6%；它是动作准确率，不是整项任务成功率。

### Now What — 对项目的启发

**我的判断：** 预览可以帮助比较外观相近的控件，但不应该充当执行成功证明；执行后仍应读回真实页面状态。

## 术语词典

STR：用符号替换可见文字的图形表示。视觉世界模型：以状态和动作为输入，预测后继的可见观察。

## 批判性评估

**我的判断：** 机制依赖截图文字可被正确识别及重新匹配。单步识别结果不能说明预测连续滚动多步后还可信；可按文字密度和遮挡分层，逐步增加规划深度，同时记录预测偏差与实际终态。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/beb0f70e479c495f1903ffdea40adef6-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/beb0f70e479c495f1903ffdea40adef6-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
