---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Go-Browse: Training Web Agents with Structured Exploration ｜ Go-Browse：使用结构化探索训练网页智能体"
authors: ["Apurva Gandhi","Graham Neubig"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=IpzRWE52yw
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Go-Browse: Training Web Agents with Structured Exploration

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010264) · [OpenReview](https://openreview.net/forum?id=IpzRWE52yw) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/go-browse_training_web_agents_with_structured_exploration/)

**会议：** ICLR 2026 · [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/e0c50c0e78db8d9d881c79cac775e499-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** Go-Browse 把探索网站改成图搜索，从目标环境自动采集训练轨迹。**学术价值：** 让独立 episode 之间共享发现。**工业价值：** 为可控站点采集训练示例。**直觉类比：** 逛商场先记下楼层和入口，再去新发现的店里练操作。

## 知识地图

网页前沿 → 导航/局部任务 → 可行性过滤 → 执行与收集 → 微调网页代理。

## 论文精读

### Why — 研究动机

一条从首页独立开始的探索轨迹有天然的覆盖偏置：容易遇到的页面重复出现，难发现的页面即使被某次访问也不容易在以后复用。

### What — 核心方法

URL 是节点，连接页面的操作轨迹是边；图的外层循环控制全站覆盖，页内循环发掘该页面能执行的操作。不是让图取代策略，而是用图来组织采样。

### How — 实现机制

（1）从 frontier 选页；（2）NavExplorer 发掘相邻页面，PageExplorer 提议本页任务；（3）FeasibilityChecker 过滤不可行任务；（4）Solvers 执行可行任务并采集轨迹。训练使用成功示范（PDF 第 4–6 页、图 1）。

### So What — 实验与证据

WebArena 数据含 9,504 条成功轨迹、39,339 个成功轨迹步骤（PDF 第 6 页表 1）。表 3 的任务成功率（PDF 第 7 页）：

| Qwen2.5-7B 系列 | 整体 | 购物后台 | GitLab |
|---|---:|---:|---:|
| NNetNav-7B | 18.8% | 14.3% | 19.9% |
| Go-Browse-7B | 21.7% | 25.3% | 15.3% |

收益随站点变动，不宜用整体结果替代逐站诊断。

### Now What — 对项目的启发

**我的判断：** 在自有沙箱中把采样停止条件设成新页面或新操作类型的边际覆盖，而不是累计生成了多少条轨迹。

## 术语词典

- **Frontier：** 已发现、待探索的网页集合。
- **成功轨迹：** 一连串可执行浏览器动作最终完成任务的示范。

## 批判性评估

**我的判断：** URL 可复用不代表 URL 对应唯一状态：角色、页面数据与已执行操作可能使同一地址行为不同。可固定站点交互预算，对照 URL 去重与 URL 加页面状态去重，并在不同初始页面状态复测成功率。

## 参考资料

- [Go-Browse: Training Web Agents with Structured Exploration · ICLR 2026 官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e0c50c0e78db8d9d881c79cac775e499-Abstract-Conference.html)。

项目：[[iclr-2026-agent-reading]]。
