---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "In-the-Flow Agentic System Optimization for Effective Planning and Tool Use ｜ 有效规划与工具使用的流式智能系统优化"
authors: ["Zhuofeng Li","Haoxiang Zhang","Seungju Han","Sheng Liu","Jianwen Xie","Yu Zhang","Yejin Choi","James Zou","Pan Lu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=Mf5AleTUVK
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# In-the-Flow Agentic System Optimization for Effective Planning and Tool Use

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009931) · [OpenReview](https://openreview.net/forum?id=Mf5AleTUVK) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/in-the-flow_agentic_system_optimization_for_effective_planning_and_tool_use/)

**英文标题：** In-the-Flow Agentic System Optimization for Effective Planning and Tool Use  
**会议：** ICLR 2026  
**来源：** [论文正文](https://proceedings.iclr.cc/paper_files/paper/2026/file/52c4a736cd63b3c7bf52011a1f66f3f6-Paper-Conference.pdf) · [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/52c4a736cd63b3c7bf52011a1f66f3f6-Abstract-Conference.html)  

**证据范围：** 全文

## 论文定位

**一句话：** 用在线工具反馈训练多模块系统中的规划器。

**学术价值：** 把模块化执行与 on-policy 优化接起来。**工业价值：** 为保留工具接口、单独更新调度器提供思路。**直觉类比：** 调度员在实操中学习，而不是只背高手的调度记录。

## 知识地图

Planner → Tool Executor → Verifier → 更新共享记忆并重复 → Generator 输出；结果反馈给 Planner。

## 论文精读

### Why — 研究动机

离线模仿看不到部署时工具返回的错误和意外状态；另一方面，全上下文单策略将调用、验收和作答揉在一起。

### What — 核心方法

AgentFlow 使用不断更新的记忆连接四模块，只在在线交互中优化规划器。

### How — 实现机制

规划器根据记忆选动作，执行器调用工具，验证器检查是否继续，生成器整理结果。Flow-GRPO 把最终可核验回报广播到同轨迹各轮，使用同题候选轨迹组归一化的优势更新规划器（PDF 第 4–6 页）。

### So What — 实验与证据

PDF 第 8 页表 3 的六项任务平均准确率：Qwen2.5-7B 冻结规划器 38.5%，Flow-GRPO 55.7%，该文离线 SFT 19.5%。其中 GAIA 为 17.2%、33.1%、6.3%。证据针对表内训练配置，不意味着所有离线训练都会退化。

### Now What — 对项目的启发

保留工具通道与输出验收的稳定接口，先用可验证任务衡量规划器更新，再测 API 超时、空结果和替代工具的恢复。

## 术语词典

- **On-policy：** 用当前策略的交互轨迹学习。
- **轨迹回报广播：** 将终局信号用于同一轨迹的多轮更新。

## 批判性评估

**我的判断：** 方案依赖可靠终局判定；共享回报无法直接区分轨迹中哪步贡献了成功。可固定工具预算，注入可逆故障并比较过程标注与纯轨迹回报对恢复率的影响。

## 参考资料

- [ICLR 2026 Proceedings：In-the-Flow Agentic System Optimization for Effective Planning and Tool Use](https://proceedings.iclr.cc/paper_files/paper/2026/hash/52c4a736cd63b3c7bf52011a1f66f3f6-Abstract-Conference.html) · [正式论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/52c4a736cd63b3c7bf52011a1f66f3f6-Paper-Conference.pdf)。文中页码按 PDF 顺序。

项目：[[iclr-2026-agent-reading]]。
