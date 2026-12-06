---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Nemotron-Research-Tool-N1: Exploring Tool-Using Language Models with Reinforced Reasoning ｜ Nemotron-Research-Tool-N1：强化推理工具使用语言模型探索"
authors: ["Shaokun Zhang","Yi Dong","Jieyu Zhang","Jan Kautz","Bryan Catanzaro","Andrew Tao","Qingyun Wu","Zhiding Yu","Guilin Liu"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=yiE16lWzDj
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# Nemotron-Research-Tool-N1: Exploring Tool-Using Language Models with Reinforced Reasoning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10006535) · [OpenReview](https://openreview.net/forum?id=yiE16lWzDj) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/nemotron-research-tool-n1_exploring_tool-using_language_models_with_reinforced_r/)

**证据范围：** 全文

## 论文定位

**一句话：** Tool-N1 用格式合法且功能正确的二元奖励训练调用工具，不要求模型模仿教师逐步推理。**学术价值：** 把是否需要蒸馏推理轨迹变成可对照的训练配方问题。**工业价值：** 在已有参考调用的场景，先验证是否需要付费标注推理过程。**直觉类比：** 评卷只核对操作是否合规、有效，不要求写出与范文一样的草稿（PDF §3、§4.3）。

## 知识地图

工具调用数据 → 思考／输出模板 → 格式及功能校验 → 二元 RL 奖励 → 基准与训练配方对照。

## 论文精读

### Why — 研究动机

只用工具调用的标注做 SFT 不提供中间推理；但蒸馏教师文本又可能把表面表达和真正的调用决策混在一起。作者转而问：只对可检验输出给奖励，是否足以学到有效调用策略？（PDF 第 1–2 页）。

### What — 核心方法

模型按模板生成思考和动作。奖励不打分思考内容；响应符合输出格式且调用功能正确才得满分。格式合规或猜对函数名不等于整个调用正确（PDF 第 4–5 页，§3.2–3.3）。

### How — 实现机制

1. 从工具调用语料整理交互上下文、可用工具与参考输出。
2. 使用统一思考模板允许模型自行推导动作。根据调用输出的格式及功能正确性计算二元奖励，再做规则驱动的 RL。
3. 单独固定一批 ToolACE 数据，比较无推理 SFT、有推理 SFT、纯 RL 与先 SFT 再 RL，避免把数据来源差异直接解释成训练配方优势（PDF 第 4–7 页）。

### So What — 实验与证据

| 测试 | 结果 | 原文 |
|---|---|---|
| BFCL 官方脚本、整体准确率 | Tool-N1-7B 84.82%、Tool-N1-14B 85.97%、GPT-4o 83.97%；7B 的个别子类并不领先 | PDF 第 6 页，表 1 |
| ToolACE 5,518 个训练实例的配方对照 | 表中几种 RL 配方平均准确率接近；先用蒸馏推理做 SFT 再做 RL 并不总优于纯 RL | PDF 第 7 页，表 2 |

### Now What — 对项目的启发

**我的判断：** 先为工具输出建立可复验的调用判定器，再选训练配方。把格式错、函数错、参数语义错分别记录作诊断指标，不必把它们全变成会被模型优化的部分奖励。

## 术语词典

- **SFT：** 对已有示范序列做监督微调。
- **二元奖励：** 同时满足所有指定条件得 1，否则为 0（PDF §3.3）。

## 批判性评估

**我的判断：** 核心假设是参考调用能代表当前上下文的功能正确性。表 1 的榜单成绩不证明模型解释可靠，也不覆盖执行结果等价但参数形式不同的所有情况。可构建多解、状态依赖的任务，在沙盒中按末态验收，再比较纯 RL 与 SFT→RL 的表现，并同时记录规则奖励与真实验收的分歧。

## 参考资料

- [ICLR 2026 Proceedings：Nemotron-Research-Tool-N1: Exploring Tool-Using Language Models with Reinforced Reasoning](https://proceedings.iclr.cc/paper_files/paper/2026/hash/93b3d975f9a2448964a906199db98a9d-Abstract-Conference.html) · [全文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/93b3d975f9a2448964a906199db98a9d-Paper-Conference.pdf)

项目：[[iclr-2026-agent-reading]]。
