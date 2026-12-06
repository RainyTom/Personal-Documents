---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "FingerTip 20K: A Benchmark for Proactive and Personalized Mobile LLM Agents ｜ FingerTip 20K：主动与个性化移动LLM代理基准"
authors: ["Qinglong Yang","Haoming Li","Haotian Zhao","Xiaokai Yan","Jingtao Ding","Fengli Xu","Yong Li"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=n3iFV0gLMc
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper]
---

# FingerTip 20K: A Benchmark for Proactive and Personalized Mobile LLM Agents

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10007512) · [OpenReview](https://openreview.net/forum?id=n3iFV0gLMc) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/fingertip_20k_a_benchmark_for_proactive_and_personalized_mobile_llm_agents/)

**发表：** ICLR 2026 · [官方 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/88f43bcddeefc0d2899153bdab07981d-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

一句话：从用户日常手机使用记录中分别考“现在可能想做什么”和“愿意怎么做”。学术价值是把任务意图及操作偏好作为不同预测对象；工业价值是给主动助手增加误推荐和偏好匹配维度。像熟悉的助手既要猜准当前需求，也要尊重个体习惯。

## 知识地图

日常意图与上下文 → 历史演示 → 主动建议；给定任务与历史 → 个性化轨迹。

## 论文精读

### Why — 研究动机

以显式指令为起点的基准不检验主动性；以终态是否成功为唯一指标的基准也看不出用户是否认可执行路线。

### What — 核心方法

FingerTip 20K 在用户日常使用中收集连续 Android 演示，分主动任务建议与个性化任务执行两条轨道（PDF 第 4 页图 2）。

### How — 实现机制

用户用采集 App 在实际使用时记录意图及操作；将配套历史与当前观察提供给建议轨，评估预测意图；执行轨在给定任务下比较完成情况与动作序列相似度（第 5 页图 3、第 8–9 页）。

### So What — 实验与证据

第 8 页表 3：一般模型的最佳主动建议 SR1 为 12.8%；论文另在人评抽样的 400 个测试 episode 上报告人类为 30.3%，应注意抽样范围。第 9 页表 4：UI-TARS-1.5-7B 的个性化执行成功率 SR2 为 38.5%，该数不等于轨迹相似度 Sim2。

### Now What — 对项目的启发

**我的判断：** 主动建议优先设计为用户可忽略的确认项；偏好表示应允许撤回，并仅保存判断任务需要的数据。

## 术语词典

SR1：主动任务建议成功率。SR2：个性化轨道的任务执行成功率。Sim2：轨迹相似度，不是任务是否完成。

## 批判性评估

**我的判断：** 将历史动作视为稳定偏好的代理是关键假设；相似路径也可能来自界面限制，不能证明用户满意。可在用户同意下呈现同等成功的不同路线，记录明确偏好，再与离线相似度对照。

## 参考资料

- [ICLR 正式论文](https://proceedings.iclr.cc/paper_files/paper/2026/file/88f43bcddeefc0d2899153bdab07981d-Paper-Conference.pdf)
- [ICLR 论文集摘要](https://proceedings.iclr.cc/paper_files/paper/2026/hash/88f43bcddeefc0d2899153bdab07981d-Abstract-Conference.html)

项目：[[iclr-2026-agent-reading]]。
