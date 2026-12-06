---
type: paper
status: inbox
created: 2026-12-01
updated: 2026-12-05
title: "Exploratory Memory-Augmented LLM Agent via Hybrid On- and Off-Policy Optimization ｜ 基于同策略与异策略混合优化的探索式记忆增强大语言模型智能体"
authors: ["Zeyuan Liu","Jeonghye Kim","Xufang Luo","Dongsheng Li","Yuqing Yang"]
year: 2026
venue: ICLR
arxiv: ""
doi: ""
url: https://openreview.net/forum?id=UOzxviKVFO
pdf: ""
code: ""
key_claim: ""
project: iclr-2026-agent-reading
tags: [paper, use/agent-memory]
---

# Exploratory Memory-Augmented LLM Agent via Hybrid On- and Off-Policy Optimization

[ICLR 官方条目](https://iclr.cc/virtual/2026/poster/10009229) · [OpenReview](https://openreview.net/forum?id=UOzxviKVFO) · [收录来源](https://m0rtzz.github.io/paper-notes/ICLR2026/llm_agent/exploratory_memory-augmented_llm_agent_via_hybrid_on-_and_off-policy_optimizatio/)

**发表：** ICLR 2026 · [官方全文](https://proceedings.iclr.cc/paper_files/paper/2026/file/b589d92785e39486e978fa273d0dc343-Paper-Conference.pdf)  

**证据范围：** 全文

## 论文定位

- 一句话：用经验提示拓展探索，再训练模型在没有提示时复用有效行为。
- 学术价值：将探索时的辅助信息与部署时的策略输入区分。
- **我的判断：** 对训练能看反馈、部署不能长期保留轨迹的任务有参考价值。
- 类比：练习时翻错题本，上场时不带。

## 知识地图

轨迹与反馈 → 经验提示 → 带／不带提示的采样与更新 → 无提示部署；也可用记忆做测试时适配。

## 论文精读

### Why — 研究动机

在线强化学习若长期访问不到有奖励的新状态，就没有足够学习信号；完全依赖外部提示又会让部署能力受提示质量制约。

### What — 核心方法

EMPO² 将经验记忆提供的探索线索与 on-policy、off-policy 更新结合，训练时既学使用提示，也学无提示地执行。

### How — 实现机制

从已有交互形成提示并用于部分 rollout；常规与带提示分支按各自条件更新；离策略分支在带提示分布采样，却更新无提示策略，用动作概率比校正（PDF 第 15 页表 3）。论文还分析低概率 token 对稳定性的影响（第 6 页图 6）。

### So What — 实验与证据

PDF 第 1 页图 1 与第 8 页表 1、第 9 页表 2 报告：相对于 GRPO，ScienceWorld 和 WebShop 分数分别相对增加 128.6% 和 11.3%，不是百分点。主表的 EMPO² 测试不使用记忆；WebShop 同表另列成功率。

### Now What — 对项目的启发

**我的判断：** 同时评测有记忆和无记忆版本，区分记忆本身的效用与行为内化。

## 术语词典

- Rollout：策略与环境交互生成的轨迹。
- Off-policy：用不同策略分布采得的行为更新目标策略。

## 批判性评估

**我的判断：** 方法假设历史提示能探索到有用行为。超出训练任务的失败经验可能反而误导；可控地替换提示质量并匹配两组环境交互预算，比较无提示模型表现。

## 参考资料

- [ICLR 2026 官方论文 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b589d92785e39486e978fa273d0dc343-Paper-Conference.pdf)
- [ICLR 2026 会议页面](https://iclr.cc/virtual/2026/poster/10009229)

项目：[[iclr-2026-agent-reading]]。
