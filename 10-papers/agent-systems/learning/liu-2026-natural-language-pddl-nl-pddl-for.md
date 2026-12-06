---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Natural Language PDDL (NL-PDDL) for Open-world Goal-oriented Commonsense Regression Planning in Embodied AI ｜ 用于具身AI开放世界目标导向常识回归规划的NL-PDDL自然语言PDDL"
authors: ["Xiaotian Liu","Armin Toroghi","Jiazhou Liang","David Courtis","Ruiwen Li","Ali Pesaranghader","Jaehong Kim","Tanmana Sadhu","Hyejeong Jeon","Scott Sanner"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=kWCNhRdcDI
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Natural Language PDDL (NL-PDDL) for Open-world Goal-oriented Commonsense Regression Planning in Embodied AI

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007784) · [OpenReview](https://openreview.net/forum?id=kWCNhRdcDI) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/natural_language_pddl_nl-pddl_for_open-world_goal-oriented_commonsense_regressio/)

**来源：** [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/d7c7b6f2e4ad3f56b85eaae765016d3a-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- **一句话：** 用符号回归规划确定动作前提，用模型判断词义对齐，并在执行时检查未知条件。
- **学术价值：** 在动作模型与自然语言目标措辞不一致时，保留可解释的逻辑规划过程。
- **工业价值：** 为家庭仿真等环境提供可追溯的感知请求，不需要先把整个世界穷举建模。
- **直觉类比：** 由「早餐要有热面包」倒推需要烤面包；先确认手边有什么，再决定走哪条方案。

## 知识地图

动作效果模型 → 后继状态公理 → 目标语义对齐 → 前置条件倒推 → 根据观察选择可执行分支。

## 论文精读

### Why — 研究动机

经典 PDDL 依赖模型形式完整且谓词能精确统一；具身代理既可能没看见必要物体，也可能遇到用户说「加热」、动作模型写「烘烤」的词义错位。直接生成动作则难以解释某动作为什么能满足预期因果前提。

### What — 核心方法

NL-PDDL 把先决条件和动作效果保留在逻辑规划骨架内，让 LLM 辅助类型及谓词蕴含判断，而不是直接生成全部计划。未知事实可在执行条件计划时按需确认（PDF pp. 2、4–7，图 1–6）。

### How — 实现机制

1. 根据动作的正、负效果构建后继状态公理，区分动作造成的变化和沿用状态。
2. 从目标向前置条件回归：例如用 LLM 判断「面包已烘烤」是否蕴含「面包已加热」；带否定时调整蕴含方向。
3. 对由多条件组成的目标按析取范式合并候选；执行时针对影响分支选择的未知条件获取观察。

### So What — 实验与证据

作者在部分可观测的 ALFWorld 对齐与措辞错位版本中比较任务完成率 SR，下面是对同一评测表中直接使用 GPT-4o 的规划基线（PDF pp. 8–9，表 1、3）。

| 场景 | 模态 | GPT-4o 直接规划 | NL-PDDL |
|---|---|---:|---:|
| 语义对齐 | 文本 | 21% | 94% |
| 语义对齐 | 视觉 | 8% | 84% |
| 目标与动作描述错位 | 文本 | 17% | 91% |
| 目标与动作描述错位 | 视觉 | 7% | 80% |

### Now What — 对项目的启发

**我的判断：** 记录每次「谓词蕴含 → 导致哪条行动分支」及必要观察项，便于把感知漏检与计划错误分开排查。

## 术语词典

- **PDDL：** 描述规划问题中动作、状态与目标的语言。
- **回归规划：** 从期望结果反推出执行某动作前需要成立的条件，不是统计回归。
- **后继状态公理：** 用先前状态与动作效果说明事实何时在下一状态成立。

## 批判性评估

**我的判断：** 可解释的推导仍取决于动作模型、观察与蕴含判断正确；这不是现实世界开放词汇的安全保证。论文指出多蕴含会放大析取展开成本（PDF p. 6）；可用容易混淆的否定、近义但不蕴含的目标做压力测试，分别记录误蕴含率、计划展开成本与执行错误。

## 参考资料

- Liu 等，ICLR 2026：[官方论文全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/d7c7b6f2e4ad3f56b85eaae765016d3a-Paper-Conference.pdf)，图 1–7、表 1–3。

项目：[[iclr-2026-agent-reading]]。
