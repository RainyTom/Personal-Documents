---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "The Tool Decathlon: Benchmarking Language Agents for Diverse, Realistic, and Long-Horizon Task Execution ｜ 工具十项全能：用于评估语言代理在多样化、现实化及长期任务执行方面的基准测试"
authors: ["Junlong Li","Wenshuo Zhao","Jian Zhao","Weihao Zeng","Haoze Wu","Xiaochen Wang","Rui Ge","Yuxuan Cao","Yuzhen Huang","Wei Liu","Junteng Liu","Zhaochen Su","Yiyang Guo","Fan Zhou","Lueyang Zhang","Juan Michelini","Xingyao Wang","Xiang Yue","Shuyan Zhou","Graham Neubig","Junxian He"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=z53s5p0qhf
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# The Tool Decathlon: Benchmarking Language Agents for Diverse, Realistic, and Long-Horizon Task Execution

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006492) · [OpenReview](https://openreview.net/forum?id=z53s5p0qhf) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/the_tool_decathlon_benchmarking_language_agents_for_diverse_realistic_and_long-h/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/5783212d85c205ef823b8974d44872c5-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：Toolathlon 把代理放进预置应用环境执行跨应用任务，用脚本检查最终状态。学术价值是将环境真实性与可重复验证放在一起；工程价值是提供工作流验收样板。像实操考试直接检查日历与交付文档，而不是只听考生复述步骤。

## 知识地图

人工选题 → 软件环境初始化 → MCP 与本地工具 → 代理执行 → 任务专用脚本（PDF 第 5 页，图 2）。

## 论文精读

### Why — 研究动机

简化任务可能只考一两次 API 调用；现实工作还要求从带上下文的应用状态中找信息，协调不同工具并把结果落到指定位置。

### What — 核心方法

任务状态不是统一空白模板：一些任务从现成课程或财务表格开始；指令更像目标说明，不逐条指定操作。评测既可匹配静态标准，也可从动态环境读取参照（§2–3）。

### How — 实现机制

1. 为任务配置环境和 MCP 服务，加载所选服务内的完整工具集，而不是仅给出标准答案涉及的工具。
2. 在独立容器运行代理；为需初始化的任务清理并装填初始数据。
3. 任务脚本基于终态或参照流程进行确定性检查（PDF 第 5–7 页）。

### So What — 实验与证据

论文汇总 108 项任务、32 个 MCP 服务及其 604 个工具，其中 72 项需初始状态（PDF 第 6 页表 2）。同基准三次运行中（PDF 第 7 页表 3）：

| 模型 | 平均 Pass@1 | Pass@3 | 三次都通过 | 平均轮次 |
|---|---:|---:|---:|---:|
| Claude-4.5-Sonnet | 38.6% | 51.9% | 20.4% | 20.2 |
| DeepSeek-V3.2-Exp | 20.1% | 27.8% | 12.0% | 26.0 |

Pass@3 是至少一次通过的任务比例，不是单次可靠性。

### Now What — 对项目的启发

**我的判断：** 给文档、日历、文件整理流程建立状态快照与验收谓词，同时记录重复运行的一致性；不要因系统某次演示成功就默认稳定。

## 术语词典

- **MCP**：向代理提供工具入口的协议。
- **环境终态**：动作结束后应用中实际保留下来的数据与产物。

## 批判性评估

**我的判断：** 任务脚本假设终态能充分代表成功，未被断言覆盖的附带修改可能漏检；主实验又预选了有用的服务范围。可对同一批任务额外核对未授权字段是否不变，并分开测试无关服务变多时的性能。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/5783212d85c205ef823b8974d44872c5-Paper-Conference.pdf)：§2–5，图 2，表 2–3。

项目：[[iclr-2026-agent-reading]]。
