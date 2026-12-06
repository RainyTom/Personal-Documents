---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "M$^2$-Miner: Multi-Agent Enhanced MCTS for Mobile GUI Agent Data Mining ｜ M$^2$-Miner：用于移动GUI代理数据挖掘的多智能体增强MCTS"
authors: ["Rui Lv","Juncheng Mo","Tianyi Chu","Chen Rao","Hongyi Jing","Jiajie Teng","Jiafu Chen","Shiqi Zhang","Liangzi Ding","Shuo Fang","Huaizhong Lin","Ziqiang Dang","Chenguang Ma","Lei Zhao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Ms9MMN8STj
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# M$^2$-Miner: Multi-Agent Enhanced MCTS for Mobile GUI Agent Data Mining

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009908) · [OpenReview](https://openreview.net/forum?id=Ms9MMN8STj) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/m2-miner_multi-agent_enhanced_mcts_for_mobile_gui_agent_data_mining/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/0a6059857ae5c82ea9726ee9282a7145-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：不是每次拿一个意图从头跑到底，而是复用探索树里已经走过的路径。学术价值是把任务数据采集组织为搜索及后验标注；工业价值是降低重复探索。像拿已测绘的路段重组多份有效行程。

## 知识地图

手机环境 → 搜索树 → 多角色协作 → 判断轨迹 → 从已有路径回收意图。

## 论文精读

### Why — 研究动机

平铺的意图—轨迹对难以复用共享前缀，单次失败也容易让有效局部经验被丢弃。

### What — 核心方法

M²-Miner 用 MCTS 组织移动 GUI 探索，以 InferAgent、OrchestraAgent、JudgeAgent 分担指导、加速与评估（PDF 第 4 页图 2）。

### How — 实现机制

按选择、扩展、模拟、回传推进搜索；用评估结果更新搜索节点；再从已采集路径抽取额外意图，与路径配对，而不总为新意图重新执行整轮采集（第 4 页图 2、第 6 页图 3）。

### So What — 实验与证据

第 9 页表 2：训练出的 M²-Miner-7B 在 AndroidControl-Low 上动作类型预测（TP）为 97.5%、步骤成功率（SR）为 93.5%，在 AndroidControl-High 上分别为 81.8%、72.9%。同表涵盖 AITZ、GUI-Odyssey 和 CAGUI；这里的 SR 是步骤级，不是端到端完成率。

### Now What — 对项目的启发

**我的判断：** 值得把搜索树作为采集资产保留，同时给回收任务附上原始状态、分支及末态依据，避免只留下自由文本标签。

## 术语词典

MCTS：按反馈选择及扩展搜索分支的算法。意图回收：从已有操作路径反向提炼可完成的指令。

## 批判性评估

**我的判断：** 回收路径有意义依赖评估角色能辨认真实任务终点。单步基准不能辨别数据是否覆盖更多独立用户目标；可以冻结采集预算，对比只采主路径和回收分支在独立 App 上的端到端表现，并人工抽检回收标签。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/0a6059857ae5c82ea9726ee9282a7145-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0a6059857ae5c82ea9726ee9282a7145-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
