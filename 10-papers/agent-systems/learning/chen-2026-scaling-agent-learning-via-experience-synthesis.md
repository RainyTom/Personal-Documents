---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Scaling Agent Learning via Experience Synthesis ｜ 通过经验合成缩放智能体学习"
authors: ["Zhaorun Chen","Zhuokai Zhao","Kai Zhang","Bo Liu","Qi Qi","Yifan Wu","Tarun Kalluri","Xuefei Cao","Yuanhao Xiong","Haibo Tong","Huaxiu Yao","Hengduo Li","Jiacheng Zhu","Xian Li","Dawn Song","Bo Li","Jason E Weston","Dat Huynh"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=cf7qpBwttr
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Scaling Agent Learning via Experience Synthesis

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008483) · [OpenReview](https://openreview.net/forum?id=cf7qpBwttr) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/scaling_agent_learning_via_experience_synthesis/)

**英文题名：** Scaling Agent Learning via Experience Synthesis  
**发表：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/c53793534833d30a40f3d18352735519-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：DreamGym 用能推断状态后果的经验模型为在线 RL 供应多轮轨迹。学术价值在于把合成对象从静态问答移到随当前策略变化的交互。**我的判断：** 对真实界面调用贵的团队，它像训练场：平时用模拟数据练，是否有效到真实考场验。

## 知识地图

离线真实轨迹 → 经验模型与回放库 → 合成状态、奖励 → PPO／GRPO 更新策略 → 由奖励差异挑课继续练（第 4 页图 2、第 5–6 页 §4）。

## 论文精读

### Why — 研究动机

策略改进后会访问离线数据没覆盖的状态，固定轨迹不能持续回答「现在换个动作会发生什么」。真实 rollout 虽能回答，却受交互成本和奖励可用性限制。

### What — 核心方法

经验模型在抽象文本空间模拟状态转移和反馈，而不是复刻界面细节。回放库为模拟保留真实经验参照，课程生成器依据当前策略表现调整任务。

### How — 实现机制

1. 将真实环境观测整理成文本状态，用离线真实数据给回放库和经验模型提供起点。
2. 策略采样动作；经验模型结合历史交互和检索出的示例，推断动作后果并生成后续观测、反馈。新合成交互补充回放库。
3. 用同类任务 rollout 的结果奖励方差筛选种子；有成功也有失败的任务优先生成变体，继续更新策略。DreamGym-S2R 在合成阶段之后追加真实环境 RL（第 5–7 页 §4–5）。

### So What — 实验与证据

第 9 页表 2 报告组件对平均任务成功率的影响：

|训练设置|WebShop|WebArena|
|---|---:|---:|
|DreamGym|63.9%|13.3%|
|去掉经验推理|55.8%|7.3%|
|去掉任务生成|57.3%|7.3%|

这些是同框架消融；第 7 页表 1 另分列真实交互训练、合成交互训练及合成后转真实训练，不能把只报告的真实数据量当作总算力。

### Now What — 对项目的启发

**我的判断：** 建立固定的真实环境验收集；训练时同时画合成与真实成功率。只有两条曲线共同改善，才把模拟器的课程推进当作策略进步的信号。

## 术语词典

- **经验回放**：从已有交互检索样例，以约束后续合成，而不只是重放旧动作。
- **Sim-to-real**：先在合成经验中训练，再用真实环境继续训练。

## 批判性评估

**我的判断：** 方法假设文本抽象留住了决定结果的状态变量。终局成功率说明策略能迁移，但未定位模拟错误是否集中在低频或跨多轮的状态依赖。可以把同一策略的状态—动作前缀分别交给模拟器和真实环境，按轨迹长度与状态频度分层统计下一状态和奖励的一致率。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/c53793534833d30a40f3d18352735519-Paper-Conference.pdf)
- [ICLR 论文集条目](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c53793534833d30a40f3d18352735519-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
