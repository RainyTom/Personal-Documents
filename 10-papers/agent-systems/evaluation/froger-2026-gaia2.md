---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Gaia2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments ｜ Gaia2：在动态异步环境中对LLM代理进行基准测试"
authors: ["Romain Froger","Pierre Andrews","Matteo Bettini","Amar Budhiraja","Ricardo Silveira Cabral","Virginie Do","Emilien Garreau","Jean-Baptiste Gaya","Hugo Laurençon","Maxime Lecanu","Kunal Malkan","Dheeraj Mekala","Pierre Menard","Gerard Moreno-Torres Bertran","Ulyana Piterbarg","Mikhail Plekhanov","Mathieu Rita","Andrey Rusakov","Vladislav Vorotilov","Mengjue Wang","Ian Yu","Amine Benhalloum","Grégoire Mialon","Thomas Scialom"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=9gw03JpKK4
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Gaia2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011091) · [OpenReview](https://openreview.net/forum?id=9gw03JpKK4) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/gaia2_benchmarking_llm_agents_on_dynamic_and_asynchronous_environments/)

**英文标题：** Gaia2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments



**证据范围：** 全文

## 论文定位

Gaia2 测的是代理在会独立变化的模拟应用中，能否按依赖和时间约束完成必要操作。学术上把时间、环境变化和协作变成可拆分的变量；工程上可用于区分能力不足与超时。好比自动助理订好了会议，但等到场地释放截止后才确认，也算失败。

## 知识地图

ARE 提供异步模拟、事件和工具；Gaia2 的场景按执行、搜寻、歧义、适应、时间、噪声、代理协作划分（PDF p.5，图 4）；写操作验证器给出结果。三者分别对应环境、任务需求和判分逻辑。

## 论文精读

### Why — 研究动机

静态工具任务往往等代理自己提交下一步。异步系统里通知可能在推理期间到达，已知信息可能失效，正确性还取决于代理何时行动。

### What — 核心方法

不是看最终回答像不像标准答案，而是把行为轨迹与最小必要写操作集合比对。独立目标允许换序，读取动作不伤害动作评分，但仍受运行预算限制；必须满足的依赖不能打乱。

### How — 实现机制

1. ARE 用按时间触发的事件更新环境，通过工具和通知交付代理可观察的信息。
2. 对照预先定义的必要操作，分别校验工具调用与参数、依赖关系、时间窗口和完成度；固定字段精确比对，自由文本按 rubric 判定。
3. 模型使用共同 ReAct 脚手架，场景运行三次；总体单次通过率是各能力切分的平均值，而非挑选三次中的最好一次（PDF pp.6–7，表 2）。

### So What — 实验与证据

| 指标 | 结果与口径 | 来源 |
|---|---|---|
| 验证器表现 | 450 条人工标注轨迹上，与人工的一致率 0.98、精确率 0.99 | PDF p.6，表 1 |
| 总体通过率 | GPT-5（high）42.1% pass@1；整体最高但 Time 并不领先 | PDF pp.6–7，表 2 |

### Now What — 对项目的启发

**我的判断：** 跑异步代理应同时记录操作顺序、外部事件和预算终止原因。对相同任务加一组放宽时间约束的实验，用来定位失败，而不是把总分直接解释为推理能力。

## 术语词典

- **ARE：** 可模拟时钟、应用和代理交互的环境平台。
- **写操作验证：** 核验能改变环境状态的调用及其参数、时机和依赖。

## 批判性评估

**我的判断：** 最小写操作清单假定已经覆盖所有合法的任务实现；自由文本规则也可能误判。人工标注轨迹验证了判分与标注的吻合程度，但没有说明模型能应对真实服务延迟分布和通知缺失。可在同一脚手架里回放经脱敏的时序日志，分开报告晚到、漏报与异序事件下的结果。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/c26a67e0470774df98c12480ec5d2d7b-Paper-Conference.pdf)；页码均指 PDF 页。

项目：[[iclr-2026-agent-reading]]。
