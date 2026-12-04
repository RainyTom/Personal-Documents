---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: iclr-2026-agent-reading
---

# 搜索工作流论文精读 | FlowSearcher：复用怎么查，不复用旧答案

**原题：** FlowSearcher: Synthesizing Memory-Guided Agentic Workflows for Web Information Seeking  
**作者：** Keyi Xiang、Zeyu Feng、Zhuoyi Lin、Yueming Lyu、Shi Boyuan、Yew-Soon Ong、Ivor Tsang、Haiyan Yin  
**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/f15747119e0e3d00a34a7c17776d2999-Paper-Conference.pdf)  
笔记：[[xiang-2026-flowsearcher]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- 一句话：按子目标生成工作流图，利用历史流程帮助新搜索。
- 学术价值：将执行结构从隐式轨迹变成可记忆对象。
- **我的判断：** 对重复出现的信息搜集任务，可把有效查证策略版本化。
- 类比：保存调研路线图，每次仍查新的原始来源。

## 知识地图

总问题 → 子问题 → 经验检索 → 合成和执行工作流图 → 汇总与记忆。

## 论文精读

### Why — 研究动机

线性的调用序列不便表示独立支路或多路比对；固定模板又无法每次选合适的深度与工具。

### What — 核心方法

FlowSearcher 为每个子目标动态选择工具块和组合顺序，用分层记忆中的历史结构指导编排与执行，不依赖监督训练或 RLHF。

### How — 实现机制

按当前证据拆下一个子问题；检索历史经验，合成本轮工作流图并执行，根据新结果继续分解或结束；旧流程被整理成可再用的结构经验（PDF 第 4 页及方法节）。

### So What — 实验与证据

PDF 第 10 页表 2：GAIA 平均 Pass@1（单次尝试答对）在 First-Hit、First-Hit + General、开放块选择三种设置分别为 27.2、35.0、55.3。该实验是工作流选项对照，不能单独识别记忆模块收益。

### Now What — 对项目的启发

**我的判断：** 记录分支理由和来源核验结果，让工作流复用可审计，避免过时经验直接污染回答。

## 术语词典

- 工作流图：描述工具块及其执行依赖。
- 结构经验：从历史搜索中提炼的任务分解和工具组合。

## 批判性评估

**我的判断：** 假设旧工作流在不同问题或网页变化下仍可迁移。可按时间分出训练经验库与测试网页，在固定工具预算下比较命中经验、空记忆及打乱经验。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/f15747119e0e3d00a34a7c17776d2999-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10011673)
