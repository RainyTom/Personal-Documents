---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "R-WoM: Retrieval-augmented World Model For Computer-use Agents ｜ R-WoM：用于计算机使用代理的检索增强世界模型"
authors: ["Kai Mei","Jiang Guo","Shuaichen Chang","Mingwen Dong","Dongkyu Lee","Xing Niu","Jiarong Jiang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=5ZaoXB3MdP
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# R-WoM: Retrieval-augmented World Model For Computer-use Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10011447) · [OpenReview](https://openreview.net/forum?id=5ZaoXB3MdP) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/r-wom_retrieval-augmented_world_model_for_computer-use_agents/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6057cd2bc818e9ae2113151ae2a5bbaa-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：先查与任务相关的教程，再把不同候选动作向未来推演。学术价值是区分检索增强决策和检索增强世界模型；工业价值是让已有操作文档直接参与策略选择。像翻着手册彩排，而不是照抄手册。

## 知识地图

检索与重排 → 策略提出候选 → 教程约束后继状态和回报预测 → 选动作 → 读取实际反馈。

## 论文精读

### Why — 研究动机

无证据的语言模型可能把旧版本知识当作当前事实，且错误会沿推演传播。论文用下一状态识别、完整步骤对齐、里程碑评估探查这个问题。

### What — 核心方法

R-WoM 不仅把教程交给策略，还用它为世界模型的多步 rollout 提供依据（PDF 第 6 页图 2）。

### How — 实现机制

按任务检索及重排教程；在当前观察下生成候选思考与动作；用教程模拟各候选的后继轨迹并估计回报；真实环境只执行选中的当前动作，进入下一轮（第 6 页算法 1）。

### So What — 实验与证据

第 8 页表 2（3 次运行，值为论文报告的任务成功率）：

| Qwen-2.5-VL-72B | OSWorld | WebArena |
|---|---:|---:|
| Vanilla | 26.36 ± 2.32 | 21.84 ± 0.42 |
| 仅 RAG | 30.84 ± 1.07 | 22.42 ± 0.42 |
| R-WoM | 37.48 ± 2.29 | 28.49 ± 0.43 |

### Now What — 对项目的启发

**我的判断：** 可先把产品手册分版本入库，观察检索是否帮智能体排除不可能的分支，而不只评估有没有找到相关文字。

## 术语词典

Rollout：沿候选动作在想象环境中展开未来若干步。里程碑：通向目标的中间进展。

## 批判性评估

**我的判断：** 教程必须和当前环境足够匹配。第 10 页表 3 专门研究教程稀缺，却无法覆盖文档存在但已过时的失配；后续可固定任务与检索召回，系统替换教程版本，测错误推荐是否随推演变深而累积。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/6057cd2bc818e9ae2113151ae2a5bbaa-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/6057cd2bc818e9ae2113151ae2a5bbaa-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
