---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: iclr-2026-agent-reading
---

# CLI Agent 评测论文精读 | Terminal-Bench：验收的是容器终态，不是命令看起来对

**英文标题：** Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces

**作者：** Mike A. Merrill、Alexander G. Shaw、Nicholas Carlini、Boxuan Li、Harsh Raj 等 · **会议：** ICLR 2026

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/444a3737adaee10d86ad2ef5f74468e6-Paper-Conference.pdf) · 笔记：[[merrill-2026-terminal-bench]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

Terminal-Bench 2.0 测代理能不能在给定命令行环境里把任务做到可执行的验收标准。学术上将自由操作与确定性验收结合；工程上可把模型、执行框架和环境一起比较。好比交付一套能运行的工程环境，评分脚本不会因为代理说“安装完成”就通过。

## 知识地图

任务说明规定目标，Dockerfile 规定起点，测试定义接受的终态，参考脚本证明可解。Harbor 运行评测，模型通过自身脚手架与容器交互；人工审计则检查基准任务本身的说明、可解性和完整性。

## 论文精读

### Why — 研究动机

工具会不会执行单条命令，与代理能否在反复检查和修正后完成一项 CLI 工作，是两个问题。真实风格任务还要求读取环境反馈，并协调文件、依赖和运行时状态。

### What — 核心方法

让代理自由执行命令，再用隐藏测试验证最终容器状态。任务没有要求重现参考脚本的每一步，因此同一终态允许不同实现路径；通过也不直接代表过程最安全、最简洁。

### How — 实现机制

1. 从社区提交中筛选任务，核对指令是否覆盖测试要求、参考实现是否能通过、起始环境是否会暴露不该提供的答案。
2. 用 Harbor 在隔离环境中启动实例；代理依据说明操作，不把参考解答当作上下文。
3. 对终态运行测试；对支持的模型与脚手架组合重复基准至少五轮，附录列出全部组合（PDF pp.3–4、6，图 2–3、§3；PDF p.81，表 2）。

### So What — 实验与证据

Terminal-Bench 2.0 纳入 89 个任务（PDF p.3，§2.2）。论文报 Codex CLI + GPT-5.2 平均任务解决率 63%，Terminus 2 + Claude Opus 4.5 为 58%，Terminus 2 + Gemini 3 Pro 为 57%（PDF pp.3、6–7，图 1、§4）。图 1 为每个模型选其最佳被测脚手架，所以这些是组合成绩，不是统一脚手架下的模型排名。

### Now What — 对项目的启发

**我的判断：** 在内部选型中先固定容器、预算和脚手架对比模型；再固定模型对比工具封装。对实际交付另记耗时、资源消耗及非预期文件变更。

## 术语词典

- **Resolution rate：** 单个尝试是否到达测试认可的终态，再对尝试汇总。
- **Oracle solution：** 用来证明指定起点下任务可解的参考方案，不是唯一允许路径。

## 批判性评估

**我的判断：** 隐藏测试假定覆盖关键终态；人工审计提高可信度，却不能保证未测试的副作用不存在。89 个筛选任务上的结果也不能直接代表带真实审批和共享资源的 CLI 运维。可在同样任务上增加权限边界与副作用审计，分报功能通过率和安全验收率。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/444a3737adaee10d86ad2ef5f74468e6-Paper-Conference.pdf)；页码均指 PDF 页。
