---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Code Driven Planning with Domain-Adaptive Selector ｜ 基于代码的规划与领域自适应选择器"
authors: ["Zikang Tian","Shaohui Peng","Di Huang","Jiaming Guo","Ruizhi Chen","Rui Zhang","Xishan Zhang","Yuxuan Guo","Zidong Du","Qi Guo","Ling Li","Yewen Pu","Xing Hu","Yunji Chen"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=yDbJHQlrbf
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Code Driven Planning with Domain-Adaptive Selector

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006576) · [OpenReview](https://openreview.net/forum?id=yDbJHQlrbf) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/code_driven_planning_with_domain-adaptive_selector/)

**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7ede97c3e082c6df10a8d6103a2eebd2-Paper-Conference.pdf) · [ICLR 会议条目](https://iclr.cc/virtual/2026/poster/10006576)  

**证据范围：** 全文

## 论文定位

- **一句话：** CoPiC 用 LLM 生成可复用的规划程序，再由环境适配的选择器挑选动作计划。
- **学术价值：** 将候选生成和长期回报估计分开，检验二者各自带来的效果。
- **工业价值：** **我的判断：** 适合低延迟、重复出现的仿真流程；节省的在线请求要与前期学习成本一起算。
- **直觉类比：** 让顾问写几套排程规则，日常由熟悉现场的调度员挑出一套，不用每一步都召回顾问。

## 知识地图

任务与观测 → 多个规划程序产出候选 → 选择器估值 → 执行与记录 → 汇总历史并改进程序／训练选择器。

## 论文精读

### Why — 研究动机

通用 LLM 知道典型的操作顺序，却不一定知道当前环境中哪些前置条件成立。每一步都追问模型，增加请求开销，而且即时反馈未必揭示长期计划质量。

### What — 核心方法

候选计划不是直接向模型逐个索要的静态文本，而是由高层规划程序随观察产生。选择器是另一个可学习的模块，从交互回报中适应目标环境。

### How — 实现机制

1. 用 LLM 初始化一组规划程序，按当前任务与观察生成多个候选动作序列。
2. 由选择器估计候选质量，执行被选中的方案，从环境收集轨迹与结果。
3. 学习阶段汇总历史，给 LLM 用于改进程序；并以 RL 更新选择器，使它不只依据表面合理性评分（PDF 第 4–6 页，图 2）。

### So What — 实验与证据

PDF 第 7 页表 1 的 ALFWorld 子任务对照，SR 是成功率，Cost 为论文统计的 token 数：

| 子任务 | CoPiC | AdaPlanner |
|---|---|---|
| Pick | 100.00%；0.05M | 100.00%；0.63M |
| Examine | 100.00%；0.04M | 64.44%；1.95M |

并非每个任务成功率都领先所有方法：同表 Pick Two 上 CoPiC 的 95.29% 低于 REPL-plan 的 100.00%。第 8 页表 2 另测 NetHack 与 StarCraft II 单位建造。

### Now What — 对项目的启发

**我的判断：** 可以先给重复工作流做多个可审阅的候选模板，再用离线历史做排序验证，单独记录候选覆盖率与排序错失率。

## 术语词典

- **规划程序：** 输入任务与状态、输出候选计划的代码，不等于计划本身。
- **域适配选择器：** 依据指定环境的数据和回报学会挑选候选的模块。
- **TSL：** 论文的 Test Set Learning 变体，不应与默认训练设置混为一谈。

## 批判性评估

**我的判断：** 选择器只能在候选中取舍，隐含假设是高质量计划已在候选里。仿真里的成功率与 token 数不能回答迁移、人工维护和总延迟。建议固定候选生成器，在未见过的环境规则下先测 oracle 候选覆盖，再测选择器实际命中及摊销开销。

## 参考资料

- [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/7ede97c3e082c6df10a8d6103a2eebd2-Paper-Conference.pdf)：第 4–6 页图 2 看规划和学习环；第 7–8 页表 1–2 看各环境分项。

项目：[[iclr-2026-agent-reading]]。
