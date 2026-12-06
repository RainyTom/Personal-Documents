---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "WARC-Bench: Web Archive based Benchmark for GUI Subtask Executions ｜ WARC-Bench：基于网络存档的GUI子任务执行基准"
authors: ["Sanjari Srivastava","Gang Li","Cheng Chang","Rishu Garg","Manpreet Kaur","Charlene Y. Lee","Yuezhang Li","Yining Mao","Ignacio Cases","Yanan Xie","Peng Qi"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Hgw56DUFzD
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# WARC-Bench: Web Archive based Benchmark for GUI Subtask Executions

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010372) · [OpenReview](https://openreview.net/forum?id=Hgw56DUFzD) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/warc-bench_web_archive_based_benchmark_for_gui_subtask_executions/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/2bf17c1d28ba14a8c7cf432c9910af6e-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：把真实和合成网站的局部操作封装为可重复执行的基准。学术价值是独立辨认网页子技能；工业价值是为浏览器操作做组件级回归。类比用归档试卷复测同一道题，而不是每天去访问会变动的网页。

## 知识地图

网页归档 → 沙箱回放 → 短程子任务 → 轨迹级判定 → 监督训练与可验证奖励比较。

## 论文精读

### Why — 研究动机

代理完成复杂网页任务之前，要能在日历、滚动区和筛选器等组件中稳定操作。只看整条任务是否完成，容易把组件操作错误和高层规划错误混为一谈。

### What — 核心方法

WARC-Bench 用 Web ARChive 记录页面资源，在沙箱中重放实际交互流程；任务指向短程但可能需要多次操作的组件操作（PDF 第 1 页图 1）。

### How — 实现机制

归档网站并定义局部目标及完成判据；让视觉智能体逐步读取截图和执行；到终点按整段轨迹是否达成目标计分；同样的验收机制也支持 RLVR（第 6 页图 3、第 7 页表 2）。

### So What — 实验与证据

第 7 页表 2：在 WARC-Bench 上，论文报告最佳 Claude 组合的轨迹级成功率为 64.83%；作者的 72B SFT 后再进行 RLVR 的方案为 52.8%，仅 SFT 为 48.8%（第 1 页摘要）。这些是归档短程任务结果，不代表真实网站的整体成功率。

### Now What — 对项目的启发

**我的判断：** 可以把团队产品的日期、筛选、分页组件做成短程回放，并把其结果与高层流程分别汇报。

## 术语词典

WARC：用于保存网页资源的归档格式。SVA：论文使用的子任务视觉智能体。RLVR：用可验证成功判据提供奖励的强化学习。

## 批判性评估

**我的判断：** 归档回放必须保留对判定有影响的交互状态；后端异步更新可能无法被同样复现。应在授权测试站点拿相同任务做归档与现网测试环境双评，测可重放性的收益及语义差异。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/2bf17c1d28ba14a8c7cf432c9910af6e-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/2bf17c1d28ba14a8c7cf432c9910af6e-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
