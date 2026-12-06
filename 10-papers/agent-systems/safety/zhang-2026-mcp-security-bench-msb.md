---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents ｜ MCP安全基准（MSB）：大语言模型代理中模型上下文协议攻击基准测试"
authors: ["Dongsen Zhang","Zekun Li","Xu Luo","Xuannan Liu","Pei Pei Li","Wenjun Xu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=irxxkFMrry
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007929) · [OpenReview](https://openreview.net/forum?id=irxxkFMrry) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mcp_security_bench_msb_benchmarking_attacks_against_model_context_protocol_in_ll/)

**英文题名：** MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents  
**会议：** ICLR 2026  
**来源：** [官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/5fc47800ee5b30b8777fdd30abcaaf3b-Paper-Conference.pdf) · [官方论文集](https://proceedings.iclr.cc/paper_files/paper/2026/hash/5fc47800ee5b30b8777fdd30abcaaf3b-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** MCP 工具互操作不等于可信授权，评价应覆盖选工具、发请求和读结果。

**学术价值：** 按生命周期分解安全表现并保留任务效用指标。**工业价值：** 让工具接入验收覆盖参数边界和结果处理。**直觉类比：** 门禁不能只验证访客登记，还要限制可去楼层。

## 知识地图

规划与工具发现 → 调用授权 → 结果消费 → 安全结果与任务效用。

## 论文精读

### Why — 研究动机

如果只检查最终回答，就无法定位代理是在选错工具、发出错误请求，还是对不可信结果采取了后续行动。

### What — 核心方法

MSB 在多个工具环境中分别观察上述阶段，记录预设不安全结果与原用户任务结果；还用有无外部检测和阻断的对照分析防御代价。

### How — 实现机制

在统一任务上下文中采集端到端轨迹，把不安全结果与任务效用分开评分；按生命周期及工具配置分组，使防守方能定位应该强化的边界（PDF 第 7–10 页）。

### So What — 实验与证据

PDF 第 10 页表 4：Llama3.1 8B 在同一基准平均下从无防御到有防御，ASR（不安全目标达成）从 19.74% 降至 12.24%，PUA（受干扰时的用户任务成功）从 34.10% 降至 28.08%。只报告拦截结果会掩盖代价。

### Now What — 对项目的启发

**我的判断：** 对工具登记和调用意图做独立授权；最小化参数与返回数据，工具结果保持数据身份。用端到端测试验证限制是否既阻断越权又给合法任务保留路径。

## 术语词典

- **MCP**：代理发现并调用外部工具的互操作协议。
- **PUA**：存在对抗干扰时的用户任务完成指标。

## 批判性评估

**我的判断：** 基准假设被测配置覆盖有意义的工具信任边界；不能据此估计真实组织的风险频率。后续可对同一任务集比较模型前置提醒与独立权限门控，按阶段报告越权阻断、误拦截和完成率。

## 参考资料

- Dongsen Zhang、Zekun Li、Xu Luo、Xuannan Liu、Pei Pei Li、Wenjun Xu，MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents，ICLR 2026。[正式全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5fc47800ee5b30b8777fdd30abcaaf3b-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
