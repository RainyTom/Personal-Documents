---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: vector-index-frontier
---

# 项目记忆论文精读 | Memorix 让“用哪一版资料”可以被重放

**原题：** Memorix: Managing Memory Selections for AI Agents  
**作者：** Jing Zhang、Xiaguannan Song、Dong Du、Erhu Feng、Yubin Xia  
**发表：** arXiv v1，2026  
**来源：** [论文页面](https://arxiv.org/abs/2611.00060v1)  
笔记：[[zhang-2026-memorix]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- **一句话：** 将跨任务稳定的资料选择提前算好，定版后按环境挂载。
- **学术价值：** 把项目级资料选择、组合与运行时读取解耦，让版本交付成为可独立测量的对象。
- **工业价值：** 可复用项目文档与规则并追踪 agent 当时看到的资料版本；适合版本选择相对稳定的项目。
- **直觉类比：** 给项目发一份有目录、有版号的资料包，而不是每做一题临时抓取几张网页。

## 知识地图

源文件 → 不可变 Store generation → Derivation 固定选择 → Environment 组合挂载 → Quest/Profile 帮助激活和更新 View。

## 论文精读

### Why — 研究动机

临时组装记忆既重复消耗资源，也可能混用不同版本的文档。若上下文来自匿名 prompt 片段，任务失败后还很难重现材料到底是什么（摘要、Fig. 1）。

### What — 核心方法

Store 负责身份与历史；View 将内容的选择（Derivations）和布局的组合（Environment）分开；Quests 与 Profiles 协助在项目中使用并刷新 View（摘要、架构小节）。

### How — 实现机制

来源按稳定身份固定，项目以 `.memory/` 激活已构建的视图，agent 使用通用文件接口读取。generation 为布局与内容提供可恢复的引用；视图不是把全部文件预先塞入上下文，agent 仍按任务决定读什么。

### So What — 实验与证据

SWE-ContextBench Lite 的 99 项任务里，Memorix 解出 64.6%，MemOS 59.6%、OpenViking 57.6%、Mem0 50.5%、无记忆 44.4%（Fig. 8）。LibEvolutionEval 子集另测交付资料版本，Memorix 在该子集所有任务中只交付正确版本（Fig. 14）；这衡量材料正确，不等于全部编程题正确，任务通过率另外见 Fig. 13。

### Now What — 对项目的启发

**我的判断：** [推断] 把 generation 成员和挂载路径用作向量实验的真值集，再测试同一历史 View 的 top-k。项目选择复用、候选召回、模型最终答题应有各自的指标，不把 View 能重放直接解释为历史 ANN 已解决。

## 术语词典

- **Generation：** 可引用的 Store 历史代次。
- **Derivation：** 固定选择结果及输入身份。
- **Environment：** 组织所选材料如何挂载到项目。

## 批判性评估

**我的判断：**

- **假设：** [推断] 适用性取决于项目内不同任务共享资料的程度，以及版本信息能否被准确定位。
- **实验：** 预计算开销需要随任务数摊销（Fig. 11），而 Fig. 12 中位端到端延迟与 MemOS 接近，不能把成本优势写成运行总是更快。
- **边界：** 论文量测预选资料和视图，不提供任意历史路径下的向量 top-k 算法。
- **后续工作：** [推断] 以频繁迁移版本、跨项目临时依赖为压力，观察预选视图的过时成本和任务时补读的收益。

## 参考资料

- [论文页面](https://arxiv.org/abs/2611.00060v1) · [原文 PDF](../../11-papers-pdf/agent-memory/zhang-2026-memorix.pdf) · [[zhang-2026-memorix|原始笔记]]
- Fig. 1 与架构小节；Figs. 8、11–14（成功率、摊销开销、延迟及版本）。
