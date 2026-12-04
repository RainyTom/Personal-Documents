---
type: writing
status: draft
created: 2026-12-04
updated: 2026-12-04
target: 论文精读
deadline: ""
project: iclr-2026-agent-reading
---

# 探索记忆论文精读 | GLoW：记住值得回头的地方，也记住为什么走不通

**原题：** Dual-Scale World Memory for LLM Agents towards Hard-Exploration Problems  
**作者：** Minsoo Kim、Seung-won Hwang  
**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/216f4cd12cfd69d46770bb2b491ae24b-Paper-Conference.pdf)  
笔记：[[kim-2026-dual-scale-world-memory-for-llm]] · [[draft-report-paper-index|全库目录]]

**证据范围：** 全文

## 论文定位

- 一句话：用全局轨迹前沿和局部试错记忆支持稀疏奖励探索。
- 学术价值：比较跨轨迹状态选择与邻近试探如何配合。
- **我的判断：** 对可回放的模拟环境有直接的评测设计启发。
- 类比：地图标记远处的岔路，现场笔记记录刚试过哪条。

## 知识地图

已发现高价值轨迹 → 全局选择出发状态 → 局部多路径试探 → 更新前沿。

## 论文精读

### Why — 研究动机

稀有奖励之间有大片无反馈地带；只看即时奖励的 Agent 难以决定是继续挖掘还是换一个出发点。

### What — 核心方法

全局保留发现的高价值轨迹供模型推断远期潜力；局部用 Multi-path Advantage Reflection 对比探索路径，提炼进展线索。

### How — 实现机制

用前沿轨迹选出值得继续的状态；从该状态试多条路径；比较这些路径与全局发现以形成局部指导，再把有价值的新轨迹放回全局前沿（PDF 方法节）。

### So What — 实验与证据

Jericho 文本游戏中，PDF 第 8 页表 1 报告各游戏分数的三次运行均值±标准差，同时列环境交互步数；GLoW 在所列十款游戏中的七款取得该表 LLM 方法最高分。第 9 页表 2 比较移除局部记忆、全局选择和轨迹前沿。

### Now What — 对项目的启发

**我的判断：** 在模拟环境可同时报告交互步数和模型 token；减少交互未必降低总预算。

## 术语词典

- 轨迹前沿：保留可供进一步探索的高价值路径。
- Advantage Reflection：从同一状态的多条路径对比中推断推进方向。

## 批判性评估

**我的判断：** 假设高潜力状态可以回访。非确定转移会让分支比较混入随机性；应限制回放次数并测试有噪声的状态恢复。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/216f4cd12cfd69d46770bb2b491ae24b-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10008626)
