---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "GTool: Graph Enhanced Tool Planning with Large Language Model ｜ GTool：基于大型语言模型的图增强工具规划"
authors: ["Wenjie Chen","Di Yao","Wenbin Li","Xuying Meng","Chang Gong","Jingping Bi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=bn47cqGQ7l
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# GTool: Graph Enhanced Tool Planning with Large Language Model

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008576) · [OpenReview](https://openreview.net/forum?id=bn47cqGQ7l) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/gtool_graph_enhanced_tool_planning_with_large_language_model/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/715cf37ace0cb884530ab593eea6a50c-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：GTool 给 LLM 一个带请求语境的工具依赖表示，而不只给工具名。学术价值是把缺边预测作为规划的辅助任务；工程价值是为有历史调用记录的目录提供依赖提示。像看菜谱时不只找食材，还知道哪步的产物是下一步的输入。

## 知识地图

历史轨迹 → 工具图 → 请求节点 → GNN 聚合 → 图向量提示 → 调用计划；掩边预测辅助训练（图 2–3）。

## 论文精读

### Why — 研究动机

工具语义相关不等于可以按任意顺序组合。真实调用日志又不会记录每一种合法连接，只把观察过的边当成全部依赖会遗漏候选。

### What — 核心方法

GTool 用有向工具图表示依赖，用 GNN 把查询语境与图结构压缩为向量，并与工具名、用户请求一起交给 LLM 生成轨迹。目标是规划而非实际传参执行。

### How — 实现机制

1. 根据历史轨迹建立有向依赖图，并给节点编码语义。
2. 为新请求加入一个汇聚节点，从各工具节点指向它。
3. 训练时遮掉部分已知边，让模型预测连边，同时学习计划生成；推理时使用请求节点的编码增强 LLM 输入（§3，PDF 第 3–5 页）。

### So What — 实验与证据

PDF 第 6 页表 1，同用 Llama-2-7B，在 HuggingFace 工具规划集：

| 方法 | 节点 F1 ↑ | 连边 F1 ↑ | 归一化编辑距离 ↓ |
|---|---:|---:|---:|
| GNN4Plan | 0.4853 | 0.2418 | 0.5267 |
| GTool | 0.7913 | 0.5403 | 0.2537 |

三项分别衡量选工具、保依赖和调用顺序；它们不计端到端执行。§5.3 还指出，极高缺边时 Qwen3-14B 上的优势会逆转（PDF 第 8 页，图 4 及讨论）。

### Now What — 对项目的启发

**我的判断：** 用只读文档处理工具先做试点，比较纯文字目录与图增强计划；随后由类型和权限校验器检查计划，不直接执行预测出来的边。

## 术语词典

- **GNN**：沿图边汇聚节点信息的神经网络。
- **缺边预测**：利用已知图与节点语义学习可能的依赖。

## 批判性评估

**我的判断：** 随机遮边不必然代表新工具没有日志或某一类工作流失踪。可以按工具家族整体留出并做可执行回放，分开测图对已见组合与未见组合的价值。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/715cf37ace0cb884530ab593eea6a50c-Paper-Conference.pdf)：§3–5，图 2–4，表 1。

项目：[[iclr-2026-agent-reading]]。
