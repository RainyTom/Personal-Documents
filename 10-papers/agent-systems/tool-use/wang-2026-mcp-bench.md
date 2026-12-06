---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers ｜ MCP-Bench：通过MCP服务器对使用LLM代理处理复杂现实任务进行基准测试的工具"
authors: ["Zhenting Wang","Qi Chang","Hemani Patel","Shashank Biju","Cheng-En Wu","Quan Liu","Aolin Ding","Alireza Rezazadeh","Ankit Shah","Yujia Bao","Eugene Siow"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=fe8mzHwMxN
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10008216) · [OpenReview](https://openreview.net/forum?id=fe8mzHwMxN) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mcp-bench_benchmarking_tool-using_llm_agents_with_complex_real-world_tasks_via_m/)

**证据范围：** 全文

## 论文定位

**一句话：** MCP-Bench 用在线 MCP 服务构建多步任务，同时检查单次调用和整条任务轨迹。**学术价值：** 区分接口正确、工具协同与答案有据。**工业价值：** 为端到端工具助理提供可拆解的回归诊断。**直觉类比：** 能拨通每个部门的电话，不代表能把多部门材料合成准确报告（PDF §2–4）。

## 知识地图

真实 MCP 服务 → 单／多服务任务 → 工具发现与结果传递 → 规则检查 × 轨迹评分。

## 论文精读

### Why — 研究动机

题目若直接写出工具名与调用步骤，测到的可能只是照单填参。真实请求经常只给目标；代理需要从含糊需求识别服务、规划先后，并把前一次的观测转化成后续调用条件（PDF 第 1–3 页）。

### What — 核心方法

使用 28 个在线 MCP 服务、250 个工具构建面向金融、旅行、科研等领域的任务；包含单一服务内协作，也包含多个服务之间的工作流（PDF 第 1 页、表 2）。

### How — 实现机制

1. 用具有输入输出依赖的工具组合构造题目；题面不规定工具名和执行路径。
2. 运行代理并保留调用参数、返回结果与最终答复。按规则检查工具名称、参数 schema 与调用执行等情况。
3. 用分维度 rubrics 评估任务完成、工具运用、答案依据与规划效率；打乱评分维度顺序后多次评分并汇总，以减少顺序效应（PDF 第 5–7 页）。

### So What — 实验与证据

| 同一基准 | 关键结果 | 原文 |
|---|---|---|
| 单／多服务任务总体评分（归一化 rubric，再按任务平均） | gpt-5 为 0.749，o3 为 0.715，gpt-oss-120b 为 0.692 | PDF 第 7 页，表 3 |
| 合法工具名与 schema 合规率 | gpt-5、o3 等多个模型在这两项均超过 98%；与综合评分不是同一口径 | PDF 第 7 页，表 3 与正文 |

### Now What — 对项目的启发

**我的判断：** 先追踪「从哪个返回提取了什么字段、下游怎样使用」，再做综合标签。若 schema 合规但交付失败，先排查工具链依赖和证据遗漏，不要盲目改 JSON 格式提示。

## 术语词典

- **MCP：** 模型经标准协议连接外部工具。
- **Schema compliance：** 传入参数符合工具声明的结构；不代表语义或业务规则正确。

## 批判性评估

**我的判断：** 以在线服务提高真实性，隐含服务可用性和返回变化不会主导模型比较。综合评分也依赖模型评审能分辨可接受的多条工具路径。可对同一批任务同时保留冻结返回与在线返回，在相同代理设置下复评，并用人工可校验样本估计裁判与实证验收的偏差。

## 参考资料

- [ICLR 2026 Proceedings：MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers](https://proceedings.iclr.cc/paper_files/paper/2026/hash/9e4b14eb6f16fe7b5818a8d633a0606a-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/9e4b14eb6f16fe7b5818a8d633a0606a-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
