---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MCPMark: A Benchmark for Stress-Testing Realistic and Comprehensive MCP Use ｜ MCPMark：用于压力测试真实且全面的MCP使用情况的基准"
authors: ["Zijian Wu","Xiangyan Liu","xinyuan zhang","Lingjun Chen","Fanqing Meng","Lingxiao Du","Yiran Zhao","Fanshi Zhang","Yaoqi Ye","Jiawei Wang","Zirui Wang","Jinjie Ni","Yufan Yang","Arvin Xu","Michael Qizhe Shieh"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=uobROwBsJm
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MCPMark: A Benchmark for Stress-Testing Realistic and Comprehensive MCP Use

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006866) · [OpenReview](https://openreview.net/forum?id=uobROwBsJm) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mcpmark_a_benchmark_for_stress-testing_realistic_and_comprehensive_mcp_use/)

**证据范围：** 全文

## 论文定位

**一句话：** MCPMark 把代理置于可重置环境，由程序检查任务结束后的真实状态。**学术价值：** 把偶尔成功和重复成功明确分开。**工业价值：** 可借鉴为有写入动作的隔离式回归测试。**直觉类比：** 不看助理说「表格更新好了」，而是打开表格检查，并换回原表重做（PDF 图 1、§3）。

## 知识地图

整理初始状态 → 自然语言目标与程序验收器 → 代理执行写读等操作 → 验收末态 → 重置并复跑。

## 论文精读

### Why — 研究动机

偏读取、链路短的工具题目，不足以暴露更新多处资源、维持一致状态或达成一组末态约束时的错误（PDF 第 1–2 页）。

### What — 核心方法

对 Filesystem、GitHub、Notion、Playwright、PostgreSQL 构建共 127 个任务，基于 38 个整理过的初始状态；每题有自然语言要求与程序化验证（PDF 第 4–5 页）。

### How — 实现机制

1. 人类领域专家与任务生成代理合作设计场景，配套编写并反复核对验收脚本。
2. 初始化对应环境，让最小代理框架通过 MCP 循环调用；执行后检查环境状态是否满足要求。
3. 将环境重置为相同起点；由独立重复运行得到单次、至少一次与每次均成功的指标（PDF 第 4–6 页）。

### So What — 实验与证据

| MCPMark-Agent 同一评测 | pass@1：单次 | pass@4：四次至少一次 | pass^4：四次均成功 |
|---|---:|---:|---:|
| gpt-5-medium | 52.56% | 68.50% | 33.86% |

来源：PDF 第 6–7 页，§3.1、表 2；pass@1 为四次独立运行的平均。复跑能扩大成功覆盖，不代表能稳定重复同一结果。

### Now What — 对项目的启发

**我的判断：** 对写操作先固定起始镜像并定义不应改变的资源；回归面板同时看首次成功和重复稳定度，不能用「多试几遍至少成功一次」取代交付可靠性。

## 术语词典

- **CRUD：** 创建、读取、更新、删除。
- **末态校验：** 按执行结束时的环境状态判定，不要求动作次序等同于参考示范。

## 批判性评估

**我的判断：** 方法假设验收脚本涵盖重要业务约束。想要的字段都改对，并不自动说明中途没有多余写操作；若验收只查最终目标，短暂副作用可能漏检。可在受控环境中同时记录对象变更审计、禁止改动断言与末态成功率，复跑观察三者何时分离。

## 参考资料

- [ICLR 2026 Proceedings：MCPMark: A Benchmark for Stress-Testing Realistic and Comprehensive MCP Use](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8138d211ce8790fdfbeeeb9781838a37-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/8138d211ce8790fdfbeeeb9781838a37-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
