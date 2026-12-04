---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: iclr-2026-agent-reading
---

# 长程搜索论文精读 | AgentFold：搜到关键线索就细记，做完子任务就深折叠

**原题：** AgentFold: Long-Horizon Web Agents with Proactive Context Folding  
**作者：** Rui Ye、Zhongwang Zhang、Kuan Li、Huifeng Yin、Zhengwei Tao、Yida Zhao、Liangcai Su、Liwen Zhang、Wenbiao Yin、Zile Qiao、Xinyu Wang、Pengjun Xie、Fei Huang、Jingren Zhou、Siheng Chen、Yong Jiang  
**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/fa948624dfde013671e72c1a7ca4aebc-Paper-Conference.pdf)  
笔记：[[ye-2026-agentfold]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- 一句话：让网页 Agent 按当前任务进展选择压缩粒度。
- 学术价值：在长程交互中研究保留细节与折叠完整子任务的时机。
- **我的判断：** 适合分析网页调研的上下文成本与证据保留。
- 类比：调查未结束时留线索卡，结案后只写一份带出处的结论。

## 知识地图

当前交互与状态摘要 → 细粒度压缩／深度合并 → 更短的工作上下文 → 后续工具调用。

## 论文精读

### Why — 研究动机

原始轨迹会随调用轮数持续增长；反复重写整个历史容易逐渐淘汰后面仍有用的事实，并破坏已可复用的前缀。

### What — 核心方法

AgentFold 把折叠作为 Agent 学到的决策：单步浓缩保留细证据，深度合并则用一条抽象替代连续多个状态。

### How — 实现机制

把最近交互变成新状态摘要并追加，或与之前的一段状态摘要融合后替换该段；未改动的前缀可以继续复用（PDF 第 2、4、7 页）。

### So What — 实验与证据

PDF 第 7 页表 1：AgentFold-30B-A3B 在 BrowseComp、BrowseComp-ZH 上分数分别为 36.2、47.3；同表 DeepSeek-V3.1-671B-A37B 分别为 30.0、49.2。这是系统级比较，不是独立折叠机制消融。PDF 第 14 页表 2 提供逐轮折叠实例。

### Now What — 对项目的启发

**我的判断：** 控制上下文时给要保留的网页事实附不被摘要重写的来源标识，便于查证。

## 术语词典

- 细粒度浓缩：以新摘要表示最近单步。
- 深度合并：将连续交互与摘要折叠成子任务级记忆。

## 批判性评估

**我的判断：** 深折叠假设已结束子任务的中间细节不会再被问到。可构造后续分支重新依赖旧页面细节的实例，在固定累计推理预算下比较折叠与原文回访。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/fa948624dfde013671e72c1a7ca4aebc-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10010254)
