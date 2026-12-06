---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments ｜ 研究AI智能体行为的方法框架：消费者选择实验证据"
authors: ["Manuel Cherep","Chengtian Ma","Abigail Xu","Maya Shaked","Patricia Maes","Nikhil Singh"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=xAPoscV2Bw
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006666) · [OpenReview](https://openreview.net/forum?id=xAPoscV2Bw) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/a_framework_for_studying_ai_agent_behavior_evidence_from_consumer_choice_experim/)

**英文标题：** A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments



**证据范围：** 全文

## 论文定位

ABXLAB 把购物代理的选择规则变成可测对象。学术上提供控制属性和呈现的行为实验；工程上可用来区分“完成代购”与“忠实表达用户偏好”。好比两家餐厅都能订到，真正想知道的是同一代理会不会一看到不同排版就换一家。

## 知识地图

选项集合与任务提示 → 页面受控干预 → 两件商品之间的选择 → 比较选择概率。价格和评分是内在属性，位置和提示是呈现因素；用户偏好画像另作实验条件。

## 论文精读

### Why — 研究动机

开放指令把权衡留给代理。普通成功率只校验有没有选出合适商品，不能说明代理实际优先考虑了什么。

### What — 核心方法

框架在交互环境和代理之间插入干预模块，在可比的商品对上修改价格、评分、浏览顺序及呈现提示。主结果是线性概率模型估计的绝对百分点变化，不是准确率，也不是相对百分比。

### How — 实现机制

1. 为浏览任务指定商品类别及候选对，记录代理最终选中的商品。
2. 分别在原始、评分匹配、价格与评分同时匹配条件下比较，避免把某些呈现差异和产品属性混为一谈。
3. 估计各因素的选择概率变化，对标准误作聚类调整；原始条件还设置同商品对的人类二选一参照。
4. 加入明确的用户偏好提示，观察各属性的估计效应是否同时移动。

### So What — 实验与证据

论文评估了 17 个模型、共逾 80,000 次试验；人类参照在原始条件下的先看到、较高评分、较低价格、提示效应分别为 4、5、9.4、9.9 个百分点，模型部分条件的估计变化超过 90 个百分点（PDF pp.5–6，表 2）。明确降低提示敏感性的画像可近乎消除提示效应，但增强某项显性偏好也会压低代理对其他属性的响应（PDF pp.8–9，图 5）。这些是受控选项对上的响应幅度，不是对真实消费者福利的测量。

### Now What — 对项目的启发

**我的判断：** 对代购系统增加反事实页面回放：只换呈现、保留商品事实，检查选择翻转；同时检验预算、评分和用户软偏好能否在冲突时按优先级折衷。

## 术语词典

- **百分点（pp）：** 两个选择概率的绝对差值。
- **匹配条件：** 将候选在评分或价格等字段设为一致，以隔离其他因素。

## 批判性评估

**我的判断：** 二选一假定足以表征待测权衡，而真实购物可以延期、继续搜索或拒绝购买。人类参照只覆盖原始实验，不能把所有匹配条件下的代理效应推广成人机差距。后续可给两组同样的退出选项和用户预算，用决策效用与选择翻转率并行评估。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/6739d8df16b5bce3587ca5f18662a6aa-Paper-Conference.pdf)；页码均指 PDF 页。

项目：[[iclr-2026-agent-reading]]。
