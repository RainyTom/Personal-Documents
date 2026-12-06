---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Benchmarking LLM Tool-Use in the Wild ｜ 真实世界中的大型语言模型工具使用基准测试"
authors: ["Peijie Yu","Wei Liu","Yifan Yang","Jinjian Li","Zelong Zhang","Xiao Feng","feng zhang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=yz7fL5vfpn
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Benchmarking LLM Tool-Use in the Wild

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006500) · [OpenReview](https://openreview.net/forum?id=yz7fL5vfpn) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/benchmarking_llm_tool-use_in_the_wild/)

**证据范围：** 全文

## 论文定位

**一句话：** WildToolBench 把组合任务、跨轮隐含意图和指令类型切换放进同一段工具对话。**学术价值：** 将调用能力和适应对话的能力分开观察。**工业价值：** 网关和助手回归不能只测一条写得很完整的调用指令。**直觉类比：** 用户边点菜边改口，有时只是问一句，并没有要下单（PDF 第 1 页、§3）。

## 知识地图

用户日志提炼行为模式 → 工具与场景配对 → 模拟多轮轨迹并人工核对 → 单任务正确率／整段会话正确率。

## 论文精读

### Why — 研究动机

真实对话的难点有时不在某个工具，而在用户把目标分多轮给出、隐去能从旧上下文推得的信息，或在闲聊、追问和真正授权执行之间切换（PDF 第 1–2 页）。

### What — 核心方法

围绕三类行为建题：组合任务要求理解串行与并行依赖；隐含意图要求利用上下文找缺失参数或推断目标；指令切换要求识别当前应调用、澄清还是作普通回复（PDF §3.3–3.5）。

### How — 实现机制

1. 从真实日志归纳使用场景和行为，改写扩展为 256 个场景，并清理公开工具接口形成候选工具集。
2. 为各场景挑选工具并配置任务；由模拟用户和助理生成初始轨迹，随后人工标注与检查。
3. 对照标注的工具调用评估各任务；整段会话须四项任务全部完成才算正确（PDF 第 3–4、6 页，图 3）。

### So What — 实验与证据

| 同一 WildToolBench 设置 | 任务准确率 | 会话准确率 |
|---|---:|---:|
| Gemini-2.0-Thinking | 61.04% | 14.45% |
| Claude-4-Sonnet | 56.54% | 12.50% |

来源：PDF 第 7 页，表 2。会话得分是合取指标：即使不少单题正确，一次调用遗漏或误触发也可能使整段不合格；不能把两列差值直接当成遗忘率。

### Now What — 对项目的启发

**我的判断：** 给工具助手加入同一目标的三种回归变体：完整说明、分轮透露、途中改口。单列未获明确意图就执行、已有上下文却重复追问、该执行却继续闲聊三类失败。

## 术语词典

- **工具调用拓扑：** 一项任务中工具之间的串行、并行或混合依赖结构。
- **会话准确率：** 全部任务成功的会话占比，不是各任务准确率的算术平均。

## 批判性评估

**我的判断：** 场景源于真实日志，但评测假设模拟和改写保持了原始行为难度。参考调用也可能漏掉真实环境中功能等价的路径。可把经授权的自然对话片段与相同工具和目标的合成版本配对，再叠加实际执行或末态验证，量化对话来源与判分方式分别造成的差异。

## 参考资料

- [ICLR 2026 Proceedings：Benchmarking LLM Tool-Use in the Wild](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4fb6b4482e4e24a33a3de5b01a011eb0-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/4fb6b4482e4e24a33a3de5b01a011eb0-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
