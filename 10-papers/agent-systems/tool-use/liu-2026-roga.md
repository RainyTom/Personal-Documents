---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "ROGA: Scaling Generalist Agents for Office Productivity Tasks via Tool Generation ｜ ROGA：通过工具生成实现通用智能体在办公生产力任务上的扩展"
authors: ["Mugeng Liu","Xiaojun Ma","Yuhang Xie","Qin Chen","Xuanzhe Liu","Yun Ma"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=KTyLxtODB9
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# ROGA: Scaling Generalist Agents for Office Productivity Tasks via Tool Generation

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10010129) · [OpenReview](https://openreview.net/forum?id=KTyLxtODB9) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/roga_scaling_generalist_agents_for_office_productivity_tasks_via_tool_generation/)

[官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1ed4723f12853cbd02aecb8160f5e0c9-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：ROGA 针对需要反复读取和修改同一文档对象的办公任务，把主动探查、对象状态和工具版本放进同一个执行循环。学术价值是把自动工具生成从单次代码合成改为有状态的能力管理；工业价值是为文档自动化提供可检验的对象账本与变更预演设计。直觉上像一名先勘查工作簿、为单元格范围贴标签、再用副本试改的同事。

## 知识地图

文档局部观察 → 理解工具 → 符号状态 → 操作工具 → 影子验证 → 执行或修订；工具管理器把通过验证的能力送回可复用集合（PDF 第 5–7 页，图 1–2）。

## 论文精读

### Why — 研究动机

长文档无法完整塞入上下文，而修改工作簿之后，下一步需要的是同一个已更新对象，不是上一轮文字摘要。只在遇到动作时生成临时代码既丢失对象演化，也会为相似子任务重复生成工具（PDF 第 2–4 页）。

### What — 核心方法

ROGA 将文件上下文、持久符号记忆和当前能力集同时列为决策状态。Planner 决定生成、执行或结束；Executor 承担对象连续性，工具管理器负责生成、验证、使用、修订与淘汰（PDF 第 4–7 页）。

### How — 实现机制

1. Planner 发现知识缺口，用理解工具定向收集元数据，再把发现写进世界模型；理解与修改分开。
2. Executor 在共享沙箱记录中间对象的句柄。后续工具引用这个对象；论文设计中，执行成功才提交，失败回滚。
3. 新工具或修订版先在当前状态的影子副本试运行，同时用 LLM 评审它是否符合用户意图。双通道反馈决定进入可用集合或返回修订（PDF 第 5–7 页，图 1–2）。

### So What — 实验与证据

PDF 第 8 页表 2，以下均使用 GPT-4.1；Exec@1 指一次执行不报错，Pass@1 指一次成功完成任务。

| 办公子集 | 对照 | Pass@1：对照 → ROGA |
|---|---|---:|
| OSWorld | OctoTools | 18.18% → 31.82% |
| WindowsAgentArena | OctoTools | 26.19% → 28.57% |
| GAIA-Office | OWL | 73.08% → 76.92% |

OSWorld 中 ROGA 的 Exec@1 为 95.45%，远不等于其 Pass@1；移除主动建模时 Exec@1 为 96.36%，但 Pass@1 为 20.00%（同表）。

### Now What — 对项目的启发

**我的判断：** 先做一个脱敏工作簿试点，把读取元数据、编辑副本、验证结果拆开；分别记录对象丢失、工具报错和业务目标不满足，避免把无异常执行当成功。

## 术语词典

- **ATG**：按需自动生成任务工具。
- **PSM**：记录中间对象句柄及状态演化的持久符号记忆。
- **SSC**：把影子执行与意图评审结合的情境自修正。

## 批判性评估

**我的判断：** 回滚和预演依赖关键状态能在沙箱表达与复制；这对内存中的文档对象合理，但表 2 不证明外部共享文档或并发编辑也具备同样保证。可在隔离环境分别引入版本变化和中途失败，独立确认是否留存副作用，并核对工具复用是否跨模板成立。

## 参考资料

- [ICLR 2026 官方论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/1ed4723f12853cbd02aecb8160f5e0c9-Paper-Conference.pdf)：§3、图 1–2；§4、表 2。

项目：[[iclr-2026-agent-reading]]。
