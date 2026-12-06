---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "EvoTest: Evolutionary Test-Time Learning for Self-Improving Agentic Systems ｜ EvoTest：用于自我改进智能系统的进化式测试时学习方法"
authors: ["Yufei He","Juncheng Liu","Yue Liu","Yibo Li","Tri Cao","Zhiyuan Hu","Xinxing Xu","Bryan Hooi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=JFnnajbkvP
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# EvoTest: Evolutionary Test-Time Learning for Self-Improving Agentic Systems

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010217) · [OpenReview](https://openreview.net/forum?id=JFnnajbkvP) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/evotest_evolutionary_test-time_learning_for_self-improving_agentic_systems/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/aa5b64942bfef625403b355214b871e0-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 用进化搜索把一局游戏的交互日志变成下一局可测试的策略变体。
- **学术价值：** J-TTL 把单次通关评估改成跨回合学习评估，区分初始能力与在线适应。
- **工业价值：** 对固定 API 模型，可把策略改进做成可回滚的配置变更，不必重新训练底座。
- **直觉类比：** 教练看录像写新战术，不是训练球员的肌肉；打法不奏效，还能换回旧方案。

## 知识地图

固定底座 → Actor 执行 → 轨迹与得分 → Evolver 提出变体 → 候选选择 → 下一局；评估看整段学习曲线。

## 论文精读

### Why — 研究动机

新环境里，知道一般解题策略不等于掌握这个游戏的规则和长程依赖。单局失败往往只留下稀疏得分，但游戏文本还能反映动作无效、状态变化和已触发事件。J-TTL 允许同一游戏连续重开，让是否能利用这类反馈成为可测问题。

### What — 核心方法

Actor 负责执行；Evolver 不更新模型参数，而是根据完整回放演化 agent 配置。它把经验保留、策略修改和候选选择分开，不要求最新修改永远取代旧策略（PDF pp. 3–6，图 1）。

### How — 实现机制

1. 挑选可执行的配置，运行 Actor，记录动作、观察和结果。
2. Evolver 读取轨迹，用结构化的 prompt 演化改写高层行为策略，并保留可供后续调用的经验。
3. 把新配置纳入候选；用 UCB 平衡已验证收益与候选探索，进而决定下一局试什么。

### So What — 实验与证据

J-TTL 表 1 的 AUC 衡量跨回合学习曲线的整体表现，而非最高单局得分。EvoTest 在六个游戏上的平均 AUC 对 Gemini 2.5 Flash 为 0.47、对 Claude 4 Sonnet 为 0.50（PDF p. 7，表 1）。以 Detective 为例，完整版本 AUC 为 0.94，移除 prompt 演化后为 0.52（PDF p. 9，表 3）；同一设定的消融说明策略演化不是可忽略的装饰。

### Now What — 对项目的启发

**我的判断：** 先给可重置工作流建立「冻结配置／只记经验／演化配置」三条学习曲线，连同更新耗时记录；配置版本和轨迹要能相互追溯。

## 术语词典

- **TTL：** 测试时从交互经验适应；此处不改底座参数。
- **UCB：** 上置信界，候选的历史收益与探索诱因共同决定选择。
- **AUC：** 学习曲线下面积；更早获得稳定表现也会反映在整体分数上。

## 批判性评估

**我的判断：** 机制依赖可重复尝试以及对照得分。相同游戏反复重开不区分规则归纳与熟悉固定解法；可加入保留规则、随机化初始状态的游戏变体，并将 Evolver 更新预算与普通反思法对齐。跨训练方式比较还要区分底座：表 1 的权重更新方法使用另一底座。

## 参考资料

- He 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/aa5b64942bfef625403b355214b871e0-Paper-Conference.pdf)，图 1、表 1–3。

项目：[[iclr-2026-agent-reading]]。
