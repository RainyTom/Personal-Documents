---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Trade in Minutes! Rationality-Driven Agentic System for Quantitative Financial Trading ｜ 交易分钟！用于量化金融交易的理性驱动智能系统"
authors: ["Zifan Song","Kaitao Song","Guosheng Hu","Ding Qi","Junyao Gao","Xiaohua Wang","Dongsheng Li","Cairong Zhao"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=ROEwZAxqyS
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Trade in Minutes! Rationality-Driven Agentic System for Quantitative Financial Trading

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009501) · [OpenReview](https://openreview.net/forum?id=ROEwZAxqyS) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/trade_in_minutes_rationality-driven_agentic_system_for_quantitative_financial_tr/)

**会议：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/2db9fbe4f34340cb928c653a6333084b-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

**一句话：** TiMi 把 LLM 介入的策略开发与分钟级交易执行分离。 **学术价值：** 研究通过反馈迭代程序，而非在每次决策时重新提示模型。 **工业价值：** 提供可审计执行路径的架构参考，不构成投资建议。 **直觉类比：** 编译器可以慢，生产程序不能等编译器来决定下一条指令。

## 知识地图

通用策略归纳 → 按交易对适配 → 分层实现 → 交易程序执行 → 回放反馈与风险约束 → 更新待发布版本（§2）。

## 论文精读

### Why — 研究动机

持续调用 LLM 的交易代理把响应延迟和推理成本放进执行关键路径。论文把问题改写为：代理如何产出可部署、可反复改进的算法？

### What — 核心方法

系统先归纳跨交易对的策略，再按标的特点调整；策略、可复用函数、可调参数分层，部署的是程序，不是逐笔对话（PDF 第 4–5 页）。

### How — 实现机制

1. 策略代理分析一般模式，适配代理挑选候选并针对标的校准参数。
2. 编程代理把规则写入策略层，把计算与执行逻辑封装在函数层，把可调数值外置。
3. 收集收益、风险事件和执行统计，反馈代理将部分风险情境转为参数约束，提出更新供编程代理实现（§2.3–2.5）。

### So What — 实验与证据

表 1（PDF 第 7 页）汇报 2024 年历史回测。同一美股股指期货组，TiMi 的 ARR 为 8.9%、Sharpe 为 0.84、最大回撤为 10.5%；Momentum 分别为 8.0%、0.73、16.8%。ARR 衡量年度收益，Sharpe 衡量单位波动的超额收益，最大回撤表示从峰值到谷底的最大跌幅。另有 2025 年 1–4 月现场交易比较（PDF 第 8 页，表 3），TiMi 同组为 6.4%、0.74、20.3%；样本期和实验条件不同，不能与回测直接当成同口径提升或退化。

### Now What — 对项目的启发

**我的判断：** 对强调低延迟的代理项目，优先区分「探索、评审、发布」和「只运行已批准程序」两条路径；冻结执行配置，使每个线上决定能追溯到版本。

## 术语词典

- **策略适配：** 将通用交易思想转成某标的可执行的规则及参数。
- **最大回撤：** 衡量最糟糕的一段峰谷跌幅，与总收益回答不同问题。

## 批判性评估

**我的判断：** 方案的可迁移性依赖反馈窗口能代表未来行情和成交约束；短期实盘不能证明长期收益稳定，也无法单独归因给代理分工。后续可锁定交易成本、撮合规则与数据截点，做多市场滚动前推，再对比同预算下无反馈更新的版本。

## 参考资料

- [ICLR 2026 论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/2db9fbe4f34340cb928c653a6333084b-Paper-Conference.pdf)：§2.3–2.5、表 1、表 3。

项目：[[iclr-2026-agent-reading]]。
