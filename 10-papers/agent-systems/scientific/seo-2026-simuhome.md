---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "SimuHome: A Temporal- and Environment-Aware Benchmark for Smart Home LLM Agents ｜ SimuHome：智能家居LLM代理的时间与环境感知基准"
authors: ["Gyuhyeon Seo","Jungwoo Yang","Junseong Pyo","Nalim Kim","Jonggeun Lee","Yohan Jo"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=LCS1WsGvha
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# SimuHome: A Temporal- and Environment-Aware Benchmark for Smart Home LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010052) · [OpenReview](https://openreview.net/forum?id=LCS1WsGvha) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/simuhome_a_temporal-_and_environment-aware_benchmark_for_smart_home_llm_agents/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/43456e781fac3a034842f0807860474a-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** SimuHome 用有时钟和物理状态的家居模拟器，考察代理能否执行、调度或恰当地拒绝请求。 **学术价值：** 区分指令理解和最终状态正确性。 **工业价值：** 为发布前的自动化预演提供评测范式。 **直觉类比：** 不只看烤箱定时器有没有设好，还要快进确认设备有没有在正确时刻完成。

## 知识地图

自然语言请求 → Matter 风格设备接口 → 模拟时钟和环境状态演进 → 状态验收或语言裁判（§3–4）。

## 论文精读

### Why — 研究动机

设备操作可改变温湿度，运行中的设备也会在未来完成任务。静态工具调用数据很难区分「注册了自动化」与「自动化按预期完成」。

### What — 核心方法

基准把家居任务分成状态查询、隐含意图、明确控制，以及按时间、按事件、多设备协同三类调度。每类都包含可行和不可行请求，后者要求指出为什么无法完成（PDF 第 4–6 页）。

### How — 实现机制

1. 从初始家居状态与请求启动单个 episode；代理通过 API 查询设备及环境。
2. 根据当前状态立即调用设备，或提交将来执行的计划；模拟器加速时钟，检查后续状态。
3. 物理结果由模拟器检验；语言回答或不可行解释交给 LLM 裁判（PDF 第 6 页，§4.3）。

### So What — 实验与证据

论文测试 18 个代理、600 个 episode；每种请求的可行和不可行版本各 50 个（PDF 第 1、6 页）。表 1（PDF 第 7 页）中 GPT-5.1 的可行明确控制成功率为 86%，可行的按时间、按事件、多设备协同调度分别为 60%、72%、56%，均由模拟器判定。不可行的协同调度为 44%，但用语言裁判评分，不应与状态通过率混作同一口径。

### Now What — 对项目的启发

**我的判断：** 在家庭自动化中，先验收承诺的执行时间、终止条件和最终设备状态，并给「不会执行」设置显式的验收样例。

## 术语词典

- **Matter：** 智能家居设备互通规范，本文以其设备通信和操作语义为模拟基础。
- **时间加速：** 在模拟器里快速推进未来状态，避免按真实时间等待计划结束。

## 批判性评估

**我的判断：** 预演价值依赖模拟设备与实际设备行为一致；论文的模拟通过不能说明真实设备重启、断联或状态回报延迟时也会成功。后续用安全的灯具或虚拟设备做硬件在环对照，分别注入断联和迟到事件，记录模拟与实际终态不一致的比例。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/43456e781fac3a034842f0807860474a-Paper-Conference.pdf)：§3–4、表 1。

项目：[[iclr-2026-agent-reading]]。
