---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "MobileIPL: Enhancing Mobile Agents Thinking Process via Iterative Preference Learning ｜ MobileIPL：通过迭代偏好学习提升移动智能体思维过程"
authors: ["Kun Huang","Weikai Xu","Yuxuan Liu","Quandong Wang","Pengzhi Gao","Wei Liu","Jian Luan","Bin Wang","Bo An"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=PS8iu4PxKz
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# MobileIPL: Enhancing Mobile Agents Thinking Process via Iterative Preference Learning

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009674) · [OpenReview](https://openreview.net/forum?id=PS8iu4PxKz) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/mobileipl_enhancing_mobile_agents_thinking_process_via_iterative_preference_lear/)

**证据范围：** 全文

## 论文定位

**一句话：** 在同一张移动截图上采样多条思路，用叶节点动作对错构造中间偏好。**学术价值：** 给无人工过程评分的推理训练提供近似信用分配。**工业价值：** 可用已有动作标注改造训练数据，而非逐句标注理由。**类比：** 给解题草稿分叉，拿最后能否答对给分叉打分。

## 知识地图

真实截图上的指令扩展 → SFT 暖启动 → CoaT 树 → 叶节点规则奖励 → 思考级偏好训练。

## 论文精读

### Why — 研究动机

固定推理模板可能过拟合；只训练最终答案又不告诉模型中间选择是否值得保留。

### What — 核心方法

迭代偏好学习 IPL 将多条 Action-Planning Thoughts 组织成树；借叶节点得分生成思考级 DPO 偏好，而不另训人工标注的过程奖励模型。

### How — 实现机制

先借 GPT-4o 在实际移动截图上生成多样问答，做暖启动；再用当前模型重复采样 CoaT 分支；对叶节点动作按规则打分并回传，取可比较的思路对做 T-DPO，更新后继续采样（PDF pp. 4–6）。

### So What — 实验与证据

AndroidControl 高层指令设置下，MobileIPL 的 Grounding 为 77.0、Step.Acc 为 72.7（PDF p. 8，表 3）；同页表 4 将域内与未见应用、未见任务拆开。Step.Acc 衡量单步判断，不等同在线整条任务达成。

### Now What — 对项目的启发

**我的判断：** 评估推理训练时，除了单步正确，还应看推理分支是否增加无关动作，及其在页面突变后的恢复率。

## 术语词典

- **CoaT：** 动作规划思考链。
- **T-DPO：** 以中间思考候选的优劣对训练偏好。

## 批判性评估

**我的判断：** 叶节点得分能给分支提供信号，但偶然选对动作也可能抬高错误思路。可用人工抽样核对分支判断，并将最终动作相同、思路不同的对照放进在线回放。

## 参考资料

- [ICLR 2026 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/61122fec6f7c24d0c4c7fee4fa3e2086-Paper-Conference.pdf)（页码为 PDF 页序）。

项目：[[iclr-2026-agent-reading]]。
